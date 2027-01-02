# Copyright 2021 George Zhao and contributors
# SPDX-License-Identifier: MIT

"""Midea cloud light engine tests."""

import asyncio
from typing import Any

import pytest

from mideacloud import MeijuCloud
from mideacloud.profiles import DeviceProfile, LightField

from .common import MockedCloud, refreshed_device, reply, sent_controls
from .const import MEIJU_CONTROL

pytestmark = pytest.mark.asyncio

LIGHT = LightField(
    key="light",
    power="led_power",
    brightness="brightness",
    brightness_range=(1, 100),
    color_temp="color_temperature",
    color_temp_range=(0, 100),
    kelvin_range=(2700, 6500),
    effects={"work": {"scene": "work"}, "night": {"scene": "night"}},
)
LAMP = LightField(key="lamp", power="power", brightness="level", command={"type": 1})
BARE = LightField(key="bare")
NIGHT = LightField(key="night", power="light_mode", rationale=("close_all", "night"))
FLAT = LightField(
    key="flat",
    brightness="level",
    brightness_range=(5, 5),
    color_temp="temperature",
    color_temp_range=(5, 5),
)
PROFILE = DeviceProfile(lights=(LIGHT, LAMP, NIGHT))


@pytest.mark.parametrize(
    ("item", "status", "is_on", "brightness", "kelvin", "effect"),
    [
        pytest.param(
            LIGHT,
            {
                "led_power": "on",
                "brightness": 100,
                "color_temperature": "50",
                "scene": "night",
            },
            True,
            255,
            4600,
            "night",
            id="on",
        ),
        pytest.param(
            LIGHT,
            {"led_power": "off", "brightness": "1", "color_temperature": 0},
            False,
            1,
            2700,
            None,
            id="off",
        ),
        pytest.param(
            LIGHT,
            {"brightness": "invalid", "color_temperature": "invalid"},
            None,
            None,
            None,
            None,
            id="invalid",
        ),
        pytest.param(BARE, {"power": "on"}, None, None, None, None, id="bare"),
        pytest.param(
            NIGHT,
            {"light_mode": "night"},
            True,
            None,
            None,
            None,
            id="rationale",
        ),
        pytest.param(
            FLAT,
            {"level": 5, "temperature": 5},
            None,
            1,
            2700,
            None,
            id="flat_ranges",
        ),
    ],
)
async def test_light_state(
    mocked: MockedCloud,
    meiju: MeijuCloud,
    item: LightField,
    status: dict[str, Any],
    is_on: bool | None,
    brightness: int | None,
    kelvin: int | None,
    effect: str | None,
) -> None:
    """Test a light's power, brightness, color temperature and effect."""
    device = await refreshed_device(mocked, meiju, status)

    assert device.light_is_on(item) is is_on
    assert device.light_brightness(item) == brightness
    assert device.light_color_temp_kelvin(item) == kelvin
    assert device.light_effect(item) == effect


@pytest.mark.parametrize(
    ("item", "status", "method", "kwargs", "controls"),
    [
        pytest.param(
            LIGHT,
            {"led_power": "off"},
            "async_light_turn_on",
            {},
            [{"led_power": "on"}],
            id="turn_on",
        ),
        pytest.param(
            LIGHT,
            {"led_power": "on"},
            "async_light_turn_on",
            {},
            [{"led_power": "on"}],
            id="turn_on_while_on",
        ),
        pytest.param(
            LIGHT,
            {"led_power": "off"},
            "async_light_turn_on",
            {"brightness": 255},
            [{"led_power": "on"}, {"brightness": 100}],
            id="power_sent_alone",
        ),
        pytest.param(
            LIGHT,
            {"led_power": "on"},
            "async_light_turn_on",
            {"brightness": 128},
            [{"brightness": 51}],
            id="brightness",
        ),
        pytest.param(
            LIGHT,
            {"led_power": "on"},
            "async_light_turn_on",
            {"color_temp_kelvin": 10000},
            [{"color_temperature": "100"}],
            id="color_temp_clamped",
        ),
        pytest.param(
            LIGHT,
            {"led_power": "on"},
            "async_light_turn_on",
            {"brightness": 1, "color_temp_kelvin": 4600},
            [{"color_temperature": "50"}, {"brightness": 1}],
            id="color_temp_sent_first",
        ),
        pytest.param(
            LIGHT,
            {"led_power": "on"},
            "async_light_turn_on",
            {"effect": "work"},
            [{"scene": "work"}],
            id="effect",
        ),
        pytest.param(
            LIGHT,
            {"led_power": "on"},
            "async_light_turn_off",
            {},
            [{"led_power": "off"}],
            id="turn_off",
        ),
        pytest.param(
            LAMP,
            {"power": "off"},
            "async_light_turn_on",
            {"brightness": 255},
            [{"type": 1, "power": "on"}, {"type": 1, "level": 255}],
            id="command_turn_on",
        ),
        pytest.param(
            LAMP,
            {"power": "on"},
            "async_light_turn_off",
            {},
            [{"type": 1, "power": "off"}],
            id="command_turn_off",
        ),
        pytest.param(
            NIGHT,
            {"light_mode": "close_all"},
            "async_light_turn_on",
            {},
            [{"light_mode": "night"}],
            id="rationale_turn_on",
        ),
        pytest.param(
            NIGHT,
            {"light_mode": "night"},
            "async_light_turn_off",
            {},
            [{"light_mode": "close_all"}],
            id="rationale_turn_off",
        ),
    ],
)
async def test_light_control(
    mocked: MockedCloud,
    meiju: MeijuCloud,
    item: LightField,
    status: dict[str, Any],
    method: str,
    kwargs: dict[str, Any],
    controls: list[dict[str, Any]],
) -> None:
    """Test light controls."""
    device = await refreshed_device(mocked, meiju, status, PROFILE)
    mocked.post(MEIJU_CONTROL, payload=reply(), repeat=len(controls))

    await getattr(device, method)(item, **kwargs)

    assert sent_controls(mocked) == controls


@pytest.mark.parametrize(
    "method",
    [
        pytest.param("async_light_turn_on", id="turn_on"),
        pytest.param("async_light_turn_off", id="turn_off"),
    ],
)
async def test_light_control_without_power(
    mocked: MockedCloud,
    meiju: MeijuCloud,
    method: str,
) -> None:
    """Test a light without a power attribute sends nothing to switch."""
    device = await refreshed_device(mocked, meiju, {"power": "on"})

    await getattr(device, method)(BARE)

    assert MEIJU_CONTROL not in mocked.requests


async def test_light_turn_on_after_pending_turn_off(
    mocked: MockedCloud,
    meiju: MeijuCloud,
) -> None:
    """Test a turn-on waits for a pending turn-off before checking the power."""
    device = await refreshed_device(mocked, meiju, {"led_power": "on"}, PROFILE)
    mocked.post(MEIJU_CONTROL, payload=reply(), repeat=3)

    await asyncio.gather(
        device.async_light_turn_off(LIGHT),
        device.async_light_turn_on(LIGHT, brightness=255),
    )

    assert sent_controls(mocked) == [
        {"led_power": "off"},
        {"led_power": "on"},
        {"brightness": 100},
    ]
