# Copyright 2021 George Zhao and contributors
# SPDX-License-Identifier: MIT

"""Per-model electric water heater profile exceptions."""

from mideacloud.profiles.model import (
    BinarySensorField,
    Calculation,
    ClimateField,
    ProfileExceptions,
    SelectField,
    SensorField,
    SwitchField,
)

_MODELS_510214HB: ProfileExceptions = {
    "calculate": (
        Calculation(
            output="end_time",
            inputs=("end_time_hour", "end_time_minute"),
            compute=lambda v: v["end_time_hour"] * 60 + v["end_time_minute"],
        ),
    ),
    "sensors": {
        "add": (
            SensorField(
                key="temperature",
                device_class="temperature",
                unit="°C",
                state_class="measurement",
                translation_key="temp_set",
            ),
            SensorField(
                key="end_time",
                device_class="duration",
                unit="min",
                state_class="measurement",
            ),
        ),
        "remove": (
            "top_temp",
            "bottom_temp",
            "in_temperature",
            "passwater_lowbyte",
            "passwater_highbyte",
            "rate",
            "cur_rate",
            "sterilize_left_days",
            "uv_sterilize_minute",
            "uv_sterilize_second",
            "screen_light",
            "morning_night_bash",
            "tds_value",
            "heat_water_level",
            "flow",
            "end_time_hour",
            "end_time_minute",
            "wash_temperature",
            "sterilize_cycle_index",
            "discharge_status",
            "water_system",
            "discharge_left_time",
            "mg_remain",
            "waterday_lowbyte",
            "waterday_highbyte",
        ),
    },
    "binary_sensors": {
        "remove": (
            "door_status",
            "limit_error",
            "sensor_error",
            "communication_error",
            "ele_exception",
            "elec_warning",
        ),
    },
    "switches": {
        "add": (
            SwitchField(key="smart_sterilize", device_class="switch"),
            SwitchField(key="eplus", device_class="switch"),
            SwitchField(key="frequency_hot", device_class="switch"),
        ),
        "remove": (
            "ti_protect",
            "auto_off",
            "sleep",
            "memory",
            "safe",
            "water_flow",
            "sterilization",
        ),
    },
    "numbers": {
        "remove": ("water_quality",),
    },
    "climates": {
        "add": (
            ClimateField(
                key="water_heater",
                power="power",
                hvac_modes={"off": {"power": "off"}, "heat": {"power": "on"}},
                target_temperature="temperature",
                current_temperature="cur_temperature",
                min_temp=30,
                max_temp=75,
                precision=1,
            ),
        ),
    },
}

