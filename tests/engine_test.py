# Copyright 2021 George Zhao and contributors
# SPDX-License-Identifier: MIT

"""Midea cloud device engine tests."""

import asyncio
from typing import Any

import pytest

from mideacloud import MeijuCloud, MideaCloudApiError
from mideacloud.devices import MideaCloudDevice
from mideacloud.profiles import (
    BinarySensorField,
    ButtonField,
    Calculation,
    DeviceProfile,
    EqualCondition,
    LockField,
    NotCondition,
    NumberField,
    SelectField,
    SensorField,
    SwitchField,
)

from .common import (
    MockedCloud,
    mock_meiju_login,
    refreshed_device,
    reply,
    sent_controls,
)
from .const import APPLIANCE, MEIJU_CONTROL, MEIJU_STATUS

pytestmark = pytest.mark.asyncio


async def test_refresh_defaults_and_calculations(
    mocked: MockedCloud,
    meiju: MeijuCloud,
) -> None:
    """Test defaults fill gaps and calculations derive values."""
    profile = DeviceProfile(
        switches=(SwitchField(key="buzzer", default_value="on"),),
        calculate=(
            Calculation(
                output="power_kw",
                inputs=("power",),
                compute=lambda v: v["power"] / 1000,
            ),
            Calculation(
                output="ratio",
                inputs=("power", "zero"),
                compute=lambda v: v["power"] / v["zero"],
            ),
            Calculation(
                output="unused",
                inputs=("missing",),
                compute=lambda v: v["missing"],
            ),
            Calculation(
                output="label",
                inputs=("mode",),
                compute=lambda v: v["mode"].upper(),
            ),
        ),
    )

    device = await refreshed_device(
        mocked,
        meiju,
        {"power": "1500", "zero": 0, "mode": "cool", "power_kw": None},
        profile,
    )

    mocked.post(MEIJU_STATUS, payload=reply({"buzzer": "off"}))
    await device.async_refresh()
    mocked.post(MEIJU_STATUS, payload=reply({}))
    await device.async_refresh()

    assert device.attributes == {
        "buzzer": "off",
        "power": "1500",
        "zero": 0,
        "mode": "cool",
        "power_kw": 1.5,
        "label": "COOL",
    }


@pytest.mark.parametrize(
    ("key", "value"),
    [
        pytest.param("power", "on", id="flat"),
        pytest.param("eco.status", "off", id="nested"),
        pytest.param("swing.lr", "on", id="underscore"),
        pytest.param("eco.missing", None, id="missing"),
        pytest.param("absent", None, id="absent"),
    ],
)
async def test_get_value(
    mocked: MockedCloud,
    meiju: MeijuCloud,
    key: str,
    value: str | None,
) -> None:
    """Test values are found flat, nested or under their underscore name."""
    device = await refreshed_device(
        mocked,
        meiju,
        {"power": "on", "eco": {"status": "off"}, "swing_lr": "on"},
    )

    assert device.get_value(key) == value


async def test_control_composition(mocked: MockedCloud, meiju: MeijuCloud) -> None:
    """Test a control carries centralized values, calculations and wire formats."""
    profile = DeviceProfile(
        centralized=("mode",),
        calculate_set=(
            Calculation(
                output="raw_temperature",
                inputs=("temperature",),
                compute=lambda v: v["temperature"] * 2,
            ),
            Calculation(
                output="unused",
                inputs=("other",),
                compute=lambda v: v["other"],
            ),
            Calculation(
                output="broken",
                inputs=("temperature",),
                compute=lambda v: v["temperature"] / 0,
            ),
        ),
        numbers=(
            NumberField(key="angle", default_value=60),
            NumberField(key="new.key"),
        ),
        switches=(SwitchField(key="light"),),
    )
    device = await refreshed_device(
        mocked,
        meiju,
        {
            "mode": "cool",
            "temperature": "20",
            "raw_temperature": 40,
            "eco": {"status": "off", "level": 1},
            "swing_lr": "off",
            "flat.key": 1,
        },
        profile,
    )
    mocked.post(MEIJU_CONTROL, payload=reply())

    await device.async_set(
        {
            "temperature": 22,
            "angle": 90,
            "light": "on",
            "eco.status": "on",
            "eco.level": 2,
            "swing.lr": "on",
            "flat.key": 2,
            "new.key": 3,
            "unknown": 1,
        },
    )

    assert sent_controls(mocked) == [
        {
            "mode": "cool",
            "temperature": "22",
            "raw_temperature": 44,
            "light": "on",
            "eco": {"status": "on", "level": 2},
            "swing_lr": "on",
            "flat.key": 2,
            "new": {"key": 3},
        },
    ]
    assert device.attributes["angle"] == 90
    assert device.attributes["eco"] == {"status": "on", "level": 2}


