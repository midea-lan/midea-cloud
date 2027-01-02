# Copyright 2021 George Zhao and contributors
# SPDX-License-Identifier: MIT

"""Default profile of the 0xB7 appliance."""

from mideacloud.profiles.model import (
    BinarySensorField,
    DeviceProfile,
    LockField,
    SelectField,
    SensorField,
    SwitchField,
)

B7_PROFILE = DeviceProfile(
    centralized=(
        "left_power",
        "left_recipe_current_step_action",
        "left_recipe_id",
        "left_dry_fire_protection",
        "left_recipe_rest_time",
        "left_gear",
        "left_current_temperature",
        "lock",
        "left_status",
        "eq_recipe_action",
        "left_lock",
        "gas_leakage_code",
        "left_work_time",
        "left_recipe_current_step",
        "left_recipe_target_steps",
        "version",
        "left_recipe_target_time",
        "is_error",
        "left_cookmode",
        "light_lampblack_mode",
        "error_type",
    ),
    sensors=(
        SensorField(key="left_recipe_current_step_action", device_class="enum"),
        SensorField(key="left_recipe_id", device_class="enum"),
        SensorField(
            key="left_recipe_rest_time",
            device_class="duration",
            unit="s",
            state_class="measurement",
        ),
        SensorField(
            key="left_current_temperature",
            device_class="temperature",
            unit="°C",
            state_class="measurement",
        ),
        SensorField(key="left_status", device_class="enum"),
        SensorField(key="eq_recipe_action", device_class="enum"),
        SensorField(key="gas_leakage_code", device_class="enum"),
        SensorField(
            key="left_work_time",
            device_class="duration",
            unit="s",
            state_class="measurement",
        ),
        SensorField(key="left_recipe_current_step", device_class="enum"),
        SensorField(key="left_recipe_target_steps", device_class="enum"),
        SensorField(
            key="left_recipe_target_time",
            device_class="duration",
            unit="s",
            state_class="measurement",
        ),
        SensorField(key="error_type", device_class="enum"),
    ),
    binary_sensors=(BinarySensorField(key="is_error", device_class="problem"),),
    switches=(
        SwitchField(key="left_power", device_class="switch"),
        SwitchField(key="left_dry_fire_protection", device_class="switch"),
        SwitchField(
            key="light_lampblack_mode", device_class="switch", rationale=(0, 1)
        ),
    ),
    selects=(
        SelectField(
            key="left_cookmode",
            options={
                "default": {"left_cookmode": "default"},
                "order": {"left_cookmode": "order"},
                "keep_temperature": {"left_cookmode": "keep_temperature"},
                "local_recipe": {"left_cookmode": "local_recipe"},
                "cloud_recipe": {"left_cookmode": "cloud_recipe"},
                "order_keep_temperature": {"left_cookmode": "order_keep_temperature"},
            },
        ),
        SelectField(
            key="left_gear",
            options={
                "0": {"left_gear": 0},
                "1": {"left_gear": 1},
                "2": {"left_gear": 2},
                "3": {"left_gear": 3},
                "4": {"left_gear": 4},
                "5": {"left_gear": 5},
                "6": {"left_gear": 6},
                "7": {"left_gear": 7},
                "8": {"left_gear": 8},
                "9": {"left_gear": 9},
            },
        ),
    ),
    locks=(
        LockField(key="lock", rationale=("0", "1"), translation_key="child_lock"),
        LockField(key="left_lock", translation_key="child_lock"),
    ),
)
