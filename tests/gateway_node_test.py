# Copyright 2021 George Zhao and contributors
# SPDX-License-Identifier: MIT

"""Midea cloud 0x21 gateway node tests."""

import json
from dataclasses import replace
from typing import Any
from unittest.mock import ANY

import pytest
from Crypto.Cipher import AES
from Crypto.Util.Padding import unpad

from mideacloud import MeijuCloud, MideaCloudConnectionError, MSmartHomeCloud
from mideacloud.devices import ClimateAction, MideaGatewayNodeDevice, get_cloud_device
from mideacloud.profiles import ClimateField

from .common import MockedCloud, mock_meiju_login, reply, request_bodies
from .const import APPLIANCE, MEIJU_API, TEST_SESSION_KEY

pytestmark = pytest.mark.asyncio

GATEWAY = "987654"
NODE_ID = "1234567890AB"
HOME_ID = "7"
AGGREGATOR = MEIJU_API + "/api/v1/aggregator/appliances"
TRANSPORT = MEIJU_API + "/v1/gateway/transport/send"
PANEL = MEIJU_API + f"/v1/appliance/operation/controlPanelFour/{GATEWAY}"
CENTRAL_AC = replace(APPLIANCE, appliance_type=0x21, model_number="0", home_id=HOME_ID)
NODE = {"nodeid": NODE_ID, "masterId": GATEWAY, "modelid": "model", "idType": "3"}
CONDITION = {
    "run_mode": "2",
    "room_temp": "25.5",
    "cool_temp_set": "24",
    "heat_temp_set": "20",
    "fan_speed": "3",
    "is_swing": "1",
    "is_elec_heat": "0",
    "is_lock_heat": "0",
}
FULL_STATE = {
    "run_mode": "2",
    "cooling_temp": "24",
    "heating_temp": "20",
    "fan_speed": "3",
    "extflag": "4",
}


def aggregator_reply(attributes: dict[str, Any]) -> dict[str, Any]:
    """Return an aggregator reply carrying a 0x21 node."""
    return reply(
        {
            "appliances": [
                {"id": "1", "type": "0xAC"},
                {"id": "2", "type": "0x21", "extraData": {"attr": attributes}},
            ],
        },
    )


async def refreshed_node(
    mocked: MockedCloud,
    meiju: MeijuCloud,
    condition: dict[str, Any] | None = None,
    model_number: str = "0",
    endlist: list[dict[str, Any]] | None = None,
) -> MideaGatewayNodeDevice:
    """Return a gateway node whose first refresh reported a state."""
    mock_meiju_login(mocked)
    device = get_cloud_device(meiju, replace(CENTRAL_AC, model_number=model_number))
    assert isinstance(device, MideaGatewayNodeDevice)
    attributes = NODE | {
        "state": {"condition_attribute": CONDITION | (condition or {})},
        "endlist": endlist or [],
    }
    mocked.post(AGGREGATOR, payload=aggregator_reply(attributes))
    await device.async_refresh()
    return device


def sent_events(mocked: MockedCloud) -> list[dict[str, Any]]:
    """Return the decrypted central AC orders sent to the gateway."""
    return [
        json.loads(
            unpad(
                AES.new(TEST_SESSION_KEY, AES.MODE_ECB).decrypt(
                    bytes.fromhex(body["order"]),
                ),
                16,
            ),
        )
        for body in request_bodies(mocked, TRANSPORT)
    ]


def thermostat(device: MideaGatewayNodeDevice) -> ClimateField:
    """Return the central AC's thermostat."""
    return device.profile.climates[0]


async def test_get_cloud_device(
    meiju: MeijuCloud,
    msmarthome: MSmartHomeCloud,
) -> None:
    """Test gateway nodes are only reachable through the Meiju cloud."""
    device = get_cloud_device(meiju, CENTRAL_AC)

    assert isinstance(device, MideaGatewayNodeDevice)
    assert [climate.key for climate in device.profile.climates] == ["thermostat"]
    assert get_cloud_device(msmarthome, CENTRAL_AC) is None


async def test_refresh(mocked: MockedCloud, meiju: MeijuCloud) -> None:
    """Test the aggregator state is flattened into the attributes."""
    device = await refreshed_node(
        mocked,
        meiju,
        {"is_elec_heat": "1", "outdoor_temp": "--"},
        endlist=[
            {"endpoint": 2, "name": "Kitchen", "event": {"OnOff": "1"}},
            {"endpoint": 3, "event": {"OnOff": "0"}},
        ],
    )

    assert device.attributes == NODE | CONDITION | {
        "room_temp": 25.5,
        "cool_temp_set": 24,
        "heat_temp_set": 20,
        "is_elec_heat": "1",
        "outdoor_temp": "--",
        "extflag": "6",
        "endpoint_2_name": "Kitchen",
        "endpoint_2_OnOff": "1",
        "endpoint_3_OnOff": "0",
    }
    assert request_bodies(mocked, AGGREGATOR) == [
        {
            "entities": ["endlist", "tips"],
            "appliances": [{"id": str(APPLIANCE.appliance_code), "type": "0x21"}],
            "reqId": ANY,
            "stamp": ANY,
        },
    ]


