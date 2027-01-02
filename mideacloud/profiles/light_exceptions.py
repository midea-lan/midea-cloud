# Copyright 2021 George Zhao and contributors
# SPDX-License-Identifier: MIT

"""Per-model light profile exceptions."""

from mideacloud.profiles.model import (
    ClimateField,
    FanField,
    LightField,
    NumberField,
    ProfileExceptions,
    SpeedRange,
)

X13_EXCEPTIONS: dict[str, ProfileExceptions] = {
    "79010863": {
        "climates": {
            "add": (
                ClimateField(
                    key="thermostat",
                    hvac_modes={
                        "off": {"fan_scene": "fanmanual"},
                        "auto": {"fan_power": "on", "fan_scene": "const_temperature"},
                    },
                    target_temperature="const_temperature_value",
                    current_temperature="indoor_temperature",
                    min_temp=20,
                    max_temp=35,
                    precision=1,
                ),
            ),
        },
        "fans": {
            "add": (
                FanField(
                    key="fan",
                    power="fan_power",
                    speeds=SpeedRange(attribute="device_fan_speed", low=1, high=6),
                    preset_modes={
                        "breathing_wind": {"fan_scene": "breathing_wind"},
                        "const_temperature": {"fan_scene": "const_temperature"},
                        "fanmanual": {"fan_scene": "fanmanual"},
                        "baby_wind": {"fan_scene": "baby_wind"},
                        "sleep_wind": {"fan_scene": "sleep_wind"},
                        "forest_wind": {"fan_scene": "forest_wind"},
                    },
                    directions={
                        "forward": {"arround_dir": "1"},
                        "reverse": {"arround_dir": "0"},
                    },
                ),
            ),
        },
    },
    "22222222": {
        "calculate": (),
        "calculate_set": (),
        "numbers": {
            "add": (
                NumberField(key="delay_light_off", min=0, max=60, step=1, unit="min"),
            ),
        },
        "fans": {
            "remove": ("fan",),
        },
        "lights": {
            "add": (
                LightField(
                    key="light",
                    power="power",
                    brightness="brightness",
                    brightness_range=(0, 255),
                    color_temp="color_temperature",
                    color_temp_range=(0, 255),
                    kelvin_range=(2700, 6500),
                    effects={
                        "night": {"scene_light": "night"},
                        "read": {"scene_light": "read"},
                        "mild": {"scene_light": "mild"},
                        "life": {"scene_light": "life"},
                        "film": {"scene_light": "film"},
                        "manual": {"scene_light": "manual"},
                    },
                ),
            ),
        },
    },
}