E2_EXCEPTIONS: dict[str, ProfileExceptions] = {
    "510214FN": {
        "calculate": (
            Calculation(
                output="end_time",
                inputs=("end_time_hour", "end_time_minute"),
                compute=lambda v: v["end_time_hour"] * 60 + v["end_time_minute"],
            ),
        ),
        "sensors": {
            "add": (
                SensorField(
                    key="cur_temperature",
                    device_class="temperature",
                    unit="°C",
                    state_class="measurement",
                    translation_key="current_water_temperature",
                ),
                SensorField(
                    key="temperature",
                    device_class="temperature",
                    unit="°C",
                    state_class="measurement",
                    translation_key="target_water_temperature",
                ),
                SensorField(
                    key="heat_water_level",
                    unit="%",
                    state_class="measurement",
                    translation_key="hot_water_amount",
                ),
                SensorField(
                    key="end_time",
                    device_class="duration",
                    unit="min",
                    state_class="measurement",
                    translation_key="heating_remaining_time",
                ),
                SensorField(
                    key="water_quality",
                    state_class="measurement",
                    translation_key="water_quality_score",
                ),
                SensorField(
                    key="error_code", device_class="enum", translation_key="fault_code"
                ),
            ),
            "remove": (
                "top_temp",
                "bottom_temp",
                "passwater_lowbyte",
                "passwater_highbyte",
                "rate",
                "cur_rate",
                "sterilize_left_days",
                "uv_sterilize_minute",
                "uv_sterilize_second",
                "screen_light",
                "morning_night_bash",
                "tds_value",
                "flow",
                "end_time_hour",
                "end_time_minute",
                "wash_temperature",
                "sterilize_cycle_index",
                "discharge_status",
                "water_system",
                "discharge_left_time",
                "mg_remain",
                "waterday_lowbyte",
                "waterday_highbyte",
            ),
        },
        "binary_sensors": {
            "add": (
                BinarySensorField(
                    key="communication_error",
                    device_class="problem",
                    translation_key="communication_exception",
                ),
                BinarySensorField(
                    key="sensor_error",
                    device_class="problem",
                    translation_key="sensor_exception",
                ),
                BinarySensorField(
                    key="limit_error",
                    device_class="problem",
                    translation_key="limit_exception",
                ),
                BinarySensorField(
                    key="ele_exception",
                    device_class="problem",
                    translation_key="mains_power_exception",
                ),
                BinarySensorField(
                    key="elec_warning",
                    device_class="problem",
                    translation_key="electrical_warning",
                ),
            ),
            "remove": ("door_status",),
        },
        "switches": {
            "add": (
                SwitchField(
                    key="eplus", device_class="switch", translation_key="e_capacity"
                ),
                SwitchField(
                    key="efficient",
                    device_class="switch",
                    translation_key="low_energy_save",
                ),
                SwitchField(
                    key="night",
                    device_class="switch",
                    translation_key="night_electricity_cloud",
                ),
                SwitchField(
                    key="sterilization",
                    device_class="switch",
                    translation_key="sterilize_high_temp",
                ),
            ),
            "remove": (
                "ti_protect",
                "auto_off",
                "protect",
                "sleep",
                "memory",
                "safe",
                "water_flow",
            ),
        },
        "selects": {
            "add": (
                SelectField(
                    key="heat",
                    options={
                        "half": {"half_heat": "on", "whole_heat": "off"},
                        "whole": {"half_heat": "off", "whole_heat": "on"},
                    },
                    translation_key="heating_capacity",
                ),
            ),
        },
        "numbers": {
            "remove": ("water_quality",),
        },
        "climates": {
            "add": (
                ClimateField(
                    key="water_heater",
                    power="power",
                    hvac_modes={"off": {"power": "off"}, "heat": {"power": "on"}},
                    target_temperature="temperature",
                    current_temperature="cur_temperature",
                    min_temp=30,
                    max_temp=75,
                    precision=1,
                ),
            ),
        },
    },
    "510214HB": _MODELS_510214HB,
    "5102152H": _MODELS_510214HB,
    "51001938": {
        "calculate": (
            Calculation(
                output="end_time",
                inputs=("end_time_hour", "end_time_minute"),
                compute=lambda v: v["end_time_hour"] * 60 + v["end_time_minute"],
            ),
        ),
        "sensors": {
            "add": (
                SensorField(
                    key="temperature",
                    device_class="temperature",
                    unit="°C",
                    state_class="measurement",
                    translation_key="temp_set",
                ),
                SensorField(
                    key="end_time",
                    device_class="duration",
                    unit="min",
                    state_class="measurement",
                ),
            ),
            "remove": (
                "top_temp",
                "bottom_temp",
                "in_temperature",
                "passwater_lowbyte",
                "passwater_highbyte",
                "rate",
                "cur_rate",
                "sterilize_left_days",
                "uv_sterilize_minute",
                "uv_sterilize_second",
                "screen_light",
                "morning_night_bash",
                "tds_value",
                "heat_water_level",
                "flow",
                "end_time_hour",
                "end_time_minute",
                "wash_temperature",
                "sterilize_cycle_index",
                "discharge_status",
                "water_system",
                "discharge_left_time",
                "mg_remain",
                "waterday_lowbyte",
                "waterday_highbyte",
            ),
        },
        "binary_sensors": {
            "remove": (
                "door_status",
                "limit_error",
                "sensor_error",
                "communication_error",
                "ele_exception",
                "elec_warning",
            ),
        },
        "switches": {
            "add": (
                SwitchField(key="efficient", device_class="switch"),
                SwitchField(key="frequency_hot", device_class="switch"),
            ),
            "remove": (
                "ti_protect",
                "protect",
                "sleep",
                "memory",
                "safe",
                "water_flow",
                "sterilization",
            ),
        },
        "numbers": {
            "remove": ("water_quality",),
        },
        "climates": {
            "add": (
                ClimateField(
                    key="water_heater",
                    power="power",
                    hvac_modes={"off": {"power": "off"}, "heat": {"power": "on"}},
                    target_temperature="temperature",
                    current_temperature="cur_temperature",
                    min_temp=30,
                    max_temp=75,
                    precision=1,
                ),
            ),
        },
    },
}
