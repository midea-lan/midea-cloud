# Copyright 2021 George Zhao and contributors
# SPDX-License-Identifier: MIT

"""Midea cloud 0x21 gateway nodes: central air conditioners and switch panels."""

import re
from collections.abc import Mapping
from typing import Any

from mideacloud.cloud import MeijuCloud
from mideacloud.exceptions import MideaCloudConnectionError
from mideacloud.models import MideaCloudAppliance
from mideacloud.profiles.model import ClimateField, DeviceProfile

from .base import ClimateAction, MideaCloudDevice, as_float

_NODE_KEYS = ("nodeid", "masterId", "modelid", "idType")
_ENDPOINT_SWITCH = re.compile(r"endpoint_(\d+)_OnOff")
_ON = "1"
_COOL_SETPOINT = "cool_temp_set"
_HEAT_SETPOINT = "heat_temp_set"
_COOLING_TEMP = "cooling_temp"
_HEATING_TEMP = "heating_temp"
_EXTFLAG = "extflag"
_ELECTRIC_HEAT_FLAG = 2
_SWING_FLAG = 4
# The setpoints a temperature change writes in each mode.
_SETPOINTS = {
    "cool": (_COOLING_TEMP,),
    "heat": (_COOLING_TEMP, _HEATING_TEMP),
    "auto": (_COOLING_TEMP, _HEATING_TEMP),
}
_MODE_ACTIONS = {"cool": ClimateAction.COOLING, "heat": ClimateAction.HEATING}


def _number(value: object) -> object:
    number = as_float(value)
    if number is None:
        return value
    return int(number) if number.is_integer() else number


def _flatten(attributes: Mapping[str, Any]) -> dict[str, Any]:
    status = {key: attributes[key] for key in _NODE_KEYS if key in attributes}
    state = attributes.get("state") or {}
    condition = dict(state.get("condition_attribute") or {})
    status.update(
        {
            key: _number(value) if "temp" in key else value
            for key, value in condition.items()
        },
    )
    if "is_swing" in condition or "is_elec_heat" in condition:
        flags = _SWING_FLAG * (condition.get("is_swing") == _ON) + (
            _ELECTRIC_HEAT_FLAG * (condition.get("is_elec_heat") == _ON)
        )
        status[_EXTFLAG] = str(flags)
    for endpoint in attributes.get("endlist") or []:
        number = endpoint.get("endpoint", 1)
        if "name" in endpoint:
            status[f"endpoint_{number}_name"] = endpoint["name"]
        for key, value in (endpoint.get("event") or {}).items():
            status[f"endpoint_{number}_{key}"] = value
    return status


class MideaGatewayNodeDevice(MideaCloudDevice):
    """A 0x21 node behind a Meiju gateway, which has no Lua codec.

    Its state comes from the aggregator. A central air conditioner takes its
    whole state with every control; a switch panel switches one endpoint.
    """

    def __init__(
        self,
        cloud: MeijuCloud,
        appliance: MideaCloudAppliance,
        profile: DeviceProfile | None = None,
    ) -> None:
        """Initialize the gateway node."""
        super().__init__(cloud, appliance, profile)
        self._meiju = cloud

    async def async_refresh(self) -> None:
        """Read the node's state from the aggregator."""
        attributes = await self._meiju.get_gateway_node_status(self.appliance)
        self._merge_status(_flatten(attributes))

    def _accepts(self, key: str) -> bool:  # noqa: ARG002
        # Controls go to the gateway, not through the reported Lua status.
        return True

    async def _async_send(self, wire: dict[str, Any]) -> None:
        if any(self._attributes.get(key) is None for key in _NODE_KEYS):
            raise MideaCloudConnectionError(
                f"Gateway node {self.appliance.appliance_code} not reported yet",
            )
        node = {key: self._attributes[key] for key in _NODE_KEYS}
        switched = False
        for key, value in wire.items():
            if match := _ENDPOINT_SWITCH.fullmatch(key):
                on = str(value) == _ON
                await self._meiju.send_switch_control(node, int(match[1]), on=on)
                switched = True
        if "endpoint" in wire:
            on = str(wire.get("run_mode")) == _ON
            await self._meiju.send_switch_control(node, int(wire["endpoint"]), on=on)
        elif not switched:
            await self._meiju.send_central_ac_control(
                self.appliance,
                node,
                self._central_ac_state() | wire,
            )
            # The node reports the setpoints under other names than it takes them.
            for setpoint, reported in (
                (_COOLING_TEMP, _COOL_SETPOINT),
                (_HEATING_TEMP, _HEAT_SETPOINT),
            ):
                if setpoint in wire:
                    self._attributes[reported] = _number(wire[setpoint])

    def _central_ac_state(self) -> dict[str, Any]:
        return {
            "run_mode": self.get_value("run_mode"),
            _COOLING_TEMP: str(self.get_value(_COOL_SETPOINT) or 26.0),
            _HEATING_TEMP: str(self.get_value(_HEAT_SETPOINT) or 20.0),
            "fan_speed": self.get_value("fan_speed"),
            _EXTFLAG: self.get_value(_EXTFLAG) or "0",
        }

    def _setpoint(self, key: str) -> float | None:
        value = as_float(self.get_value(key))
        return value if value is not None and value > 0 else None

    def climate_target_temperature(self, item: ClimateField) -> float | None:
        """Return the cooling or heating setpoint of the current mode."""
        mode = self.climate_hvac_mode(item)
        cool, heat = self._setpoint(_COOL_SETPOINT), self._setpoint(_HEAT_SETPOINT)
        if mode == "cool":
            return cool
        if mode == "heat":
            return heat if heat is not None else cool
        if mode == "auto":
            return cool if cool is not None else heat
        return None

    async def async_set_climate_temperature(
        self,
        item: ClimateField,
        temperature: float,
        hvac_mode: str | None = None,
    ) -> None:
        """Set the setpoints of the current or given mode."""
        mode = hvac_mode or self.climate_hvac_mode(item)
        control: dict[str, Any] = dict(
            item.hvac_modes.get(hvac_mode, {}) if hvac_mode is not None else {},
        )
        control.update(dict.fromkeys(_SETPOINTS.get(mode, ()), str(temperature)))
        if control:
            await self._async_set_climate_control(item, control, hvac_mode)

    def climate_action(self, item: ClimateField) -> ClimateAction:
        """Return the action of the current mode; the node reports no running state."""
        mode = self.climate_hvac_mode(item)
        return _MODE_ACTIONS.get(mode) or super().climate_action(item)
