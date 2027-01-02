# Copyright 2021 George Zhao and contributors
# SPDX-License-Identifier: MIT

"""Declarative description of what a cloud appliance reports and accepts."""

from collections.abc import Callable, Mapping
from dataclasses import dataclass, field, replace
from typing import Any, TypedDict, cast

from mideacloud.const import DEFAULT_SN8
from mideacloud.models import MideaCloudAppliance

type Query = Mapping[str, Any]
type Command = Mapping[str, Any]

_NO_SN8 = frozenset({"", "0", DEFAULT_SN8})


@dataclass(frozen=True, kw_only=True)
class Calculation:
    """A status value derived from other status values."""

    output: str
    inputs: tuple[str, ...]
    compute: Callable[[Mapping[str, Any]], Any]


@dataclass(frozen=True, kw_only=True)
class NotCondition:
    """Available only while none of the attributes is truthy."""

    attributes: tuple[str, ...]


@dataclass(frozen=True, kw_only=True)
class EqualCondition:
    """Available only while the attribute equals the value."""

    attribute: str
    value: Any


type Condition = NotCondition | EqualCondition


@dataclass(frozen=True, kw_only=True)
class Field:
    """A value the appliance reports, and possibly accepts."""

    key: str
    attribute: str | None = None
    translation_key: str | None = None
    name_attribute: str | None = None
    condition: Condition | None = None

    @property
    def status_key(self) -> str:
        """Return the status attribute holding the value."""
        return self.attribute or self.key


@dataclass(frozen=True, kw_only=True)
class SensorField(Field):
    """A read-only value."""

    device_class: str | None = None
    state_class: str | None = None
    unit: str | None = None
    precision: float | None = None
    options: tuple[str, ...] | None = None
    unit_attribute: str | None = None


@dataclass(frozen=True, kw_only=True)
class BinarySensorField(Field):
    """A read-only on/off value."""

    device_class: str | None = None
    rationale: tuple[Any, Any] | None = None
    on_values: tuple[Any, ...] = ()
    off_values: tuple[Any, ...] = ()


@dataclass(frozen=True, kw_only=True)
class SwitchField(Field):
    """An on/off setting."""

    device_class: str | None = None
    rationale: tuple[Any, Any] | None = None
    state_attribute: str | None = None
    command: Command | None = None
    also_set: tuple[str, ...] = ()
    include_current: tuple[str, ...] = ()
    merge_attributes: tuple[str, ...] = ()
    default_value: Any = None


@dataclass(frozen=True, kw_only=True)
class SelectField(Field):
    """A setting with named options, each a set of status values."""

    options: Mapping[str, Command] = field(default_factory=dict)
    status_attribute: str | None = None
    ignore_values: tuple[Any, ...] = ()
    command: Command | None = None
    include_current: tuple[str, ...] = ()
    device_class: str | None = None


@dataclass(frozen=True, kw_only=True)
class NumberField(Field):
    """A numeric setting; a str bound names the attribute holding it."""

    min: float | str = 0
    max: float | str = 100
    step: float = 1
    unit: str | None = None
    device_class: str | None = None
    mode: str | None = None
    icon: str | None = None
    command: Command | None = None
    command_if_zero: Command | None = None
    default_value: Any = None


@dataclass(frozen=True, kw_only=True)
class ButtonField(Field):
    """An action sending a fixed command."""

    command: Command


@dataclass(frozen=True, kw_only=True)
class LockField(Field):
    """A lockable setting, such as a child lock."""

    rationale: tuple[Any, Any] | None = None
    command: Command | None = None
    include_current: tuple[str, ...] = ()


