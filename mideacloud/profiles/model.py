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


_FIELD_KINDS = (
    "sensors",
    "binary_sensors",
    "switches",
    "selects",
    "numbers",
    "buttons",
    "locks",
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
