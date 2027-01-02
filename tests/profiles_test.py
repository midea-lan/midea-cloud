# Copyright 2021 George Zhao and contributors
# SPDX-License-Identifier: MIT

"""Midea cloud profile tests."""

import re
from dataclasses import replace
from typing import Any, cast

import pytest

from mideacloud import MeijuCloud
from mideacloud.devices import MideaCloudDevice, get_cloud_device
from mideacloud.profiles import (
    PROFILES,
    DeviceProfile,
    Field,
    FieldChanges,
    ProfileExceptions,
    SensorField,
    apply_exceptions,
    get_profile,
    select_profile,
)

from .common import (
    MockedCloud,
    mock_meiju_login,
    reply,
    request_bodies,
    sent_controls,
)
from .const import APPLIANCE, MEIJU_CONTROL, MEIJU_STATUS

FIELD_KINDS = (
    "sensors",
    "binary_sensors",
    "switches",
    "selects",
    "numbers",
    "buttons",
    "locks",
    "climates",
    "fans",
    "lights",
    "covers",
    "humidifiers",
    "water_heaters",
    "vacuums",
)
HVAC_MODES = {"off", "heat", "cool", "heat_cool", "auto", "dry", "fan_only"}
SLUG = re.compile(r"[a-z0-9_]+")
MODEL_PROFILES = [
    pytest.param(default, key, delta, id=f"{appliance_type:#x}-{key}")
    for appliance_type, (default, exceptions) in PROFILES.items()
    for key, delta in exceptions.items()
]
PROFILE_VARIANTS = [
    pytest.param(default, id=f"{appliance_type:#x}-default")
    for appliance_type, (default, _) in PROFILES.items()
] + [
    pytest.param(apply_exceptions(default, delta), id=f"{appliance_type:#x}-{key}")
    for appliance_type, (default, exceptions) in PROFILES.items()
    for key, delta in exceptions.items()
]
TEMPERATURE = SensorField(key="temperature")
HUMIDITY = SensorField(key="humidity")
DEFAULT = DeviceProfile(sensors=(TEMPERATURE, HUMIDITY))
EXCEPTIONS: dict[str, ProfileExceptions] = {
    "subtype:12": {"manufacturer": "subtype"},
    "00000Q1F": {"manufacturer": "sn8"},
    "category:wall_air_conditioner": {"manufacturer": "category"},
}


def test_apply_exceptions() -> None:
    """Test exceptions replace settings and add, replace or remove fields."""
    renamed = SensorField(key="temperature", translation_key="room_temperature")
    power = SensorField(key="power")

    profile = apply_exceptions(
        DEFAULT,
        {
            "queries": ({"query_type": "power"},),
            "sensors": {"add": (renamed, power), "remove": ("humidity",)},
        },
    )

    assert profile.queries == ({"query_type": "power"},)
    assert profile.sensors == (renamed, power)
    assert profile.switches == ()


@pytest.mark.parametrize(
    ("model_number", "sn8", "category", "manufacturer"),
    [
        pytest.param("12", "00000Q1F", "wall-air-conditioner", "subtype", id="subtype"),
        pytest.param("0", "00000Q1F", "wall-air-conditioner", "sn8", id="sn8"),
        pytest.param(
            "0",
            "00000000",
            "wall-air-conditioner",
            "category",
            id="category_without_sn8",
        ),
        pytest.param("0", "00000ABC", None, "Midea", id="default"),
    ],
)
def test_select_profile(
    model_number: str,
    sn8: str,
    category: str | None,
    manufacturer: str,
) -> None:
    """Test the most specific exceptions of an appliance apply."""
    appliance = replace(
        APPLIANCE,
        model_number=model_number,
        sn8=sn8,
        category=category,
    )

    profile = select_profile(DEFAULT, EXCEPTIONS, appliance)

    assert profile.manufacturer == manufacturer


def test_get_profile_unknown_type() -> None:
    """Test types without a profile have none."""
    assert get_profile(replace(APPLIANCE, appliance_type=0x01)) is None


