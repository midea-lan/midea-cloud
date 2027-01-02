# Copyright 2021 George Zhao and contributors
# SPDX-License-Identifier: MIT

"""Midea cloud vacuum engine tests."""

from typing import Any

import pytest

from mideacloud import MeijuCloud
from mideacloud.devices import VacuumActivity
from mideacloud.profiles import DeviceProfile, VacuumField

from .common import MockedCloud, refreshed_device, reply, sent_controls
from .const import MEIJU_CONTROL

pytestmark = pytest.mark.asyncio

VACUUM = VacuumField(
    key="vacuum",
    control="work_status",
    return_value="home",
    fan_speeds={
        "soft": {"fan_level": "soft"},
        "high": {"fan_level": "high"},
        "nested": {"fan_setting.level": "high"},
    },
    fan_speed_command={"work_status": "switch"},
    fan_speed_include_current=("fan_level", "water_level"),
)
BARE = VacuumField(key="bare")


@pytest.mark.parametrize(
    ("status", "activity"),
    [
        pytest.param("work", VacuumActivity.CLEANING, id="cleaning"),
        pytest.param("charging_on_dock", VacuumActivity.DOCKED, id="docked"),
        pytest.param("stop", VacuumActivity.IDLE, id="idle"),
        pytest.param("clean_pause", VacuumActivity.PAUSED, id="paused"),
        pytest.param("charge", VacuumActivity.RETURNING, id="returning"),
        pytest.param("error", VacuumActivity.ERROR, id="error"),
        pytest.param("relocate", None, id="no_activity"),
    ],
)
async def test_vacuum_activity(
    mocked: MockedCloud,
    meiju: MeijuCloud,
    status: str,
    activity: VacuumActivity | None,
) -> None:
    """Test a vacuum's work status and the activity it maps to."""
    device = await refreshed_device(mocked, meiju, {"work_status": status})

    assert device.vacuum_status(VACUUM) == status
    assert device.vacuum_activity(VACUUM) is activity


@pytest.mark.parametrize(
    ("status", "speed"),
    [
        pytest.param({"fan_level": "soft"}, "soft", id="flat"),
        pytest.param({"fan_setting": {"level": "high"}}, "nested", id="nested"),
        pytest.param({"fan_level": "turbo"}, None, id="unknown"),
    ],
)
async def test_vacuum_fan_speed(
    mocked: MockedCloud,
    meiju: MeijuCloud,
    status: dict[str, Any],
    speed: str | None,
) -> None:
    """Test a vacuum's fan speed, also from a nested value."""
    device = await refreshed_device(mocked, meiju, status)

    assert device.vacuum_fan_speed(VACUUM) == speed


async def test_vacuum_without_attributes(
    mocked: MockedCloud,
    meiju: MeijuCloud,
) -> None:
    """Test a vacuum without a control key or fan speeds."""
    device = await refreshed_device(mocked, meiju, {"work_status": "work"})

    assert device.vacuum_status(BARE) is None
    assert device.vacuum_activity(BARE) is None
    assert device.vacuum_fan_speed(BARE) is None


@pytest.mark.parametrize(
    ("method", "args", "control"),
    [
        pytest.param("async_vacuum_start", (), {"work_status": "work"}, id="start"),
        pytest.param("async_vacuum_stop", (), {"work_status": "stop"}, id="stop"),
        pytest.param("async_vacuum_pause", (), {"work_status": "pause"}, id="pause"),
        pytest.param(
            "async_vacuum_return_to_base",
            (),
            {"work_status": "home"},
            id="return",
        ),
        pytest.param(
            "async_set_vacuum_fan_speed",
            ("high",),
            {"work_status": "switch", "fan_level": "high", "water_level": "low"},
            id="fan_speed",
        ),
        pytest.param(
            "async_set_vacuum_fan_speed",
            ("nested",),
            {
                "work_status": "switch",
                "fan_setting": {"level": "high"},
                "fan_level": "soft",
                "water_level": "low",
            },
            id="nested_fan_speed",
        ),
    ],
)
async def test_vacuum_control(
    mocked: MockedCloud,
    meiju: MeijuCloud,
    method: str,
    args: tuple[Any, ...],
    control: dict[str, Any],
) -> None:
    """Test vacuum controls."""
    device = await refreshed_device(
        mocked,
        meiju,
        {"work_status": "stop", "fan_level": "soft", "water_level": "low"},
        DeviceProfile(vacuums=(VACUUM,)),
    )
    mocked.post(MEIJU_CONTROL, payload=reply())

    await getattr(device, method)(VACUUM, *args)

    assert sent_controls(mocked) == [control]


@pytest.mark.parametrize(
    ("method", "args"),
    [
        pytest.param("async_vacuum_start", (), id="start"),
        pytest.param("async_vacuum_return_to_base", (), id="return"),
        pytest.param("async_set_vacuum_fan_speed", ("high",), id="fan_speed"),
    ],
)
async def test_vacuum_control_unsupported(
    mocked: MockedCloud,
    meiju: MeijuCloud,
    method: str,
    args: tuple[Any, ...],
) -> None:
    """Test controls a vacuum does not describe send nothing."""
    device = await refreshed_device(mocked, meiju, {"work_status": "work"})

    await getattr(device, method)(BARE, *args)

    assert MEIJU_CONTROL not in mocked.requests
