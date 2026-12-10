"""Appliance profiles by device type."""

from collections.abc import Mapping

from mideacloud.models import MideaCloudAppliance

from .ac import AC_PROFILE
from .air_conditioner_exceptions import AC_EXCEPTIONS
from .air_sensor_exceptions import BC_EXCEPTIONS
from .bc import BC_PROFILE
from .c3 import C3_PROFILE
from .ca import CA_PROFILE
from .cc import CC_PROFILE
from .cd import CD_PROFILE
from .central_heating_exceptions import CF_EXCEPTIONS
from .cf import CF_PROFILE
from .ducted_controller_exceptions import CC_EXCEPTIONS
from .e2 import E2_PROFILE
from .e3 import E3_PROFILE
from .electric_water_heater_exceptions import E2_EXCEPTIONS
from .fa import FA_PROFILE
from .fan_exceptions import FA_EXCEPTIONS
from .fb import FB_PROFILE
from .gas_water_heater_exceptions import E3_EXCEPTIONS
from .heat_pump_exceptions import C3_EXCEPTIONS
from .heat_pump_water_heater_exceptions import CD_EXCEPTIONS
from .heater_exceptions import FB_EXCEPTIONS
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
from .refrigerator_exceptions import CA_EXCEPTIONS
from .thermostat_exceptions import X44_EXCEPTIONS
from .x44 import X44_PROFILE

PROFILES: Mapping[int, tuple[DeviceProfile, Mapping[str, ProfileExceptions]]] = {
    0x44: (X44_PROFILE, X44_EXCEPTIONS),
    0xAC: (AC_PROFILE, AC_EXCEPTIONS),
    0xBC: (BC_PROFILE, BC_EXCEPTIONS),
    0xC3: (C3_PROFILE, C3_EXCEPTIONS),
    0xCA: (CA_PROFILE, CA_EXCEPTIONS),
    0xCC: (CC_PROFILE, CC_EXCEPTIONS),
    0xCD: (CD_PROFILE, CD_EXCEPTIONS),
    0xCF: (CF_PROFILE, CF_EXCEPTIONS),
    0xE2: (E2_PROFILE, E2_EXCEPTIONS),
    0xE3: (E3_PROFILE, E3_EXCEPTIONS),
    0xFA: (FA_PROFILE, FA_EXCEPTIONS),
    0xFB: (FB_PROFILE, FB_EXCEPTIONS),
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
