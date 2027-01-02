# Copyright 2021 George Zhao and contributors
# SPDX-License-Identifier: MIT

"""Default profile of the 0xCE appliance."""

from mideacloud.profiles.model import (
    DeviceProfile,
    SelectField,
    SensorField,
    SwitchField,
)

CE_PROFILE = DeviceProfile(
    centralized=("power", "mode_state", "fan_set", "room_temp_value", "humidity_set"),
    sensors=(
        SensorField(
            key="room_temp_value",
            device_class="temperature",
            unit="°C",
            state_class="measurement",
        ),
        SensorField(
            key="clean_net_used_time",
            device_class="duration",
            unit="h",
            state_class="measurement",
        ),
        SensorField(
            key="change_net_used_time",
            device_class="duration",
            unit="h",
            state_class="measurement",
        ),
        SensorField(
            key="tvoc_value",
            device_class="volatile_organic_compounds",
            unit="mg/m³",
            state_class="measurement",
        ),
        SensorField(
            key="change_set_real_time",
            device_class="duration",
            unit="h",
            state_class="measurement",
        ),
        SensorField(
            key="clean_set_real_time",
            device_class="duration",
            unit="h",
            state_class="measurement",
        ),
        SensorField(key="error_code", device_class="enum"),
        SensorField(
            key="humidity_set",
            device_class="humidity",
            unit="%",
            state_class="measurement",
        ),
        SensorField(
            key="room_aqi_value", device_class="aqi", state_class="measurement"
        ),
        SensorField(
            key="change_net_set_time",
            device_class="duration",
            unit="h",
            state_class="measurement",
        ),
        SensorField(
            key="clean_net_set_time",
            device_class="duration",
            unit="h",
            state_class="measurement",
        ),
        SensorField(
            key="humidity_value",
            device_class="humidity",
            unit="%",
            state_class="measurement",
        ),
        SensorField(
            key="hcho_value",
            device_class="volatile_organic_compounds",
            unit="mg/m³",
            state_class="measurement",
        ),
        SensorField(
            key="pm25_value",
            device_class="pm25",
            unit="μg/m³",
            state_class="measurement",
        ),
        SensorField(
            key="co2_value",
            device_class="carbon_dioxide",
            unit="ppm",
            state_class="measurement",
        ),
        SensorField(key="machine_type", device_class="enum"),
    ),
    switches=(
        SwitchField(key="lock_state", device_class="switch"),
        SwitchField(key="esp_state", device_class="switch"),
        SwitchField(key="passby_enable", device_class="switch"),
        SwitchField(key="preheat_enable", device_class="switch"),
        SwitchField(key="remain_able", device_class="switch"),
        SwitchField(key="hcho_check_enable", device_class="switch"),
        SwitchField(key="co2_check_enable", device_class="switch"),
        SwitchField(key="function_set_link", device_class="switch"),
        SwitchField(key="function_set_sleep", device_class="switch"),
        SwitchField(key="function_set_energy_save", device_class="switch"),
        SwitchField(key="function_set_prheat", device_class="switch"),
        SwitchField(key="function_set_ultimate", device_class="switch"),
        SwitchField(key="clean_net_clean_flg", device_class="switch"),
        SwitchField(key="change_net_change_flg", device_class="switch"),
        SwitchField(key="condensation_state", device_class="switch"),
        SwitchField(key="humidity_state", device_class="switch"),
        SwitchField(key="preheat_state", device_class="switch"),
        SwitchField(key="esp_enable", device_class="switch"),
        SwitchField(key="pm25_check_enable", device_class="switch"),
        SwitchField(key="timer_state", device_class="switch"),
        SwitchField(key="power", device_class="switch"),
        SwitchField(key="freeze_state", device_class="switch"),
        SwitchField(key="humidity_check_enable", device_class="switch"),
    ),
    selects=(
        SelectField(
            key="mode_state",
            options={
                "passby": {"mode_state": "passby"},
                "auto": {"mode_state": "auto"},
                "manual": {"mode_state": "manual"},
                "sleep": {"mode_state": "sleep"},
                "energy_save": {"mode_state": "energy_save"},
                "ultimate": {"mode_state": "ultimate"},
            },
        ),
        SelectField(
            key="fan_set",
            options={
                "off": {"fan_set": "0"},
                "low": {"fan_set": "1"},
                "medium": {"fan_set": "2"},
                "high": {"fan_set": "3"},
                "auto": {"fan_set": "4"},
            },
        ),
    ),
)
