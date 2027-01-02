# Copyright 2021 George Zhao and contributors
# SPDX-License-Identifier: MIT

"""Midea cloud thermostat engine tests."""

from dataclasses import replace
from typing import Any

import pytest

from mideacloud import MeijuCloud, MideaCloudApiError
from mideacloud.devices import ClimateAction
from mideacloud.profiles import ClimateField, DeviceProfile

from .common import (
    MockedCloud,
    refreshed_device,
    reply,
    sent_controls,
)
from .const import MEIJU_CONTROL, MEIJU_STATUS

pytestmark = pytest.mark.asyncio

THERMOSTAT = ClimateField(
    key="thermostat",
    power="power",
    pre_mode="mode",
    hvac_modes={
        "off": {"power": "off"},
        "heat": {"power": "on", "mode": "heat"},
        "cool": {"power": "on", "mode": "cool"},
        "auto": {"power": "on", "mode": "auto"},
        "dry": {"power": "on", "mode": "dry"},
        "fan_only": {"power": "on", "mode": "fan"},
    },
    preset_modes={"none": {"eco": "off"}, "eco": {"eco": "on"}},
    swing_modes={"off": {"swing": "off"}, "on": {"swing": "on"}},
    fan_modes={"low": {"wind": 1}, "high": {"wind": 2}},
    fan_lock_hvac_modes=("auto",),
    aux_heat="ptc",
    current_temperature="indoor",
    target_temperature="target",
    min_temp="min_target",
    unit_attribute="unit",
    current_humidity="humidity",
    target_humidity="humidity_target",
    min_humidity=40,
    max_humidity="max_humidity",
)
RANGE = ClimateField(
    key="range",
    power="power",
    hvac_modes={
        "off": {"power": "off"},
        "heat": {"power": "on", "mode": "heat"},
        "cool": {"power": "on", "mode": "cool"},
        "auto": {"power": "on", "mode": "auto"},
    },
    current_temperature="indoor",
    target_temperature="target",
    target_temperature_low="low",
    target_temperature_high="high",
    range_hvac_modes=("auto",),
    action_compressor="compressor",
    action_fan="fan",
    action_direction="direction",
)
RANGE_WITHOUT_TELEMETRY = replace(
    RANGE,
    action_compressor=None,
    action_fan=None,
    action_direction=None,
)
BARE = ClimateField(key="bare", hvac_modes={"off": {}})
MODES_ONLY = ClimateField(
    key="modes",
    hvac_modes={
        "off": {"mode": "off"},
        "heat": {"mode": "heat"},
        "cool": {"mode": "cool"},
    },
)


async def test_climate_state(mocked: MockedCloud, meiju: MeijuCloud) -> None:
    """Test a thermostat's state is read from the status."""
    device = await refreshed_device(
        mocked,
        meiju,
        {
            "power": "on",
            "mode": "heat",
            "indoor": "21.5",
            "target": 22,
            "min_target": "18",
            "unit": 1,
            "humidity": "40",
            "humidity_target": 50,
            "max_humidity": "invalid",
            "ptc": "on",
            "eco": "on",
            "swing": "on",
            "wind": "2",
        },
    )

    assert device.climate_hvac_mode(THERMOSTAT) == "heat"
    assert device.climate_uses_temperature_range(THERMOSTAT) is False
    assert device.climate_fan_mode_locked(THERMOSTAT) is False
    assert device.climate_temperature_unit(THERMOSTAT) == "°F"
    assert device.climate_current_temperature(THERMOSTAT) == 21.5
    assert device.climate_target_temperature(THERMOSTAT) == 22
    assert device.climate_target_temperature_low(THERMOSTAT) is None
    assert device.climate_target_temperature_high(THERMOSTAT) is None
    assert device.climate_min_temperature(THERMOSTAT) == 18
    assert device.climate_max_temperature(THERMOSTAT) == 30
    assert device.climate_current_humidity(THERMOSTAT) == 40
    assert device.climate_target_humidity(THERMOSTAT) == 50
    assert device.climate_min_humidity(THERMOSTAT) == 40
    assert device.climate_max_humidity(THERMOSTAT) == 65
    assert device.climate_preset_mode(THERMOSTAT) == "eco"
    assert device.climate_fan_mode(THERMOSTAT) == "high"
    assert device.climate_swing_mode(THERMOSTAT) == "on"
    assert device.climate_aux_heat(THERMOSTAT) is True


