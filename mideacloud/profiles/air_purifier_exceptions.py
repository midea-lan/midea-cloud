# Copyright 2021 George Zhao and contributors
# SPDX-License-Identifier: MIT

"""Per-model air purifier profile exceptions."""

from mideacloud.profiles.model import (
    ProfileExceptions,
    SelectField,
    SensorField,
    SwitchField,
)

FC_EXCEPTIONS: dict[str, ProfileExceptions] = {
    "571Z306N": {
        "sensors": {
            "add": (
                SensorField(
                    key="tvoc",
                    device_class="volatile_organic_compounds",
                    unit="μg/m³",
                    state_class="measurement",
                    translation_key="tvoc_value",
                ),
            ),
            "remove": (
                "temperature_feedback",
                "humidify_feedback",
                "hcho",
                "pm1",
                "pm10",
            ),
        },
        "switches": {
            "remove": ("anion",),
        },
        "selects": {
            "add": (
                SelectField(
                    key="mode",
                    options={
                        "manual": {"mode": "manual", "hosting": "off"},
                        "sleep": {"mode": "sleep", "hosting": "off"},
                        "fast": {"mode": "fast", "hosting": "off"},
                        "auto": {"mode": "auto", "hosting": "on"},
                    },
                ),
                SelectField(
                    key="gear",
                    options={
                        "low": {"wind_speed": 2},
                        "medium": {"wind_speed": 6},
                        "high": {"wind_speed": 10},
                    },
                ),
            ),
            "remove": ("bias_gear", "humidity"),
        },
    },
    "571Z3081": {
        "sensors": {
            "add": (
                SensorField(
                    key="deep_filter_percent", unit="%", state_class="measurement"
                ),
            ),
        },
        "switches": {
            "add": (
                SwitchField(
                    key="buzzer", device_class="switch", translation_key="voice"
                ),
            ),
            "remove": ("anion",),
        },
        "selects": {
            "add": (
                SelectField(
                    key="mode",
                    options={
                        "manual": {"mode": "manual"},
                        "sleep": {"mode": "sleep"},
                        "auto": {"mode": "auto"},
                        "air_dry": {"mode": "air_dry"},
                    },
                ),
            ),
            "remove": ("humidity",),
        },
    },
    "571Z307F": {
        "sensors": {
            "add": (
                SensorField(
                    key="deep_filter_percent", unit="%", state_class="measurement"
                ),
                SensorField(
                    key="ash_tvoc",
                    unit="μg/m³",
                    state_class="measurement",
                    translation_key="tvoc_value",
                ),
            ),
            "remove": ("hcho", "pm1"),
        },
        "switches": {
            "add": (
                SwitchField(
                    key="buzzer", device_class="switch", translation_key="voice"
                ),
            ),
            "remove": ("anion",),
        },
        "selects": {
            "add": (
                SelectField(
                    key="mode",
                    options={
                        "manual": {"mode": "manual"},
                        "sleep": {"mode": "sleep"},
                        "auto": {"mode": "auto"},
                        "fast": {"mode": "fast"},
                    },
                ),
                SelectField(
                    key="humidity",
                    options={
                        "off": {"humidity": 0},
                        "40_percent": {"humidity": 40},
                        "50_percent": {"humidity": 50},
                        "60_percent": {"humidity": 60},
                    },
                ),
            ),
            "remove": ("bias_gear",),
        },
    },
}