@pytest.mark.asyncio
async def test_air_sensor_model_profile(
    mocked: MockedCloud,
    meiju: MeijuCloud,
) -> None:
    """Test an air sensor model reads its own fields."""
    appliance = replace(APPLIANCE, appliance_type=0xBC, sn8="79610129")
    device = get_cloud_device(meiju, appliance)
    assert isinstance(device, MideaCloudDevice)
    mock_meiju_login(mocked)
    mocked.post(MEIJU_STATUS, payload=reply({"env_temperature": "21.5"}))

    await device.async_refresh()

    assert [field.key for field in device.profile.sensors] == [
        "env_temperature",
        "env_humidity",
        "battery_level",
    ]
    assert device.sensor_value(device.profile.sensors[0]) == 21.5


@pytest.mark.asyncio
async def test_air_sensor_default_profile(
    mocked: MockedCloud,
    meiju: MeijuCloud,
) -> None:
    """Test the air sensor derives its indoor temperature."""
    device = MideaCloudDevice(meiju, APPLIANCE, PROFILES[0xBC][0])
    mock_meiju_login(mocked)
    mocked.post(MEIJU_STATUS, payload=reply({"temperature": 215, "co2": 600}))

    await device.async_refresh()

    sensors = {field.key: field for field in device.profile.sensors}
    assert device.sensor_value(sensors["indoor_temperature"]) == 21.5
    assert device.sensor_value(sensors["co2_value"]) == 600


@pytest.mark.parametrize("sn8", ["22040055", "22040053"])
def test_air_conditioner_shared_model_exceptions(sn8: str) -> None:
    """Test models listed together share their exceptions."""
    profile = get_profile(replace(APPLIANCE, sn8=sn8))

    assert profile is not None
    assert profile.fans == ()
    assert profile.climates[0].fan_modes is not None
    assert list(profile.climates[0].fan_modes) == [
        "auto",
        "low",
        "medium_low",
        "medium",
        "high",
        "max",
    ]


@pytest.mark.parametrize(
    ("status", "available"),
    [
        pytest.param(
            {"remove_peculiar_smell": 1, "air_exhaust": 0},
            {"remove_peculiar_smell": True, "air_exhaust": False},
            id="odor_removal_on",
        ),
        pytest.param(
            {"down_wind_left_switch": 1, "down_wind_right_switch": 1},
            {"down_wind_left_switch": True, "down_wind_right_switch": True},
            id="down_wind_both_off",
        ),
        pytest.param(
            {"down_wind_left_switch": 0, "down_wind_right_switch": 1},
            {"down_wind_left_switch": True, "down_wind_right_switch": False},
            id="down_wind_left_on",
        ),
    ],
)
@pytest.mark.asyncio
async def test_air_conditioner_exclusive_switches(
    mocked: MockedCloud,
    meiju: MeijuCloud,
    status: dict[str, int],
    available: dict[str, bool],
) -> None:
    """Test an active exclusive switch stays available and blocks its peer."""
    device = get_cloud_device(meiju, replace(APPLIANCE, sn8="22259015"))
    assert isinstance(device, MideaCloudDevice)
    switches = {item.key: item for item in device.profile.switches}
    mock_meiju_login(mocked)
    mocked.post(MEIJU_STATUS, payload=reply(status))
    mocked.post(MEIJU_STATUS, payload=reply(), repeat=len(device.profile.queries) - 1)

    await device.async_refresh()

    assert {key: device.is_available(switches[key]) for key in available} == available


@pytest.mark.parametrize(("default", "key", "delta"), MODEL_PROFILES)
def test_exceptions_remove_known_fields(
    default: DeviceProfile,
    key: str,
    delta: ProfileExceptions,
) -> None:
    """Test every model exception removes only fields its default profile has."""
    for kind in FIELD_KINDS:
        changes = cast("FieldChanges[Field]", delta.get(kind, {}))
        removed = set(changes.get("remove", ()))
        assert removed <= {item.key for item in getattr(default, kind)}, key