async def test_climate_without_attributes(
    mocked: MockedCloud,
    meiju: MeijuCloud,
) -> None:
    """Test a thermostat without optional attributes reads defaults."""
    device = await refreshed_device(mocked, meiju, {"power": "on"})

    assert device.climate_hvac_mode(BARE) == "off"
    assert device.climate_temperature_unit(BARE) == "°C"
    assert device.climate_current_temperature(BARE) is None
    assert device.climate_target_temperature(BARE) is None
    assert device.climate_min_temperature(BARE) == 16
    assert device.climate_max_temperature(BARE) == 30
    assert device.climate_preset_mode(BARE) is None
    assert device.climate_fan_mode(BARE) is None
    assert device.climate_swing_mode(BARE) is None
    assert device.climate_aux_heat(BARE) is None


@pytest.mark.parametrize(
    ("item", "current", "target"),
    [
        pytest.param(
            replace(BARE, current_temperature=("whole", "half")),
            21.5,
            None,
            id="split",
        ),
        pytest.param(
            replace(BARE, current_temperature=("whole", "missing")),
            None,
            None,
            id="split_missing",
        ),
        pytest.param(
            replace(BARE, target_temperature=("whole",)),
            None,
            21,
            id="single",
        ),
        pytest.param(
            replace(BARE, target_temperature=("whole", "half")),
            None,
            21.5,
            id="target_split",
        ),
    ],
)
async def test_climate_split_temperatures(
    mocked: MockedCloud,
    meiju: MeijuCloud,
    item: ClimateField,
    current: float | None,
    target: float | None,
) -> None:
    """Test temperatures split into whole and fractional attributes."""
    device = await refreshed_device(mocked, meiju, {"whole": 21, "half": 0.5})

    assert device.climate_current_temperature(item) == current
    assert device.climate_target_temperature(item) == target


@pytest.mark.parametrize(
    ("item", "status", "mode"),
    [
        pytest.param(
            THERMOSTAT,
            {"power": "on", "mode": "turbo"},
            "heat",
            id="powered_on",
        ),
        pytest.param(
            THERMOSTAT,
            {"power": "off", "mode": "turbo"},
            "off",
            id="powered_off",
        ),
        pytest.param(
            replace(THERMOSTAT, power=None),
            {"power": "on", "mode": "turbo"},
            "off",
            id="no_power_attribute",
        ),
    ],
)
async def test_climate_keeps_last_mode(
    mocked: MockedCloud,
    meiju: MeijuCloud,
    item: ClimateField,
    status: dict[str, Any],
    mode: str,
) -> None:
    """Test an unmatched status while powered on keeps the last mode."""
    device = await refreshed_device(mocked, meiju, {"power": "on", "mode": "heat"})
    assert device.climate_hvac_mode(item) == "heat"
    mocked.post(MEIJU_STATUS, payload=reply(status))

    await device.async_refresh()

    assert device.climate_hvac_mode(item) == mode


@pytest.mark.parametrize(
    ("item", "method", "args"),
    [
        pytest.param(
            THERMOSTAT,
            "async_set_climate_hvac_mode",
            ("cool",),
            id="hvac_mode",
        ),
        pytest.param(
            THERMOSTAT,
            "async_set_climate_temperature",
            (22, "cool"),
            id="temperature_and_mode",
        ),
        pytest.param(
            replace(THERMOSTAT, target_temperature=None),
            "async_set_climate_temperature",
            (22, "cool"),
            id="mode_without_target",
        ),
    ],
)
async def test_climate_remembers_set_mode(
    mocked: MockedCloud,
    meiju: MeijuCloud,
    item: ClimateField,
    method: str,
    args: tuple[Any, ...],
) -> None:
    """Test a mode set successfully is the one kept on an unmatched status."""
    device = await refreshed_device(mocked, meiju, {"power": "on", "mode": "heat"})
    assert device.climate_hvac_mode(item) == "heat"
    mocked.post(MEIJU_CONTROL, payload=reply())
    mocked.post(MEIJU_STATUS, payload=reply({"power": "on", "mode": "turbo"}))

    await getattr(device, method)(item, *args)
    await device.async_refresh()

    assert device.climate_hvac_mode(item) == "cool"