@pytest.mark.parametrize(
    "appliances",
    [
        pytest.param([], id="no_appliance"),
        pytest.param([{"id": "2", "type": "0x21"}], id="no_extra_data"),
    ],
)
async def test_refresh_without_node(
    mocked: MockedCloud,
    meiju: MeijuCloud,
    appliances: list[dict[str, Any]],
) -> None:
    """Test a reply without the node's attributes reports nothing."""
    mock_meiju_login(mocked)
    device = get_cloud_device(meiju, CENTRAL_AC)
    assert device is not None
    mocked.post(AGGREGATOR, payload=reply({"appliances": appliances}))

    await device.async_refresh()

    assert device.attributes == {}


async def test_refresh_invalid_reply(mocked: MockedCloud, meiju: MeijuCloud) -> None:
    """Test a malformed aggregator reply is a connection error."""
    mock_meiju_login(mocked)
    device = get_cloud_device(meiju, CENTRAL_AC)
    assert device is not None
    mocked.post(AGGREGATOR, payload=reply({"appliances": [{"id": "2"}]}))

    with pytest.raises(MideaCloudConnectionError, match="Invalid appliance list"):
        await device.async_refresh()


@pytest.mark.parametrize(
    ("condition", "mode", "target"),
    [
        pytest.param({}, "cool", 24, id="cool"),
        pytest.param({"run_mode": "3"}, "heat", 20, id="heat"),
        pytest.param(
            {"run_mode": "3", "heat_temp_set": "0"},
            "heat",
            24,
            id="heat_without_setpoint",
        ),
        pytest.param({"run_mode": "4"}, "auto", 24, id="auto"),
        pytest.param(
            {"run_mode": "4", "cool_temp_set": "0"},
            "auto",
            20,
            id="auto_without_cooling_setpoint",
        ),
        pytest.param({"run_mode": "1"}, "fan_only", None, id="fan_only"),
    ],
)
async def test_target_temperature(
    mocked: MockedCloud,
    meiju: MeijuCloud,
    condition: dict[str, str],
    mode: str,
    target: float | None,
) -> None:
    """Test the target is the setpoint of the current mode."""
    device = await refreshed_node(mocked, meiju, condition)

    assert device.climate_hvac_mode(thermostat(device)) == mode
    assert device.climate_target_temperature(thermostat(device)) == target


@pytest.mark.parametrize(
    ("condition", "hvac_mode", "event", "cooling", "heating"),
    [
        pytest.param(
            {},
            None,
            {"cooling_temp": "22.5"},
            22.5,
            20,
            id="cool",
        ),
        pytest.param(
            {"run_mode": "3"},
            None,
            {"run_mode": "3", "cooling_temp": "22.5", "heating_temp": "22.5"},
            22.5,
            22.5,
            id="heat",
        ),
        pytest.param(
            {"run_mode": "4"},
            None,
            {"run_mode": "4", "cooling_temp": "22.5", "heating_temp": "22.5"},
            22.5,
            22.5,
            id="auto",
        ),
        pytest.param(
            {},
            "heat",
            {"run_mode": "3", "cooling_temp": "22.5", "heating_temp": "22.5"},
            22.5,
            22.5,
            id="with_hvac_mode",
        ),
    ],
)
async def test_set_temperature(
    mocked: MockedCloud,
    meiju: MeijuCloud,
    condition: dict[str, str],
    hvac_mode: str | None,
    event: dict[str, str],
    cooling: float,
    heating: float,
) -> None:
    """Test a temperature change writes the setpoints of the mode with the state."""
    device = await refreshed_node(mocked, meiju, condition)
    mocked.post(TRANSPORT, payload=reply())

    await device.async_set_climate_temperature(thermostat(device), 22.5, hvac_mode)

    assert [
        order["command"]["acattri_ctrl"]["event"] for order in sent_events(mocked)
    ] == [
        FULL_STATE | event,
    ]
    assert device.get_value("cool_temp_set") == cooling
    assert device.get_value("heat_temp_set") == heating


async def test_set_temperature_without_setpoint(
    mocked: MockedCloud,
    meiju: MeijuCloud,
) -> None:
    """Test modes without a setpoint send nothing."""
    device = await refreshed_node(mocked, meiju, {"run_mode": "1"})

    await device.async_set_climate_temperature(thermostat(device), 22.5)

    assert sent_events(mocked) == []