@pytest.mark.parametrize("profile", PROFILE_VARIANTS)
def test_profile_names_are_slugs(profile: DeviceProfile) -> None:
    """Test option and mode names can be translation keys, and HVAC modes are HA's."""
    names = [name for item in profile.selects for name in item.options]
    for climate in profile.climates:
        assert set(climate.hvac_modes or {}) <= HVAC_MODES
        for modes in (
            climate.preset_modes,
            climate.fan_modes,
            climate.swing_modes,
            *(climate.preset_fan_modes or {}).values(),
            *(climate.preset_swing_modes or {}).values(),
        ):
            names.extend(modes or {})
        assert set((climate.preset_hvac_modes or {}).values()) <= HVAC_MODES
    for fan in profile.fans:
        names.extend(fan.preset_modes or {})
    for light in profile.lights:
        names.extend(light.effects or {})
    for humidifier in profile.humidifiers:
        names.extend(humidifier.modes or {})
    for water_heater in profile.water_heaters:
        names.extend(water_heater.operations or {})
    for vacuum in profile.vacuums:
        names.extend(vacuum.fan_speeds or {})

    assert [name for name in names if not SLUG.fullmatch(name)] == []


@pytest.mark.parametrize("profile", PROFILE_VARIANTS)
def test_profile_enum_sensors_have_no_state_class(profile: DeviceProfile) -> None:
    """Test enum sensors have no state class, which HA rejects for them."""
    assert [
        item.key
        for item in profile.sensors
        if item.device_class == "enum" and item.state_class is not None
    ] == []


@pytest.mark.parametrize("profile", PROFILE_VARIANTS)
def test_profile_enum_sensors_have_no_unit(profile: DeviceProfile) -> None:
    """Test enum sensors have no unit, which HA rejects for them."""
    assert [
        item.key
        for item in profile.sensors
        if item.device_class == "enum" and item.unit is not None
    ] == []


@pytest.mark.parametrize("profile", PROFILE_VARIANTS)
def test_profile_selects_keep_commands_apart(profile: DeviceProfile) -> None:
    """Test mode selects hold no operation commands that leave the mode as it is."""
    mixed: list[tuple[str, str]] = []
    for item in profile.selects:
        status = item.status_attribute or item.status_key
        if not any(status in option for option in item.options.values()):
            continue
        commands = [
            next(iter(option))
            for option in item.options.values()
            if len(option) == 1 and status not in option
        ]
        mixed.extend(
            (item.key, key) for key in set(commands) if commands.count(key) > 1
        )

    assert mixed == []


@pytest.mark.parametrize("profile", PROFILE_VARIANTS)
def test_profile_battery_sensors_report_a_battery(profile: DeviceProfile) -> None:
    """Test only battery levels use the battery device class."""
    assert [
        item.key
        for item in profile.sensors
        if item.device_class == "battery"
        and "battery" not in f"{item.key} {item.translation_key}"
    ] == []


@pytest.mark.parametrize("profile", PROFILE_VARIANTS)
def test_profile_number_commands_send_the_value(profile: DeviceProfile) -> None:
    """Test number commands carry the chosen value."""
    assert [
        item.key
        for item in profile.numbers
        if item.command is not None and "{value}" not in item.command.values()
    ] == []


@pytest.mark.parametrize("profile", PROFILE_VARIANTS)
def test_profile_select_options_match_on_distinct_values(
    profile: DeviceProfile,
) -> None:
    """Test no select option matches on a value every option shares."""
    shared = [
        (item.key, key)
        for item in profile.selects
        if len(item.options) > 1
        for key, value in next(iter(item.options.values())).items()
        if all(option.get(key) == value for option in item.options.values())
    ]

    assert shared == []


@pytest.mark.asyncio
async def test_central_heating_queries(
    mocked: MockedCloud,
    meiju: MeijuCloud,
) -> None:
    """Test the central heating sends only the empty query its cloud Lua answers."""
    device = get_cloud_device(meiju, replace(APPLIANCE, appliance_type=0xCF))
    assert isinstance(device, MideaCloudDevice)
    mock_meiju_login(mocked)
    mocked.post(MEIJU_STATUS, payload=reply())

    await device.async_refresh()

    assert [body["command"] for body in request_bodies(mocked, MEIJU_STATUS)] == [
        {"query": {}},
    ]