async def test_climate_failed_control_keeps_last_mode(
    mocked: MockedCloud,
    meiju: MeijuCloud,
) -> None:
    """Test a failed mode change does not replace the last mode."""
    device = await refreshed_device(mocked, meiju, {"power": "on", "mode": "heat"})
    assert device.climate_hvac_mode(THERMOSTAT) == "heat"
    mocked.post(MEIJU_CONTROL, payload=reply(code=1))
    mocked.post(MEIJU_STATUS, payload=reply({"power": "on", "mode": "turbo"}))

    with pytest.raises(MideaCloudApiError):
        await device.async_set_climate_hvac_mode(THERMOSTAT, "cool")
    await device.async_refresh()

    assert device.climate_hvac_mode(THERMOSTAT) == "heat"


async def test_climate_unmatched_mode_without_history(
    mocked: MockedCloud,
    meiju: MeijuCloud,
) -> None:
    """Test an unmatched status reads as off before any mode matched."""
    device = await refreshed_device(mocked, meiju, {"power": "on", "mode": "turbo"})

    assert device.climate_hvac_mode(THERMOSTAT) == "off"


async def test_climate_temperature_range(
    mocked: MockedCloud,
    meiju: MeijuCloud,
) -> None:
    """Test a range mode reads the low/high range instead of the target."""
    device = await refreshed_device(
        mocked,
        meiju,
        {"power": "on", "mode": "auto", "target": 22, "low": "18", "high": 26},
    )

    assert device.climate_uses_temperature_range(RANGE) is True
    assert device.climate_target_temperature(RANGE) is None
    assert device.climate_target_temperature_low(RANGE) == 18
    assert device.climate_target_temperature_high(RANGE) == 26
    assert device.climate_fan_mode_locked(THERMOSTAT) is True


