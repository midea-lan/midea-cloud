# Copyright 2021 George Zhao and contributors
# SPDX-License-Identifier: MIT

"""Per-model humidifier profile exceptions."""

from mideacloud.profiles.model import (
    ProfileExceptions,
    SelectField,
    SensorField,
    SwitchField,
)

FD_EXCEPTIONS: dict[str, ProfileExceptions] = {
    "202Z310H": {
        "centralized": (),
        "sensors": {
            "add": (
                SensorField(
                    key="cur_humidity",
                    device_class="humidity",
                    unit="%",
                    state_class="measurement",
                ),
            ),
            "remove": ("sensor_battery", "sensor_humidify", "sensor_temperature"),
        },
        "switches": {
            "add": (
                SwitchField(
                    key="buzzer", device_class="switch", translation_key="voice"
                ),
            ),
            "remove": ("netIons_on_off",),
        },
        "selects": {
            "add": (
                SelectField(
                    key="humidity_mode",
                    options={
                        "manual": {"humidity_mode": "manual"},
                        "auto": {"humidity_mode": "auto"},
                        "sleep": {"humidity_mode": "sleep"},
                    },
                ),
                SelectField(
                    key="wind_speed",
                    options={
                        "low": {"wind_speed": "low"},
                        "middle": {"wind_speed": "middle"},
                        "high": {"wind_speed": "high"},
                    },
                ),
            ),
            "remove": ("wind_gear", "light_color", "bright_led"),
        },
        "humidifiers": {
            "remove": ("humidifier",),
        },
    },
    "202Z219V": {
        "centralized": (),
        "sensors": {
            "add": (
                SensorField(
                    key="cur_humidity",
                    device_class="humidity",
                    unit="%",
                    state_class="measurement",
                ),
            ),
            "remove": (
                "running_percent",
                "error_code",
                "cur_temperature",
                "sensor_battery",
                "sensor_humidify",
                "sensor_temperature",
                "air_dry_left_time",
                "time_on",
                "time_off",
                "tank_status",
            ),
        },
        "binary_sensors": {
            "remove": ("add_water_flag",),
        },
        "switches": {
            "add": (
                SwitchField(
                    key="bright_led",
                    device_class="switch",
                    rationale=("exit", "light"),
                    translation_key="light_mode",
                ),
            ),
            "remove": (
                "netIons_on_off",
                "airDry_on_off",
                "buzzer",
                "power_on_timer",
                "power_off_timer",
            ),
        },
        "selects": {
            "add": (
                SelectField(
                    key="humidity",
                    options={
                        "40_percent": {"humidity": 40},
                        "45_percent": {"humidity": 45},
                        "50_percent": {"humidity": 50},
                        "55_percent": {"humidity": 55},
                        "60_percent": {"humidity": 60},
                    },
                    command={"humidity_mode": "auto"},
                ),
                SelectField(
                    key="wind_speed",
                    options={
                        "low": {"wind_speed": "low"},
                        "middle": {"wind_speed": "middle"},
                        "high": {"wind_speed": "high"},
                    },
                    command={"humidity_mode": "manual"},
                ),
            ),
            "remove": ("humidity_mode", "wind_gear", "light_color", "bright_led"),
        },
        "humidifiers": {
            "remove": ("humidifier",),
        },
    },
}
