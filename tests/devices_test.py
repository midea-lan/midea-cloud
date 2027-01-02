# Copyright 2021 George Zhao and contributors
# SPDX-License-Identifier: MIT

"""Midea cloud device tests."""

from dataclasses import replace
from typing import Any

import pytest

from mideacloud import MeijuCloud
from mideacloud.devices import MideaCloudDevice, get_cloud_device

from .common import MockedCloud, mock_meiju_login, reply, request_bodies
from .const import APPLIANCE, MEIJU_CONTROL, MEIJU_STATUS

pytestmark = pytest.mark.asyncio

STATUS = {
    "power": "on",
    "mode": "cool",
    "temperature": 24,
    "small_temperature": 0.5,
    "indoor_temperature": 26.5,
    "eco": "off",
    "comfort_power_save": "off",
    "cool_power_saving": 0,
    "strong_wind": "off",
    "wind_swing_lr": "off",
    "wind_swing_ud": "on",
    "wind_speed": 60,
}


async def _refreshed_ac(
    mocked: MockedCloud,
    meiju: MeijuCloud,
    status: dict[str, Any],
) -> MideaCloudDevice:
    """Return an air conditioner whose first refresh reported a status."""
    mock_meiju_login(mocked)
    mocked.post(MEIJU_STATUS, payload=reply(status))
    mocked.post(MEIJU_STATUS, payload=reply(), repeat=4)
    device = get_cloud_device(meiju, APPLIANCE)
    assert device is not None
    await device.async_refresh()
    return device


async def test_refresh_merges_queries(
    mocked: MockedCloud,
    meiju: MeijuCloud,
) -> None:
    """Test a refresh runs every query and merges the replies."""
    mock_meiju_login(mocked)
    mocked.post(MEIJU_STATUS, payload=reply({"power": "on", "mode": "cool"}))
    mocked.post(MEIJU_STATUS, payload=reply({"mode": "heat"}))
    mocked.post(MEIJU_STATUS, payload=reply(), repeat=2)
    mocked.post(MEIJU_STATUS, payload=reply({"indoor_temperature": 21}))
    device = get_cloud_device(meiju, APPLIANCE)
    assert device is not None

    await device.async_refresh()

    assert device.attributes == {
        "power": "on",
        "mode": "heat",
        "indoor_temperature": 21,
    }
    assert [body["command"] for body in request_bodies(mocked, MEIJU_STATUS)] == [
        {"query": {}},
        {"query": {"query_type": "run_status"}},
        {"query": {"query_type": "indoor_humidity"}},
        {"query": {"query_type": "indoor_temperature"}},
        {"query": {"query_type": "group_data_four"}},
    ]


async def test_refresh_skips_unsupported_query(
    mocked: MockedCloud,
    meiju: MeijuCloud,
) -> None:
    """Test a query the Lua codec cannot decode is not sent again."""
    mock_meiju_login(mocked)
    mocked.post(MEIJU_STATUS, payload=reply())
    mocked.post(MEIJU_STATUS, payload=reply(code=1014))
    mocked.post(MEIJU_STATUS, payload=reply(), repeat=3 + 4)
    device = get_cloud_device(meiju, APPLIANCE)
    assert device is not None

    await device.async_refresh()
    await device.async_refresh()

    queries = [body["command"] for body in request_bodies(mocked, MEIJU_STATUS)]
    assert queries.count({"query": {"query_type": "run_status"}}) == 1
    assert len(queries) == 5 + 4


async def test_ac_state(mocked: MockedCloud, meiju: MeijuCloud) -> None:
    """Test the air conditioner thermostat is read from the status."""
    device = await _refreshed_ac(mocked, meiju, STATUS)
    thermostat = device.profile.climates[0]

    assert device.climate_hvac_mode(thermostat) == "cool"
    assert device.climate_target_temperature(thermostat) == 24.5
    assert device.climate_current_temperature(thermostat) == 26.5
    assert device.climate_preset_mode(thermostat) == "none"
    assert device.climate_swing_mode(thermostat) == "vertical"
    assert device.climate_fan_mode(thermostat) == "medium"


@pytest.mark.parametrize(
    ("method", "args", "control"),
    [
        pytest.param(
            "async_climate_turn_on",
            (),
            {"power": "on", "mode": "cool"},
            id="turn_on",
        ),
        pytest.param("async_climate_turn_off", (), {"power": "off"}, id="turn_off"),
        pytest.param(
            "async_set_climate_hvac_mode",
            ("heat",),
            {"power": "on", "mode": "heat"},
            id="mode",
        ),
        pytest.param(
            "async_set_climate_temperature",
            (22.5,),
            {"temperature": 22, "small_temperature": 0.5},
            id="temperature",
        ),
        pytest.param(
            "async_set_climate_temperature",
            (21.9, "dry"),
            {"power": "on", "mode": "dry", "temperature": 22, "small_temperature": 0.0},
            id="temperature_and_mode",
        ),
        pytest.param(
            "async_set_climate_preset_mode",
            ("none",),
            {
                "eco": "off",
                "comfort_power_save": "off",
                "cool_power_saving": 0,
                "strong_wind": "off",
            },
            id="preset_none",
        ),
        pytest.param(
            "async_set_climate_preset_mode",
            ("boost",),
            {
                "eco": "off",
                "comfort_power_save": "off",
                "cool_power_saving": 0,
                "strong_wind": "on",
            },
            id="preset_boost",
        ),
        pytest.param(
            "async_set_climate_swing_mode",
            ("both",),
            {"wind_swing_lr": "on", "wind_swing_ud": "on"},
            id="swing",
        ),
        pytest.param(
            "async_set_climate_fan_mode",
            ("auto",),
            {"wind_speed": 102},
            id="fan_mode",
        ),
    ],
)
async def test_ac_control(
    mocked: MockedCloud,
    meiju: MeijuCloud,
    method: str,
    args: tuple[Any, ...],
    control: dict[str, Any],
) -> None:
    """Test thermostat controls send the fields to change with the current status."""
    device = await _refreshed_ac(mocked, meiju, STATUS)
    mocked.post(MEIJU_CONTROL, payload=reply())

    await getattr(device, method)(device.profile.climates[0], *args)

    assert request_bodies(mocked, MEIJU_CONTROL)[0]["command"] == {
        "control": control,
        "status": STATUS,
    }
    assert device.attributes == STATUS | control


async def test_get_cloud_device(meiju: MeijuCloud) -> None:
    """Test the profile is picked by appliance type."""
    device = get_cloud_device(meiju, APPLIANCE)

    assert isinstance(device, MideaCloudDevice)
    assert [climate.key for climate in device.profile.climates] == ["thermostat"]
    assert get_cloud_device(meiju, replace(APPLIANCE, appliance_type=0x45)) is None
