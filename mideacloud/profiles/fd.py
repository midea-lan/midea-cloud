# Copyright 2021 George Zhao and contributors
# SPDX-License-Identifier: MIT

"""Default profile of the 0xFD appliance."""

from mideacloud.profiles.model import (
    BinarySensorField,
    DeviceProfile,
    HumidifierField,
    SelectField,
    SensorField,
    SwitchField,
)

FD_PROFILE = DeviceProfile(
    centralized=(
        "power",
        "disinfect_on_off",
        "netIons_on_off",
        "airDry_on_off",
        "wind_gear",
        "wind_speed",
        "light_color",
        "bright_led",
        "humidity_mode",
        "tank_status",
        "humidity",
        "cur_humidity",
    ),
    sensors=(
        SensorField(
            key="running_percent",
            device_class="power_factor",
            unit="%",
            state_class="measurement",
        ),
        SensorField(key="error_code", device_class="enum"),
        SensorField(
            key="cur_temperature",
            device_class="temperature",
            unit="°C",
            state_class="measurement",
        ),
        SensorField(
            key="sensor_battery",
            device_class="battery",
            unit="%",
            state_class="measurement",
        ),
        SensorField(
            key="sensor_humidify",
            device_class="humidity",
            unit="%",
            state_class="measurement",
        ),
        SensorField(
            key="sensor_temperature",
            device_class="temperature",
            unit="°C",
            state_class="measurement",
        ),
        SensorField(
            key="air_dry_left_time",
            device_class="duration",
            unit="min",
            state_class="measurement",
        ),
        SensorField(
            key="time_on",
            device_class="duration",
            unit="min",
            state_class="measurement",
        ),
        SensorField(
            key="time_off",
            device_class="duration",
            unit="min",
            state_class="measurement",
        ),
        SensorField(key="tank_status", unit="%", state_class="measurement"),
    ),
    binary_sensors=(BinarySensorField(key="add_water_flag", device_class="problem"),),
    switches=(
        SwitchField(
            key="netIons_on_off",
            device_class="switch",
            translation_key="netions_on_off",
        ),
        SwitchField(
            key="airDry_on_off", device_class="switch", translation_key="airdry_on_off"
        ),
        SwitchField(key="power", device_class="switch"),
        SwitchField(key="buzzer", device_class="switch"),
        SwitchField(key="power_on_timer", device_class="switch"),
        SwitchField(key="power_off_timer", device_class="switch"),
    ),
    selects=(
        SelectField(
            key="humidity_mode",
            options={
                "manual": {"humidity_mode": "manual"},
                "moist_skin": {"humidity_mode": "moist_skin"},
                "sleep": {"humidity_mode": "sleep"},
            },
        ),
        SelectField(
            key="wind_gear",
            options={
                "low": {"wind_gear": "low"},
                "medium": {"wind_gear": "medium"},
                "high": {"wind_gear": "high"},
                "auto": {"wind_gear": "auto"},
            },
            ignore_values=("invalid",),
        ),
        SelectField(
            key="wind_speed",
            options={
                "low": {"wind_speed": "low"},
                "medium": {"wind_speed": "medium"},
                "high": {"wind_speed": "high"},
                "auto": {"wind_speed": "auto"},
            },
            ignore_values=("invalid",),
        ),
        SelectField(
            key="light_color",
            options={"warm": {"light_color": "warm"}, "off": {"light_color": "off"}},
        ),
        SelectField(
            key="bright_led",
            options={
                "light": {"bright_led": "light"},
                "dark": {"bright_led": "dark"},
                "exit": {"bright_led": "exit"},
            },
        ),
    ),
    humidifiers=(
        HumidifierField(
            key="humidifier",
            device_class="humidifier",
            power="power",
            target_humidity="humidity",
            current_humidity="cur_humidity",
            min_humidity=30,
            max_humidity=80,
            modes={
                "manual": {"humidity_mode": "manual"},
                "moist_skin": {"humidity_mode": "moist_skin"},
                "sleep": {"humidity_mode": "sleep"},
            },
        ),
    ),
)