@pytest.mark.asyncio
async def test_heat_pump_water_pump_mode(
    mocked: MockedCloud,
    meiju: MeijuCloud,
) -> None:
    """Test the heat pump's water pump runs as fan only, and power uses the modes."""
    appliance = replace(APPLIANCE, appliance_type=0xC3, sn8="171000AU")
    device = get_cloud_device(meiju, appliance)
    assert isinstance(device, MideaCloudDevice)
    water = device.profile.climates[0]
    mock_meiju_login(mocked)
    mocked.post(MEIJU_STATUS, payload=reply({"mode": "waterpump"}))
    mocked.post(MEIJU_STATUS, payload=reply())
    mocked.post(MEIJU_CONTROL, payload=reply(), repeat=2)
    await device.async_refresh()

    assert device.climate_hvac_mode(water) == "fan_only"
    await device.async_climate_turn_off(water)
    await device.async_climate_turn_on(water)

    assert sent_controls(mocked) == [{"mode": "off"}, {"mode": "waterpump"}]


@pytest.mark.parametrize(
    ("appliance_type", "status", "hvac_mode"),
    [
        pytest.param(0xE3, {"power": "on", "mode": "bath"}, "heat", id="gas_bath"),
        pytest.param(
            0xCF,
            {"power_state": "on", "run_mode": "fan"},
            "fan_only",
            id="central_heating_fan",
        ),
        pytest.param(
            0xCF,
            {"power_state": "on", "run_mode": "dry"},
            "dry",
            id="central_heating_dry",
        ),
    ],
)
@pytest.mark.asyncio
async def test_climate_mode_follows_status(
    mocked: MockedCloud,
    meiju: MeijuCloud,
    appliance_type: int,
    status: dict[str, str],
    hvac_mode: str,
) -> None:
    """Test each mode the mode select can set maps to an HVAC mode."""
    device = get_cloud_device(meiju, replace(APPLIANCE, appliance_type=appliance_type))
    assert isinstance(device, MideaCloudDevice)
    mock_meiju_login(mocked)
    mocked.post(MEIJU_STATUS, payload=reply(status))
    mocked.post(MEIJU_STATUS, payload=reply(), repeat=len(device.profile.queries) - 1)

    await device.async_refresh()

    assert device.climate_hvac_mode(device.profile.climates[0]) == hvac_mode


@pytest.mark.parametrize(
    ("sn8", "status", "mode"),
    [
        pytest.param("00000000", {"mode": {"current": "heat"}}, "heat", id="nested"),
        pytest.param("000K86JB", {"mode": "fan"}, "fan", id="flat"),
    ],
)
@pytest.mark.asyncio
async def test_ducted_controller_mode_sensor(
    mocked: MockedCloud,
    meiju: MeijuCloud,
    sn8: str,
    status: dict[str, Any],
    mode: str,
) -> None:
    """Test the mode sensor reads the scalar mode of each status layout."""
    device = get_cloud_device(meiju, replace(APPLIANCE, appliance_type=0xCC, sn8=sn8))
    assert isinstance(device, MideaCloudDevice)
    sensors = {item.key: item for item in device.profile.sensors}
    mock_meiju_login(mocked)
    mocked.post(MEIJU_STATUS, payload=reply(status))
    mocked.post(MEIJU_STATUS, payload=reply(), repeat=len(device.profile.queries) - 1)

    await device.async_refresh()

    assert device.sensor_value(sensors["mode"]) == mode


@pytest.mark.parametrize(
    ("sn8", "status"),
    [
        pytest.param("00000000", {"swing": {"multiple": "true"}}, id="nested"),
        pytest.param("171PNL01", {"swing_multiple": "true"}, id="underscore"),
    ],
)
@pytest.mark.asyncio
async def test_ducted_controller_swing_modes_exclusive(
    mocked: MockedCloud,
    meiju: MeijuCloud,
    sn8: str,
    status: dict[str, Any],
) -> None:
    """Test each swing mode leaves only itself matching after another one."""
    device = get_cloud_device(meiju, replace(APPLIANCE, appliance_type=0xCC, sn8=sn8))
    assert isinstance(device, MideaCloudDevice)
    thermostat = device.profile.climates[0]
    mock_meiju_login(mocked)
    mocked.post(MEIJU_STATUS, payload=reply(status))
    mocked.post(MEIJU_STATUS, payload=reply(), repeat=len(device.profile.queries) - 1)
    mocked.post(MEIJU_CONTROL, payload=reply(), repeat=2)
    await device.async_refresh()

    await device.async_set_climate_swing_mode(thermostat, "horizontal")
    assert device.climate_swing_mode(thermostat) == "horizontal"
    await device.async_set_climate_swing_mode(thermostat, "off")
    assert device.climate_swing_mode(thermostat) == "off"