@dataclass(frozen=True, kw_only=True)
class ClimateField(Field):
    """A thermostat; a str bound names the attribute holding it."""

    power: str | None = None
    pre_mode: str | None = None
    hvac_modes: Mapping[str, Command] = field(default_factory=dict)
    preset_modes: Mapping[str, Command] | None = None
    swing_modes: Mapping[str, Command] | None = None
    fan_modes: Mapping[str, Command] | None = None
    fan_lock_hvac_modes: tuple[str, ...] = ()
    aux_heat: str | None = None
    current_temperature: str | tuple[str, str] | None = None
    target_temperature: str | tuple[str] | tuple[str, str] | None = None
    target_temperature_low: str | None = None
    target_temperature_high: str | None = None
    range_hvac_modes: tuple[str, ...] = ()
    min_temp: float | str = 16
    max_temp: float | str = 30
    precision: float | None = None
    unit_attribute: str | None = None
    current_humidity: str | None = None
    target_humidity: str | None = None
    min_humidity: float | str = 45
    max_humidity: float | str = 65
    action_compressor: str | None = None
    action_fan: str | None = None
    action_direction: str | None = None
    preset_target_temperatures: Mapping[str, str] | None = None
    preset_fan_modes: Mapping[str, Mapping[str, Command]] | None = None
    preset_swing_modes: Mapping[str, Mapping[str, Command]] | None = None
    preset_hvac_modes: Mapping[str, str] | None = None

    @property
    def written_attributes(self) -> set[str]:
        """Return the attributes the thermostat writes."""
        keys = {
            key
            for key in (
                self.power,
                self.pre_mode,
                self.aux_heat,
                self.target_temperature_low,
                self.target_temperature_high,
                self.target_humidity,
            )
            if key is not None
        }
        if isinstance(self.target_temperature, str):
            keys.add(self.target_temperature)
        elif self.target_temperature is not None:
            keys.update(self.target_temperature)
        keys.update((self.preset_target_temperatures or {}).values())
        for modes in (
            self.hvac_modes,
            self.preset_modes,
            self.swing_modes,
            self.fan_modes,
            *(self.preset_fan_modes or {}).values(),
            *(self.preset_swing_modes or {}).values(),
        ):
            for command in (modes or {}).values():
                keys.update(command)
        return keys


@dataclass(frozen=True, kw_only=True)
class SpeedRange:
    """Fan speeds low..high of one attribute, each sent with a fixed command."""

    attribute: str
    low: int
    high: int
    command: Command = field(default_factory=dict)

    @property
    def speeds(self) -> tuple[Command, ...]:
        """Return the speed commands, slowest first."""
        return tuple(
            {**self.command, self.attribute: speed}
            for speed in range(self.low, self.high + 1)
        )


type Speeds = tuple[Command, ...] | SpeedRange


def speed_commands(speeds: Speeds) -> tuple[Command, ...]:
    """Return the speed commands, slowest first."""
    return speeds.speeds if isinstance(speeds, SpeedRange) else speeds


@dataclass(frozen=True, kw_only=True)
class FanField(Field):
    """A fan with speeds, presets, oscillation and direction."""

    power: str | None = None
    rationale: tuple[Any, Any] | None = None
    preset_modes: Mapping[str, Command] | None = None
    preset_attribute: str | None = None
    preset_speeds: Mapping[str, Speeds] = field(default_factory=dict)
    speeds: Speeds = ()
    oscillate: str | None = None
    oscillate_rationale: tuple[Any, Any] | None = None
    directions: Mapping[str, Command] | None = None

    @property
    def written_attributes(self) -> set[str]:
        """Return the attributes the fan writes."""
        keys = {key for key in (self.power, self.oscillate) if key is not None}
        speeds = [self.speeds, *self.preset_speeds.values()]
        commands = [
            *(self.preset_modes or {}).values(),
            *(self.directions or {}).values(),
            *(command for item in speeds for command in speed_commands(item)),
        ]
        for command in commands:
            keys.update(command)
        return keys


@dataclass(frozen=True, kw_only=True)
class LightField(Field):
    """A light; brightness and color temperature are scaled from device ranges."""

    power: str | None = None
    rationale: tuple[Any, Any] | None = None
    brightness: str | None = None
    brightness_range: tuple[int, int] = (0, 255)
    color_temp: str | None = None
    color_temp_range: tuple[int, int] = (1, 100)
    kelvin_range: tuple[int, int] = (2700, 6500)
    effects: Mapping[str, Command] | None = None
    command: Command | None = None

    @property
    def written_attributes(self) -> set[str]:
        """Return the attributes the light writes."""
        keys = {
            key
            for key in (self.power, self.brightness, self.color_temp)
            if key is not None
        }
        for command in (*(self.effects or {}).values(), self.command or {}):
            keys.update(command)
        return keys


@dataclass(frozen=True, kw_only=True)
class CoverField(Field):
    """A cover moved by writing a motion value, optionally to a position."""

    open_value: Any = "open"
    close_value: Any = "close"
    stop_value: Any = "stop"
    position: str | None = None
    device_class: str | None = None


