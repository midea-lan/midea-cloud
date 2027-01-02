# Copyright 2021 George Zhao and contributors
# SPDX-License-Identifier: MIT

"""Per-model microwave oven profile exceptions."""

from mideacloud.profiles.model import (
    BinarySensorField,
    NumberField,
    ProfileExceptions,
    SelectField,
    SensorField,
)

B0_EXCEPTIONS: dict[str, ProfileExceptions] = {
    "category:microwave_oven": {
        "centralized": (
            "work_mode",
            "fire_power",
            "pre_heat",
            "temperature",
            "work_hour",
            "work_minute",
            "work_second",
            "weight",
        ),
        "sensors": {
            "add": (
                SensorField(
                    key="cur_temperature",
                    device_class="temperature",
                    unit="°C",
                    state_class="measurement",
                ),
                SensorField(key="work_status", device_class="enum"),
                SensorField(key="work_mode", device_class="enum"),
                SensorField(key="fire_power", device_class="enum"),
                SensorField(key="error_code", device_class="enum"),
            ),
        },
        "binary_sensors": {
            "add": (
                BinarySensorField(
                    key="door_open",
                    device_class="opening",
                    translation_key="door_opened",
                ),
            ),
        },
        "selects": {
            "add": (
                SelectField(
                    key="work_mode",
                    options={
                        "microwave_1": {"work_mode": "microwave_1"},
                        "double_tube_hot_wind_tube_fan_1": {
                            "work_mode": "double_tube_hot_wind_tube_fan_1"
                        },
                        "steam_double_tube_fan_1": {
                            "work_mode": "steam_double_tube_fan_1"
                        },
                        "double_tube_1": {"work_mode": "double_tube_1"},
                        "steam_double_tube_1": {"work_mode": "steam_double_tube_1"},
                        "fast_unfreeze": {
                            "work_mode": "auto_menu",
                            "cloudmenuid": "217",
                        },
                        "zymosis": {"work_mode": "auto_menu", "cloudmenuid": "997"},
                        "warm": {"work_mode": "auto_menu", "cloudmenuid": "998"},
                        "none": {"work_mode": "ff"},
                    },
                ),
                SelectField(
                    key="fire_power",
                    options={
                        "100": {"fire_power": "high_power"},
                        "80": {"fire_power": "medium_high_power"},
                        "50": {"fire_power": "medium_power"},
                        "30": {"fire_power": "medium_low_power"},
                        "10": {"fire_power": "low_power"},
                        "none": {"fire_power": "ff"},
                    },
                ),
                SelectField(
                    key="pre_heat",
                    options={"off": {"pre_heat": "off"}, "on": {"pre_heat": "on"}},
                ),
                SelectField(
                    key="work_status",
                    options={
                        "stop": {"work_status": "standby"},
                        "pause": {"work_status": "pause"},
                        "work": {"work_status": "work"},
                    },
                ),
            ),
        },
        "numbers": {
            "add": (
                NumberField(key="temperature", min=0, max=250, step=5, unit="°C"),
                NumberField(key="work_hour", min=0, max=23, step=1, unit="h"),
                NumberField(key="work_minute", min=0, max=59, step=1, unit="min"),
                NumberField(key="work_second", min=0, max=59, step=1, unit="s"),
                NumberField(key="weight", min=0, max=1500, step=100, unit="g"),
            ),
        },
    },
}
