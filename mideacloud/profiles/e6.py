# Copyright 2021 George Zhao and contributors
# SPDX-License-Identifier: MIT

"""Default profile of the 0xE6 appliance."""

from mideacloud.profiles.model import (
    BinarySensorField,
    DeviceProfile,
    NumberField,
    SensorField,
    SwitchField,
)

E6_PROFILE = DeviceProfile(
    sensors=(
        SensorField(key="heat_exchanger", device_class="enum"),
        SensorField(key="fan_type", device_class="enum"),
        SensorField(key="ignitor_output", device_class="enum"),
        SensorField(key="fan_output", device_class="enum"),
        SensorField(
            key="heat_out_water_temperature",
            device_class="temperature",
            unit="°C",
            state_class="measurement",
        ),
        SensorField(
            key="bath_out_water_temperature",
            device_class="temperature",
            unit="°C",
            state_class="measurement",
        ),
        SensorField(key="water_gage", unit="Pa", state_class="measurement"),
    ),
    binary_sensors=(
        BinarySensorField(key="heating_work", device_class="running"),
        BinarySensorField(key="bathing_work", device_class="running"),
    ),
    switches=(
        SwitchField(key="winter_mode", device_class="switch"),
        SwitchField(key="summer_mode", device_class="switch"),
        SwitchField(key="power", device_class="switch"),
    ),
    numbers=(
        NumberField(key="current_heat_set_temperature", min=25, max=80, step=1),
        NumberField(key="current_bath_set_temperature", min=25, max=80, step=1),
    ),
)
