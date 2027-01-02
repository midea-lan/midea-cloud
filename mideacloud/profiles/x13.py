# Copyright 2021 George Zhao and contributors
# SPDX-License-Identifier: MIT

"""Default profile of the 0x13 appliance."""

from mideacloud.profiles.model import (
    Calculation,
    DeviceProfile,
    FanField,
    LightField,
    SpeedRange,
)

X13_PROFILE = DeviceProfile(
    calculate=(
        Calculation(
            output="device_fan_speed",
            inputs=("fan_speed",),
            compute=lambda v: int((int(v["fan_speed"])) / 20) + 1,
        ),
    ),
    calculate_set=(
        Calculation(
            output="fan_speed",
            inputs=("device_fan_speed",),
            compute=lambda v: min(int((int(v["device_fan_speed"]) - 1) * 20 + 1), 100),
        ),
    ),
    fans=(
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
            oscillate="oscillating_switch",
        ),
    ),
    lights=(
        LightField(
            key="light",
            power="led_power",
            brightness="brightness",
            brightness_range=(1, 100),
            color_temp="color_temperature",
            color_temp_range=(0, 100),
            kelvin_range=(2700, 6500),
            effects={
                "work": {"led_scene_light": "work"},
                "eating": {"led_scene_light": "eating"},
                "film": {"led_scene_light": "film"},
                "night": {"led_scene_light": "night"},
                "ledmanual": {"led_scene_light": "ledmanual"},
            },
        ),
    ),
)