@pytest.mark.parametrize(
    ("item", "status", "action"),
    [
        pytest.param(THERMOSTAT, {"power": "off"}, ClimateAction.OFF, id="off"),
        pytest.param(
            THERMOSTAT,
            {"power": "on", "mode": "fan"},
            ClimateAction.FAN,
            id="fan_only",
        ),
        pytest.param(
            THERMOSTAT,
            {"power": "on", "mode": "dry"},
            ClimateAction.DRYING,
            id="dry",
        ),
        pytest.param(
            THERMOSTAT,
            {"power": "on", "mode": "heat", "indoor": 20, "target": 22},
            ClimateAction.HEATING,
            id="heat_below",
        ),
        pytest.param(
            THERMOSTAT,
            {"power": "on", "mode": "heat", "indoor": 22, "target": 22},
            ClimateAction.IDLE,
            id="heat_reached",
        ),
        pytest.param(
            THERMOSTAT,
            {"power": "on", "mode": "cool", "indoor": 24, "target": 22},
            ClimateAction.COOLING,
            id="cool_above",
        ),
        pytest.param(
            THERMOSTAT,
            {"power": "on", "mode": "cool", "indoor": 22, "target": 22},
            ClimateAction.IDLE,
            id="cool_reached",
        ),
        pytest.param(
            THERMOSTAT,
            {"power": "on", "mode": "auto", "indoor": 21, "target": 22},
            ClimateAction.HEATING,
            id="auto_below",
        ),
        pytest.param(
            THERMOSTAT,
            {"power": "on", "mode": "auto", "indoor": 23, "target": 22},
            ClimateAction.COOLING,
            id="auto_above",
        ),
        pytest.param(
            THERMOSTAT,
            {"power": "on", "mode": "auto", "indoor": 22.5, "target": 22},
            ClimateAction.IDLE,
            id="auto_reached",
        ),
        pytest.param(
            replace(
                THERMOSTAT,
                hvac_modes={"heat_cool": {"power": "on", "mode": "heat_cool"}},
            ),
            {"power": "on", "mode": "heat_cool", "indoor": 18, "target": 22},
            ClimateAction.IDLE,
            id="other_mode",
        ),
        pytest.param(
            THERMOSTAT,
            {"power": "on", "mode": "heat"},
            ClimateAction.HEATING,
            id="heat_unknown_temperature",
        ),
        pytest.param(
            RANGE_WITHOUT_TELEMETRY,
            {"power": "on", "mode": "auto", "indoor": 16, "low": 18, "high": 26},
            ClimateAction.HEATING,
            id="range_below",
        ),
        pytest.param(
            RANGE_WITHOUT_TELEMETRY,
            {"power": "on", "mode": "auto", "indoor": 28, "low": 18, "high": 26},
            ClimateAction.COOLING,
            id="range_above",
        ),
        pytest.param(
            RANGE_WITHOUT_TELEMETRY,
            {"power": "on", "mode": "auto", "indoor": 22, "low": 18, "high": 26},
            ClimateAction.IDLE,
            id="range_within",
        ),
        pytest.param(
            RANGE_WITHOUT_TELEMETRY,
            {"power": "on", "mode": "auto", "low": 18, "high": 26},
            ClimateAction.IDLE,
            id="range_unknown_temperature",
        ),
        pytest.param(
            THERMOSTAT,
            {"power": "on", "mode": "cool"},
            ClimateAction.COOLING,
            id="cool_unknown_temperature",
        ),
        pytest.param(
            THERMOSTAT,
            {"power": "on", "mode": "auto"},
            ClimateAction.IDLE,
            id="auto_unknown_temperature",
        ),
        pytest.param(
            RANGE,
            {"power": "on", "mode": "heat", "compressor": 1},
            ClimateAction.HEATING,
            id="running_heat",
        ),
        pytest.param(
            RANGE,
            {"power": "on", "mode": "cool", "compressor": "on"},
            ClimateAction.COOLING,
            id="running_cool",
        ),
        pytest.param(
            RANGE,
            {"power": "on", "mode": "auto", "compressor": 1, "direction": "1"},
            ClimateAction.COOLING,
            id="running_direction_cooling",
        ),
        pytest.param(
            RANGE,
            {"power": "on", "mode": "auto", "compressor": 1, "direction": 2},
            ClimateAction.HEATING,
            id="running_direction_heating",
        ),
        pytest.param(
            RANGE,
            {
                "power": "on",
                "mode": "auto",
                "compressor": 1,
                "direction": 0,
                "indoor": 18,
                "low": 18,
            },
            ClimateAction.HEATING,
            id="running_below_range",
        ),
        pytest.param(
            RANGE,
            {
                "power": "on",
                "mode": "auto",
                "compressor": 1,
                "indoor": 20,
                "low": 18,
            },
            ClimateAction.COOLING,
            id="running_in_range",
        ),
        pytest.param(
            RANGE,
            {"power": "on", "mode": "auto", "compressor": 1, "low": 18},
            ClimateAction.COOLING,
            id="running_unknown_temperature",
        ),
        pytest.param(
            replace(RANGE, action_direction=None, range_hvac_modes=()),
            {"power": "on", "mode": "auto", "compressor": 1, "indoor": 10},
            ClimateAction.COOLING,
            id="running_without_range",
        ),
        pytest.param(
            RANGE,
            {"power": "on", "mode": "heat", "compressor": 0, "fan": "1"},
            ClimateAction.FAN,
            id="fan_running",
        ),
        pytest.param(
            replace(RANGE, action_compressor=None),
            {"power": "on", "mode": "heat", "fan": 0},
            ClimateAction.IDLE,
            id="idle",
        ),
        pytest.param(
            replace(RANGE, action_fan=None),
            {"power": "on", "mode": "heat", "compressor": 0},
            ClimateAction.IDLE,
            id="idle_without_fan",
        ),
    ],
)
async def test_climate_action(
    mocked: MockedCloud,
    meiju: MeijuCloud,
    item: ClimateField,
    status: dict[str, Any],
    action: ClimateAction,
) -> None:
    """Test what the equipment is doing is read or estimated."""
    device = await refreshed_device(mocked, meiju, status)

    assert device.climate_action(item) is action


