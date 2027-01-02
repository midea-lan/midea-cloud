# Copyright 2021 George Zhao and contributors
# SPDX-License-Identifier: MIT

"""Default profile of the 0x5D appliance."""

from mideacloud.profiles.model import (
    BinarySensorField,
    DeviceProfile,
    SelectField,
    SensorField,
    SwitchField,
)

X5D_PROFILE = DeviceProfile(
    centralized=(
        "power_switch",
        "ice_making_mode",
        "cleaning_switch",
        "forced_deice_switch",
        "uv_sterilization_switch",
    ),
    sensors=(
        SensorField(key="error_type", device_class="enum"),
        SensorField(key="alarm_status_identifier", device_class="enum"),
    ),
    binary_sensors=(BinarySensorField(key="connected", device_class="connectivity"),),
    switches=(
        SwitchField(key="power_switch", device_class="switch"),
        SwitchField(key="cleaning_switch", device_class="switch"),
        SwitchField(key="forced_deice_switch", device_class="switch"),
        SwitchField(key="uv_sterilization_switch", device_class="switch"),
    ),
    selects=(
        SelectField(
            key="ice_making_mode",
            status_attribute="ice_making_mode",
            options={
                "big": {"ice_making_mode": "big"},
                "small": {"ice_making_mode": "small"},
            },
            ignore_values=("invalid",),
        ),
    ),
)
