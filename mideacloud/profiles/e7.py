# Copyright 2021 George Zhao and contributors
# SPDX-License-Identifier: MIT

"""Default profile of the 0xE7 appliance."""

from mideacloud.profiles.model import (
    Calculation,
    DeviceProfile,
    NumberField,
    SelectField,
    SensorField,
)

E7_PROFILE = DeviceProfile(
    calculate=(
        Calculation(
            output="time_running",
            inputs=("time_running_hr", "time_running_min"),
            compute=lambda v: v["time_running_hr"] * 60 + v["time_running_min"],
        ),
        Calculation(
            output="time_surplus",
            inputs=("time_surplus_hr", "time_surplus_min"),
            compute=lambda v: v["time_surplus_hr"] * 60 + v["time_surplus_min"],
        ),
    ),
    sensors=(
        SensorField(
            key="time_surplus",
            device_class="duration",
            unit="min",
            state_class="measurement",
        ),
        SensorField(
            key="time_running",
            device_class="duration",
            unit="min",
            state_class="measurement",
        ),
    ),
    selects=(
        SelectField(
            key="fire_level",
            options={
                "120_w": {"fire_level": "1"},
                "300_w": {"fire_level": "2"},
                "500_w": {"fire_level": "3"},
                "800_w": {"fire_level": "4"},
                "1200_w": {"fire_level": "5"},
                "1400_w": {"fire_level": "6"},
                "1600_w": {"fire_level": "7"},
                "1800_w": {"fire_level": "8"},
                "2200_w": {"fire_level": "9"},
            },
        ),
        SelectField(
            key="work_status",
            options={
                "standby": {"work_status": "0"},
                "work": {"work_status": "1"},
                "order": {"work_status": "2"},
                "keep_warm": {"work_status": "3"},
                "pause": {"work_status": "4"},
                "power_off": {"work_status": "5"},
                "spare_time": {"work_status": "6"},
            },
        ),
    ),
    numbers=(
        NumberField(key="temperature", min=25, max=100, step=1),
        NumberField(key="definite_time_hr", min=0, max=3, step=1),
        NumberField(key="definite_time_min", min=1, max=59, step=1),
    ),
)