@pytest.mark.parametrize(
    ("method", "args", "kwargs", "control"),
    [
        pytest.param(
            "async_climate_turn_on",
            (),
            {},
            {"power": "on", "mode": "cool"},
            id="turn_on",
        ),
        pytest.param(
            "async_climate_turn_off",
            (),
            {},
            {"power": "off"},
            id="turn_off",
        ),
        pytest.param(
            "async_set_climate_aux_heat",
            (),
            {"on": True},
            {"ptc": "on", "mode": "cool"},
            id="aux_heat_on",
        ),
        pytest.param(
            "async_set_climate_aux_heat",
            (),
            {"on": False},
            {"ptc": "off"},
            id="aux_heat_off",
        ),
        pytest.param(
            "async_set_climate_hvac_mode",
            ("heat",),
            {},
            {"power": "on", "mode": "heat"},
            id="hvac_mode",
        ),
        pytest.param(
            "async_set_climate_temperature",
            (21.5,),
            {},
            {"target": 21.5},
            id="temperature",
        ),
        pytest.param(
            "async_set_climate_temperature",
            (21.5, "heat"),
            {},
            {"power": "on", "mode": "heat", "target": 21.5},
            id="temperature_and_mode",
        ),
        pytest.param(
            "async_set_climate_humidity",
            (55.4,),
            {},
            {"humidity_target": 55},
            id="humidity",
        ),
        pytest.param(
            "async_set_climate_fan_mode",
            ("low",),
            {},
            {"wind": 1},
            id="fan_mode",
        ),
        pytest.param(
            "async_set_climate_preset_mode",
            ("eco",),
            {},
            {"eco": "on"},
            id="preset",
        ),
        pytest.param(
            "async_set_climate_swing_mode",
            ("on",),
            {},
            {"swing": "on"},
            id="swing",
        ),
    ],
)
async def test_climate_control(
    mocked: MockedCloud,
    meiju: MeijuCloud,
    method: str,
    args: tuple[Any, ...],
    kwargs: dict[str, Any],
    control: dict[str, Any],
) -> None:
    """Test thermostat controls."""
    device = await refreshed_device(
        mocked,
        meiju,
        {"power": "off", "mode": "cool"},
        DeviceProfile(climates=(THERMOSTAT,)),
    )
    mocked.post(MEIJU_CONTROL, payload=reply())

    await getattr(device, method)(THERMOSTAT, *args, **kwargs)

    assert sent_controls(mocked) == [control]


@pytest.mark.parametrize(
    ("item", "method", "args", "control"),
    [
        pytest.param(
            replace(BARE, target_temperature=("whole",)),
            "async_set_climate_temperature",
            (21.7,),
            {"whole": 21},
            id="single_attribute",
        ),
        pytest.param(
            replace(THERMOSTAT, target_temperature=None),
            "async_set_climate_temperature",
            (21, "heat"),
            {"power": "on", "mode": "heat"},
            id="mode_without_target",
        ),
        pytest.param(
            RANGE,
            "async_set_climate_temperature_range",
            (20.6, None),
            {"low": "20"},
            id="range_low",
        ),
        pytest.param(
            RANGE,
            "async_set_climate_temperature_range",
            (None, 25),
            {"high": "25"},
            id="range_high",
        ),
        pytest.param(
            THERMOSTAT,
            "async_climate_turn_on",
            (),
            {"power": "on"},
            id="turn_on_without_mode",
        ),
    ],
)
async def test_climate_other_controls(
    mocked: MockedCloud,
    meiju: MeijuCloud,
    item: ClimateField,
    method: str,
    args: tuple[Any, ...],
    control: dict[str, Any],
) -> None:
    """Test setpoint controls of other thermostat layouts."""
    device = await refreshed_device(
        mocked,
        meiju,
        {"power": "off"},
        DeviceProfile(climates=(item,)),
    )
    mocked.post(MEIJU_CONTROL, payload=reply())

    await getattr(device, method)(item, *args)

    assert sent_controls(mocked) == [control]