async def test_control_calculation_output_not_reported(
    mocked: MockedCloud,
    meiju: MeijuCloud,
) -> None:
    """Test a calculated wire key is sent before the appliance reports it."""
    profile = DeviceProfile(
        calculate_set=(
            Calculation(
                output="raw_temperature",
                inputs=("temperature",),
                compute=lambda v: v["temperature"] * 2,
            ),
        ),
    )
    device = await refreshed_device(mocked, meiju, {"temperature": 20}, profile)
    mocked.post(MEIJU_CONTROL, payload=reply())

    await device.async_set({"temperature": 22})

    assert sent_controls(mocked) == [{"temperature": 22, "raw_temperature": 44}]


async def test_control_with_only_local_values(
    mocked: MockedCloud,
    meiju: MeijuCloud,
) -> None:
    """Test a control of local-only settings stores them without a request."""
    profile = DeviceProfile(numbers=(NumberField(key="angle", default_value=60),))
    device = await refreshed_device(mocked, meiju, {"power": "on"}, profile)

    await device.async_set({"angle": 30})

    assert MEIJU_CONTROL not in mocked.requests
    assert device.attributes["angle"] == 30


@pytest.mark.parametrize(
    ("condition", "available"),
    [
        pytest.param(None, True, id="none"),
        pytest.param(NotCondition(attributes=("child_lock", "error")), False, id="not"),
        pytest.param(EqualCondition(attribute="mode", value="cool"), True, id="eq"),
        pytest.param(EqualCondition(attribute="mode", value="heat"), False, id="ne"),
    ],
)
async def test_is_available(
    mocked: MockedCloud,
    meiju: MeijuCloud,
    condition: NotCondition | EqualCondition | None,
    available: bool,
) -> None:
    """Test a field's condition decides whether it is available."""
    device = await refreshed_device(mocked, meiju, {"mode": "cool", "error": 1})

    item = SwitchField(key="power", condition=condition)

    assert device.is_available(item) is available


@pytest.mark.parametrize(
    ("name_attribute", "name"),
    [
        pytest.param(None, None, id="no_attribute"),
        pytest.param("program_name", "Eco 40", id="reported"),
        pytest.param("empty_name", None, id="empty"),
    ],
)
async def test_field_name(
    mocked: MockedCloud,
    meiju: MeijuCloud,
    name_attribute: str | None,
    name: str | None,
) -> None:
    """Test a field's name can come from the appliance."""
    device = await refreshed_device(
        mocked,
        meiju,
        {"program_name": "Eco 40", "empty_name": ""},
    )

    item = ButtonField(key="start", command={}, name_attribute=name_attribute)

    assert device.field_name(item) == name