@dataclass(frozen=True, kw_only=True)
class HumidifierField(Field):
    """A humidifier or dehumidifier with a target humidity and modes."""

    device_class: str = "humidifier"
    power: str | None = None
    target_humidity: str | None = None
    current_humidity: str | None = None
    min_humidity: float = 30
    max_humidity: float = 80
    target_humidity_step: float = 1
    modes: Mapping[str, Command] | None = None

    @property
    def written_attributes(self) -> set[str]:
        """Return the attributes the humidifier writes."""
        keys = {key for key in (self.power, self.target_humidity) if key is not None}
        for command in (self.modes or {}).values():
            keys.update(command)
        return keys


@dataclass(frozen=True, kw_only=True)
class WaterHeaterField(Field):
    """A water heater; a str bound names the attribute holding it."""

    power: str | None = None
    operations: Mapping[str, Command] | None = None
    current_temperature: str | None = None
    target_temperature: str | None = None
    min_temp: float | str = 30
    max_temp: float | str = 75
    precision: float = 1
    unit_attribute: str | None = None

    @property
    def written_attributes(self) -> set[str]:
        """Return the attributes the water heater writes."""
        keys = {key for key in (self.power, self.target_temperature) if key is not None}
        for command in (self.operations or {}).values():
            keys.update(command)
        return keys


@dataclass(frozen=True, kw_only=True)
class VacuumField(Field):
    """A robot vacuum driven by writing action values to its control key."""

    control: str | None = None
    start_value: Any = "work"
    stop_value: Any = "stop"
    pause_value: Any = "pause"
    return_value: Any = "charge"
    fan_speeds: Mapping[str, Command] | None = None
    fan_speed_command: Command | None = None
    fan_speed_include_current: tuple[str, ...] = ()

    @property
    def written_attributes(self) -> set[str]:
        """Return the attributes the vacuum writes."""
        keys = {self.control} if self.control is not None else set()
        for command in (
            *(self.fan_speeds or {}).values(),
            self.fan_speed_command or {},
        ):
            keys.update(command)
        return keys


@dataclass(frozen=True, kw_only=True)
class DeviceProfile:
    """Everything the engine needs to read and control one appliance model."""

    rationale: tuple[Any, Any] = ("off", "on")
    queries: tuple[Query, ...] = ({},)
    centralized: tuple[str, ...] = ()
    calculate: tuple[Calculation, ...] = ()
    calculate_set: tuple[Calculation, ...] = ()
    manufacturer: str = "Midea"
    sensors: tuple[SensorField, ...] = ()
    binary_sensors: tuple[BinarySensorField, ...] = ()
    switches: tuple[SwitchField, ...] = ()
    selects: tuple[SelectField, ...] = ()
    numbers: tuple[NumberField, ...] = ()
    buttons: tuple[ButtonField, ...] = ()
    locks: tuple[LockField, ...] = ()
    climates: tuple[ClimateField, ...] = ()
    fans: tuple[FanField, ...] = ()
    lights: tuple[LightField, ...] = ()
    covers: tuple[CoverField, ...] = ()
    humidifiers: tuple[HumidifierField, ...] = ()
    water_heaters: tuple[WaterHeaterField, ...] = ()
    vacuums: tuple[VacuumField, ...] = ()

    @property
    def default_values(self) -> dict[str, Any]:
        """Return the local-only settings and their initial values."""
        defaults: dict[str, Any] = {}
        settings: tuple[SwitchField | NumberField, ...] = (
            *self.switches,
            *self.numbers,
        )
        for item in settings:
            if item.default_value is not None:
                defaults[item.status_key] = item.default_value
        return defaults

    @property
    def known_attributes(self) -> frozenset[str]:
        """Return the attributes control may write before the appliance reports."""
        keys = set(self.centralized)
        keys.update(calculation.output for calculation in self.calculate_set)
        fields: tuple[Field, ...] = (
            *self.sensors,
            *self.binary_sensors,
            *self.switches,
            *self.selects,
            *self.numbers,
            *self.buttons,
            *self.locks,
            *self.climates,
            *self.fans,
            *self.lights,
            *self.covers,
            *self.humidifiers,
            *self.water_heaters,
            *self.vacuums,
        )
        for item in fields:
            keys.update((item.key, item.status_key))
        commands: list[Command | None] = [
            *(item.command for item in self.switches),
            *(item.command for item in self.selects),
            *(item.command for item in self.numbers),
            *(item.command_if_zero for item in self.numbers),
            *(item.command for item in self.buttons),
            *(item.command for item in self.locks),
            *(status for item in self.selects for status in item.options.values()),
        ]
        for command in commands:
            keys.update(command or ())
        for switch in self.switches:
            keys.update((*switch.also_set, *switch.merge_attributes))
        composites: tuple[
            ClimateField
            | FanField
            | LightField
            | HumidifierField
            | WaterHeaterField
            | VacuumField,
            ...,
        ] = (
            *self.climates,
            *self.fans,
            *self.lights,
            *self.humidifiers,
            *self.water_heaters,
            *self.vacuums,
        )
        for composite in composites:
            keys.update(composite.written_attributes)
        keys.update(item.position for item in self.covers if item.position)
        return frozenset(keys)


