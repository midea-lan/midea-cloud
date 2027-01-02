# Copyright 2021 George Zhao and contributors
# SPDX-License-Identifier: MIT

"""Per-model thermostat profile exceptions."""

from mideacloud.profiles.model import (
    ProfileExceptions,
)

X44_EXCEPTIONS: dict[str, ProfileExceptions] = {
    "115PD077": {
        "sensors": {
            "remove": (
                "dry_remain_time",
                "screen_temperature_sensor_value",
                "screen_humidity_sensor_value",
            ),
        },
        "binary_sensors": {
            "remove": ("outdoor_compressor_operating_status", "indoor_fan_run_status"),
        },
        "switches": {
            "remove": (
                "eco",
                "ptc",
                "digital_display",
                "voice_control",
                "voice_control_speaking",
                "mute_voice",
            ),
        },
        "selects": {
            "remove": ("dry_time_interval",),
        },
        "numbers": {
            "remove": ("auto_temperature_lower_limit", "auto_temperature_upper_limit"),
        },
        "climates": {
            "remove": ("thermostat",),
        },
    },
}