@pytest.mark.parametrize(
    ("item", "value"),
    [
        pytest.param(SensorField(key="number"), 21, id="number"),
        pytest.param(SensorField(key="invalid"), None, id="invalid"),
        pytest.param(SensorField(key="integer"), 7, id="integer_string"),
        pytest.param(SensorField(key="decimal"), 7.5, id="decimal_string"),
        pytest.param(SensorField(key="text"), "standby", id="text"),
        pytest.param(
            SensorField(key="text", device_class="temperature"),
            None,
            id="text_with_device_class",
        ),
        pytest.param(
            SensorField(key="integer", device_class="enum"),
            "7",
            id="enum",
        ),
        pytest.param(
            SensorField(key="integer", options=("7", "8")),
            "7",
            id="options",
        ),
    ],
)
async def test_sensor_value(
    mocked: MockedCloud,
    meiju: MeijuCloud,
    item: SensorField,
    value: object,
) -> None:
    """Test sensor values are converted from their wire formats."""
    device = await refreshed_device(
        mocked,
        meiju,
        {
            "number": 21,
            "invalid": "Invalid",
            "integer": "7",
            "decimal": "7.5",
            "text": "standby",
        },
    )

    assert device.sensor_value(item) == value


@pytest.mark.parametrize(
    ("unit_flag", "unit"),
    [
        pytest.param(1, "°F", id="fahrenheit"),
        pytest.param("0", "°C", id="celsius"),
    ],
)
async def test_sensor_unit(
    mocked: MockedCloud,
    meiju: MeijuCloud,
    unit_flag: object,
    unit: str,
) -> None:
    """Test a sensor's unit can come from the appliance."""
    device = await refreshed_device(mocked, meiju, {"temp_unit": unit_flag})

    assert device.sensor_unit(SensorField(key="t", unit="%")) == "%"
    assert device.sensor_unit(SensorField(key="t", unit_attribute="temp_unit")) == unit


@pytest.mark.parametrize(
    ("item", "is_on"),
    [
        pytest.param(BinarySensorField(key="missing"), None, id="missing"),
        pytest.param(
            BinarySensorField(key="charge", on_values=("charging",)),
            True,
            id="on_value",
        ),
        pytest.param(
            BinarySensorField(key="charge", off_values=("charging",)),
            False,
            id="off_value",
        ),
        pytest.param(
            BinarySensorField(key="door", rationale=("closed", "open")),
            True,
            id="rationale",
        ),
        pytest.param(BinarySensorField(key="flag"), True, id="bool"),
        pytest.param(BinarySensorField(key="level"), True, id="truthy_value"),
        pytest.param(BinarySensorField(key="door"), False, id="other_value"),
        pytest.param(
            BinarySensorField(key="door", off_values=("closed",)),
            None,
            id="unlisted_value",
        ),
    ],
)
async def test_binary_sensor(
    mocked: MockedCloud,
    meiju: MeijuCloud,
    item: BinarySensorField,
    is_on: bool | None,
) -> None:
    """Test binary sensor states across value formats."""
    device = await refreshed_device(
        mocked,
        meiju,
        {"charge": "charging", "door": "open", "flag": True, "level": "1"},
    )

    assert device.binary_sensor_is_on(item) is is_on


@pytest.mark.parametrize(
    ("item", "is_on"),
    [
        pytest.param(SwitchField(key="power"), True, id="profile_rationale"),
        pytest.param(SwitchField(key="level", rationale=(0, 1)), True, id="rationale"),
        pytest.param(SwitchField(key="state"), False, id="coerced"),
        pytest.param(SwitchField(key="missing"), None, id="missing"),
        pytest.param(SwitchField(key="fault"), None, id="unknown"),
        pytest.param(
            SwitchField(key="power", state_attribute="power_now"),
            False,
            id="state_attribute",
        ),
        pytest.param(
            SwitchField(key="power", state_attribute="missing"),
            True,
            id="state_attribute_missing",
        ),
    ],
)
async def test_switch_state(
    mocked: MockedCloud,
    meiju: MeijuCloud,
    item: SwitchField,
    is_on: bool | None,
) -> None:
    """Test switch states are read through their rationale."""
    device = await refreshed_device(
        mocked,
        meiju,
        {
            "power": "on",
            "level": 1,
            "state": "no",
            "power_now": "off",
            "fault": "Unknown",
        },
    )

    assert device.switch_is_on(item) is is_on


