# Copyright 2021 George Zhao and contributors
# SPDX-License-Identifier: MIT

"""Per-model robot vacuum profile exceptions."""

from mideacloud.profiles.model import (
    BinarySensorField,
    NumberField,
    ProfileExceptions,
    SelectField,
    VacuumField,
)

B8_EXCEPTIONS: dict[str, ProfileExceptions] = {
    "750004AT": {
        "queries": ({"query_type": "work"},),
        "centralized": (
            "work_status",
            "battery_percent",
            "sweep_mop_mode",
            "mop",
            "sub_work_status",
        ),
        "sensors": {
            "remove": (
                "move_direction",
                "switch_status",
                "water_station_status",
                "planner_status",
                "error_desc",
            ),
        },
        "binary_sensors": {
            "add": (
                BinarySensorField(
                    key="is_charging",
                    device_class="battery_charging",
                    on_values=("charging",),
                    off_values=("work", "stop", "pause", "on_base"),
                ),
            ),
            "remove": ("set_status", "have_reserve_task"),
        },
        "switches": {
            "remove": ("carpet_switch",),
        },
        "selects": {
            "add": (
                SelectField(
                    key="sweep_mop_mode",
                    options={
                        "sweep_and_mop": {
                            "work_mode_setting.work_mode": "sweep_and_mop"
                        },
                        "sweep": {"work_mode_setting.work_mode": "sweep"},
                        "mop": {"work_mode_setting.work_mode": "mop"},
                        "sweep_then_mop": {
                            "work_mode_setting.work_mode": "sweep_then_mop"
                        },
                    },
                ),
            ),
            "remove": (
                "set_status",
                "speed",
                "fan_setting",
                "water_level",
                "work_mode",
                "work_status",
                "water_tank_setting",
            ),
        },
        "numbers": {
            "add": (NumberField(key="voice_level", min=1, max=100, step=1),),
        },
        "buttons": {
            "remove": ("find",),
        },
        "vacuums": {
            "add": (
                VacuumField(
                    key="vacuum",
                    control="work_status",
                    fan_speeds={
                        "soft": {"fan_setting.level": "soft"},
                        "normal": {"fan_setting.level": "normal"},
                        "high": {"fan_setting.level": "high"},
                    },
                ),
            ),
        },
    },
    "530VR0Y0": {
        "selects": {
            "add": (
                SelectField(
                    key="fan_setting",
                    command={"work_status": "setup"},
                    include_current=("fan_level", "water_level"),
                    options={
                        "off": {"fan_level": "off"},
                        "low": {"fan_level": "low"},
                        "normal": {"fan_level": "normal"},
                        "high": {"fan_level": "high"},
                    },
                ),
                SelectField(
                    key="water_level",
                    command={"work_status": "setup"},
                    include_current=("fan_level", "water_level"),
                    options={
                        "dry": {"water_level": "off"},
                        "low": {"water_level": "low"},
                        "normal": {"water_level": "normal"},
                        "high": {"water_level": "high"},
                    },
                ),
            ),
        },
        "vacuums": {
            "add": (
                VacuumField(
                    key="vacuum",
                    control="work_status",
                    fan_speed_command={"work_status": "setup"},
                    fan_speed_include_current=("fan_level", "water_level"),
                    fan_speeds={
                        "low": {"fan_level": "low"},
                        "normal": {"fan_level": "normal"},
                        "high": {"fan_level": "high"},
                    },
                ),
            ),
        },
    },
}
