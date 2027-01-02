# Copyright 2021 George Zhao and contributors
# SPDX-License-Identifier: MIT

"""Default profile of the 0xDA appliance."""

from mideacloud.profiles.model import (
    BinarySensorField,
    Calculation,
    DeviceProfile,
    LockField,
    NumberField,
    SelectField,
    SensorField,
    SwitchField,
)

DA_PROFILE = DeviceProfile(
    calculate=(
        Calculation(
            output="remain_time",
            inputs=("remain_time",),
            compute=lambda v: v["remain_time"],
        ),
    ),
    sensors=(
        SensorField(key="running_status", device_class="enum"),
        SensorField(
            key="appointment_time",
            device_class="duration",
            unit="min",
            state_class="measurement",
        ),
        SensorField(
            key="remain_time",
            device_class="duration",
            unit="min",
            state_class="measurement",
        ),
        SensorField(key="progress", unit="%", state_class="measurement"),
        SensorField(key="error_code", device_class="enum"),
    ),
    binary_sensors=(
        BinarySensorField(key="softener_lack", device_class="problem"),
        BinarySensorField(key="detergent_lack", device_class="problem"),
        BinarySensorField(key="door_opened", device_class="problem"),
        BinarySensorField(key="bucket_water_overheating", device_class="problem"),
    ),
    switches=(
        SwitchField(key="power", device_class="switch"),
        SwitchField(key="control_status", rationale=("pause", "start")),
    ),
    selects=(
        SelectField(
            key="mode",
            options={
                "normal": {"mode": "normal"},
                "dry": {"mode": "dry"},
                "continuous": {"mode": "continus"},
            },
        ),
        SelectField(
            key="program",
            options={
                "standard": {"program": "standard"},
                "quick_wash": {"program": "fast"},
                "bedding": {"program": "blanket"},
                "wool": {"program": "wool"},
                "soak": {"program": "embathe"},
                "memory": {"program": "memory"},
                "kids_wear": {"program": "child"},
                "heavy_wash": {"program": "strong_wash"},
                "drum_self_clean": {"program": "bucket_self_clean"},
            },
        ),
    ),
    numbers=(
        NumberField(key="temperature", min=0, max=100, step=1),
        NumberField(key="detergent", min=0, max=5, step=1),
        NumberField(key="softener", min=0, max=5, step=1),
        NumberField(key="dehydration_speed", min=0, max=1600, step=100),
        NumberField(key="soak_time", min=0, max=40, step=10),
        NumberField(key="wash_time", min=0, max=20, step=1),
        NumberField(key="rinse_count", min=0, max=3, step=1),
        NumberField(key="dehydration_time", min=0, max=9, step=1),
        NumberField(key="wash_level", min=0, max=8, step=1),
        NumberField(key="rinse_level", min=0, max=8, step=1),
        NumberField(key="wash_strength", min=1, max=4, step=1),
    ),
    locks=(LockField(key="lock"),),
)
