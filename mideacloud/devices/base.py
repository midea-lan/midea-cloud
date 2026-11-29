"""Midea cloud device base."""

import copy
import logging
from collections.abc import Mapping
from typing import Any

from mideacloud.cloud import MideaCloud
from mideacloud.exceptions import MideaCloudLuaAnalysisError
from mideacloud.models import MideaCloudAppliance
from mideacloud.profiles.model import (
    BinarySensorField,
    ButtonField,
    Calculation,
    DeviceProfile,
    EqualCondition,
    Field,
    LockField,
    NotCondition,
    NumberField,
    SelectField,
    SensorField,
    SwitchField,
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
        self._last_options: dict[str, str] = {}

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
        outgoing = {key: self._attributes.get(key) for key in self.profile.centralized}
        outgoing.update(control)
        for calculation in self.profile.calculate_set:
            if not outgoing.keys() & set(calculation.inputs):
                continue
            values = {key: outgoing.get(key) for key in calculation.inputs}
            if (result := _compute(calculation, values)) is not _MISSING:
                outgoing[calculation.output] = result
        defaults = self.profile.default_values
        local = {key: value for key, value in outgoing.items() if key in defaults}
        to_send = {
            key: value
            for key, value in outgoing.items()
            if key not in defaults and self._accepts(key)
        }
        wire = self._to_wire(to_send)
        if wire:
            await self._cloud.send_device_control(
                self.appliance,
                wire,
                self._attributes,
            )
        _deep_update(self._attributes, wire)
        self._attributes.update(local)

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
        current = self.get_value(key)
        if isinstance(current, str):
            if current.lower() in _YES_NO:
                return "yes" if on else "no"
            if current.lower() in _ON_OFF:
                return "on" if on else "off"
        return (rationale or self.profile.rationale)[int(on)]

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
        is_fahrenheit = self.get_value(item.unit_attribute) in (
            _FAHRENHEIT,
            str(_FAHRENHEIT),
        )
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

    def number_value(self, item: NumberField) -> float | None:
        """Return a number's value."""
        value = self.get_value(item.status_key)
        if value == _HEX_ZERO:
            return 0.0
        return as_float(value)

    def _number_bound(self, bound: float | str, default: float) -> float:
        if not isinstance(bound, str):
            return float(bound)
        value = as_float(self.get_value(bound))
        return default if value is None else value

    def number_min(self, item: NumberField) -> float:
        """Return a number's lowest value."""
        return self._number_bound(item.min, 0)

    def number_max(self, item: NumberField) -> float:
        """Return a number's highest value."""
        return self._number_bound(item.max, 100)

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


def _number_wire(value: float, step: float) -> str:
    if float(step).is_integer():
        return str(int(value))
    return str(value)
