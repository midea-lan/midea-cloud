# Copyright 2021 George Zhao and contributors
# SPDX-License-Identifier: MIT

"""Default profile of the 0x15 appliance."""

from mideacloud.profiles.model import (
    BinarySensorField,
    DeviceProfile,
    NumberField,
    SelectField,
    SensorField,
)

X15_PROFILE = DeviceProfile(
    centralized=(
        "warm_target_temp",
        "boil_target_temp",
        "meate_select",
        "max_work_time",
        "warm_time_min",
    ),
    sensors=(
        SensorField(
            key="current_temp",
            device_class="temperature",
            unit="°C",
            state_class="measurement",
        ),
    ),
    binary_sensors=(BinarySensorField(key="islack_water", device_class="problem"),),
    selects=(
        SelectField(
            key="work_mode",
            options={
                "cancel": {"work_mode": "0", "work_switch": "cancel"},
                "boil_water": {"work_mode": "1", "work_switch": "start"},
                "dechlorinate": {"work_mode": "2", "work_switch": "start"},
                "herbal_tea": {"work_mode": "4", "work_switch": "start"},
                "health_soup": {"work_mode": "5", "work_switch": "start"},
            },
        ),
    ),
    numbers=(
        NumberField(key="warm_time_min", min=0, max=480, step=60),
        NumberField(key="max_work_time", min=0, max=12, step=1),
        NumberField(key="warm_target_temp", min=0, max=100, step=1),
        NumberField(key="boil_target_temp", min=0, max=100, step=1),
    ),
)
