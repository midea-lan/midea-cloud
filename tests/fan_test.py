# Copyright 2021 George Zhao and contributors
# SPDX-License-Identifier: MIT

"""Midea cloud fan engine tests."""

from typing import Any

import pytest

from mideacloud import MeijuCloud
from mideacloud.profiles import DeviceProfile, FanField, SpeedRange

from .common import MockedCloud, refreshed_device, reply, sent_controls
from .const import MEIJU_CONTROL

pytestmark = pytest.mark.asyncio

FAN = FanField(
    key="fan",
    power="power",
    preset_modes={"normal": {"mode": 1}, "sleep": {"mode": 2}, "baby": {"mode": 3}},
    preset_speeds={"sleep": ({"gear": 1}, {"gear": 2}), "baby": ({"gear": 1},)},
    speeds=SpeedRange(attribute="gear", low=1, high=4),
    oscillate="swing",
    oscillate_rationale=("off", "default"),
    directions={"forward": {"direction": "1"}, "reverse": {"direction": "0"}},
)
BARE = FanField(key="bare")
SPEED_ONLY = FanField(key="speed", speeds=SpeedRange(attribute="gear", low=1, high=4))


@pytest.mark.parametrize(
    ("status", "preset", "speed_count", "percentage"),
    [
        pytest.param(
            {"power": "on", "mode": 1, "gear": 2},
            "normal",
            4,
            50,
            id="normal",
        ),
        pytest.param(
            {"power": "on", "mode": 2, "gear": "2"},
            "sleep",
            2,
            100,
            id="preset_speeds",
        ),
        pytest.param(
            {"power": "on", "mode": 3, "gear": 1},
            "baby",
            1,
            100,
            id="single_speed",
        ),
        pytest.param(
            {"power": "on", "mode": 1, "gear": 9},
            "normal",
            4,
            0,
            id="unknown_speed",
        ),
        pytest.param(
            {"power": "off", "mode": 4, "gear": 2},
            None,
            4,
            0,
            id="off",
        ),
    ],
)
async def test_fan_speed(
    mocked: MockedCloud,
    meiju: MeijuCloud,
    status: dict[str, Any],
    preset: str | None,
    speed_count: int,
    percentage: int,
) -> None:
    """Test a fan's preset and speed are read from the status."""
    device = await refreshed_device(mocked, meiju, status)

    assert device.fan_preset_mode(FAN) == preset
    assert len(device.fan_speeds(FAN)) == speed_count
    assert device.fan_percentage(FAN) == percentage


async def test_fan_state(mocked: MockedCloud, meiju: MeijuCloud) -> None:
    """Test a fan's power, oscillation and direction."""
    device = await refreshed_device(
        mocked,
        meiju,
        {"power": "on", "swing": "diy", "direction": "0"},
    )

    assert device.fan_is_on(FAN) is True
    assert device.fan_oscillate_supported(FAN) is True
    assert device.fan_oscillating(FAN) is True
    assert device.fan_direction(FAN) == "reverse"


async def test_fan_speed_without_power(
    mocked: MockedCloud,
    meiju: MeijuCloud,
) -> None:
    """Test a fan without a power attribute reads its speed."""
    device = await refreshed_device(mocked, meiju, {"gear": 2})

    assert device.fan_percentage(SPEED_ONLY) == 50


async def test_fan_without_attributes(
    mocked: MockedCloud,
    meiju: MeijuCloud,
) -> None:
    """Test a fan without optional attributes."""
    device = await refreshed_device(mocked, meiju, {"power": "on"})

    assert device.fan_is_on(BARE) is None
    assert device.fan_percentage(BARE) == 0
    assert device.fan_speeds(BARE) == ()
    assert device.fan_preset_mode(BARE) is None
    assert device.fan_oscillate_supported(BARE) is False
    assert device.fan_oscillating(BARE) is None
    assert device.fan_direction(BARE) is None


@pytest.mark.parametrize(
    ("status", "supported", "oscillating"),
    [
        pytest.param({}, False, None, id="missing"),
        pytest.param({"swing": "unknown"}, True, None, id="unknown"),
        pytest.param({"swing": "default"}, True, True, id="on"),
        pytest.param({"swing": "off"}, True, False, id="off"),
        pytest.param({"swing": 0}, True, False, id="numeric_off"),
        pytest.param({"en_swing": "off", "swing": "off"}, False, False, id="disabled"),
        pytest.param({"en_swing": "on"}, True, None, id="enabled"),
    ],
)
async def test_fan_oscillation(
    mocked: MockedCloud,
    meiju: MeijuCloud,
    status: dict[str, Any],
    supported: bool,
    oscillating: bool | None,
) -> None:
    """Test oscillation support and state."""
    device = await refreshed_device(mocked, meiju, {"power": "on", **status})

    assert device.fan_oscillate_supported(FAN) is supported
    assert device.fan_oscillating(FAN) is oscillating


