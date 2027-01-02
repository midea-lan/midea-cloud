# Copyright 2021 George Zhao and contributors
# SPDX-License-Identifier: MIT

"""Per-model electric steamer profile exceptions."""

from mideacloud.profiles.model import (
    BinarySensorField,
    NumberField,
    ProfileExceptions,
    SelectField,
    SensorField,
)

B2_EXCEPTIONS: dict[str, ProfileExceptions] = {
    "0TPN36R5": {
        "centralized": (
            "temperature",
            "steam_set",
            "work_hour",
            "work_minute",
            "work_second",
        ),
        "sensors": {
            "add": (
                SensorField(key="work_status", device_class="enum"),
                SensorField(key="tips_code", device_class="enum"),
            ),
            "remove": (
                "cur_temperature_above",
                "cur_temperature_underside",
                "people_number",
                "steam_quantity",
                "hour_set",
                "minute_set",
                "second_set",
                "ota",
                "version",
                "cbs_version",
            ),
        },
        "binary_sensors": {
            "add": (BinarySensorField(key="probo_on", device_class="plug"),),
            "remove": (
                "lock",
                "dissipate_heat",
                "lack_water",
                "lack_box",
                "clean_sink_ponding",
                "clean_scale",
                "flip_side",
                "reaction",
                "ramadan",
                "change_water",
                "execute",
            ),
        },
        "selects": {
            "add": (
                SelectField(
                    key="work_mode",
                    options={
                        "pure_steam": {"work_mode": "pure_steam"},
                        "zymosis": {"work_mode": "zymosis"},
                        "dry": {"work_mode": "dry"},
                        "clean": {"work_mode": "scale_clean"},
                        "auto_menu": {"work_mode": "auto_menu"},
                        "custom": {"work_mode": "ff"},
                    },
                    command={"work_status": "start"},
                ),
                SelectField(
                    key="work_status",
                    options={
                        "stop": {"work_status": "standby"},
                        "pause": {"work_status": "pause"},
                    },
                ),
            ),
        },
        "numbers": {
            "add": (
                NumberField(key="temperature", min=0, max=100, step=5, unit="°C"),
                NumberField(
                    key="steam_set",
                    min=0,
                    max=100,
                    step=5,
                    unit="%",
                    translation_key="steam_quantity",
                ),
                NumberField(
                    key="work_hour",
                    min=0,
                    max=23,
                    step=1,
                    unit="h",
                    device_class="duration",
                ),
                NumberField(
                    key="work_minute",
                    min=0,
                    max=59,
                    step=1,
                    unit="min",
                    device_class="duration",
                ),
                NumberField(
                    key="work_second",
                    min=0,
                    max=59,
                    step=1,
                    unit="s",
                    device_class="duration",
                ),
            ),
        },
    },
    "1TPN26PS": {
        "centralized": ("temperature", "work_hour", "work_minute", "work_second"),
        "sensors": {
            "add": (
                SensorField(key="water_status", device_class="enum"),
                SensorField(key="work_status", device_class="enum"),
            ),
            "remove": (
                "work_hour",
                "work_minute",
                "work_second",
                "cur_temperature_above",
                "cur_temperature_underside",
                "weight",
                "people_number",
                "steam_quantity",
                "totalstep",
                "stepnum",
                "hour_set",
                "minute_set",
                "second_set",
                "ota",
                "version",
                "cbs_version",
                "cloudmenuid",
            ),
        },
        "binary_sensors": {
            "remove": (
                "lock",
                "dissipate_heat",
                "lack_water",
                "high_temperature_work",
                "lack_box",
                "clean_sink_ponding",
                "clean_scale",
                "flip_side",
                "reaction",
                "ramadan",
                "change_water",
                "execute",
            ),
        },
        "selects": {
            "add": (
                SelectField(
                    key="work_mode",
                    options={
                        "steam_fish": {
                            "work_mode": "steam_fish",
                            "temperature": 100,
                            "work_minute": 25,
                        },
                        "steam_ribs": {
                            "work_mode": "steam_ribs",
                            "temperature": 100,
                            "work_minute": 25,
                        },
                        "steam_vegetables": {
                            "work_mode": "steam_vegetables",
                            "temperature": 100,
                            "work_minute": 10,
                        },
                        "steam_rice": {
                            "work_mode": "steam_rice",
                            "temperature": 100,
                            "work_minute": 35,
                        },
                        "keep_warm": {
                            "work_mode": "steam_clean",
                            "temperature": 50,
                            "work_minute": 30,
                        },
                        "unfreeze": {
                            "work_mode": "unfreeze",
                            "temperature": 60,
                            "work_minute": 30,
                        },
                        "pure_steam": {
                            "work_mode": "pure_steam",
                            "temperature": 100,
                            "work_minute": 30,
                        },
                        "steam_clean": {
                            "work_mode": "steam_clean",
                            "temperature": 100,
                            "work_minute": 30,
                        },
                    },
                    command={"work_status": "work", "work_hour": 0, "work_second": 0},
                ),
                SelectField(
                    key="work_status",
                    options={
                        "start": {"work_status": "work"},
                        "stop": {"work_status": "standby"},
                        "pause": {"work_status": "pause"},
                    },
                ),
            ),
        },
        "numbers": {
            "add": (
                NumberField(
                    key="temperature",
                    min=30,
                    max=100,
                    step=1,
                    unit="°C",
                    device_class="temperature",
                ),
                NumberField(
                    key="work_hour",
                    min=0,
                    max=2,
                    step=1,
                    unit="h",
                    device_class="duration",
                ),
                NumberField(
                    key="work_minute",
                    min=0,
                    max=59,
                    step=1,
                    unit="min",
                    device_class="duration",
                ),
                NumberField(
                    key="work_second",
                    min=0,
                    max=59,
                    step=1,
                    unit="s",
                    device_class="duration",
                ),
            ),
        },
    },
}
