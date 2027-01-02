# Copyright 2021 George Zhao and contributors
# SPDX-License-Identifier: MIT

"""Midea cloud water heater engine tests."""

from typing import Any

import pytest

from mideacloud import MeijuCloud
from mideacloud.profiles import DeviceProfile, WaterHeaterField

from .common import MockedCloud, refreshed_device, reply, sent_controls
from .const import MEIJU_CONTROL

pytestmark = pytest.mark.asyncio

WATER_HEATER = WaterHeaterField(
    key="water_heater",
    power="power",
    operations={"off": {"power": "off"}, "heat": {"power": "on"}},
    target_temperature="bath_target",
    current_temperature="bath_temperature",
    max_temp="bath_max",
    unit_attribute="unit",
)
BARE = WaterHeaterField(key="bare")


async def test_water_heater_state(mocked: MockedCloud, meiju: MeijuCloud) -> None:
    """Test a water heater's power, operation, temperatures and bounds."""
    device = await refreshed_device(
        mocked,
        meiju,
        {
            "power": "on",
            "bath_target": "50",
            "bath_temperature": 42.5,
            "bath_max": 70,
            "unit": 1,
        },
    )

    assert device.water_heater_is_on(WATER_HEATER) is True
    assert device.water_heater_operation(WATER_HEATER) == "heat"
    assert device.water_heater_target_temperature(WATER_HEATER) == 50
    assert device.water_heater_current_temperature(WATER_HEATER) == 42.5
    assert device.water_heater_min_temperature(WATER_HEATER) == 30
    assert device.water_heater_max_temperature(WATER_HEATER) == 70
    assert device.water_heater_temperature_unit(WATER_HEATER) == "°F"


async def test_water_heater_without_attributes(
    mocked: MockedCloud,
    meiju: MeijuCloud,
) -> None:
    """Test a water heater without optional attributes."""
    device = await refreshed_device(mocked, meiju, {"power": "on"})

    assert device.water_heater_is_on(BARE) is None
    assert device.water_heater_operation(BARE) is None
    assert device.water_heater_target_temperature(BARE) is None
    assert device.water_heater_current_temperature(BARE) is None
    assert device.water_heater_max_temperature(WATER_HEATER) == 75
    assert device.water_heater_temperature_unit(BARE) == "°C"


@pytest.mark.parametrize(
    ("method", "args", "control"),
    [
        pytest.param("async_water_heater_turn_on", (), {"power": "on"}, id="on"),
        pytest.param("async_water_heater_turn_off", (), {"power": "off"}, id="off"),
        pytest.param(
            "async_set_water_heater_temperature",
            (55,),
            {"bath_target": 55},
            id="temperature",
        ),
        pytest.param(
            "async_set_water_heater_operation",
            ("heat",),
            {"power": "on"},
            id="operation",
        ),
    ],
)
async def test_water_heater_control(
    mocked: MockedCloud,
    meiju: MeijuCloud,
    method: str,
    args: tuple[Any, ...],
    control: dict[str, Any],
) -> None:
    """Test water heater controls."""
    device = await refreshed_device(
        mocked,
        meiju,
        {"power": "off"},
        DeviceProfile(water_heaters=(WATER_HEATER,)),
    )
    mocked.post(MEIJU_CONTROL, payload=reply())

    await getattr(device, method)(WATER_HEATER, *args)

    assert sent_controls(mocked) == [control]


@pytest.mark.parametrize(
    ("method", "args"),
    [
        pytest.param("async_water_heater_turn_on", (), id="on"),
        pytest.param("async_water_heater_turn_off", (), id="off"),
        pytest.param("async_set_water_heater_temperature", (55,), id="temperature"),
        pytest.param("async_set_water_heater_operation", ("heat",), id="operation"),
    ],
)
async def test_water_heater_control_unsupported(
    mocked: MockedCloud,
    meiju: MeijuCloud,
    method: str,
    args: tuple[Any, ...],
) -> None:
    """Test controls a water heater does not describe send nothing."""
    device = await refreshed_device(mocked, meiju, {"power": "on"})

    await getattr(device, method)(BARE, *args)

    assert MEIJU_CONTROL not in mocked.requests
