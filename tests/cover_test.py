# Copyright 2021 George Zhao and contributors
# SPDX-License-Identifier: MIT

"""Midea cloud cover engine tests."""

from typing import Any

import pytest

from mideacloud import MeijuCloud
from mideacloud.profiles import CoverField, DeviceProfile

from .common import MockedCloud, refreshed_device, reply, sent_controls
from .const import MEIJU_CONTROL

pytestmark = pytest.mark.asyncio

RACK = CoverField(
    key="updown",
    open_value="up",
    close_value="down",
    stop_value="pause",
)
BLIND = CoverField(key="motion", position="height")


@pytest.mark.parametrize(
    ("item", "status", "position", "closed", "opening", "closing"),
    [
        pytest.param(
            BLIND,
            {"motion": "open", "height": "40"},
            40,
            False,
            True,
            False,
            id="opening",
        ),
        pytest.param(
            BLIND,
            {"motion": "close", "height": 0},
            0,
            True,
            False,
            True,
            id="closing",
        ),
        pytest.param(
            BLIND,
            {"motion": "stop", "height": "invalid"},
            None,
            False,
            False,
            False,
            id="unknown_position",
        ),
        pytest.param(
            RACK, {"updown": "pause"}, None, False, False, False, id="stopped"
        ),
        pytest.param(RACK, {"updown": "up"}, None, None, True, False, id="moving"),
        pytest.param(RACK, {}, None, None, False, False, id="missing"),
    ],
)
async def test_cover_state(
    mocked: MockedCloud,
    meiju: MeijuCloud,
    item: CoverField,
    status: dict[str, Any],
    position: int | None,
    closed: bool | None,
    opening: bool,
    closing: bool,
) -> None:
    """Test a cover's position and motion."""
    device = await refreshed_device(mocked, meiju, {"power": "on", **status})

    assert device.cover_position(item) == position
    assert device.cover_is_closed(item) is closed
    assert device.cover_is_opening(item) is opening
    assert device.cover_is_closing(item) is closing


@pytest.mark.parametrize(
    ("item", "method", "args", "control"),
    [
        pytest.param(RACK, "async_open_cover", (), {"updown": "up"}, id="open"),
        pytest.param(RACK, "async_close_cover", (), {"updown": "down"}, id="close"),
        pytest.param(RACK, "async_stop_cover", (), {"updown": "pause"}, id="stop"),
        pytest.param(
            BLIND,
            "async_set_cover_position",
            (50,),
            {"height": 50},
            id="position",
        ),
    ],
)
async def test_cover_control(
    mocked: MockedCloud,
    meiju: MeijuCloud,
    item: CoverField,
    method: str,
    args: tuple[Any, ...],
    control: dict[str, Any],
) -> None:
    """Test cover controls."""
    device = await refreshed_device(
        mocked,
        meiju,
        {"power": "on"},
        DeviceProfile(covers=(RACK, BLIND)),
    )
    mocked.post(MEIJU_CONTROL, payload=reply())

    await getattr(device, method)(item, *args)

    assert sent_controls(mocked) == [control]


async def test_cover_position_unsupported(
    mocked: MockedCloud,
    meiju: MeijuCloud,
) -> None:
    """Test a cover without a position attribute sends no position."""
    device = await refreshed_device(mocked, meiju, {"updown": "up"})

    await device.async_set_cover_position(RACK, 50)

    assert MEIJU_CONTROL not in mocked.requests
