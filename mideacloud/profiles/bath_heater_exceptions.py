# Copyright 2021 George Zhao and contributors
# SPDX-License-Identifier: MIT

"""Per-model bath heater profile exceptions."""

from mideacloud.profiles.model import (
    BinarySensorField,
    ClimateField,
    LightField,
    NumberField,
    ProfileExceptions,
    SelectField,
    SensorField,
    SwitchField,
)

X26_EXCEPTIONS: dict[str, ProfileExceptions] = {
    "category:bath_heater": {
        "centralized": (),
        "sensors": {
            "add": (
                SensorField(
                    key="night_light_brightness", unit="%", state_class="measurement"
                ),
                SensorField(
                    key="main_light_brightness", unit="%", state_class="measurement"
                ),
                SensorField(
                    key="current_temperature",
                    device_class="temperature",
                    unit="°C",
                    state_class="measurement",
                    translation_key="cur_temperature",
                ),
            ),
            "remove": (
                "drying_time",
                "bath_heating_time",
                "delay_time",
                "bath_temperature",
                "blowing_speed",
            ),
        },
        "binary_sensors": {
            "add": (
                BinarySensorField(key="current_radar_status", device_class="occupancy"),
            ),
        },
        "switches": {
            "add": (SwitchField(key="radar_induction_enable", device_class="switch"),),
            "remove": (
                "function_led_enable",
                "smelly_trigger",
                "delay_enable",
                "digit_led_enable",
                "dehumidity_trigger",
            ),
        },
        "selects": {
            "remove": (
                "blowing_direction",
                "heating_direction",
                "mode",
                "bath_direction",
                "drying_direction",
            ),
        },
        "numbers": {
            "add": (
                NumberField(key="bath_temperature", min=30, max=42, step=1, unit="°C"),
                NumberField(
                    key="heating_temperature", min=30, max=42, step=1, unit="°C"
                ),
                NumberField(
                    key="main_light_brightness", min=10, max=100, step=1, unit="%"
                ),
                NumberField(
                    key="radar_induction_closing_time", min=1, max=5, step=1, unit="min"
                ),
            ),
        },
        "climates": {
            "add": (
                ClimateField(
                    key="bath_heater",
                    hvac_modes={"off": {"mode": "close_all"}},
                    preset_modes={
                        "close": {"mode": "close_all"},
                        "heating": {"mode": "heating"},
                        "bath": {"mode": "bath"},
                        "ventilation": {"mode": "ventilation"},
                        "drying": {"mode": "drying"},
                        "blowing": {"mode": "blowing"},
                    },
                    preset_target_temperatures={
                        "heating": "heating_temperature",
                        "bath": "bath_temperature",
                    },
                    current_temperature="current_temperature",
                    preset_fan_modes={
                        "ventilation": {
                            "silent": {"ventilation_speed": "29"},
                            "soft_wind": {"ventilation_speed": "42"},
                            "standard": {"ventilation_speed": "56"},
                            "strong": {"ventilation_speed": "69"},
                            "storm": {"ventilation_speed": "83"},
                        },
                        "blowing": {
                            "silent": {"blowing_speed": "29"},
                            "soft_wind": {"blowing_speed": "38"},
                            "standard": {"blowing_speed": "52"},
                            "strong": {"blowing_speed": "60"},
                            "storm": {"blowing_speed": "69"},
                        },
                    },
                    preset_swing_modes={
                        "heating": {
                            "60": {"heating_direction": "60"},
                            "70": {"heating_direction": "70"},
                            "80": {"heating_direction": "80"},
                            "90": {"heating_direction": "90"},
                            "100": {"heating_direction": "100"},
                            "110": {"heating_direction": "110"},
                            "120": {"heating_direction": "120"},
                            "swing": {"heating_direction": "253"},
                        },
                        "bath": {
                            "60": {"bath_direction": "60"},
                            "70": {"bath_direction": "70"},
                            "80": {"bath_direction": "80"},
                            "90": {"bath_direction": "90"},
                            "100": {"bath_direction": "100"},
                            "110": {"bath_direction": "110"},
                            "120": {"bath_direction": "120"},
                            "swing": {"bath_direction": "253"},
                        },
                        "ventilation": {
                            "60": {"blowing_direction": "60"},
                            "70": {"blowing_direction": "70"},
                            "80": {"blowing_direction": "80"},
                            "90": {"blowing_direction": "90"},
                            "100": {"blowing_direction": "100"},
                            "110": {"blowing_direction": "110"},
                            "120": {"blowing_direction": "120"},
                            "swing": {"blowing_direction": "253"},
                        },
                        "drying": {
                            "60": {"drying_direction": "60"},
                            "70": {"drying_direction": "70"},
                            "80": {"drying_direction": "80"},
                            "90": {"drying_direction": "90"},
                            "100": {"drying_direction": "100"},
                            "110": {"drying_direction": "110"},
                            "120": {"drying_direction": "120"},
                            "swing": {"drying_direction": "253"},
                        },
                    },
                    min_temp=30,
                    max_temp=42,
                    precision=1,
                    preset_hvac_modes={
                        "close": "off",
                        "heating": "heat",
                        "bath": "heat",
                        "ventilation": "auto",
                        "drying": "dry",
                        "blowing": "fan_only",
                    },
                ),
            ),
        },
        "lights": {
            "add": (
                LightField(
                    key="main_light",
                    power="light_mode",
                    brightness="main_light_brightness",
                    brightness_range=(10, 100),
                    rationale=("close_all", "main_light"),
                ),
                LightField(
                    key="night_light",
                    power="light_mode",
                    brightness="night_light_brightness",
                    brightness_range=(5, 30),
                    rationale=("close_all", "night_light"),
                ),
            ),
        },
    },
    "M0100040": {
        "centralized": (),
        "sensors": {
            "add": (
                SensorField(
                    key="night_light_brightness", unit="%", state_class="measurement"
                ),
                SensorField(
                    key="main_light_brightness", unit="%", state_class="measurement"
                ),
            ),
            "remove": (
                "drying_time",
                "bath_heating_time",
                "bath_temperature",
                "blowing_speed",
            ),
        },
        "switches": {
            "add": (SwitchField(key="radar_induction_enable", device_class="switch"),),
            "remove": (
                "function_led_enable",
                "smelly_trigger",
                "delay_enable",
                "digit_led_enable",
                "dehumidity_trigger",
            ),
        },
        "selects": {
            "add": (
                SelectField(
                    key="wind_direction",
                    options={
                        "60": {
                            "heating_direction": "60",
                            "bath_direction": "60",
                            "blowing_direction": "60",
                            "drying_direction": "60",
                        },
                        "70": {
                            "heating_direction": "70",
                            "bath_direction": "70",
                            "blowing_direction": "70",
                            "drying_direction": "70",
                        },
                        "80": {
                            "heating_direction": "80",
                            "bath_direction": "80",
                            "blowing_direction": "80",
                            "drying_direction": "80",
                        },
                        "90": {
                            "heating_direction": "90",
                            "bath_direction": "90",
                            "blowing_direction": "90",
                            "drying_direction": "90",
                        },
                        "100": {
                            "heating_direction": "100",
                            "bath_direction": "100",
                            "blowing_direction": "100",
                            "drying_direction": "100",
                        },
                        "110": {
                            "heating_direction": "110",
                            "bath_direction": "110",
                            "blowing_direction": "110",
                            "drying_direction": "110",
                        },
                        "120": {
                            "heating_direction": "120",
                            "bath_direction": "120",
                            "blowing_direction": "120",
                            "drying_direction": "120",
                        },
                        "swing": {
                            "heating_direction": "253",
                            "bath_direction": "253",
                            "blowing_direction": "253",
                            "drying_direction": "253",
                        },
                    },
                ),
                SelectField(
                    key="mode",
                    options={
                        "close_all": {"mode": "close_all"},
                        "heating": {"mode": "heating"},
                        "bath": {"mode": "bath"},
                        "blowing": {"mode": "blowing"},
                        "ventilation": {"mode": "ventilation"},
                        "drying": {"mode": "drying"},
                    },
                ),
            ),
            "remove": (
                "blowing_direction",
                "heating_direction",
                "bath_direction",
                "drying_direction",
            ),
        },
        "numbers": {
            "add": (
                NumberField(key="bath_temperature", min=30, max=42, step=1, unit="°C"),
                NumberField(
                    key="heating_temperature", min=30, max=42, step=1, unit="°C"
                ),
                NumberField(
                    key="main_light_brightness", min=10, max=100, step=1, unit="%"
                ),
                NumberField(
                    key="radar_induction_closing_time", min=1, max=5, step=1, unit="min"
                ),
            ),
        },
    },
    "M0100064": {
        "centralized": (),
        "sensors": {
            "add": (
                SensorField(key="blowing_speed", state_class="measurement"),
                SensorField(key="ventilation_speed", state_class="measurement"),
                SensorField(key="smelly_level", state_class="measurement"),
                SensorField(
                    key="night_light_brightness", unit="%", state_class="measurement"
                ),
                SensorField(
                    key="main_light_brightness", unit="%", state_class="measurement"
                ),
                SensorField(
                    key="current_temperature",
                    device_class="temperature",
                    unit="°C",
                    state_class="measurement",
                    translation_key="cur_temperature",
                ),
            ),
            "remove": ("bath_temperature",),
        },
        "binary_sensors": {
            "add": (
                BinarySensorField(key="smelly_trigger", device_class="problem"),
                BinarySensorField(key="dehumidity_trigger", device_class="running"),
                BinarySensorField(key="current_radar_status", device_class="occupancy"),
            ),
        },
        "switches": {
            "add": (
                SwitchField(key="anion_enable", device_class="switch"),
                SwitchField(key="smelly_enable", device_class="switch"),
                SwitchField(key="radar_induction_enable", device_class="switch"),
            ),
            "remove": ("smelly_trigger", "dehumidity_trigger"),
        },
        "selects": {
            "add": (
                SelectField(
                    key="smelly_threshold",
                    options={
                        "high": {"smelly_threshold": 1},
                        "medium": {"smelly_threshold": 2},
                        "low": {"smelly_threshold": 3},
                    },
                    ignore_values=(255, "ff"),
                ),
            ),
            "remove": (
                "blowing_direction",
                "heating_direction",
                "mode",
                "bath_direction",
                "drying_direction",
            ),
        },
        "numbers": {
            "add": (
                NumberField(key="bath_temperature", min=30, max=42, step=1, unit="°C"),
                NumberField(
                    key="heating_temperature", min=30, max=42, step=1, unit="°C"
                ),
                NumberField(
                    key="main_light_brightness", min=10, max=100, step=1, unit="%"
                ),
                NumberField(
                    key="radar_induction_closing_time", min=1, max=5, step=1, unit="min"
                ),
            ),
        },
        "climates": {
            "add": (
                ClimateField(
                    key="bath_heater",
                    hvac_modes={"off": {"mode": "close_all"}},
                    preset_modes={
                        "close": {"mode": "close_all"},
                        "heating": {"mode": "heating"},
                        "bath": {"mode": "bath"},
                        "ventilation": {"mode": "ventilation"},
                        "drying": {"mode": "drying"},
                        "blowing": {"mode": "blowing"},
                    },
                    preset_target_temperatures={
                        "heating": "heating_temperature",
                        "bath": "bath_temperature",
                    },
                    current_temperature="current_temperature",
                    preset_fan_modes={
                        "ventilation": {
                            "silent": {"ventilation_speed": "29"},
                            "soft_wind": {"ventilation_speed": "42"},
                            "standard": {"ventilation_speed": "56"},
                            "strong": {"ventilation_speed": "69"},
                            "storm": {"ventilation_speed": "83"},
                        },
                        "blowing": {
                            "silent": {"blowing_speed": "29"},
                            "soft_wind": {"blowing_speed": "38"},
                            "standard": {"blowing_speed": "52"},
                            "strong": {"blowing_speed": "60"},
                            "storm": {"blowing_speed": "69"},
                        },
                    },
                    preset_swing_modes={
                        "heating": {
                            "60": {"heating_direction": "60"},
                            "70": {"heating_direction": "70"},
                            "80": {"heating_direction": "80"},
                            "90": {"heating_direction": "90"},
                            "100": {"heating_direction": "100"},
                            "110": {"heating_direction": "110"},
                            "120": {"heating_direction": "120"},
                            "swing": {"heating_direction": "253"},
                        },
                        "bath": {
                            "60": {"bath_direction": "60"},
                            "70": {"bath_direction": "70"},
                            "80": {"bath_direction": "80"},
                            "90": {"bath_direction": "90"},
                            "100": {"bath_direction": "100"},
                            "110": {"bath_direction": "110"},
                            "120": {"bath_direction": "120"},
                            "swing": {"bath_direction": "253"},
                        },
                        "ventilation": {
                            "60": {"blowing_direction": "60"},
                            "70": {"blowing_direction": "70"},
                            "80": {"blowing_direction": "80"},
                            "90": {"blowing_direction": "90"},
                            "100": {"blowing_direction": "100"},
                            "110": {"blowing_direction": "110"},
                            "120": {"blowing_direction": "120"},
                            "swing": {"blowing_direction": "253"},
                        },
                        "drying": {
                            "60": {"drying_direction": "60"},
                            "70": {"drying_direction": "70"},
                            "80": {"drying_direction": "80"},
                            "90": {"drying_direction": "90"},
                            "100": {"drying_direction": "100"},
                            "110": {"drying_direction": "110"},
                            "120": {"drying_direction": "120"},
                            "swing": {"drying_direction": "253"},
                        },
                    },
                    min_temp=30,
                    max_temp=42,
                    precision=1,
                    preset_hvac_modes={
                        "close": "off",
                        "heating": "heat",
                        "bath": "heat",
                        "ventilation": "auto",
                        "drying": "dry",
                        "blowing": "fan_only",
                    },
                ),
            ),
        },
        "lights": {
            "add": (
                LightField(
                    key="main_light",
                    power="light_mode",
                    brightness="main_light_brightness",
                    brightness_range=(10, 100),
                    rationale=("close_all", "main_light"),
                ),
                LightField(
                    key="night_light",
                    power="light_mode",
                    brightness="night_light_brightness",
                    brightness_range=(5, 30),
                    rationale=("close_all", "night_light"),
                ),
            ),
        },
    },
}