class FieldChanges[F: Field](TypedDict, total=False):
    """Fields a model adds, replaces (same key) or removes."""

    add: tuple[F, ...]
    remove: tuple[str, ...]


class ProfileExceptions(TypedDict, total=False):
    """What a specific model changes in its device type's default profile."""

    rationale: tuple[Any, Any]
    queries: tuple[Query, ...]
    centralized: tuple[str, ...]
    calculate: tuple[Calculation, ...]
    calculate_set: tuple[Calculation, ...]
    manufacturer: str
    sensors: FieldChanges[SensorField]
    binary_sensors: FieldChanges[BinarySensorField]
    switches: FieldChanges[SwitchField]
    selects: FieldChanges[SelectField]
    numbers: FieldChanges[NumberField]
    buttons: FieldChanges[ButtonField]
    locks: FieldChanges[LockField]
    climates: FieldChanges[ClimateField]
    fans: FieldChanges[FanField]
    lights: FieldChanges[LightField]
    covers: FieldChanges[CoverField]
    humidifiers: FieldChanges[HumidifierField]
    water_heaters: FieldChanges[WaterHeaterField]
    vacuums: FieldChanges[VacuumField]


_FIELD_KINDS = (
    "sensors",
    "binary_sensors",
    "switches",
    "selects",
    "numbers",
    "buttons",
    "locks",
    "climates",
    "fans",
    "lights",
    "covers",
    "humidifiers",
    "water_heaters",
    "vacuums",
)
_PROFILE_SETTINGS = (
    "rationale",
    "queries",
    "centralized",
    "calculate",
    "calculate_set",
    "manufacturer",
)


def _changed_fields[F: Field](
    fields: tuple[F, ...],
    changes: FieldChanges[F],
) -> tuple[F, ...]:
    added = changes.get("add", ())
    dropped = {*changes.get("remove", ()), *(item.key for item in added)}
    return (*(item for item in fields if item.key not in dropped), *added)


def apply_exceptions(
    profile: DeviceProfile,
    exceptions: ProfileExceptions,
) -> DeviceProfile:
    """Return the profile with a model's exceptions applied."""
    values: Mapping[str, object] = exceptions
    updates: dict[str, Any] = {
        name: values[name] for name in _PROFILE_SETTINGS if name in values
    }
    for kind in _FIELD_KINDS:
        if kind in values:
            updates[kind] = _changed_fields(
                getattr(profile, kind),
                cast("FieldChanges[Field]", values[kind]),
            )
    return replace(profile, **updates)


def exception_keys(appliance: MideaCloudAppliance) -> list[str]:
    """Return the exception keys of an appliance, most specific first."""
    keys = [f"subtype:{appliance.model_number}"]
    if appliance.sn8 not in _NO_SN8:
        keys.append(appliance.sn8)
    if appliance.category:
        keys.append(f"category:{appliance.category.replace('-', '_')}")
    return keys


def select_profile(
    default: DeviceProfile,
    exceptions: Mapping[str, ProfileExceptions],
    appliance: MideaCloudAppliance,
) -> DeviceProfile:
    """Return the default profile with the appliance's first matching exceptions."""
    for key in exception_keys(appliance):
        if key in exceptions:
            return apply_exceptions(default, exceptions[key])
    return default
