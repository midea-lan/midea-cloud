# Copyright 2021 George Zhao and contributors
# SPDX-License-Identifier: MIT

"""Per-model range hood profile exceptions."""

from mideacloud.profiles.model import (
    Calculation,
    ProfileExceptions,
    SelectField,
)

B6_EXCEPTIONS: dict[str, ProfileExceptions] = {
    "7300073N": {
        "calculate": (),
        "sensors": {
            "remove": (
                "b7_left_status",
                "b7_right_status",
                "b7_vbattery",
                "total_energy_consumption",
            ),
        },
        "switches": {
            "remove": ("light", "wisdom_wind"),
        },
        "selects": {
            "remove": (
                "wind_pressure",
                "gesture",
                "gesture_value",
                "gesture_sensitivity_value",
                "inverter",
            ),
        },
        "buttons": {
            "remove": ("left_stove_off", "right_stove_off", "middle_stove_off"),
        },
    },
    "7300078W": {
        "calculate": (
            Calculation(
                output="total_energy_consumption",
                inputs=("total_working_time",),
                compute=lambda v: float(v["total_working_time"] / 60 * 0.14),
            ),
        ),
        "sensors": {
            "remove": ("b7_left_status", "b7_right_status", "b7_vbattery"),
        },
        "switches": {
            "remove": ("light", "wisdom_wind"),
        },
        "selects": {
            "add": (
                SelectField(
                    key="gear",
                    options={
                        "off": {"gear": 0},
                        "low": {"gear": 1},
                        "high": {"gear": 2},
                        "extreme": {"gear": 3},
                    },
                ),
                SelectField(
                    key="gesture_value",
                    options={
                        "power": {"gesture_value": 1},
                        "fan_speed": {"gesture_value": 2},
                        "light": {"gesture_value": 3},
                    },
                    command={
                        "electronic_control_version": 2,
                        "type": "b6",
                        "b6_action": "setting",
                        "setting": "gesture",
                    },
                ),
                SelectField(
                    key="aidry",
                    options={"off": {"aidry": "off"}, "on": {"aidry": "on"}},
                    command={
                        "electronic_control_version": 2,
                        "type": "b6",
                        "b6_action": "control",
                    },
                ),
            ),
            "remove": ("wind_pressure", "inverter"),
        },
        "buttons": {
            "remove": ("left_stove_off", "right_stove_off", "middle_stove_off"),
        },
    },
}
