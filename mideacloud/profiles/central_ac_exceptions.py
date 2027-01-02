# Copyright 2021 George Zhao and contributors
# SPDX-License-Identifier: MIT

"""Per-model central ac profile exceptions."""

from mideacloud.profiles.model import (
    ButtonField,
    ProfileExceptions,
    SwitchField,
)

X21_EXCEPTIONS: dict[str, ProfileExceptions] = {
    "subtype:78": {
        "rationale": ("0", "1"),
        "sensors": {
            "remove": ("room_temp", "cool_temp_set", "heat_temp_set"),
        },
        "switches": {
            "remove": ("is_lock_heat", "is_lock_cool", "fan_speed_lock", "is_lock_rc"),
        },
        "buttons": {
            "add": (
                ButtonField(
                    key="endpoint_1_OnOff",
                    name_attribute="endpoint_1_name",
                    command={"endpoint": 1, "run_mode": "1"},
                ),
                ButtonField(
                    key="endpoint_2_OnOff",
                    name_attribute="endpoint_2_name",
                    command={"endpoint": 2, "run_mode": "1"},
                ),
                ButtonField(
                    key="endpoint_3_OnOff",
                    name_attribute="endpoint_3_name",
                    command={"endpoint": 3, "run_mode": "1"},
                ),
                ButtonField(
                    key="endpoint_4_OnOff",
                    name_attribute="endpoint_4_name",
                    command={"endpoint": 4, "run_mode": "1"},
                ),
            ),
        },
        "climates": {
            "remove": ("thermostat",),
        },
    },
    "subtype:68": {
        "rationale": ("0", "1"),
        "sensors": {
            "remove": ("room_temp", "cool_temp_set", "heat_temp_set"),
        },
        "switches": {
            "add": (
                SwitchField(
                    key="endpoint_1_OnOff",
                    device_class="switch",
                    rationale=("0", "1"),
                    name_attribute="endpoint_1_name",
                    attribute="endpoint_1_OnOff",
                    translation_key="endpoint_1_onoff",
                ),
            ),
            "remove": ("is_lock_heat", "is_lock_cool", "fan_speed_lock", "is_lock_rc"),
        },
        "climates": {
            "remove": ("thermostat",),
        },
    },
    "subtype:71": {
        "rationale": ("0", "1"),
        "sensors": {
            "remove": ("room_temp", "cool_temp_set", "heat_temp_set"),
        },
        "switches": {
            "add": (
                SwitchField(
                    key="endpoint_1_OnOff",
                    device_class="switch",
                    rationale=("0", "1"),
                    name_attribute="endpoint_1_name",
                    attribute="endpoint_1_OnOff",
                    translation_key="endpoint_1_onoff",
                ),
                SwitchField(
                    key="endpoint_2_OnOff",
                    device_class="switch",
                    rationale=("0", "1"),
                    name_attribute="endpoint_2_name",
                    attribute="endpoint_2_OnOff",
                    translation_key="endpoint_2_onoff",
                ),
            ),
            "remove": ("is_lock_heat", "is_lock_cool", "fan_speed_lock", "is_lock_rc"),
        },
        "climates": {
            "remove": ("thermostat",),
        },
    },
    "subtype:74": {
        "rationale": ("0", "1"),
        "sensors": {
            "remove": ("room_temp", "cool_temp_set", "heat_temp_set"),
        },
        "switches": {
            "add": (
                SwitchField(
                    key="endpoint_1_OnOff",
                    device_class="switch",
                    rationale=("0", "1"),
                    name_attribute="endpoint_1_name",
                    attribute="endpoint_1_OnOff",
                    translation_key="endpoint_1_onoff",
                ),
                SwitchField(
                    key="endpoint_2_OnOff",
                    device_class="switch",
                    rationale=("0", "1"),
                    name_attribute="endpoint_2_name",
                    attribute="endpoint_2_OnOff",
                    translation_key="endpoint_2_onoff",
                ),
                SwitchField(
                    key="endpoint_3_OnOff",
                    device_class="switch",
                    rationale=("0", "1"),
                    name_attribute="endpoint_3_name",
                    attribute="endpoint_3_OnOff",
                    translation_key="endpoint_3_onoff",
                ),
            ),
            "remove": ("is_lock_heat", "is_lock_cool", "fan_speed_lock", "is_lock_rc"),
        },
        "climates": {
            "remove": ("thermostat",),
        },
    },
    "subtype:76": {
        "rationale": ("0", "1"),
        "sensors": {
            "remove": ("room_temp", "cool_temp_set", "heat_temp_set"),
        },
        "switches": {
            "add": (
                SwitchField(
                    key="endpoint_1_OnOff",
                    device_class="switch",
                    rationale=("0", "1"),
                    name_attribute="endpoint_1_name",
                    attribute="endpoint_1_OnOff",
                    translation_key="endpoint_1_onoff",
                ),
                SwitchField(
                    key="endpoint_2_OnOff",
                    device_class="switch",
                    rationale=("0", "1"),
                    name_attribute="endpoint_2_name",
                    attribute="endpoint_2_OnOff",
                    translation_key="endpoint_2_onoff",
                ),
                SwitchField(
                    key="endpoint_3_OnOff",
                    device_class="switch",
                    rationale=("0", "1"),
                    name_attribute="endpoint_3_name",
                    attribute="endpoint_3_OnOff",
                    translation_key="endpoint_3_onoff",
                ),
                SwitchField(
                    key="endpoint_4_OnOff",
                    device_class="switch",
                    rationale=("0", "1"),
                    name_attribute="endpoint_4_name",
                    attribute="endpoint_4_OnOff",
                    translation_key="endpoint_4_onoff",
                ),
            ),
            "remove": ("is_lock_heat", "is_lock_cool", "fan_speed_lock", "is_lock_rc"),
        },
        "climates": {
            "remove": ("thermostat",),
        },
    },
    "category:electric_curtain": {
        "rationale": ("0", "1"),
        "sensors": {
            "remove": ("room_temp", "cool_temp_set", "heat_temp_set"),
        },
        "switches": {
            "remove": ("is_lock_heat", "is_lock_cool", "fan_speed_lock", "is_lock_rc"),
        },
        "climates": {
            "remove": ("thermostat",),
        },
    },
    "subtype:3043": {
        "rationale": ("0", "1"),
        "sensors": {
            "remove": ("room_temp", "cool_temp_set", "heat_temp_set"),
        },
        "switches": {
            "remove": ("is_lock_heat", "is_lock_cool", "fan_speed_lock", "is_lock_rc"),
        },
        "climates": {
            "remove": ("thermostat",),
        },
    },
}