async def test_central_ac_order(mocked: MockedCloud, meiju: MeijuCloud) -> None:
    """Test the order addresses the node through its gateway and home."""
    device = await refreshed_node(mocked, meiju)
    mocked.post(TRANSPORT, payload=reply())

    await device.async_set_climate_preset_mode(thermostat(device), "electric_heat")

    (body,) = request_bodies(mocked, TRANSPORT)
    assert body["applianceCode"] == GATEWAY
    assert body["homegroupId"] == HOME_ID
    (order,) = sent_events(mocked)
    assert order.pop("msgId")
    assert order == {
        "applianceCode": GATEWAY,
        "modelId": "model",
        "topic": "/subdevice/multicontrol",
        "command": {
            "nodeid": NODE_ID,
            "acattri_ctrl": {
                "nodeid": NODE_ID,
                "modelid": "model",
                "type": 3,
                "aclist_data": "AB",
                "event": FULL_STATE | {"extflag": "2"},
            },
        },
    }


async def test_turn_off_and_on(mocked: MockedCloud, meiju: MeijuCloud) -> None:
    """Test power goes through the HVAC modes and restores the last mode."""
    device = await refreshed_node(mocked, meiju, {"run_mode": "3"})
    mocked.post(TRANSPORT, payload=reply(), repeat=2)
    item = thermostat(device)

    await device.async_climate_turn_off(item)
    assert device.climate_hvac_mode(item) == "off"
    await device.async_climate_turn_on(item)

    assert [
        order["command"]["acattri_ctrl"]["event"]["run_mode"]
        for order in sent_events(mocked)
    ] == ["0", "3"]
    assert device.climate_hvac_mode(item) == "heat"


@pytest.mark.parametrize(
    ("run_mode", "action"),
    [
        pytest.param("0", ClimateAction.OFF, id="off"),
        pytest.param("1", ClimateAction.FAN, id="fan_only"),
        pytest.param("2", ClimateAction.COOLING, id="cool"),
        pytest.param("3", ClimateAction.HEATING, id="heat"),
        pytest.param("4", ClimateAction.COOLING, id="auto"),
        pytest.param("5", ClimateAction.DRYING, id="dry"),
    ],
)
async def test_climate_action(
    mocked: MockedCloud,
    meiju: MeijuCloud,
    run_mode: str,
    action: ClimateAction,
) -> None:
    """Test the action follows the mode; the node reports no running state."""
    device = await refreshed_node(mocked, meiju, {"run_mode": run_mode})

    assert device.climate_action(thermostat(device)) is action


async def test_lock_switch(mocked: MockedCloud, meiju: MeijuCloud) -> None:
    """Test a central AC switch goes with the node's state."""
    device = await refreshed_node(mocked, meiju)
    mocked.post(TRANSPORT, payload=reply())
    (lock,) = (item for item in device.profile.switches if item.key == "is_lock_heat")

    await device.async_set_switch(lock, on=True)

    assert [
        order["command"]["acattri_ctrl"]["event"] for order in sent_events(mocked)
    ] == [
        FULL_STATE | {"is_lock_heat": "1"},
    ]
    assert device.switch_is_on(lock)


@pytest.mark.parametrize(("on", "attribute"), [(True, 1), (False, 0)])
async def test_panel_switch(
    mocked: MockedCloud,
    meiju: MeijuCloud,
    *,
    on: bool,
    attribute: int,
) -> None:
    """Test a switch panel switches one endpoint."""
    device = await refreshed_node(
        mocked,
        meiju,
        model_number="76",
        endlist=[
            {"endpoint": 2, "name": "Kitchen", "event": {"OnOff": str(1 - attribute)}}
        ],
    )
    mocked.post(PANEL, payload=reply())
    (switch,) = (
        item for item in device.profile.switches if item.key == "endpoint_2_OnOff"
    )

    await device.async_set_switch(switch, on=on)

    (request,) = mocked.requests[PANEL]
    assert request.method == "PUT"
    assert request.body == {
        "msgId": ANY,
        "reqId": ANY,
        "stamp": ANY,
        "deviceControlList": [{"endPoint": 2, "attribute": attribute}],
        "deviceId": GATEWAY,
        "nodeId": NODE_ID,
    }
    assert device.switch_is_on(switch) is on
    assert sent_events(mocked) == []


async def test_panel_button(mocked: MockedCloud, meiju: MeijuCloud) -> None:
    """Test a button panel press switches its endpoint on."""
    device = await refreshed_node(mocked, meiju, model_number="78")
    mocked.post(PANEL, payload=reply())

    await device.async_press(device.profile.buttons[2])

    (request,) = mocked.requests[PANEL]
    assert request.body["deviceControlList"] == [{"endPoint": 3, "attribute": 1}]
    assert sent_events(mocked) == []


async def test_control_before_refresh(meiju: MeijuCloud) -> None:
    """Test a control fails until the node was reported."""
    device = get_cloud_device(meiju, CENTRAL_AC)
    assert isinstance(device, MideaGatewayNodeDevice)

    with pytest.raises(MideaCloudConnectionError, match="not reported yet"):
        await device.async_set_climate_hvac_mode(thermostat(device), "cool")