@pytest.mark.parametrize(
    ("item", "method", "args"),
    [
        pytest.param(BARE, "async_climate_turn_on", (), id="turn_on"),
        pytest.param(BARE, "async_climate_turn_off", (), id="turn_off"),
        pytest.param(
            ClimateField(key="no_modes"),
            "async_climate_turn_off",
            (),
            id="turn_off_without_modes",
        ),
        pytest.param(BARE, "async_set_climate_hvac_mode", ("off",), id="empty_mode"),
        pytest.param(BARE, "async_set_climate_temperature", (21,), id="no_target"),
        pytest.param(
            BARE,
            "async_set_climate_temperature",
            (21, "off"),
            id="no_target_empty_mode",
        ),
        pytest.param(
            BARE,
            "async_set_climate_temperature_range",
            (18, 26),
            id="no_range",
        ),
        pytest.param(
            RANGE,
            "async_set_climate_temperature_range",
            (None, None),
            id="empty_range",
        ),
        pytest.param(BARE, "async_set_climate_humidity", (50,), id="no_humidity"),
        pytest.param(BARE, "async_set_climate_fan_mode", ("low",), id="no_fan"),
        pytest.param(
            THERMOSTAT,
            "async_set_climate_fan_mode",
            ("low",),
            id="fan_locked",
        ),
        pytest.param(BARE, "async_set_climate_preset_mode", ("eco",), id="no_preset"),
        pytest.param(BARE, "async_set_climate_swing_mode", ("on",), id="no_swing"),
    ],
)
async def test_climate_control_without_change(
    mocked: MockedCloud,
    meiju: MeijuCloud,
    item: ClimateField,
    method: str,
    args: tuple[Any, ...],
) -> None:
    """Test controls a thermostat does not support send nothing."""
    device = await refreshed_device(
        mocked,
        meiju,
        {"power": "on", "mode": "auto"},
        DeviceProfile(climates=(item,)),
    )

    await getattr(device, method)(item, *args)

    assert MEIJU_CONTROL not in mocked.requests


async def test_climate_aux_heat_without_key(
    mocked: MockedCloud,
    meiju: MeijuCloud,
) -> None:
    """Test a thermostat without auxiliary heating sends nothing for it."""
    device = await refreshed_device(
        mocked,
        meiju,
        {"power": "on"},
        DeviceProfile(climates=(BARE,)),
    )

    await device.async_set_climate_aux_heat(BARE, on=True)

    assert MEIJU_CONTROL not in mocked.requests


@pytest.mark.parametrize(
    ("status", "controls"),
    [
        pytest.param(
            {"mode": "cool"},
            [{"mode": "off"}, {"mode": "cool"}],
            id="previous_mode",
        ),
        pytest.param(
            {"mode": "off"},
            [{"mode": "off"}, {"mode": "heat"}],
            id="first_mode",
        ),
    ],
)
async def test_climate_power_without_key(
    mocked: MockedCloud,
    meiju: MeijuCloud,
    status: dict[str, str],
    controls: list[dict[str, str]],
) -> None:
    """Test a thermostat without a power key turns off and on through its modes."""
    device = await refreshed_device(
        mocked,
        meiju,
        status,
        DeviceProfile(climates=(MODES_ONLY,)),
    )
    mocked.post(MEIJU_CONTROL, payload=reply(), repeat=2)

    await device.async_climate_turn_off(MODES_ONLY)
    await device.async_climate_turn_on(MODES_ONLY)

    assert sent_controls(mocked) == controls


async def test_climate_turn_on_keeps_reported_mode(
    mocked: MockedCloud,
    meiju: MeijuCloud,
) -> None:
    """Test turning on a running thermostat without a power key keeps its mode."""
    device = await refreshed_device(
        mocked,
        meiju,
        {"mode": "cool"},
        DeviceProfile(climates=(MODES_ONLY,)),
    )
    mocked.post(MEIJU_CONTROL, payload=reply())

    await device.async_climate_turn_on(MODES_ONLY)

    assert sent_controls(mocked) == [{"mode": "cool"}]