@pytest.mark.parametrize(
    ("item", "on", "control"),
    [
        pytest.param(SwitchField(key="dry"), True, {"dry": "yes"}, id="yes_no"),
        pytest.param(
            SwitchField(key="mode", rationale=("standby", "run")),
            True,
            {"mode": "run"},
            id="other_string",
        ),
        pytest.param(SwitchField(key="eco"), False, {"eco": "off"}, id="on_off"),
        pytest.param(
            SwitchField(key="mode"),
            True,
            {"mode": "on"},
            id="unrecognised_string",
        ),
        pytest.param(
            SwitchField(key="eco", rationale=("on", "off")),
            True,
            {"eco": "off"},
            id="inverted_rationale",
        ),
        pytest.param(
            SwitchField(key="level", rationale=(0, 1)),
            True,
            {"level": 1},
            id="rationale",
        ),
        pytest.param(
            SwitchField(
                key="lamp1",
                merge_attributes=("lamp2", "lamp3"),
                command={"ignored": 1},
            ),
            True,
            {"lamp1": "on", "lamp2": "on", "lamp3": "off"},
            id="merge_attributes",
        ),
        pytest.param(
            SwitchField(
                key="purify",
                attribute="purify_on",
                command={"control_type": "purify"},
                also_set=("anion",),
                include_current=("mode", "dry", "missing"),
            ),
            True,
            {
                "control_type": "purify",
                "purify_on": "on",
                "anion": "on",
                "mode": "cool",
                "dry": "no",
            },
            id="composite",
        ),
    ],
)
async def test_switch_control(
    mocked: MockedCloud,
    meiju: MeijuCloud,
    item: SwitchField,
    on: bool,
    control: dict[str, Any],
) -> None:
    """Test switch controls follow the appliance's wire format."""
    device = await refreshed_device(
        mocked,
        meiju,
        {
            "dry": "no",
            "eco": "on",
            "level": 0,
            "lamp1": "off",
            "lamp2": "on",
            "mode": "cool",
            "purify_on": 0,
            "anion": 0,
            "control_type": "x",
        },
    )
    mocked.post(MEIJU_CONTROL, payload=reply())
    device.profile = DeviceProfile(switches=(item,))

    await device.async_set_switch(item, on=on)

    assert sent_controls(mocked) == [control]


MODE_SELECT = SelectField(
    key="mode",
    options={"cool": {"mode": "cool"}, "heat": {"mode": "heat"}},
    ignore_values=("invalid",),
)
SPEED_SELECT = SelectField(
    key="speed",
    options={"low": {"speed": 1, "turbo": "off"}, "high": {"speed": 3, "turbo": "1"}},
)
PROGRAM_SELECT = SelectField(
    key="program",
    status_attribute="program_now",
    options={"eco": {"program": "eco"}, "quick": {"program": "quick"}},
    ignore_values=(255,),
)
LEVEL_SELECT = SelectField(
    key="level",
    attribute="level_index",
    options={"low": {"level": "low"}, "high": {"level": "high"}},
    ignore_values=("unknown",),
)
FLAG_SELECT = SelectField(
    key="flag",
    options={"enabled": {"flag": True}, "disabled": {"flag": False}},
)
SOFT_SELECT = SelectField(
    key="swing",
    options={"on": {"swing": "on"}, "off": {"swing": "off"}},
)