@pytest.mark.parametrize(
    ("status", "method", "args", "kwargs", "control"),
    [
        pytest.param({}, "async_fan_turn_on", (), {}, {"power": "on"}, id="turn_on"),
        pytest.param(
            {},
            "async_fan_turn_on",
            (),
            {"percentage": 0},
            {"power": "off"},
            id="turn_on_zero",
        ),
        pytest.param(
            {},
            "async_fan_turn_on",
            (),
            {"percentage": 75},
            {"power": "on", "gear": 3},
            id="turn_on_speed",
        ),
        pytest.param(
            {},
            "async_fan_turn_on",
            (),
            {"preset_mode": "baby"},
            {"power": "on", "mode": 3, "gear": 1},
            id="turn_on_single_speed_preset",
        ),
        pytest.param(
            {},
            "async_fan_turn_on",
            (),
            {"percentage": 100, "preset_mode": "sleep"},
            {"power": "on", "mode": 2, "gear": 2},
            id="turn_on_preset_speed",
        ),
        pytest.param(
            {},
            "async_fan_turn_on",
            (),
            {"preset_mode": "normal"},
            {"power": "on", "mode": 1},
            id="turn_on_preset",
        ),
        pytest.param(
            {"mode": 2},
            "async_fan_turn_on",
            (),
            {"percentage": 75, "preset_mode": "normal"},
            {"power": "on", "mode": 1, "gear": 3},
            id="turn_on_requested_preset_speeds",
        ),
        pytest.param({}, "async_fan_turn_off", (), {}, {"power": "off"}, id="off"),
        pytest.param(
            {},
            "async_set_fan_percentage",
            (0,),
            {},
            {"power": "off"},
            id="percentage_zero",
        ),
        pytest.param(
            {},
            "async_set_fan_percentage",
            (30,),
            {},
            {"power": "on", "gear": 1},
            id="percentage_turns_on",
        ),
        pytest.param(
            {"power": "on"},
            "async_set_fan_percentage",
            (100,),
            {},
            {"gear": 4},
            id="percentage",
        ),
        pytest.param(
            {"power": "on", "mode": 3},
            "async_set_fan_percentage",
            (50,),
            {},
            {"gear": 1},
            id="percentage_single_speed",
        ),
        pytest.param(
            {},
            "async_set_fan_preset_mode",
            ("sleep",),
            {},
            {"power": "on", "mode": 2},
            id="preset_turns_on",
        ),
        pytest.param(
            {"power": "on"},
            "async_set_fan_preset_mode",
            ("sleep",),
            {},
            {"mode": 2},
            id="preset",
        ),
        pytest.param(
            {"power": "on", "gear": 3},
            "async_set_fan_preset_mode",
            ("sleep",),
            {},
            {"mode": 2, "gear": 1},
            id="preset_unsupported_speed",
        ),
        pytest.param(
            {"swing": "off"},
            "async_set_fan_oscillating",
            (),
            {"oscillating": True},
            {"swing": "default"},
            id="oscillate",
        ),
        pytest.param(
            {},
            "async_set_fan_direction",
            ("forward",),
            {},
            {"direction": "1"},
            id="direction",
        ),
    ],
)
async def test_fan_control(
    mocked: MockedCloud,
    meiju: MeijuCloud,
    status: dict[str, Any],
    method: str,
    args: tuple[Any, ...],
    kwargs: dict[str, Any],
    control: dict[str, Any],
) -> None:
    """Test fan controls."""
    device = await refreshed_device(
        mocked,
        meiju,
        {"power": "off", "mode": 1, "gear": 1, **status},
        DeviceProfile(fans=(FAN,)),
    )
    mocked.post(MEIJU_CONTROL, payload=reply())

    await getattr(device, method)(FAN, *args, **kwargs)

    assert sent_controls(mocked) == [control]


@pytest.mark.parametrize(
    ("item", "method", "args", "kwargs"),
    [
        pytest.param(BARE, "async_fan_turn_on", (), {"percentage": 50}, id="turn_on"),
        pytest.param(BARE, "async_fan_turn_off", (), {}, id="turn_off"),
        pytest.param(BARE, "async_set_fan_percentage", (50,), {}, id="no_speeds"),
        pytest.param(
            BARE,
            "async_set_fan_oscillating",
            (),
            {"oscillating": True},
            id="no_oscillation",
        ),
        pytest.param(
            FAN,
            "async_set_fan_oscillating",
            (),
            {"oscillating": True},
            id="already_oscillating",
        ),
        pytest.param(BARE, "async_set_fan_direction", ("forward",), {}, id="no_dir"),
    ],
)
async def test_fan_control_without_change(
    mocked: MockedCloud,
    meiju: MeijuCloud,
    item: FanField,
    method: str,
    args: tuple[Any, ...],
    kwargs: dict[str, Any],
) -> None:
    """Test controls a fan does not support send nothing."""
    device = await refreshed_device(mocked, meiju, {"power": "on", "swing": "diy"})

    await getattr(device, method)(item, *args, **kwargs)

    assert MEIJU_CONTROL not in mocked.requests


async def test_fan_zero_percentage_without_speeds(
    mocked: MockedCloud,
    meiju: MeijuCloud,
) -> None:
    """Test 0% turns off a fan without speeds."""
    item = FanField(key="fan", power="power")
    device = await refreshed_device(
        mocked,
        meiju,
        {"power": "on"},
        DeviceProfile(fans=(item,)),
    )
    mocked.post(MEIJU_CONTROL, payload=reply())

    await device.async_set_fan_percentage(item, 0)

    assert sent_controls(mocked) == [{"power": "off"}]


@pytest.mark.parametrize(
    ("status", "preset"),
    [
        pytest.param({"mode": 5, "area_time": 4}, "area", id="adjusted"),
        pytest.param({"mode": 1}, "normal", id="plain"),
        pytest.param({"mode": 9}, None, id="unknown"),
        pytest.param({}, None, id="missing"),
    ],
)
async def test_fan_preset_attribute(
    mocked: MockedCloud,
    meiju: MeijuCloud,
    status: dict[str, Any],
    preset: str | None,
) -> None:
    """Test presets are recognised by their attribute alone."""
    item = FanField(
        key="fan",
        preset_modes={"normal": {"mode": 1}, "area": {"mode": 5, "area_time": 3}},
        preset_attribute="mode",
    )
    device = await refreshed_device(mocked, meiju, status)

    assert device.fan_preset_mode(item) == preset
