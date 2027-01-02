# Copyright 2021 George Zhao and contributors
# SPDX-License-Identifier: MIT

"""Default profile of the 0x44 appliance."""

from mideacloud.profiles.model import (
    BinarySensorField,
    ClimateField,
    DeviceProfile,
    NumberField,
    SelectField,
    SensorField,
    SwitchField,
)

X44_PROFILE = DeviceProfile(
    sensors=(
        SensorField(
            key="dry_remain_time",
            device_class="duration",
            unit="min",
            state_class="measurement",
        ),
        SensorField(
            key="screen_temperature_sensor_value",
            device_class="temperature",
            unit_attribute="temperature_unit",
            unit="°C",
            state_class="measurement",
            translation_key="indoor_temperature",
        ),
        SensorField(
            key="screen_humidity_sensor_value",
            device_class="humidity",
            unit="%",
            state_class="measurement",
            translation_key="indoor_humidity",
        ),
    ),
    binary_sensors=(
        BinarySensorField(
            key="outdoor_compressor_operating_status", device_class="running"
        ),
        BinarySensorField(key="indoor_fan_run_status", device_class="running"),
    ),
    switches=(
        SwitchField(key="eco", device_class="switch"),
        SwitchField(key="ptc", device_class="switch"),
        SwitchField(key="digital_display", device_class="switch"),
        SwitchField(key="voice_control", device_class="switch"),
        SwitchField(key="voice_control_speaking", device_class="switch"),
        SwitchField(key="mute_voice", device_class="switch"),
    ),
    selects=(
        SelectField(
            key="dry_time_interval",
            options={
                "15min": {"dry_time_interval": 15},
                "30min": {"dry_time_interval": 30},
                "45min": {"dry_time_interval": 45},
                "60min": {"dry_time_interval": 60},
            },
        ),
    ),
    numbers=(
        NumberField(
            key="auto_temperature_lower_limit",
            attribute="control_function_set_temperature_lower_limit",
            min="set_temperature_lower_limit",
            max="set_temperature_upper_limit",
            step=1,
        ),
        NumberField(
            key="auto_temperature_upper_limit",
            attribute="control_function_set_temperature_upper_limit",
            min="set_temperature_lower_limit",
            max="set_temperature_upper_limit",
            step=1,
        ),
    ),
    climates=(
        ClimateField(
            key="thermostat",
            power="power",
            hvac_modes={
                "off": {"power": "off"},
                "auto": {"power": "on", "mode": 1},
                "cool": {"power": "on", "mode": 2},
                "dry": {"power": "on", "mode": 3},
                "heat": {"power": "on", "mode": 4},
                "fan_only": {"power": "on", "mode": 5},
            },
            preset_modes={
                "none": {"eco": "off", "strong_wind": "off"},
                "eco": {"eco": "on"},
                "boost": {"strong_wind": "on"},
            },
            fan_modes={
                "low": {"wind_speed": 30},
                "medium": {"wind_speed": 60},
                "high": {"wind_speed": 90},
                "auto": {"wind_speed": 102},
            },
            fan_lock_hvac_modes=("auto",),
            target_temperature="temperature",
            target_temperature_low="control_function_set_temperature_lower_limit",
            target_temperature_high="control_function_set_temperature_upper_limit",
            range_hvac_modes=("auto",),
            current_temperature="screen_temperature_sensor_value",
            aux_heat="ptc",
            min_temp="set_temperature_lower_limit",
            max_temp="set_temperature_upper_limit",
            unit_attribute="temperature_unit",
            precision=1,
            action_compressor="outdoor_compressor_operating_status",
            action_fan="indoor_fan_run_status",
            action_direction="auto_mode_actual_operating_status",
        ),
    ),
)