@pytest.mark.parametrize(
    ("item", "status", "option"),
    [
        pytest.param(MODE_SELECT, {"mode": "heat"}, "heat", id="match"),
        pytest.param(MODE_SELECT, {"mode": "dry"}, None, id="no_match"),
        pytest.param(MODE_SELECT, {}, None, id="missing"),
        pytest.param(
            SPEED_SELECT, {"speed": "3", "turbo": "1.0"}, "high", id="numeric"
        ),
        pytest.param(
            SPEED_SELECT, {"speed": 1, "turbo": "on"}, None, id="str_mismatch"
        ),
        pytest.param(
            SPEED_SELECT,
            {"speed": 1, "turbo": 0},
            "low",
            id="loose_second_pass",
        ),
        pytest.param(PROGRAM_SELECT, {"program_now": "quick"}, "quick", id="status"),
        pytest.param(PROGRAM_SELECT, {"program_now": "dry"}, None, id="status_other"),
        pytest.param(PROGRAM_SELECT, {}, None, id="status_missing"),
        pytest.param(LEVEL_SELECT, {"level_index": "high"}, "high", id="label"),
        pytest.param(LEVEL_SELECT, {"level_index": 0}, "low", id="index"),
        pytest.param(LEVEL_SELECT, {"level_index": 5}, None, id="bad_index"),
        pytest.param(LEVEL_SELECT, {"level_index": "x"}, None, id="not_index"),
        pytest.param(LEVEL_SELECT, {}, None, id="by_value_missing"),
        pytest.param(SOFT_SELECT, {"swing": 1}, "on", id="soft"),
        pytest.param(FLAG_SELECT, {"flag": True}, "enabled", id="bool_value"),
        pytest.param(SOFT_SELECT, {"swing": "auto"}, None, id="soft_no_match"),
    ],
)
async def test_select_option(
    mocked: MockedCloud,
    meiju: MeijuCloud,
    item: SelectField,
    status: dict[str, Any],
    option: str | None,
) -> None:
    """Test the current option is matched from the status."""
    device = await refreshed_device(mocked, meiju, status)

    assert device.select_option(item) == option


@pytest.mark.parametrize(
    ("item", "status", "ignored"),
    [
        pytest.param(MODE_SELECT, {"mode": "cool"}, "invalid", id="options"),
        pytest.param(PROGRAM_SELECT, {"program_now": "eco"}, 255, id="status"),
        pytest.param(LEVEL_SELECT, {"level_index": 1}, "unknown", id="by_value"),
        pytest.param(
            SelectField(
                key="swing",
                options={"on": {"swing": "on"}},
                ignore_values=("unknown",),
            ),
            {"swing": 1},
            "unknown",
            id="soft",
        ),
    ],
)
async def test_select_ignored_value_keeps_last_option(
    mocked: MockedCloud,
    meiju: MeijuCloud,
    item: SelectField,
    status: dict[str, Any],
    ignored: object,
) -> None:
    """Test an ignored status value keeps showing the last option."""
    device = await refreshed_device(mocked, meiju, status)
    last = device.select_option(item)
    mocked.post(MEIJU_STATUS, payload=reply(dict.fromkeys(status, ignored)))

    await device.async_refresh()

    assert last is not None
    assert device.select_option(item) == last


async def test_select_control(mocked: MockedCloud, meiju: MeijuCloud) -> None:
    """Test selecting an option sends its values, the command and current ones."""
    item = SelectField(
        key="mode",
        options={"cool": {"mode": "cool", "fan": "auto"}},
        command={"fan": "low"},
        include_current=("fan", "power"),
    )
    device = await refreshed_device(
        mocked, meiju, {"mode": "heat", "power": "on", "fan": 1}
    )
    mocked.post(MEIJU_CONTROL, payload=reply())

    await device.async_select_option(item, "cool")

    assert sent_controls(mocked) == [{"mode": "cool", "fan": "low", "power": "on"}]
    assert device.select_option(item) is None


