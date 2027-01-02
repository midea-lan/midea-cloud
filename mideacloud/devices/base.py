# Copyright 2021 George Zhao and contributors
# SPDX-License-Identifier: MIT

"""Midea cloud device base."""

import asyncio
import copy
import logging
from collections.abc import Mapping
from enum import StrEnum
from typing import Any

from mideacloud.cloud import MideaCloud
from mideacloud.exceptions import MideaCloudLuaAnalysisError
from mideacloud.models import MideaCloudAppliance
from mideacloud.profiles.model import (
    BinarySensorField,
    ButtonField,
    Calculation,
    ClimateField,
    Command,
    CoverField,
    DeviceProfile,
    EqualCondition,
    FanField,
    Field,
    HumidifierField,
    LightField,
    LockField,
    NotCondition,
    NumberField,
    SelectField,
    SensorField,
    SwitchField,
    VacuumField,
    WaterHeaterField,
    speed_commands,
)

_LOGGER = logging.getLogger(__name__)

_ON_VALUES = frozenset({"on", "yes", "true"})
_OFF_VALUES = frozenset({"off", "no", "false", "invalid", "unknown"})


def as_bool(value: object) -> bool | None:
    """Return the on/off state of a status value, if it has one."""
    if isinstance(value, str):
        normalized = value.lower()
        if normalized in _ON_VALUES:
            return True
        if normalized in _OFF_VALUES:
            return False
        value = as_float(normalized)
    if isinstance(value, int | float):
        return bool(value)
    return None


def as_float(value: object) -> float | None:
    """Return a status value as a float, if it is a number."""
    if not isinstance(value, str | int | float):
        return None
    try:
        return float(value)
    except ValueError:
        return None


def values_match(value: object, expected: object) -> bool:
    """Compare a status value with an expected value across wire formats."""
    if value == expected:
        return True
    value_float, expected_float = as_float(value), as_float(expected)
    if value_float is not None and expected_float is not None:
        return value_float == expected_float
    value_bool, expected_bool = as_bool(value), as_bool(expected)
    if value_bool is not None and expected_bool is not None:
        return value_bool == expected_bool
    return str(value) == str(expected)


def coerce_calculation_input(value: object) -> object:
    """Return a status value as the number a calculation expects, if it is one."""
    if isinstance(value, str):
        try:
            return float(value) if "." in value else int(value)
        except ValueError:
            return value
    return value


def _nested_get(attributes: Mapping[str, Any], path: list[str]) -> object:
    value: object = attributes
    for part in path:
        if not isinstance(value, Mapping) or part not in value:
            return _MISSING
        value = value[part]
    return value


def _nested_set(attributes: dict[str, Any], path: list[str], value: object) -> None:
    target = attributes
    for part in path[:-1]:
        child = target.get(part)
        if not isinstance(child, dict):
            child = target[part] = {}
        target = child
    target[path[-1]] = value


def _deep_update(target: dict[str, Any], source: Mapping[str, Any]) -> None:
    for key, value in source.items():
        current = target.get(key)
        if isinstance(value, Mapping) and isinstance(current, dict):
            _deep_update(current, value)
        else:
            target[key] = copy.deepcopy(value)


_MISSING = object()
_INVALID_SENSOR_VALUES = frozenset({"invalid", "none", "null", ""})
_BINARY_ON_VALUES = (1, "1", "on", "true", "yes")
_UNKNOWN_VALUES = frozenset({"invalid", "unknown"})
_YES_NO = frozenset({"yes", "no"})
_ON_OFF = frozenset({"on", "off"})
_FAHRENHEIT = 1
_ENUM = "enum"
_HEX_ZERO = "ff"
_RUNNING_VALUES = (1, "1", True, "on", "true")
_DIRECTION_COOLING = (1, "1")
_DIRECTION_HEATING = (2, "2")
_AUTO_HYSTERESIS = 0.5
_MODE_OFF = "off"
_MODE_HEAT = "heat"
_MODE_COOL = "cool"
_MODE_AUTO = "auto"
_MODE_DRY = "dry"
_MODE_FAN_ONLY = "fan_only"
_PRESET_NONE = "none"
_BRIGHTNESS_RANGE = (0, 255)


class ClimateAction(StrEnum):
    """What a thermostat's equipment is currently doing."""

    OFF = "off"
    HEATING = "heating"
    COOLING = "cooling"
    DRYING = "drying"
    FAN = "fan"
    IDLE = "idle"


class HumidifierAction(StrEnum):
    """What a humidifier is currently doing."""

    OFF = "off"
    HUMIDIFYING = "humidifying"
    DRYING = "drying"
    IDLE = "idle"


class VacuumActivity(StrEnum):
    """What a robot vacuum is currently doing."""

    CLEANING = "cleaning"
    DOCKED = "docked"
    ERROR = "error"
    IDLE = "idle"
    PAUSED = "paused"
    RETURNING = "returning"


# Work statuses of the B8 Lua codecs with a clear activity.
_VACUUM_ACTIVITIES = {
    "work": VacuumActivity.CLEANING,
    "auto_clean": VacuumActivity.CLEANING,
    "charging_on_dock": VacuumActivity.DOCKED,
    "charging_with_wire": VacuumActivity.DOCKED,
    "charge_finish": VacuumActivity.DOCKED,
    "on_base": VacuumActivity.DOCKED,
    "sleep_in_station": VacuumActivity.DOCKED,
    "stop": VacuumActivity.IDLE,
    "sleep": VacuumActivity.IDLE,
    "pause": VacuumActivity.PAUSED,
    "clean_pause": VacuumActivity.PAUSED,
    "charge_pause": VacuumActivity.PAUSED,
    "charge": VacuumActivity.RETURNING,
    "charging": VacuumActivity.RETURNING,
    "error": VacuumActivity.ERROR,
}
_DEHUMIDIFIER = "dehumidifier"
_MODE_ACTIONS = {
    _MODE_OFF: ClimateAction.OFF,
    _MODE_FAN_ONLY: ClimateAction.FAN,
    _MODE_DRY: ClimateAction.DRYING,
}
_MODE_DIRECTIONS = {
    _MODE_HEAT: ClimateAction.HEATING,
    _MODE_COOL: ClimateAction.COOLING,
}


