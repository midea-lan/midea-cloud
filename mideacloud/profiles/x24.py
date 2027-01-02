# Copyright 2021 George Zhao and contributors
# SPDX-License-Identifier: MIT

"""Default profile of the 0x24 appliance."""

from mideacloud.profiles.model import (
    DeviceProfile,
    NumberField,
    SelectField,
    SensorField,
)

X24_PROFILE = DeviceProfile(
    centralized=(
        "temperature",
        "fire_level",
        "set_work_time_sec",
        "sub_type",
        "childLock_flag",
        "control_mode",
    ),
    sensors=(
        SensorField(key="work_status", device_class="enum"),
        SensorField(
            key="cur_temperature",
            device_class="temperature",
            unit="°C",
            state_class="measurement",
            precision=0.5,
        ),
        SensorField(key="cur_fire_level", device_class="enum"),
        SensorField(key="cur_step", device_class="enum"),
        SensorField(key="total_step", device_class="enum"),
    ),
    selects=(
        SelectField(
            key="work_switch",
            options={
                "cancel": {"work_switch": "cancel"},
                "schedule": {"work_switch": "schedule"},
                "work": {"work_switch": "work"},
                "pause": {"work_switch": "pause"},
                "power_off": {"work_switch": "power_off"},
                "power_on": {"work_switch": "power_on"},
            },
        ),
    ),
    numbers=(
        NumberField(key="temperature", min=25, max=100, step=1),
        NumberField(key="fire_level", min=0, max=100, step=1),
        NumberField(key="set_work_time_sec", min=60, max=10800, step=60),
    ),
)
