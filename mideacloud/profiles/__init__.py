# Copyright 2021 George Zhao and contributors
# SPDX-License-Identifier: MIT

"""Appliance profiles by device type."""

from collections.abc import Mapping

from mideacloud.models import MideaCloudAppliance

from .a1 import A1_PROFILE
from .ac import AC_PROFILE
from .air_conditioner_exceptions import AC_EXCEPTIONS
from .air_purifier_exceptions import FC_EXCEPTIONS
from .air_sensor_exceptions import BC_EXCEPTIONS
from .b0 import B0_PROFILE
from .b2 import B2_PROFILE
from .b3 import B3_PROFILE
from .b6 import B6_PROFILE
from .b7 import B7_PROFILE
from .b8 import B8_PROFILE
from .bath_heater_exceptions import X26_EXCEPTIONS
from .bc import BC_PROFILE
from .bf import BF_PROFILE
from .blender_exceptions import F1_EXCEPTIONS
from .c1 import C1_PROFILE
from .c2 import C2_PROFILE
from .c3 import C3_PROFILE
from .ca import CA_PROFILE
from .cc import CC_PROFILE
from .cd import CD_PROFILE
from .ce import CE_PROFILE
from .central_ac_exceptions import X21_EXCEPTIONS
from .central_heating_exceptions import CF_EXCEPTIONS
from .cf import CF_PROFILE
from .clothes_dryer_exceptions import DC_EXCEPTIONS
from .combi_boiler_exceptions import C1_EXCEPTIONS
from .d9 import D9_PROFILE
from .da import DA_PROFILE
from .db import DB_PROFILE
from .dc import DC_PROFILE
from .dehumidifier_exceptions import A1_EXCEPTIONS
from .dishwasher_exceptions import E1_EXCEPTIONS
from .disinfection_cabinet_exceptions import B3_EXCEPTIONS
from .ducted_controller_exceptions import CC_EXCEPTIONS
from .e1 import E1_PROFILE
from .e2 import E2_PROFILE
from .e3 import E3_PROFILE
from .e6 import E6_PROFILE
from .e7 import E7_PROFILE
from .ea import EA_PROFILE
from .ed import ED_PROFILE
from .electric_steamer_exceptions import B2_EXCEPTIONS
from .electric_water_heater_exceptions import E2_EXCEPTIONS
from .f1 import F1_PROFILE
from .fa import FA_PROFILE
from .fan_exceptions import FA_EXCEPTIONS
from .fb import FB_PROFILE
from .fc import FC_PROFILE
from .fd import FD_PROFILE
from .fresh_air_system_exceptions import CE_EXCEPTIONS
from .front_load_washer_exceptions import DB_EXCEPTIONS
from .gas_stove_exceptions import B7_EXCEPTIONS
from .gas_water_heater_exceptions import E3_EXCEPTIONS
from .health_kettle_exceptions import X15_EXCEPTIONS
from .heat_pump_exceptions import C3_EXCEPTIONS
from .heat_pump_water_heater_exceptions import CD_EXCEPTIONS
from .heater_exceptions import FB_EXCEPTIONS
from .humidifier_exceptions import FD_EXCEPTIONS
from .ice_maker_exceptions import X5D_EXCEPTIONS
from .induction_cooker_exceptions import E7_EXCEPTIONS
from .integrated_stove_exceptions import X9C_EXCEPTIONS
from .laundry_rack_exceptions import X17_EXCEPTIONS
from .light_exceptions import X13_EXCEPTIONS
from .microwave_oven_exceptions import B0_EXCEPTIONS
from .microwave_steam_oven_exceptions import BF_EXCEPTIONS
from .model import (
    BinarySensorField,
    ButtonField,
    Calculation,
    ClimateField,
    CoverField,
    DeviceProfile,
    EqualCondition,
    FanField,
    Field,
    FieldChanges,
    HumidifierField,
    LightField,
    LockField,
    NotCondition,
    NumberField,
    ProfileExceptions,
    SelectField,
    SensorField,
    SpeedRange,
    SwitchField,
    VacuumField,
    WaterHeaterField,
    apply_exceptions,
    select_profile,
)
from .pressure_cooker_exceptions import X24_EXCEPTIONS
from .range_hood_exceptions import B6_EXCEPTIONS
from .refrigerator_exceptions import CA_EXCEPTIONS
from .rice_cooker_exceptions import EA_EXCEPTIONS
from .robot_vacuum_exceptions import B8_EXCEPTIONS
from .steam_oven_exceptions import X9B_EXCEPTIONS
from .thermo_pot_exceptions import X3D_EXCEPTIONS
from .thermostat_exceptions import X44_EXCEPTIONS
from .toilet_exceptions import C2_EXCEPTIONS
from .top_load_washer_exceptions import DA_EXCEPTIONS
from .twin_tub_washer_exceptions import D9_EXCEPTIONS
from .wall_hung_boiler_exceptions import E6_EXCEPTIONS
from .water_softener_exceptions import ED_EXCEPTIONS
from .x3d import X3D_PROFILE
from .x5d import X5D_PROFILE
from .x9b import X9B_PROFILE
from .x9c import X9C_PROFILE
from .x13 import X13_PROFILE
from .x15 import X15_PROFILE
from .x17 import X17_PROFILE
from .x21 import X21_PROFILE
from .x24 import X24_PROFILE
from .x26 import X26_PROFILE
from .x44 import X44_PROFILE

