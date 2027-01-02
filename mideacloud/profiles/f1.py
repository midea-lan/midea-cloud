# Copyright 2021 George Zhao and contributors
# SPDX-License-Identifier: MIT

"""Default profile of the 0xF1 appliance."""

from mideacloud.profiles.model import (
    Calculation,
    DeviceProfile,
    SelectField,
    SensorField,
    SwitchField,
)

F1_PROFILE = DeviceProfile(
    centralized=("power", "work_mode", "speed"),
    calculate=(
        Calculation(
            output="power",
            inputs=("power_on_flag",),
            compute=lambda v: "on" if str(v["power_on_flag"]) == "1" else "off",
        ),
    ),
    sensors=(
        SensorField(
            key="current_temp",
            device_class="temperature",
            unit="°C",
            state_class="measurement",
        ),
        SensorField(
            key="current_time",
            device_class="duration",
            unit="s",
            state_class="measurement",
        ),
        SensorField(key="work_status", device_class="enum"),
        SensorField(key="work_stage", device_class="enum"),
        SensorField(key="step_status", device_class="enum"),
        SensorField(key="cup_status", device_class="enum"),
        SensorField(key="lid_status", device_class="enum"),
        SensorField(key="error_code", device_class="enum"),
        SensorField(key="response_type", device_class="enum"),
        SensorField(key="power_on_flag", device_class="enum"),
        SensorField(
            key="appoint_time",
            device_class="duration",
            unit="s",
            state_class="measurement",
        ),
        SensorField(
            key="set_work_time",
            device_class="duration",
            unit="s",
            state_class="measurement",
        ),
        SensorField(
            key="set_keep_warm_time",
            device_class="duration",
            unit="s",
            state_class="measurement",
        ),
        SensorField(
            key="set_work_temp",
            device_class="temperature",
            unit="°C",
            state_class="measurement",
        ),
        SensorField(
            key="set_keep_warm_temp",
            device_class="temperature",
            unit="°C",
            state_class="measurement",
        ),
    ),
    switches=(
        SwitchField(key="power", device_class="switch", rationale=("off", "on")),
    ),
    selects=(
        SelectField(
            key="work_mode",
            options={
                "0": {"work_mode": "0"},
                "1": {"work_mode": "1"},
                "2": {"work_mode": "2"},
                "3": {"work_mode": "3"},
                "4": {"work_mode": "4"},
                "5": {"work_mode": "5"},
                "6": {"work_mode": "6"},
                "7": {"work_mode": "7"},
                "8": {"work_mode": "8"},
                "9": {"work_mode": "9"},
                "10": {"work_mode": "10"},
            },
        ),
        SelectField(
            key="speed",
            options={
                "0": {"speed": "0"},
                "1": {"speed": "1"},
                "2": {"speed": "2"},
                "3": {"speed": "3"},
                "4": {"speed": "4"},
                "5": {"speed": "5"},
                "6": {"speed": "6"},
                "7": {"speed": "7"},
                "8": {"speed": "8"},
            },
        ),
    ),
)
