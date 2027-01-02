# Copyright 2021 George Zhao and contributors
# SPDX-License-Identifier: MIT

"""Per-model dehumidifier profile exceptions."""

from mideacloud.profiles.model import (
    BinarySensorField,
    HumidifierField,
    ProfileExceptions,
    SelectField,
    SensorField,
    SwitchField,
)

A1_EXCEPTIONS: dict[str, ProfileExceptions] = {
    "category:dehumidifier": {
        "selects": {
            "remove": ("power_on_time", "power_off_time"),
        },
    },
    "20104032": {
        "queries": ({}, {"query_type": "light,sound"}),
        "sensors": {
            "add": (
                SensorField(key="error_code", state_class="measurement"),
                SensorField(key="version", state_class="measurement"),
            ),
            "remove": ("cur_humidity", "tank_status"),
        },
        "binary_sensors": {
            "add": (
                BinarySensorField(key="water_pump", device_class="running"),
                BinarySensorField(key="water_pump_enable"),
            ),
        },
        "switches": {
            "add": (SwitchField(key="dry", device_class="switch"),),
            "remove": ("self_clean", "water_pump"),
        },
        "selects": {
            "add": (
                SelectField(
                    key="wind_speed",
                    options={
                        "silent": {"wind_speed": "20"},
                        "comfortable": {"wind_speed": "60"},
                        "high": {"wind_speed": "80"},
                        "turbo": {"wind_speed": "100"},
                    },
                ),
                SelectField(
                    key="power_on_time",
                    options={
                        "off": {"power_on_timer": "off", "power_on_time_value": 0},
                        "15": {"power_on_timer": "on", "power_on_time_value": 1},
                        "30": {"power_on_timer": "on", "power_on_time_value": 2},
                        "45": {"power_on_timer": "on", "power_on_time_value": 3},
                        "60": {"power_on_timer": "on", "power_on_time_value": 4},
                    },
                ),
                SelectField(
                    key="power_off_time",
                    options={
                        "off": {"power_off_timer": "off", "power_off_time_value": 0},
                        "15": {"power_off_timer": "on", "power_off_time_value": 1},
                        "30": {"power_off_timer": "on", "power_off_time_value": 2},
                        "45": {"power_off_timer": "on", "power_off_time_value": 3},
                        "60": {"power_off_timer": "on", "power_off_time_value": 4},
                    },
                ),
            ),
        },
        "humidifiers": {
            "add": (
                HumidifierField(
                    key="dehumidifier",
                    device_class="dehumidifier",
                    power="power",
                    target_humidity="humidity",
                    current_humidity="cur_humidity",
                    min_humidity=35,
                    max_humidity=85,
                    target_humidity_step=5,
                    modes={
                        "set": {"mode": "set"},
                        "continuity": {"mode": "continuity"},
                        "eco": {"mode": "eco"},
                        "dry_clothes": {"mode": "dry_clothes"},
                    },
                ),
            ),
        },
    },
}
