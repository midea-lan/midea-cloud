# Copyright 2021 George Zhao and contributors
# SPDX-License-Identifier: MIT

"""Per-model twin tub washer profile exceptions."""

from mideacloud.profiles.model import (
    ButtonField,
    Calculation,
    NumberField,
    ProfileExceptions,
    SelectField,
    SensorField,
)

D9_EXCEPTIONS: dict[str, ProfileExceptions] = {
    "38206322": {
        "queries": ({"query_type": "db"}, {"query_type": "dc", "dc_location": 1}),
        "calculate": (
            Calculation(
                output="remaining_time",
                inputs=("db_remain_time",),
                compute=lambda v: v["db_remain_time"],
            ),
            Calculation(
                output="db_stage",
                inputs=("db_progress", "db_running_status"),
                compute=lambda v: (
                    {
                        1: "dehydrating",
                        2: "rinsing",
                        4: "washing",
                        8: "pre_wash",
                        16: "drying",
                        32: "weighing",
                        64: "high_speed_dehydrating",
                    }.get(int(v["db_progress"]), "idle")
                    if v["db_running_status"] == "start"
                    else "idle"
                ),
            ),
        ),
        "sensors": {
            "add": (
                SensorField(
                    key="db_stage",
                    device_class="enum",
                    options=(
                        "idle",
                        "weighing",
                        "pre_wash",
                        "washing",
                        "rinsing",
                        "dehydrating",
                        "high_speed_dehydrating",
                        "drying",
                    ),
                ),
                SensorField(key="dc_running_status", device_class="enum"),
                SensorField(
                    key="dc_remain_time",
                    device_class="duration",
                    unit="min",
                    state_class="measurement",
                ),
                SensorField(key="dc_program", device_class="enum"),
                SensorField(key="dc_dry_status", device_class="enum"),
            ),
            "remove": ("db_progress",),
        },
        "selects": {
            "add": (
                SelectField(
                    key="db_program",
                    options={
                        "water_intelligent": {"db_program": "water_intelligent"},
                        "big": {"db_program": "big"},
                        "silk": {"db_program": "silk"},
                        "water_shirt": {"db_program": "water_shirt"},
                        "green_wool": {"db_program": "green_wool"},
                        "down_jacket": {"db_program": "down_jacket"},
                        "steam_sterilize_wash": {"db_program": "steam_sterilize_wash"},
                        "fast_wash_30": {"db_program": "fast_wash_30"},
                        "single_dehytration": {"db_program": "single_dehytration"},
                        "ssp": {"db_program": "ssp"},
                        "water_mixed_wash": {"db_program": "water_mixed_wash"},
                        "fast_wash": {"db_program": "fast_wash"},
                        "water_eco": {"db_program": "water_eco"},
                        "rinsing_dehydration": {"db_program": "rinsing_dehydration"},
                        "water_steep": {"db_program": "water_steep"},
                        "new_water_cotton": {"db_program": "new_water_cotton"},
                        "water_baby_clothes": {"db_program": "water_baby_clothes"},
                        "water_underwear": {"db_program": "water_underwear"},
                        "sport_clothes": {"db_program": "sport_clothes"},
                        "remove_mite_wash": {"db_program": "remove_mite_wash"},
                        "color": {"db_program": "color"},
                        "spring_autumn_wash": {"db_program": "spring_autumn_wash"},
                        "summer_wash": {"db_program": "summer_wash"},
                        "winter_wash": {"db_program": "winter_wash"},
                        "bath_towel": {"db_program": "bath_towel"},
                        "new_clothes_wash": {"db_program": "new_clothes_wash"},
                    },
                ),
            ),
        },
        "numbers": {
            "add": (
                NumberField(
                    key="db_appointment_time",
                    min=0,
                    max=1440,
                    step=1,
                    unit="min",
                    command={
                        "db_control_status": "start",
                        "db_appointment": 1,
                        "db_appointment_time": "{value}",
                    },
                    translation_key="appointment_finish_in",
                ),
            ),
        },
        "buttons": {
            "add": (
                ButtonField(
                    key="cancel_appointment",
                    command={
                        "db_control_status": "pause",
                        "db_appointment": 0,
                        "db_appointment_time": 0,
                    },
                ),
            ),
        },
    },
}