async def test_select_failed_control_keeps_last_option(
    mocked: MockedCloud,
    meiju: MeijuCloud,
) -> None:
    """Test a failed selection does not replace the remembered option."""
    device = await refreshed_device(mocked, meiju, {"mode": "cool"}, DeviceProfile())
    assert device.select_option(MODE_SELECT) == "cool"
    mocked.post(MEIJU_CONTROL, payload=reply(code=1))
    mocked.post(MEIJU_STATUS, payload=reply({"mode": "invalid"}))

    with pytest.raises(MideaCloudApiError):
        await device.async_select_option(MODE_SELECT, "heat")
    await device.async_refresh()

    assert device.select_option(MODE_SELECT) == "cool"


@pytest.mark.parametrize(
    ("item", "value", "minimum", "maximum"),
    [
        pytest.param(NumberField(key="angle"), 45.0, 0, 100, id="plain"),
        pytest.param(NumberField(key="hex"), 0.0, 0, 100, id="hex_zero"),
        pytest.param(
            NumberField(key="angle", min="min_angle", max="max_angle"),
            45.0,
            10,
            100,
            id="attribute_bounds",
        ),
        pytest.param(
            NumberField(key="angle", min="limits.min"),
            45.0,
            20,
            100,
            id="nested_bound",
        ),
    ],
)
async def test_number_state(
    mocked: MockedCloud,
    meiju: MeijuCloud,
    item: NumberField,
    value: float,
    minimum: float,
    maximum: float,
) -> None:
    """Test number values and bounds."""
    device = await refreshed_device(
        mocked,
        meiju,
        {
            "angle": "45",
            "hex": "ff",
            "min_angle": "10",
            "max_angle": "invalid",
            "limits": {"min": 20},
        },
    )

    assert device.number_value(item) == value
    assert device.number_min(item) == minimum
    assert device.number_max(item) == maximum


@pytest.mark.parametrize(
    ("item", "value", "control"),
    [
        pytest.param(NumberField(key="angle"), 150, {"angle": "100"}, id="clamped"),
        pytest.param(
            NumberField(key="volume", step=0.5),
            2.5,
            {"volume": "2.5"},
            id="fractional",
        ),
        pytest.param(
            NumberField(
                key="timer",
                command={"timer_set": "{value}", "timer_on": 1},
                command_if_zero={"timer_on": 0},
            ),
            30,
            {"timer_set": "30", "timer_on": 1},
            id="command",
        ),
        pytest.param(
            NumberField(
                key="timer",
                command={"timer_set": "{value}", "timer_on": 1},
                command_if_zero={"timer_on": 0},
            ),
            0,
            {"timer_on": 0},
            id="command_if_zero",
        ),
    ],
)
async def test_number_control(
    mocked: MockedCloud,
    meiju: MeijuCloud,
    item: NumberField,
    value: float,
    control: dict[str, Any],
) -> None:
    """Test number controls."""
    device = MideaCloudDevice(meiju, APPLIANCE)
    mock_meiju_login(mocked)
    mocked.post(MEIJU_CONTROL, payload=reply())

    await device.async_set_number(item, value)

    assert sent_controls(mocked) == [control]


async def test_button_and_lock(mocked: MockedCloud, meiju: MeijuCloud) -> None:
    """Test buttons send their command and locks follow their rationale."""
    lock = LockField(
        key="child_lock",
        rationale=(0, 1),
        command={"type": "lock"},
        include_current=("mode",),
    )
    button = ButtonField(key="start", command={"start": 1})
    device = await refreshed_device(
        mocked,
        meiju,
        {"child_lock": 1, "mode": "cool"},
        DeviceProfile(buttons=(button,), locks=(lock,)),
    )
    mocked.post(MEIJU_CONTROL, payload=reply(), repeat=2)

    await device.async_press(button)
    await device.async_set_lock(lock, locked=False)

    assert device.lock_is_locked(lock) is False
    assert sent_controls(mocked) == [
        {"start": 1},
        {"type": "lock", "child_lock": 0, "mode": "cool"},
    ]


