# Copyright 2021 George Zhao and contributors
# SPDX-License-Identifier: MIT

"""Midea cloud humidifier engine tests."""

from typing import Any

import pytest

from mideacloud import MeijuCloud
from mideacloud.devices import HumidifierAction
from mideacloud.profiles import DeviceProfile, HumidifierField

from .common import MockedCloud, refreshed_device, reply, sent_controls
from .const import MEIJU_CONTROL

pytestmark = pytest.mark.asyncio

HUMIDIFIER = HumidifierField(
    key="humidifier",
    power="power",
    target_humidity="humidity",
    current_humidity="cur_humidity",
    modes={"manual": {"humidity_mode": "manual"}, "sleep": {"humidity_mode": "sleep"}},
)
DEHUMIDIFIER = HumidifierField(
    key="dehumidifier",
    device_class="dehumidifier",
    power="power",
    target_humidity="humidity",
    current_humidity="cur_humidity",
)
BARE = HumidifierField(key="bare")


@pytest.mark.parametrize(
    ("item", "status", "action"),
    [
        pytest.param(
            HUMIDIFIER,
            {"power": "on", "humidity": 60, "cur_humidity": "40"},
            HumidifierAction.HUMIDIFYING,
            id="humidifying",
        ),
        pytest.param(
            HUMIDIFIER,
            {"power": "on", "humidity": 40, "cur_humidity": 60},
            HumidifierAction.IDLE,
            id="humid_enough",
        ),
        pytest.param(
            DEHUMIDIFIER,
            {"power": "on", "humidity": 40, "cur_humidity": 60},
            HumidifierAction.DRYING,
            id="drying",
        ),
        pytest.param(
            DEHUMIDIFIER,
            {"power": "on", "humidity": 60, "cur_humidity": 40},
            HumidifierAction.IDLE,
            id="dry_enough",
        ),
        pytest.param(
            HUMIDIFIER,
            {"power": "on", "humidity": 60, "cur_humidity": "invalid"},
            HumidifierAction.IDLE,
            id="unknown_humidity",
        ),
        pytest.param(
            HUMIDIFIER,
            {"power": "off", "humidity": 60, "cur_humidity": 40},
            HumidifierAction.OFF,
            id="off",
        ),
        pytest.param(BARE, {"power": "on"}, HumidifierAction.OFF, id="no_power"),
    ],
)
async def test_humidifier_action(
    mocked: MockedCloud,
    meiju: MeijuCloud,
    item: HumidifierField,
    status: dict[str, Any],
    action: HumidifierAction,
) -> None:
    """Test what a humidifier is doing follows its type and the humidity."""
    device = await refreshed_device(mocked, meiju, status)

    assert device.humidifier_action(item) is action


async def test_humidifier_state(mocked: MockedCloud, meiju: MeijuCloud) -> None:
    """Test a humidifier's power, humidity and mode."""
    device = await refreshed_device(
        mocked,
        meiju,
        {"power": "on", "humidity": "55", "cur_humidity": 48, "humidity_mode": "sleep"},
    )

    assert device.humidifier_is_on(HUMIDIFIER) is True
    assert device.humidifier_target_humidity(HUMIDIFIER) == 55
    assert device.humidifier_current_humidity(HUMIDIFIER) == 48
    assert device.humidifier_mode(HUMIDIFIER) == "sleep"
    assert device.humidifier_is_on(BARE) is None
    assert device.humidifier_target_humidity(BARE) is None
    assert device.humidifier_current_humidity(BARE) is None
    assert device.humidifier_mode(BARE) is None


@pytest.mark.parametrize(
    ("method", "args", "control"),
    [
        pytest.param("async_humidifier_turn_on", (), {"power": "on"}, id="turn_on"),
        pytest.param("async_humidifier_turn_off", (), {"power": "off"}, id="turn_off"),
        pytest.param(
            "async_set_humidifier_humidity",
            (45,),
            {"humidity": 45},
            id="humidity",
        ),
        pytest.param(
            "async_set_humidifier_mode",
            ("sleep",),
            {"humidity_mode": "sleep"},
            id="mode",
        ),
    ],
)
async def test_humidifier_control(
    mocked: MockedCloud,
    meiju: MeijuCloud,
    method: str,
    args: tuple[Any, ...],
    control: dict[str, Any],
) -> None:
    """Test humidifier controls."""
    device = await refreshed_device(
        mocked,
        meiju,
        {"power": "off"},
        DeviceProfile(humidifiers=(HUMIDIFIER,)),
    )
    mocked.post(MEIJU_CONTROL, payload=reply())

    await getattr(device, method)(HUMIDIFIER, *args)

    assert sent_controls(mocked) == [control]


@pytest.mark.parametrize(
    ("method", "args"),
    [
        pytest.param("async_humidifier_turn_on", (), id="turn_on"),
        pytest.param("async_humidifier_turn_off", (), id="turn_off"),
        pytest.param("async_set_humidifier_humidity", (45,), id="humidity"),
        pytest.param("async_set_humidifier_mode", ("sleep",), id="mode"),
    ],
)
async def test_humidifier_control_unsupported(
    mocked: MockedCloud,
    meiju: MeijuCloud,
    method: str,
    args: tuple[Any, ...],
) -> None:
    """Test controls a humidifier does not describe send nothing."""
    device = await refreshed_device(mocked, meiju, {"power": "on"})

    await getattr(device, method)(BARE, *args)

    assert MEIJU_CONTROL not in mocked.requests
