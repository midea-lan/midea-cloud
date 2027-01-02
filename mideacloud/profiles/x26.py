# Copyright 2021 George Zhao and contributors
# SPDX-License-Identifier: MIT

"""Default profile of the 0x26 appliance."""

from mideacloud.profiles.model import (
    DeviceProfile,
    SelectField,
    SensorField,
    SwitchField,
)

X26_PROFILE = DeviceProfile(
    centralized=(
        "blowing_direction",
        "function_led_enable",
        "smelly_trigger",
        "subpacket_type",
        "heating_direction",
        "light_mode",
        "drying_time",
        "wifi_led_enable",
        "mode",
        "night_light_brightness",
        "bath_heating_time",
        "bath_direction",
        "delay_enable",
        "main_light_brightness",
        "current_temperature",
        "digit_led_enable",
        "version",
        "dehumidity_trigger",
        "delay_time",
        "bath_temperature",
        "blowing_speed",
    ),
    sensors=(
        SensorField(
            key="drying_time",
            device_class="duration",
            unit="min",
            state_class="measurement",
        ),
        SensorField(key="night_light_brightness", device_class="enum"),
        SensorField(
            key="bath_heating_time",
            device_class="duration",
            unit="min",
            state_class="measurement",
        ),
        SensorField(key="main_light_brightness", device_class="enum"),
        SensorField(
            key="current_temperature",
            device_class="temperature",
            unit="°C",
            state_class="measurement",
        ),
        SensorField(
            key="delay_time",
            device_class="duration",
            unit="min",
            state_class="measurement",
        ),
        SensorField(
            key="bath_temperature",
            device_class="temperature",
            unit="°C",
            state_class="measurement",
        ),
        SensorField(key="blowing_speed", device_class="enum"),
    ),
    switches=(
        SwitchField(key="function_led_enable", device_class="switch"),
        SwitchField(key="smelly_trigger", device_class="switch"),
        SwitchField(key="wifi_led_enable", device_class="switch"),
        SwitchField(key="delay_enable", device_class="switch"),
        SwitchField(key="digit_led_enable", device_class="switch"),
        SwitchField(key="dehumidity_trigger", device_class="switch"),
    ),
    selects=(
        SelectField(
            key="blowing_direction",
            options={
                "0": {"blowing_direction": 0},
                "45": {"blowing_direction": 45},
                "90": {"blowing_direction": 90},
                "135": {"blowing_direction": 135},
                "180": {"blowing_direction": 180},
                "225": {"blowing_direction": 225},
                "253": {"blowing_direction": 253},
            },
        ),
        SelectField(
            key="heating_direction",
            options={
                "0": {"heating_direction": 0},
                "45": {"heating_direction": 45},
                "90": {"heating_direction": 90},
                "135": {"heating_direction": 135},
                "180": {"heating_direction": 180},
                "225": {"heating_direction": 225},
                "253": {"heating_direction": 253},
            },
        ),
        SelectField(
            key="light_mode",
            options={
                "close_all": {"light_mode": "close_all"},
                "night_light": {"light_mode": "night_light"},
                "main_light": {"light_mode": "main_light"},
            },
        ),
        SelectField(
            key="mode",
            options={
                "close_all": {"mode": "close_all"},
                "strong_heating": {"mode": "strong_heating"},
                "weak_heating": {"mode": "weak_heating"},
                "heating": {"mode": "heating"},
                "bath": {"mode": "bath"},
                "soft_wind": {"mode": "soft_wind"},
                "ventilation": {"mode": "ventilation"},
                "morning_ventilation": {"mode": "morning_ventilation"},
                "drying": {"mode": "drying"},
                "blowing": {"mode": "blowing"},
                "drying_safe_power": {"mode": "drying_safe_power"},
                "drying_fast": {"mode": "drying_fast"},
            },
        ),
        SelectField(
            key="bath_direction",
            options={
                "0": {"bath_direction": 0},
                "45": {"bath_direction": 45},
                "90": {"bath_direction": 90},
                "135": {"bath_direction": 135},
                "180": {"bath_direction": 180},
                "225": {"bath_direction": 225},
                "253": {"bath_direction": 253},
            },
        ),
        SelectField(
            key="drying_direction",
            options={
                "0": {"drying_direction": 0},
                "45": {"drying_direction": 45},
                "90": {"drying_direction": 90},
                "135": {"drying_direction": 135},
                "180": {"drying_direction": 180},
                "225": {"drying_direction": 225},
                "253": {"drying_direction": 253},
            },
        ),
    ),
)