@pytest.mark.parametrize("eco", ["off", "on"])
@pytest.mark.asyncio
async def test_ducted_controller_ptc_ignores_eco(
    mocked: MockedCloud,
    meiju: MeijuCloud,
    eco: str,
) -> None:
    """Test the PTC select reads the PTC setting, whatever eco is."""
    appliance = replace(APPLIANCE, appliance_type=0xCC, sn8="000K86JB")
    device = get_cloud_device(meiju, appliance)
    assert isinstance(device, MideaCloudDevice)
    selects = {item.key: item for item in device.profile.selects}
    mock_meiju_login(mocked)
    mocked.post(
        MEIJU_STATUS,
        payload=reply({"ptc_setting": "ptc_setting_on", "eco": eco}),
    )
    mocked.post(MEIJU_STATUS, payload=reply(), repeat=len(device.profile.queries) - 1)

    await device.async_refresh()

    assert device.select_option(selects["ptc"]) == "on"


@pytest.mark.asyncio
async def test_heat_pump_water_heater_presets(
    mocked: MockedCloud,
    meiju: MeijuCloud,
) -> None:
    """Test the heat pump water heater presets have English names."""
    appliance = replace(APPLIANCE, appliance_type=0xCD)
    device = get_cloud_device(meiju, appliance)
    assert isinstance(device, MideaCloudDevice)
    heater = device.profile.climates[0]
    mock_meiju_login(mocked)
    mocked.post(MEIJU_STATUS, payload=reply({"power": "on", "mode": "energy"}))
    mocked.post(MEIJU_CONTROL, payload=reply())
    await device.async_refresh()

    assert device.climate_preset_mode(heater) == "energy_saving"
    await device.async_set_climate_preset_mode(heater, "fast_heating")

    assert sent_controls(mocked) == [{"mode": "compatibilizing"}]
    assert device.profile.manufacturer == "Midea"


@pytest.mark.parametrize(
    ("status", "hvac_mode"),
    [
        pytest.param(
            {"fan_power": "on", "fan_scene": "const_temperature"},
            "auto",
            id="constant_temperature",
        ),
        pytest.param(
            {"fan_power": "off", "fan_scene": "const_temperature"},
            "off",
            id="fan_off",
        ),
        pytest.param(
            {"fan_power": "on", "fan_scene": "fanmanual"},
            "off",
            id="manual",
        ),
    ],
)
@pytest.mark.asyncio
async def test_ceiling_fan_thermostat(
    mocked: MockedCloud,
    meiju: MeijuCloud,
    status: dict[str, str],
    hvac_mode: str,
) -> None:
    """Test the ceiling fan thermostat is its constant temperature scene."""
    appliance = replace(APPLIANCE, appliance_type=0x13, sn8="79010863")
    device = get_cloud_device(meiju, appliance)
    assert isinstance(device, MideaCloudDevice)
    thermostat = device.profile.climates[0]
    mock_meiju_login(mocked)
    mocked.post(MEIJU_STATUS, payload=reply(status))
    mocked.post(MEIJU_STATUS, payload=reply(), repeat=len(device.profile.queries) - 1)
    mocked.post(MEIJU_CONTROL, payload=reply(), repeat=2)
    await device.async_refresh()

    assert device.climate_hvac_mode(thermostat) == hvac_mode
    await device.async_climate_turn_on(thermostat)
    assert device.climate_hvac_mode(thermostat) == "auto"
    await device.async_climate_turn_off(thermostat)
    assert device.climate_hvac_mode(thermostat) == "off"

    assert sent_controls(mocked) == [
        {"fan_power": "on", "fan_scene": "const_temperature"},
        {"fan_scene": "fanmanual"},
    ]