async def test_button_command_not_changed_by_controls(
    mocked: MockedCloud,
    meiju: MeijuCloud,
) -> None:
    """Test a later control does not change a button's fixed command."""
    button = ButtonField(key="reset", command={"settings": {"level": 1}})
    device = await refreshed_device(
        mocked,
        meiju,
        {"power": "on"},
        DeviceProfile(buttons=(button,)),
    )
    mocked.post(MEIJU_CONTROL, payload=reply(), repeat=3)

    await device.async_press(button)
    await device.async_set({"settings.level": 5})
    await device.async_press(button)

    assert button.command == {"settings": {"level": 1}}
    assert sent_controls(mocked)[2] == {"settings": {"level": 1}}


async def test_centralized_local_value_is_sent(
    mocked: MockedCloud,
    meiju: MeijuCloud,
) -> None:
    """Test a centralized local-only value goes with sends, not on its own."""
    profile = DeviceProfile(
        centralized=("buzzer",),
        switches=(
            SwitchField(key="buzzer", default_value="on"),
            SwitchField(key="power"),
        ),
    )
    device = await refreshed_device(mocked, meiju, {"power": "off"}, profile)
    mocked.post(MEIJU_CONTROL, payload=reply(), repeat=2)

    mocked.post(MEIJU_CONTROL, payload=reply())

    await device.async_set({"power": "on"})
    await device.async_set({"buzzer": "off"})
    await device.async_set({"power": "off"})
    await device.async_set({"buzzer": "on", "power": "on"})

    assert sent_controls(mocked) == [
        {"buzzer": "on", "power": "on"},
        {"buzzer": "off", "power": "off"},
        {"buzzer": "on", "power": "on"},
    ]


async def test_centralized_default_before_refresh(
    mocked: MockedCloud,
    meiju: MeijuCloud,
) -> None:
    """Test a centralized value not stored yet is sent with its declared default."""
    profile = DeviceProfile(
        centralized=("buzzer",),
        switches=(
            SwitchField(key="buzzer", default_value="on"),
            SwitchField(key="power"),
        ),
    )
    device = MideaCloudDevice(meiju, APPLIANCE, profile)
    mock_meiju_login(mocked)
    mocked.post(MEIJU_CONTROL, payload=reply())

    await device.async_set({"power": "on"})

    assert sent_controls(mocked) == [{"buzzer": "on", "power": "on"}]


async def test_overlapping_sends_keep_both_changes(
    mocked: MockedCloud,
    meiju: MeijuCloud,
) -> None:
    """Test a send waits for the previous one, so it carries its change."""
    profile = DeviceProfile(
        centralized=("storage", "freezing"),
        numbers=(NumberField(key="storage"), NumberField(key="freezing")),
    )
    device = await refreshed_device(
        mocked,
        meiju,
        {"storage": 4, "freezing": -18},
        profile,
    )
    mocked.post(MEIJU_CONTROL, payload=reply(), repeat=2)

    await asyncio.gather(
        device.async_set({"storage": 5}),
        device.async_set({"freezing": -20}),
    )

    assert sent_controls(mocked) == [
        {"storage": 5, "freezing": -18},
        {"storage": 5, "freezing": -20},
    ]
    assert device.attributes == {"storage": 5, "freezing": -20}


async def test_calculation_reads_centralized_value(
    mocked: MockedCloud,
    meiju: MeijuCloud,
) -> None:
    """Test a calculation reads a stored centralized input the request lacks."""
    profile = DeviceProfile(
        centralized=("scale",),
        calculate_set=(
            Calculation(
                output="raw_temperature",
                inputs=("temperature", "scale"),
                compute=lambda v: v["temperature"] * v["scale"],
            ),
        ),
    )
    device = await refreshed_device(
        mocked,
        meiju,
        {"scale": 2, "temperature": 20, "raw_temperature": 40},
        profile,
    )
    mocked.post(MEIJU_CONTROL, payload=reply())

    await device.async_set({"temperature": 22})

    assert sent_controls(mocked) == [
        {"scale": 2, "temperature": 22, "raw_temperature": 44},
    ]