BATH_HEATER = ClimateField(
    key="bath_heater",
    hvac_modes={"off": {"mode": "close_all"}},
    preset_modes={
        "close": {"mode": "close_all"},
        "heating": {"mode": "heating"},
        "ventilation": {"mode": "ventilation"},
    },
    preset_target_temperatures={"heating": "heating_temperature"},
    preset_fan_modes={"ventilation": {"low": {"speed": "29"}, "high": {"speed": "83"}}},
    preset_swing_modes={"heating": {"swing": {"direction": "253"}}},
    preset_hvac_modes={"close": "off", "heating": "heat"},
)


@pytest.mark.parametrize(
    ("status", "hvac_mode", "target", "fan_mode", "swing_mode"),
    [
        pytest.param(
            {"mode": "heating", "heating_temperature": "38", "direction": 253},
            "heat",
            38,
            None,
            "swing",
            id="heating",
        ),
        pytest.param(
            {"mode": "ventilation", "heating_temperature": 38, "speed": "83"},
            "auto",
            None,
            "high",
            None,
            id="ventilation",
        ),
        pytest.param({"mode": "close_all"}, "off", None, None, None, id="closed"),
        pytest.param({"mode": "unknown"}, "auto", None, None, None, id="unknown"),
    ],
)
async def test_climate_preset_settings(
    mocked: MockedCloud,
    meiju: MeijuCloud,
    status: dict[str, Any],
    hvac_mode: str,
    target: float | None,
    fan_mode: str | None,
    swing_mode: str | None,
) -> None:
    """Test a thermostat whose preset picks its target, fan and swing modes."""
    device = await refreshed_device(mocked, meiju, status)

    assert device.climate_hvac_mode(BATH_HEATER) == hvac_mode
    assert device.climate_target_temperature(BATH_HEATER) == target
    assert device.climate_fan_mode(BATH_HEATER) == fan_mode
    assert device.climate_swing_mode(BATH_HEATER) == swing_mode


@pytest.mark.parametrize(
    ("status", "method", "args", "controls"),
    [
        pytest.param(
            {"mode": "heating"},
            "async_set_climate_temperature",
            (39.6,),
            [{"heating_temperature": 39}],
            id="preset_target",
        ),
        pytest.param(
            {"mode": "ventilation"},
            "async_set_climate_temperature",
            (39,),
            [],
            id="preset_without_target",
        ),
        pytest.param(
            {"mode": "ventilation"},
            "async_set_climate_fan_mode",
            ("low",),
            [{"speed": "29"}],
            id="preset_fan_mode",
        ),
        pytest.param(
            {"mode": "heating"},
            "async_set_climate_fan_mode",
            ("low",),
            [],
            id="preset_without_fan_modes",
        ),
        pytest.param(
            {"mode": "heating"},
            "async_set_climate_swing_mode",
            ("swing",),
            [{"direction": "253"}],
            id="preset_swing_mode",
        ),
        pytest.param(
            {"mode": "ventilation"},
            "async_set_climate_swing_mode",
            ("swing",),
            [],
            id="preset_without_swing_modes",
        ),
        pytest.param(
            {"mode": "heating"},
            "async_set_climate_hvac_mode",
            ("heat",),
            [],
            id="reported_only_hvac_mode",
        ),
        pytest.param(
            {"mode": "heating"},
            "async_climate_turn_off",
            (),
            [{"mode": "close_all"}],
            id="turn_off",
        ),
    ],
)
async def test_climate_preset_controls(
    mocked: MockedCloud,
    meiju: MeijuCloud,
    status: dict[str, Any],
    method: str,
    args: tuple[Any, ...],
    controls: list[dict[str, Any]],
) -> None:
    """Test controls of a thermostat whose preset picks its settings."""
    device = await refreshed_device(
        mocked,
        meiju,
        status,
        DeviceProfile(climates=(BATH_HEATER,)),
    )
    mocked.post(MEIJU_CONTROL, payload=reply(), repeat=max(len(controls), 1))

    await getattr(device, method)(BATH_HEATER, *args)

    assert sent_controls(mocked) == controls