PROFILES: Mapping[int, tuple[DeviceProfile, Mapping[str, ProfileExceptions]]] = {
    0x13: (X13_PROFILE, X13_EXCEPTIONS),
    0x15: (X15_PROFILE, X15_EXCEPTIONS),
    0x17: (X17_PROFILE, X17_EXCEPTIONS),
    0x21: (X21_PROFILE, X21_EXCEPTIONS),
    0x24: (X24_PROFILE, X24_EXCEPTIONS),
    0x26: (X26_PROFILE, X26_EXCEPTIONS),
    0x3D: (X3D_PROFILE, X3D_EXCEPTIONS),
    0x44: (X44_PROFILE, X44_EXCEPTIONS),
    0x5D: (X5D_PROFILE, X5D_EXCEPTIONS),
    0x9B: (X9B_PROFILE, X9B_EXCEPTIONS),
    0x9C: (X9C_PROFILE, X9C_EXCEPTIONS),
    0xA1: (A1_PROFILE, A1_EXCEPTIONS),
    0xAC: (AC_PROFILE, AC_EXCEPTIONS),
    0xB0: (B0_PROFILE, B0_EXCEPTIONS),
    0xB2: (B2_PROFILE, B2_EXCEPTIONS),
    0xB3: (B3_PROFILE, B3_EXCEPTIONS),
    0xB6: (B6_PROFILE, B6_EXCEPTIONS),
    0xB7: (B7_PROFILE, B7_EXCEPTIONS),
    0xB8: (B8_PROFILE, B8_EXCEPTIONS),
    0xBC: (BC_PROFILE, BC_EXCEPTIONS),
    0xBF: (BF_PROFILE, BF_EXCEPTIONS),
    0xC1: (C1_PROFILE, C1_EXCEPTIONS),
    0xC2: (C2_PROFILE, C2_EXCEPTIONS),
    0xC3: (C3_PROFILE, C3_EXCEPTIONS),
    0xCA: (CA_PROFILE, CA_EXCEPTIONS),
    0xCC: (CC_PROFILE, CC_EXCEPTIONS),
    0xCD: (CD_PROFILE, CD_EXCEPTIONS),
    0xCE: (CE_PROFILE, CE_EXCEPTIONS),
    0xCF: (CF_PROFILE, CF_EXCEPTIONS),
    0xD9: (D9_PROFILE, D9_EXCEPTIONS),
    0xDA: (DA_PROFILE, DA_EXCEPTIONS),
    0xDB: (DB_PROFILE, DB_EXCEPTIONS),
    0xDC: (DC_PROFILE, DC_EXCEPTIONS),
    0xE1: (E1_PROFILE, E1_EXCEPTIONS),
    0xE2: (E2_PROFILE, E2_EXCEPTIONS),
    0xE3: (E3_PROFILE, E3_EXCEPTIONS),
    0xE6: (E6_PROFILE, E6_EXCEPTIONS),
    0xE7: (E7_PROFILE, E7_EXCEPTIONS),
    0xEA: (EA_PROFILE, EA_EXCEPTIONS),
    0xED: (ED_PROFILE, ED_EXCEPTIONS),
    0xF1: (F1_PROFILE, F1_EXCEPTIONS),
    0xFA: (FA_PROFILE, FA_EXCEPTIONS),
    0xFB: (FB_PROFILE, FB_EXCEPTIONS),
    0xFC: (FC_PROFILE, FC_EXCEPTIONS),
    0xFD: (FD_PROFILE, FD_EXCEPTIONS),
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
    "CoverField",
    "DeviceProfile",
    "EqualCondition",
    "FanField",
    "Field",
    "FieldChanges",
    "HumidifierField",
    "LightField",
    "LockField",
    "NotCondition",
    "NumberField",
    "ProfileExceptions",
    "SelectField",
    "SensorField",
    "SpeedRange",
    "SwitchField",
    "VacuumField",
    "WaterHeaterField",
    "apply_exceptions",
    "get_profile",
    "select_profile",
]