class MideaCloudDevice:
    """An appliance read and controlled through the cloud Lua codec."""

    default_profile = DeviceProfile()

    def __init__(
        self,
        cloud: MideaCloud,
        appliance: MideaCloudAppliance,
        profile: DeviceProfile | None = None,
    ) -> None:
        """Initialize the device."""
        self._cloud = cloud
        self.appliance = appliance
        self.profile = profile or self.default_profile
        self._attributes: dict[str, Any] = {}
        self._reported_fields: set[str] = set()
        self._unsupported_queries: set[int] = set()
        self._set_lock = asyncio.Lock()
        self._last_options: dict[str, str] = {}
        self._last_hvac_modes: dict[str, str] = {}
        self._active_hvac_modes: dict[str, str] = {}

    @property
    def attributes(self) -> dict[str, Any]:
        """Return a copy of the last known status."""
        return dict(self._attributes)

    def get_value(self, key: str) -> Any:  # noqa: ANN401
        """Return a status value; a dotted key may name a nested value."""
        exact = self._attributes.get(key)
        if exact is not None or "." not in key:
            return exact
        path = key.split(".")
        nested = _nested_get(self._attributes, path)
        if nested is not _MISSING:
            return nested
        return self._attributes.get("_".join(path))

    async def async_refresh(self) -> None:
        """Run every status query and merge the replies."""
        for index, query in enumerate(self.profile.queries):
            if index in self._unsupported_queries:
                continue
            try:
                status = await self._cloud.get_device_status(
                    self.appliance,
                    dict(query),
                )
            except MideaCloudLuaAnalysisError:
                # The appliance's Lua codec cannot decode this query; it never will.
                _LOGGER.debug(
                    "Appliance %s does not support query %s",
                    self.appliance.appliance_code,
                    query,
                )
                self._unsupported_queries.add(index)
                continue
            self._merge_status(status)

    def _merge_status(self, status: Mapping[str, Any]) -> None:
        for key, value in self.profile.default_values.items():
            if self._attributes.get(key) is None:
                self._attributes[key] = value
        calculated = {calculation.output for calculation in self.profile.calculate}
        for key, value in status.items():
            # Keep a derived value the appliance does not report itself.
            if value is None and key in calculated:
                continue
            self._attributes[key] = value
        self._reported_fields.update(status)
        for calculation in self.profile.calculate:
            values = {key: self._attributes.get(key) for key in calculation.inputs}
            if any(value is None for value in values.values()):
                continue
            if (result := _compute(calculation, values)) is not _MISSING:
                self._attributes[calculation.output] = result

    async def async_set(self, control: Mapping[str, Any]) -> None:
        """Send a control and store what was sent."""
        # Each send carries a snapshot of the stored values; overlapping sends
        # would otherwise revert each other's changes.
        async with self._set_lock:
            await self._async_set(control)

    async def _async_set(self, control: Mapping[str, Any]) -> None:
        defaults = self.profile.default_values
        centralized = {
            key: defaults.get(key)
            if (value := self._attributes.get(key)) is None
            else value
            for key in self.profile.centralized
        }
        outgoing = dict(control)
        for calculation in self.profile.calculate_set:
            if not outgoing.keys() & set(calculation.inputs):
                continue
            values = {
                key: outgoing.get(key, centralized.get(key))
                for key in calculation.inputs
            }
            if (result := _compute(calculation, values)) is not _MISSING:
                outgoing[calculation.output] = result
        local = {key: value for key, value in outgoing.items() if key in defaults}
        changes = {
            key: value
            for key, value in outgoing.items()
            if key not in defaults and self._accepts(key)
        }
        # Centralized values, local-only ones included, ride along with every send.
        requested = {key: local[key] for key in centralized.keys() & local.keys()}
        wire = self._to_wire(centralized | requested | changes if changes else {})
        if wire:
            await self._async_send(wire)
        _deep_update(self._attributes, wire)
        self._attributes.update(local)

    async def _async_send(self, wire: dict[str, Any]) -> None:
        await self._cloud.send_device_control(self.appliance, wire, self._attributes)

    def _accepts(self, key: str) -> bool:
        if not self._reported_fields or key in self._reported_fields:
            return True
        if key in self.profile.known_attributes:
            return True
        if "." not in key:
            return False
        path = key.split(".")
        return (
            "_".join(path) in self._attributes
            or _nested_get(self._attributes, path) is not _MISSING
        )

    def _to_wire(self, control: Mapping[str, Any]) -> dict[str, Any]:
        wire: dict[str, Any] = {}
        for key, value in control.items():
            path = key.split(".")
            current = (
                self._attributes.get(key)
                if len(path) == 1
                else _nested_get(self._attributes, path)
            )
            if len(path) > 1 and current is _MISSING:
                underscore = "_".join(path)
                if underscore in self._attributes:
                    path, current = [underscore], self._attributes[underscore]
                elif key in self._attributes:
                    path, current = [key], self._attributes[key]
            stringify = isinstance(current, str) and not isinstance(
                value,
                str | Mapping | list,
            )
            _nested_set(wire, path, str(value) if stringify else value)
        return wire

    def is_available(self, item: Field) -> bool:
        """Return whether a field's condition currently allows it."""
        condition = item.condition
        if isinstance(condition, NotCondition):
            return not any(self._attributes.get(key) for key in condition.attributes)
        if isinstance(condition, EqualCondition):
            return bool(self._attributes.get(condition.attribute) == condition.value)
        return True

    def field_name(self, item: Field) -> str | None:
        """Return a field's name reported by the appliance, if it has one."""
        if item.name_attribute is None:
            return None
        name = self.get_value(item.name_attribute)
        return str(name) if name not in (None, "") else None

    def _is_on(self, key: str, rationale: tuple[Any, Any] | None) -> bool | None:
        value = self.get_value(key)
        if value is None:
            return None
        choices = rationale or self.profile.rationale
        if value in choices:
            return bool(choices.index(value))
        if isinstance(value, str) and value.lower() in _UNKNOWN_VALUES:
            return None
        return as_bool(value)

    def _wire_on_off(
        self,
        key: str,
        rationale: tuple[Any, Any] | None,
        *,
        on: bool,
    ) -> Any:  # noqa: ANN401
        if rationale is not None:
            return rationale[int(on)]
        current = self.get_value(key)
        if isinstance(current, str):
            if current.lower() in _YES_NO:
                return "yes" if on else "no"
            if current.lower() in _ON_OFF:
                return "on" if on else "off"
        return self.profile.rationale[int(on)]

    def _current_values(self, keys: tuple[str, ...]) -> dict[str, Any]:
        return {
            key: value for key in keys if (value := self.get_value(key)) is not None
        }

    def sensor_value(self, item: SensorField) -> Any:  # noqa: ANN401
        """Return a sensor's value."""
        value = self.get_value(item.status_key)
        if not isinstance(value, str):
            return value
        if value.lower() in _INVALID_SENSOR_VALUES:
            return None
        if item.device_class == _ENUM or item.options is not None:
            return value
        try:
            return float(value) if "." in value else int(value)
        except ValueError:
            return value if item.device_class is None else None

    def sensor_unit(self, item: SensorField) -> str | None:
        """Return a sensor's unit, which some appliances report themselves."""
        if item.unit_attribute is None:
            return item.unit
        return self._temperature_unit(item.unit_attribute)

    def _temperature_unit(self, key: str | None) -> str:
        if key is None:
            return "°C"
        is_fahrenheit = self.get_value(key) in (_FAHRENHEIT, str(_FAHRENHEIT))
        return "°F" if is_fahrenheit else "°C"

    def binary_sensor_is_on(self, item: BinarySensorField) -> bool | None:
        """Return a binary sensor's state."""
        value = self.get_value(item.status_key)
        if value is None:
            return None
        if value in item.on_values:
            return True
        if value in item.off_values:
            return False
        if item.rationale is not None and value in item.rationale:
            return bool(item.rationale.index(value))
        if isinstance(value, bool) or value in _BINARY_ON_VALUES:
            return bool(value)
        return None if item.off_values else False

    def switch_is_on(self, item: SwitchField) -> bool | None:
        """Return a switch's state."""
        if (
            item.state_attribute is not None
            and self.get_value(item.state_attribute) is not None
        ):
            return self._is_on(item.state_attribute, item.rationale)
        return self._is_on(item.status_key, item.rationale)

    async def async_set_switch(self, item: SwitchField, *, on: bool) -> None:
        """Turn a switch on or off."""
        key = item.status_key
        wire = self._wire_on_off(key, item.rationale, on=on)
        if item.merge_attributes:
            off = (item.rationale or self.profile.rationale)[0]
            control = {key: wire}
            for other in item.merge_attributes:
                current = self.get_value(other)
                control[other] = off if current is None else current
            await self.async_set(control)
            return
        control = {**(item.command or {}), key: wire}
        control.update(dict.fromkeys(item.also_set, wire))
        control.update(self._current_values(item.include_current))
        await self.async_set(control)

    def select_option(self, item: SelectField) -> str | None:
        """Return a select's current option."""
        matched, ignored = self._match_select(item)
        if matched is not None:
            self._last_options[item.key] = matched
            return matched
        if ignored:
            return self._last_options.get(item.key)
        if item.attribute is not None and item.attribute != item.key:
            return self._select_by_value(item)
        option = next(
            (
                option
                for option, status in item.options.items()
                if self._status_matches(status)
            ),
            None,
        )
        if option is not None:
            self._last_options[item.key] = option
        return option

    def _is_ignored(self, item: SelectField, value: object) -> bool:
        return value is not None and any(
            value == ignored or str(value) == str(ignored)
            for ignored in item.ignore_values
        )

    def _match_select(self, item: SelectField) -> tuple[str | None, bool]:
        if item.status_attribute is not None:
            return self._match_status_attribute(item, item.status_attribute)
        return self._match_options(item)

    def _match_status_attribute(
        self,
        item: SelectField,
        key: str,
    ) -> tuple[str | None, bool]:
        value = self.get_value(key)
        if value is None:
            return None, False
        if self._is_ignored(item, value):
            return None, True
        for option, status in item.options.items():
            if next(iter(status.values()), None) == value:
                return option, False
        return None, False

    def _match_options(self, item: SelectField) -> tuple[str | None, bool]:
        for option, status in item.options.items():
            matched = True
            for key, expected in status.items():
                value = self.get_value(key)
                if value is None:
                    matched = False
                    break
                if self._is_ignored(item, value):
                    return None, True
                if not _select_value_matches(value, expected):
                    matched = False
                    break
            if matched:
                return option, False
        return None, False

    def _select_by_value(self, item: SelectField) -> str | None:
        value = self.get_value(item.status_key)
        if value is None or self._is_ignored(item, value):
            return self._last_options.get(item.key)
        options = list(item.options)
        if isinstance(value, str) and value in item.options:
            option: str | None = value
        else:
            try:
                index = int(value)
            except (TypeError, ValueError):
                index = -1
            option = options[index] if 0 <= index < len(options) else None
        if option is None:
            return self._last_options.get(item.key)
        self._last_options[item.key] = option
        return option

    def _status_matches(self, status: Mapping[str, Any]) -> bool:
        for key, expected in status.items():
            value = self.get_value(key)
            if value is None or not values_match(value, expected):
                return False
        return True

    async def async_select_option(self, item: SelectField, option: str) -> None:
        """Select an option."""
        status = item.options[option]
        control = {**status, **(item.command or {})}
        for key, value in self._current_values(item.include_current).items():
            control.setdefault(key, value)
        await self.async_set(control)
        self._last_options[item.key] = option

    def _match_modes(self, modes: Mapping[str, Command] | None) -> str | None:
        return next(
            (
                mode
                for mode, status in (modes or {}).items()
                if self._status_matches(status)
            ),
            None,
        )

    def _bound(self, bound: float | str, default: float) -> float:
        if not isinstance(bound, str):
            return float(bound)
        value = as_float(self.get_value(bound))
        return default if value is None else value

    def _measurement(self, keys: str | tuple[str, ...] | None) -> float | None:
        if keys is None or isinstance(keys, str):
            return as_float(self.get_value(keys)) if keys else None
        values = [as_float(self.get_value(key)) for key in keys]
        if any(value is None for value in values):
            return None
        return sum(value for value in values if value is not None)

    def climate_hvac_mode(self, item: ClimateField) -> str:
        """Return a thermostat's operating mode."""
        if item.preset_hvac_modes is not None:
            preset = self.climate_preset_mode(item)
            return item.preset_hvac_modes.get(preset or "", _MODE_AUTO)
        if (mode := self._remember_reported_hvac_mode(item)) is not None:
            return mode
        # A mode change can briefly report an unmatched status while powered on.
        last = self._last_hvac_modes.get(item.key)
        if last not in (None, _MODE_OFF) and self._climate_power_is_on(item):
            return str(last)
        return _MODE_OFF

    def _remember_reported_hvac_mode(self, item: ClimateField) -> str | None:
        if (mode := self._match_modes(item.hvac_modes)) is not None:
            self._remember_hvac_mode(item, mode)
        return mode

    def _remember_hvac_mode(self, item: ClimateField, mode: str) -> None:
        self._last_hvac_modes[item.key] = mode
        if mode != _MODE_OFF:
            self._active_hvac_modes[item.key] = mode

    def _climate_power_is_on(self, item: ClimateField) -> bool | None:
        if item.power is None:
            return None
        return self._is_on(item.power, None)

    def climate_uses_temperature_range(self, item: ClimateField) -> bool:
        """Return whether the current mode sets a low/high range."""
        return (
            item.target_temperature_low is not None
            and item.target_temperature_high is not None
            and self.climate_hvac_mode(item) in item.range_hvac_modes
        )

    def climate_fan_mode_locked(self, item: ClimateField) -> bool:
        """Return whether the current mode leaves the fan speed to the appliance."""
        return self.climate_hvac_mode(item) in item.fan_lock_hvac_modes

    def climate_temperature_unit(self, item: ClimateField) -> str:
        """Return a thermostat's temperature unit."""
        return self._temperature_unit(item.unit_attribute)

    def climate_current_temperature(self, item: ClimateField) -> float | None:
        """Return the measured temperature."""
        return self._measurement(item.current_temperature)

    def climate_target_temperature(self, item: ClimateField) -> float | None:
        """Return the single target temperature."""
        if self.climate_uses_temperature_range(item):
            return None
        if item.preset_target_temperatures is not None:
            key = self._climate_preset_target(item)
            return None if key is None else as_float(self.get_value(key))
        return self._measurement(item.target_temperature)

    def _climate_preset_target(self, item: ClimateField) -> str | None:
        preset = self.climate_preset_mode(item)
        return (item.preset_target_temperatures or {}).get(preset or "")

    def climate_target_temperature_low(self, item: ClimateField) -> float | None:
        """Return the lower end of the target range."""
        if not self.climate_uses_temperature_range(item):
            return None
        return as_float(self.get_value(str(item.target_temperature_low)))

    def climate_target_temperature_high(self, item: ClimateField) -> float | None:
        """Return the upper end of the target range."""
        if not self.climate_uses_temperature_range(item):
            return None
        return as_float(self.get_value(str(item.target_temperature_high)))

    def climate_min_temperature(self, item: ClimateField) -> float:
        """Return the lowest target temperature."""
        return self._bound(item.min_temp, 16)

    def climate_max_temperature(self, item: ClimateField) -> float:
        """Return the highest target temperature."""
        return self._bound(item.max_temp, 30)

    def climate_current_humidity(self, item: ClimateField) -> float | None:
        """Return the measured humidity."""
        return self._measurement(item.current_humidity)

    def climate_target_humidity(self, item: ClimateField) -> float | None:
        """Return the target humidity."""
        return self._measurement(item.target_humidity)

    def climate_min_humidity(self, item: ClimateField) -> float:
        """Return the lowest target humidity."""
        return self._bound(item.min_humidity, 45)

    def climate_max_humidity(self, item: ClimateField) -> float:
        """Return the highest target humidity."""
        return self._bound(item.max_humidity, 65)

    def climate_preset_mode(self, item: ClimateField) -> str | None:
        """Return the current preset."""
        return self._match_modes(item.preset_modes)

    def climate_fan_modes(self, item: ClimateField) -> Mapping[str, Command] | None:
        """Return the fan modes, which some thermostats set per preset."""
        if item.preset_fan_modes is None:
            return item.fan_modes
        return item.preset_fan_modes.get(self.climate_preset_mode(item) or "")

    def climate_swing_modes(self, item: ClimateField) -> Mapping[str, Command] | None:
        """Return the swing modes, which some thermostats set per preset."""
        if item.preset_swing_modes is None:
            return item.swing_modes
        return item.preset_swing_modes.get(self.climate_preset_mode(item) or "")

    def climate_fan_mode(self, item: ClimateField) -> str | None:
        """Return the current fan mode."""
        return self._match_modes(self.climate_fan_modes(item))

    def climate_swing_mode(self, item: ClimateField) -> str | None:
        """Return the current swing mode."""
        return self._match_modes(self.climate_swing_modes(item))

    def climate_aux_heat(self, item: ClimateField) -> bool | None:
        """Return whether auxiliary heating is on."""
        if item.aux_heat is None:
            return None
        return self._is_on(item.aux_heat, None)

    def climate_action(self, item: ClimateField) -> ClimateAction:
        """Return what the equipment is currently doing."""
        mode = self.climate_hvac_mode(item)
        if (action := _MODE_ACTIONS.get(mode)) is not None:
            return action
        if (
            item.action_compressor is None
            and item.action_fan is None
            and item.action_direction is None
        ):
            return self._estimated_action(item, mode)
        if item.action_compressor and self._is_running(item.action_compressor):
            return self._running_direction(item, mode)
        running = item.action_fan is not None and self._is_running(item.action_fan)
        return ClimateAction.FAN if running else ClimateAction.IDLE

    def _is_running(self, key: str) -> bool:
        return self.get_value(key) in _RUNNING_VALUES

    def _estimated_action(self, item: ClimateField, mode: str) -> ClimateAction:
        current = self.climate_current_temperature(item)
        if self.climate_uses_temperature_range(item):
            return self._estimated_range_action(item, current)
        target = self.climate_target_temperature(item)
        if current is None or target is None:
            return _MODE_DIRECTIONS.get(mode, ClimateAction.IDLE)
        auto = mode == _MODE_AUTO
        if (mode == _MODE_HEAT and current < target) or (
            auto and current < target - _AUTO_HYSTERESIS
        ):
            return ClimateAction.HEATING
        if (mode == _MODE_COOL and current > target) or (
            auto and current > target + _AUTO_HYSTERESIS
        ):
            return ClimateAction.COOLING
        return ClimateAction.IDLE

    def _estimated_range_action(
        self,
        item: ClimateField,
        current: float | None,
    ) -> ClimateAction:
        low = self.climate_target_temperature_low(item)
        high = self.climate_target_temperature_high(item)
        if current is not None and low is not None and current < low:
            return ClimateAction.HEATING
        if current is not None and high is not None and current > high:
            return ClimateAction.COOLING
        return ClimateAction.IDLE

    def _running_direction(self, item: ClimateField, mode: str) -> ClimateAction:
        if (action := _MODE_DIRECTIONS.get(mode)) is not None:
            return action
        if item.action_direction is not None:
            direction = self.get_value(item.action_direction)
            if direction in _DIRECTION_COOLING:
                return ClimateAction.COOLING
            if direction in _DIRECTION_HEATING:
                return ClimateAction.HEATING
        current = self.climate_current_temperature(item)
        low = self.climate_target_temperature_low(item)
        if current is not None and low is not None and current <= low:
            return ClimateAction.HEATING
        return ClimateAction.COOLING

    async def _async_set_climate_on_off(
        self,
        item: ClimateField,
        key: str,
        *,
        on: bool,
    ) -> None:
        control = {key: self._wire_on_off(key, None, on=on)}
        # The Lua codec needs the mode to build a power-on command.
        mode = self.get_value(item.pre_mode) if on and item.pre_mode else None
        if item.pre_mode is not None and mode is not None:
            control[item.pre_mode] = mode
        await self.async_set(control)

    async def async_climate_turn_on(self, item: ClimateField) -> None:
        """Turn a thermostat on in its previous mode."""
        if item.power is not None:
            await self._async_set_climate_on_off(item, item.power, on=True)
            return
        # Without a power key, the operating modes carry power.
        self._remember_reported_hvac_mode(item)
        mode = self._active_hvac_modes.get(item.key) or next(
            (mode for mode in item.hvac_modes if mode != _MODE_OFF), None
        )
        if mode is not None:
            await self.async_set_climate_hvac_mode(item, mode)

    async def async_climate_turn_off(self, item: ClimateField) -> None:
        """Turn a thermostat off."""
        if item.power is not None:
            await self._async_set_climate_on_off(item, item.power, on=False)
        elif _MODE_OFF in item.hvac_modes:
            self._remember_reported_hvac_mode(item)
            await self.async_set_climate_hvac_mode(item, _MODE_OFF)

    async def async_set_climate_aux_heat(self, item: ClimateField, *, on: bool) -> None:
        """Turn auxiliary heating on or off."""
        if item.aux_heat is not None:
            await self._async_set_climate_on_off(item, item.aux_heat, on=on)

    async def async_set_climate_hvac_mode(self, item: ClimateField, mode: str) -> None:
        """Set a thermostat's operating mode; modes it only reports are ignored."""
        if status := item.hvac_modes.get(mode):
            await self.async_set(status)
            self._remember_hvac_mode(item, mode)

    async def async_set_climate_temperature(
        self,
        item: ClimateField,
        temperature: float,
        hvac_mode: str | None = None,
    ) -> None:
        """Set the target temperature, and optionally the operating mode."""
        if item.preset_target_temperatures is not None:
            # The current preset picks the target; it sets the mode too.
            if (key := self._climate_preset_target(item)) is not None:
                await self.async_set({key: int(temperature)})
            return
        control: dict[str, Any] = dict(
            item.hvac_modes[hvac_mode] if hvac_mode is not None else {},
        )
        keys = item.target_temperature
        if keys is None:
            if control:
                await self._async_set_climate_control(item, control, hvac_mode)
            return
        if isinstance(keys, str):
            control[keys] = temperature
        elif len(keys) == 1:
            control[keys[0]] = int(temperature)
        else:
            # The Lua codec accepts only whole and half degrees.
            whole, fraction = divmod(round(temperature * 2) / 2, 1)
            control[keys[0]] = int(whole)
            control[keys[1]] = fraction
        await self._async_set_climate_control(item, control, hvac_mode)

    async def _async_set_climate_control(
        self,
        item: ClimateField,
        control: Mapping[str, Any],
        hvac_mode: str | None,
    ) -> None:
        await self.async_set(control)
        if hvac_mode is not None:
            self._remember_hvac_mode(item, hvac_mode)

    async def async_set_climate_temperature_range(
        self,
        item: ClimateField,
        low: float | None,
        high: float | None,
    ) -> None:
        """Set the low/high target range."""
        if item.target_temperature_low is None or item.target_temperature_high is None:
            return
        control = {}
        if low is not None:
            control[item.target_temperature_low] = str(int(low))
        if high is not None:
            control[item.target_temperature_high] = str(int(high))
        if control:
            await self.async_set(control)

    async def async_set_climate_humidity(
        self,
        item: ClimateField,
        humidity: float,
    ) -> None:
        """Set the target humidity."""
        if item.target_humidity is not None:
            await self.async_set({item.target_humidity: int(humidity)})

    async def async_set_climate_fan_mode(self, item: ClimateField, mode: str) -> None:
        """Set the fan mode, unless the current operating mode locks it."""
        modes = self.climate_fan_modes(item)
        if modes is None or mode not in modes or self.climate_fan_mode_locked(item):
            return
        await self.async_set(modes[mode])

    async def async_set_climate_preset_mode(
        self,
        item: ClimateField,
        mode: str,
    ) -> None:
        """Set a preset, clearing the others when a "none" preset describes that."""
        if item.preset_modes is None:
            return
        reset = item.preset_modes.get(_PRESET_NONE, {})
        await self.async_set({**reset, **item.preset_modes[mode]})

    async def async_set_climate_swing_mode(self, item: ClimateField, mode: str) -> None:
        """Set the swing mode."""
        modes = self.climate_swing_modes(item)
        if modes is not None and mode in modes:
            await self.async_set(modes[mode])

    def fan_is_on(self, item: FanField) -> bool | None:
        """Return whether a fan is on."""
        if item.power is None:
            return None
        return self._is_on(item.power, item.rationale)

    def fan_preset_mode(self, item: FanField) -> str | None:
        """Return a fan's current preset."""
        if (key := item.preset_attribute) is None:
            return self._match_modes(item.preset_modes)
        if (value := self.get_value(key)) is None:
            return None
        return next(
            (
                preset
                for preset, command in (item.preset_modes or {}).items()
                if key in command and values_match(value, command[key])
            ),
            None,
        )

    def fan_speeds(self, item: FanField) -> tuple[Command, ...]:
        """Return the speeds of the current preset, slowest first."""
        preset = self.fan_preset_mode(item)
        if preset is not None and preset in item.preset_speeds:
            return speed_commands(item.preset_speeds[preset])
        return speed_commands(item.speeds)

    def fan_percentage(self, item: FanField) -> int | None:
        """Return a fan's speed as a percentage; 0 while it is off."""
        if item.power is not None and not self.fan_is_on(item):
            return 0
        speeds = self.fan_speeds(item)
        index = next(
            (
                index
                for index, status in enumerate(speeds)
                if self._status_matches(status)
            ),
            None,
        )
        if index is None:
            return 0
        if len(speeds) <= 1:
            return 100
        return round((index + 1) * 100 / len(speeds))

    def fan_oscillate_supported(self, item: FanField) -> bool:
        """Return whether the appliance reports oscillation."""
        if item.oscillate is None:
            return False
        capability = f"en_{item.oscillate}"
        if self.get_value(capability) is not None:
            return bool(self._is_on(capability, None))
        return self.get_value(item.oscillate) is not None

    def fan_oscillating(self, item: FanField) -> bool | None:
        """Return whether a fan oscillates."""
        if item.oscillate is None:
            return None
        value = self.get_value(item.oscillate)
        if value is None:
            return None
        if isinstance(value, str) and value.lower() in _UNKNOWN_VALUES:
            return None
        rationale = item.oscillate_rationale or self.profile.rationale
        if value in rationale:
            return bool(rationale.index(value))
        # Values such as "diy" or "normal" are oscillation patterns.
        return as_bool(value) is not False

    def fan_direction(self, item: FanField) -> str | None:
        """Return a fan's direction."""
        return self._match_modes(item.directions)

    def _fan_power(self, item: FanField, *, on: bool) -> dict[str, Any]:
        if item.power is None:
            return {}
        return {item.power: (item.rationale or self.profile.rationale)[int(on)]}

    def _fan_speed(self, speeds: tuple[Command, ...], percentage: int) -> Command:
        if len(speeds) <= 1:
            return speeds[0]
        index = round(percentage * len(speeds) / 100) - 1
        return speeds[max(0, min(index, len(speeds) - 1))]

    def _fan_preset(self, item: FanField, preset: str) -> dict[str, Any]:
        control = dict((item.preset_modes or {})[preset])
        speeds = speed_commands(item.preset_speeds.get(preset, ()))
        if len(speeds) == 1 or (
            speeds and not any(self._status_matches(speed) for speed in speeds)
        ):
            control.update(speeds[0])
        return control

    async def async_fan_turn_on(
        self,
        item: FanField,
        percentage: int | None = None,
        preset_mode: str | None = None,
    ) -> None:
        """Turn a fan on, optionally at a speed or in a preset."""
        if percentage == 0:
            await self.async_fan_turn_off(item)
            return
        control = self._fan_power(item, on=True)
        speeds = self.fan_speeds(item)
        if preset_mode is not None:
            control.update(self._fan_preset(item, preset_mode))
            speeds = speed_commands(item.preset_speeds.get(preset_mode, item.speeds))
        if percentage is not None and speeds:
            control.update(self._fan_speed(speeds, percentage))
        if control:
            await self.async_set(control)

    async def async_fan_turn_off(self, item: FanField) -> None:
        """Turn a fan off."""
        if control := self._fan_power(item, on=False):
            await self.async_set(control)

    async def async_set_fan_percentage(self, item: FanField, percentage: int) -> None:
        """Set a fan's speed; 0 turns it off."""
        if percentage == 0:
            await self.async_fan_turn_off(item)
            return
        if not (speeds := self.fan_speeds(item)):
            return
        control = {} if self.fan_is_on(item) else self._fan_power(item, on=True)
        control.update(self._fan_speed(speeds, percentage))
        await self.async_set(control)

    async def async_set_fan_preset_mode(self, item: FanField, preset: str) -> None:
        """Set a fan's preset, turning it on first."""
        control = {} if self.fan_is_on(item) else self._fan_power(item, on=True)
        control.update(self._fan_preset(item, preset))
        await self.async_set(control)

    async def async_set_fan_oscillating(
        self,
        item: FanField,
        *,
        oscillating: bool,
    ) -> None:
        """Start or stop oscillation."""
        if item.oscillate is None or self.fan_oscillating(item) is oscillating:
            return
        rationale = item.oscillate_rationale or self.profile.rationale
        await self.async_set({item.oscillate: rationale[int(oscillating)]})

    async def async_set_fan_direction(self, item: FanField, direction: str) -> None:
        """Set a fan's direction."""
        if item.directions is not None:
            await self.async_set(item.directions[direction])

    def light_is_on(self, item: LightField) -> bool | None:
        """Return whether a light is on."""
        if item.power is None:
            return None
        return self._is_on(item.power, item.rationale)

    def light_brightness(self, item: LightField) -> int | None:
        """Return a light's brightness, 1-255."""
        if item.brightness is None:
            return None
        value = as_float(self.get_value(item.brightness))
        if value is None:
            return None
        return max(1, _rescale(value, item.brightness_range, _BRIGHTNESS_RANGE))

    def light_color_temp_kelvin(self, item: LightField) -> int | None:
        """Return a light's color temperature in kelvin."""
        if item.color_temp is None:
            return None
        value = as_float(self.get_value(item.color_temp))
        if value is None:
            return None
        return _rescale(value, item.color_temp_range, item.kelvin_range)

    def light_effect(self, item: LightField) -> str | None:
        """Return a light's current effect."""
        return self._match_modes(item.effects)

    def _light_control(
        self,
        item: LightField,
        brightness: int | None,
        color_temp_kelvin: int | None,
        effect: str | None,
    ) -> dict[str, Any]:
        control = dict((item.effects or {})[effect]) if effect is not None else {}
        if brightness is not None and item.brightness is not None:
            control[item.brightness] = _rescale(
                brightness,
                _BRIGHTNESS_RANGE,
                item.brightness_range,
            )
        if color_temp_kelvin is not None and item.color_temp is not None:
            control[item.color_temp] = str(
                _rescale(color_temp_kelvin, item.kelvin_range, item.color_temp_range),
            )
        return control

    async def async_light_turn_on(
        self,
        item: LightField,
        brightness: int | None = None,
        color_temp_kelvin: int | None = None,
        effect: str | None = None,
    ) -> None:
        """Turn a light on, optionally setting brightness, color or effect."""
        control = self._light_control(item, brightness, color_temp_kelvin, effect)
        command = item.command or {}
        # A pending turn-off must land before the power state is checked.
        async with self._set_lock:
            if item.power is not None:
                on = self._wire_on_off(item.power, item.rationale, on=True)
                if not self.light_is_on(item):
                    # Some Lua codecs accept power only in a control of its own.
                    await self._async_set({**command, item.power: on})
                elif not control:
                    control[item.power] = on
            if not control:
                return
            if item.brightness in control and item.color_temp in control:
                # Brightness and color temperature are exclusive controls as well.
                color_temp = control.pop(item.color_temp)
                await self._async_set({**command, item.color_temp: color_temp})
            await self._async_set({**command, **control})

    async def async_light_turn_off(self, item: LightField) -> None:
        """Turn a light off."""
        if item.power is not None:
            off = self._wire_on_off(item.power, item.rationale, on=False)
            await self.async_set({**(item.command or {}), item.power: off})

    def _cover_motion_is(self, item: CoverField, expected: object) -> bool:
        value = self.get_value(item.status_key)
        return value is not None and values_match(value, expected)

    def cover_position(self, item: CoverField) -> int | None:
        """Return a cover's position, 0 being closed."""
        if item.position is None:
            return None
        value = as_float(self.get_value(item.position))
        return None if value is None else int(value)

    def cover_is_closed(self, item: CoverField) -> bool | None:
        """Return whether a cover is closed, if known."""
        if (position := self.cover_position(item)) is not None:
            return position == 0
        return False if self._cover_motion_is(item, item.stop_value) else None

    def cover_is_opening(self, item: CoverField) -> bool:
        """Return whether a cover is opening."""
        return self._cover_motion_is(item, item.open_value)

    def cover_is_closing(self, item: CoverField) -> bool:
        """Return whether a cover is closing."""
        return self._cover_motion_is(item, item.close_value)

    async def async_open_cover(self, item: CoverField) -> None:
        """Open a cover."""
        await self.async_set({item.status_key: item.open_value})

    async def async_close_cover(self, item: CoverField) -> None:
        """Close a cover."""
        await self.async_set({item.status_key: item.close_value})

    async def async_stop_cover(self, item: CoverField) -> None:
        """Stop a cover."""
        await self.async_set({item.status_key: item.stop_value})

    async def async_set_cover_position(self, item: CoverField, position: int) -> None:
        """Move a cover to a position."""
        if item.position is not None:
            await self.async_set({item.position: position})

    def humidifier_is_on(self, item: HumidifierField) -> bool | None:
        """Return whether a humidifier is on."""
        if item.power is None:
            return None
        return self._is_on(item.power, None)

    def humidifier_current_humidity(self, item: HumidifierField) -> float | None:
        """Return the measured humidity."""
        return self._measurement(item.current_humidity)

    def humidifier_target_humidity(self, item: HumidifierField) -> float | None:
        """Return the target humidity."""
        return self._measurement(item.target_humidity)

    def humidifier_mode(self, item: HumidifierField) -> str | None:
        """Return a humidifier's current mode."""
        return self._match_modes(item.modes)

    def humidifier_action(self, item: HumidifierField) -> HumidifierAction:
        """Return what a humidifier is currently doing."""
        if not self.humidifier_is_on(item):
            return HumidifierAction.OFF
        current = self.humidifier_current_humidity(item)
        target = self.humidifier_target_humidity(item)
        if current is None or target is None:
            return HumidifierAction.IDLE
        if item.device_class == _DEHUMIDIFIER:
            return (
                HumidifierAction.DRYING if current > target else HumidifierAction.IDLE
            )
        return (
            HumidifierAction.HUMIDIFYING if current < target else HumidifierAction.IDLE
        )

    async def _async_set_humidifier_power(
        self,
        item: HumidifierField,
        *,
        on: bool,
    ) -> None:
        if item.power is not None:
            await self.async_set(
                {item.power: self._wire_on_off(item.power, None, on=on)}
            )

    async def async_humidifier_turn_on(self, item: HumidifierField) -> None:
        """Turn a humidifier on."""
        await self._async_set_humidifier_power(item, on=True)

    async def async_humidifier_turn_off(self, item: HumidifierField) -> None:
        """Turn a humidifier off."""
        await self._async_set_humidifier_power(item, on=False)

    async def async_set_humidifier_humidity(
        self,
        item: HumidifierField,
        humidity: int,
    ) -> None:
        """Set the target humidity."""
        if item.target_humidity is not None:
            await self.async_set({item.target_humidity: humidity})

    async def async_set_humidifier_mode(self, item: HumidifierField, mode: str) -> None:
        """Set a humidifier's mode."""
        if item.modes is not None:
            await self.async_set(item.modes[mode])

    def water_heater_is_on(self, item: WaterHeaterField) -> bool | None:
        """Return whether a water heater is on."""
        if item.power is None:
            return None
        return self._is_on(item.power, None)

    def water_heater_operation(self, item: WaterHeaterField) -> str | None:
        """Return a water heater's current operation."""
        return self._match_modes(item.operations)

    def water_heater_temperature_unit(self, item: WaterHeaterField) -> str:
        """Return a water heater's temperature unit."""
        return self._temperature_unit(item.unit_attribute)

    def water_heater_current_temperature(
        self,
        item: WaterHeaterField,
    ) -> float | None:
        """Return the measured water temperature."""
        return self._measurement(item.current_temperature)

    def water_heater_target_temperature(
        self,
        item: WaterHeaterField,
    ) -> float | None:
        """Return the target water temperature."""
        return self._measurement(item.target_temperature)

    def water_heater_min_temperature(self, item: WaterHeaterField) -> float:
        """Return the lowest target temperature."""
        return self._bound(item.min_temp, 30)

    def water_heater_max_temperature(self, item: WaterHeaterField) -> float:
        """Return the highest target temperature."""
        return self._bound(item.max_temp, 75)

    async def _async_set_water_heater_power(
        self,
        item: WaterHeaterField,
        *,
        on: bool,
    ) -> None:
        if item.power is not None:
            wire = self._wire_on_off(item.power, None, on=on)
            await self.async_set({item.power: wire})

    async def async_water_heater_turn_on(self, item: WaterHeaterField) -> None:
        """Turn a water heater on."""
        await self._async_set_water_heater_power(item, on=True)

    async def async_water_heater_turn_off(self, item: WaterHeaterField) -> None:
        """Turn a water heater off."""
        await self._async_set_water_heater_power(item, on=False)

    async def async_set_water_heater_temperature(
        self,
        item: WaterHeaterField,
        temperature: float,
    ) -> None:
        """Set the target water temperature."""
        if item.target_temperature is not None:
            await self.async_set({item.target_temperature: temperature})

    async def async_set_water_heater_operation(
        self,
        item: WaterHeaterField,
        operation: str,
    ) -> None:
        """Set a water heater's operation."""
        if item.operations is not None:
            await self.async_set(item.operations[operation])

    def vacuum_status(self, item: VacuumField) -> str | None:
        """Return the work status a vacuum reports."""
        if item.control is None:
            return None
        value = self.get_value(item.control)
        return None if value is None else str(value)

    def vacuum_activity(self, item: VacuumField) -> VacuumActivity | None:
        """Return what a vacuum is currently doing, if its status tells."""
        return _VACUUM_ACTIVITIES.get(self.vacuum_status(item) or "")

    def vacuum_fan_speed(self, item: VacuumField) -> str | None:
        """Return a vacuum's current fan speed."""
        return self._match_modes(item.fan_speeds)

    async def _async_vacuum_action(self, item: VacuumField, value: object) -> None:
        if item.control is not None:
            await self.async_set({item.control: value})

    async def async_vacuum_start(self, item: VacuumField) -> None:
        """Start or resume cleaning."""
        await self._async_vacuum_action(item, item.start_value)

    async def async_vacuum_stop(self, item: VacuumField) -> None:
        """Stop cleaning."""
        await self._async_vacuum_action(item, item.stop_value)

    async def async_vacuum_pause(self, item: VacuumField) -> None:
        """Pause cleaning."""
        await self._async_vacuum_action(item, item.pause_value)

    async def async_vacuum_return_to_base(self, item: VacuumField) -> None:
        """Send a vacuum back to its base."""
        await self._async_vacuum_action(item, item.return_value)

    async def async_set_vacuum_fan_speed(self, item: VacuumField, speed: str) -> None:
        """Set a vacuum's fan speed."""
        if item.fan_speeds is None:
            return
        control = {**(item.fan_speed_command or {}), **item.fan_speeds[speed]}
        current = self._current_values(item.fan_speed_include_current)
        for key, value in current.items():
            control.setdefault(key, value)
        await self.async_set(control)

    def number_value(self, item: NumberField) -> float | None:
        """Return a number's value."""
        value = self.get_value(item.status_key)
        if value == _HEX_ZERO:
            return 0.0
        return as_float(value)

    def number_min(self, item: NumberField) -> float:
        """Return a number's lowest value."""
        return self._bound(item.min, 0)

    def number_max(self, item: NumberField) -> float:
        """Return a number's highest value."""
        return self._bound(item.max, 100)

    async def async_set_number(self, item: NumberField, value: float) -> None:
        """Set a number."""
        value = min(max(value, self.number_min(item)), self.number_max(item))
        wire = _number_wire(value, item.step)
        command = item.command_if_zero if value == 0 else None
        command = command or item.command
        if command is None:
            await self.async_set({item.status_key: wire})
            return
        await self.async_set(
            {
                key: entry.replace("{value}", wire) if isinstance(entry, str) else entry
                for key, entry in command.items()
            },
        )

    async def async_press(self, item: ButtonField) -> None:
        """Press a button."""
        await self.async_set(item.command)

    def lock_is_locked(self, item: LockField) -> bool | None:
        """Return whether a lock is locked."""
        return self._is_on(item.status_key, item.rationale)

    async def async_set_lock(self, item: LockField, *, locked: bool) -> None:
        """Lock or unlock."""
        key = item.status_key
        control = {
            **(item.command or {}),
            key: self._wire_on_off(key, item.rationale, on=locked),
        }
        control.update(self._current_values(item.include_current))
        await self.async_set(control)


def _compute(calculation: Calculation, values: Mapping[str, Any]) -> object:
    coerced = {key: coerce_calculation_input(value) for key, value in values.items()}
    try:
        return calculation.compute(coerced)
    except (ArithmeticError, LookupError, TypeError, ValueError):
        _LOGGER.debug("Cannot compute %s from %s", calculation.output, values)
        return _MISSING


def _select_value_matches(value: object, expected: object) -> bool:
    if isinstance(expected, int | float) and not isinstance(expected, bool):
        return as_float(value) == float(expected)
    if isinstance(expected, str):
        if str(value) == expected:
            return True
        value_float, expected_float = as_float(value), as_float(expected)
        return value_float is not None and value_float == expected_float
    return value == expected


def _rescale(value: float, source: tuple[int, int], target: tuple[int, int]) -> int:
    """Map a value from one range onto another, keeping it inside the target."""
    (low, high), (start, end) = source, target
    if high <= low:
        return start
    scaled = round(start + (value - low) * (end - start) / (high - low))
    return max(start, min(end, scaled))


def _number_wire(value: float, step: float) -> str:
    if float(step).is_integer():
        return str(int(value))
    return str(value)
