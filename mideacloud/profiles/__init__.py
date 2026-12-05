"""Appliance profiles by device type."""

from collections.abc import Mapping

from mideacloud.models import MideaCloudAppliance

from .ac import AC_PROFILE
from .air_conditioner_exceptions import AC_EXCEPTIONS
from .air_sensor_exceptions import BC_EXCEPTIONS
from .bc import BC_PROFILE
from .model import (
    BinarySensorField,
    ButtonField,
    Calculation,
    ClimateField,
    DeviceProfile,
    EqualCondition,
    FanField,
    Field,
    FieldChanges,
    LockField,
    NotCondition,
    NumberField,
    ProfileExceptions,
    SelectField,
    SensorField,
    SpeedRange,
    SwitchField,
    apply_exceptions,
    select_profile,
)

PROFILES: Mapping[int, tuple[DeviceProfile, Mapping[str, ProfileExceptions]]] = {
    0xAC: (AC_PROFILE, AC_EXCEPTIONS),
    0xBC: (BC_PROFILE, BC_EXCEPTIONS),
}


def get_profile(appliance: MideaCloudAppliance) -> DeviceProfile | None:
    """Return the profile of an appliance, or None if its type has none."""
    if (entry := PROFILES.get(appliance.appliance_type)) is None:
        return None
    default, exceptions = entry
    return select_profile(default, exceptions, appliance)


__all__ = [
    "PROFILES",
    "BinarySensorField",
    "ButtonField",
    "Calculation",
    "ClimateField",
    "DeviceProfile",
    "EqualCondition",
    "FanField",
    "Field",
    "FieldChanges",
    "LockField",
    "NotCondition",
    "NumberField",
    "ProfileExceptions",
    "SelectField",
    "SensorField",
    "SpeedRange",
    "SwitchField",
    "apply_exceptions",
    "get_profile",
    "select_profile",
]
