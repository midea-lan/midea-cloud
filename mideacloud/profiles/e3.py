# Copyright 2021 George Zhao and contributors
# SPDX-License-Identifier: MIT

"""Default profile of the 0xE3 appliance."""

from mideacloud.profiles.model import (
    ClimateField,
    DeviceProfile,
    SelectField,
    SensorField,
    SwitchField,
)

E3_PROFILE = DeviceProfile(
    queries=({}, {"query_type": "status"}, {"device_type": "controller"}),
    sensors=(
        SensorField(
            key="out_water_tem",
            device_class="temperature",
            unit="°C",
            state_class="measurement",
        ),
        SensorField(
            key="water_volume",
            device_class="volume",
            unit="L",
            state_class="total_increasing",
        ),
        SensorField(
            key="zero_cold_tem",
            device_class="temperature",
            unit="°C",
            state_class="measurement",
        ),
        SensorField(
            key="bath_out_volume",
            device_class="volume",
            unit="L",
            state_class="total_increasing",
        ),
        SensorField(
            key="return_water_tem",
            device_class="temperature",
            unit="°C",
            state_class="measurement",
        ),
        SensorField(
            key="change_litre",
            device_class="volume",
            unit="L",
            state_class="total_increasing",
        ),
        SensorField(
            key="bathtub_water_level",
            device_class="volume",
            unit="L",
            state_class="total_increasing",
        ),
        SensorField(
            key="temperature",
            device_class="temperature",
            unit="°C",
            state_class="measurement",
        ),
        SensorField(
            key="gas_lift_percent",
            device_class="power_factor",
            unit="%",
            state_class="measurement",
        ),
        SensorField(
            key="person_tem_one",
            device_class="temperature",
            unit="°C",
            state_class="measurement",
        ),
        SensorField(
            key="person_tem_two",
            device_class="temperature",
            unit="°C",
            state_class="measurement",
        ),
        SensorField(
            key="person_tem_three",
            device_class="temperature",
            unit="°C",
            state_class="measurement",
        ),
        SensorField(
            key="in_water_tem",
            device_class="temperature",
            unit="°C",
            state_class="measurement",
        ),
        SensorField(key="error_code", device_class="enum"),
    ),
    switches=(
        SwitchField(key="power", device_class="switch"),
        SwitchField(key="bubble", device_class="switch"),
        SwitchField(key="cold_water", device_class="switch"),
        SwitchField(key="cold_water_master", device_class="switch"),
        SwitchField(key="bathtub", device_class="switch"),
        SwitchField(key="safe", device_class="switch"),
        SwitchField(key="cold_water_dot", device_class="switch"),
        SwitchField(key="change_litre_switch", device_class="switch"),
        SwitchField(key="cold_water_ai", device_class="switch"),
        SwitchField(key="cold_water_pressure", device_class="switch"),
        SwitchField(key="person_mode_one", device_class="switch"),
        SwitchField(key="person_mode_two", device_class="switch"),
        SwitchField(key="person_mode_three", device_class="switch"),
        SwitchField(
            key="lamp_control1_power",
            device_class="switch",
            translation_key="light",
            merge_attributes=("lamp_control2_power", "lamp_control3_power"),
        ),
        SwitchField(
            key="lamp_control2_power",
            device_class="switch",
            merge_attributes=("lamp_control1_power", "lamp_control3_power"),
        ),
        SwitchField(
            key="lamp_control3_power",
            device_class="switch",
            merge_attributes=("lamp_control1_power", "lamp_control2_power"),
        ),
    ),
    selects=(
        SelectField(
            key="mode",
            options={
                "shower": {"mode": "shower"},
                "bath": {"mode": "bath"},
                "mixed": {"mode": "mixed"},
                "eco": {"mode": "eco"},
                "kitchen": {"mode": "kitchen"},
                "thalposis": {"mode": "thalposis"},
                "intelligence": {"mode": "intelligence"},
                "unfreeze": {"mode": "unfreeze"},
                "wash_bowl": {"mode": "wash_bowl"},
                "high_temperature": {"mode": "high_temperature"},
                "baby": {"mode": "baby"},
                "adult": {"mode": "adult"},
                "old": {"mode": "old"},
            },
        ),
        SelectField(
            key="power_level",
            options={
                "low": {"power_level": 0},
                "medium": {"power_level": 1},
                "high": {"power_level": 2},
                "max": {"power_level": 3},
            },
        ),
        SelectField(
            key="type_machine",
            options={
                "standard": {"type_machine": 20},
                "premium": {"type_machine": 21},
                "deluxe": {"type_machine": 22},
            },
        ),
        SelectField(
            key="capacity",
            options={
                "small": {"capacity": 1},
                "medium": {"capacity": 2},
                "large": {"capacity": 3},
            },
        ),
    ),
    climates=(
        ClimateField(
            key="water_heater",
            power="power",
            hvac_modes={"off": {"power": "off"}, "heat": {"power": "on"}},
            target_temperature="temperature",
            current_temperature="out_water_tem",
            min_temp=20,
            max_temp=60,
            precision=0.5,
        ),
    ),
)
