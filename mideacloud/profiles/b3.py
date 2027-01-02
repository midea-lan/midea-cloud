# Copyright 2021 George Zhao and contributors
# SPDX-License-Identifier: MIT

"""Default profile of the 0xB3 appliance."""

from mideacloud.profiles.model import (
    BinarySensorField,
    DeviceProfile,
    SelectField,
    SensorField,
)

B3_PROFILE = DeviceProfile(
    centralized=(
        "upstair_work_status",
        "downstair_work_status",
        "middlestair_work_status",
        "upstair_mode",
        "downstair_mode",
        "middlestair_mode",
        "upstair_temp",
        "downstair_temp",
        "middlestair_temp",
    ),
    sensors=(
        SensorField(
            key="upstair_temp",
            device_class="temperature",
            unit="°C",
            state_class="measurement",
        ),
        SensorField(
            key="downstair_temp",
            device_class="temperature",
            unit="°C",
            state_class="measurement",
        ),
        SensorField(
            key="middlestair_temp",
            device_class="temperature",
            unit="°C",
            state_class="measurement",
        ),
        SensorField(
            key="upstair_hour",
            device_class="duration",
            unit="h",
            state_class="measurement",
        ),
        SensorField(
            key="upstair_min",
            device_class="duration",
            unit="min",
            state_class="measurement",
        ),
        SensorField(
            key="upstair_sec",
            device_class="duration",
            unit="s",
            state_class="measurement",
        ),
        SensorField(
            key="middlestair_hour",
            device_class="duration",
            unit="h",
            state_class="measurement",
        ),
        SensorField(
            key="middlestair_min",
            device_class="duration",
            unit="min",
            state_class="measurement",
        ),
        SensorField(
            key="middlestair_sec",
            device_class="duration",
            unit="s",
            state_class="measurement",
        ),
        SensorField(
            key="downstair_hour",
            device_class="duration",
            unit="h",
            state_class="measurement",
        ),
        SensorField(
            key="downstair_min",
            device_class="duration",
            unit="min",
            state_class="measurement",
        ),
        SensorField(
            key="downstair_sec",
            device_class="duration",
            unit="s",
            state_class="measurement",
        ),
        SensorField(
            key="order_hour",
            device_class="duration",
            unit="h",
            state_class="measurement",
        ),
        SensorField(
            key="order_min",
            device_class="duration",
            unit="min",
            state_class="measurement",
        ),
        SensorField(
            key="order_sec",
            device_class="duration",
            unit="s",
            state_class="measurement",
        ),
    ),
    binary_sensors=(
        BinarySensorField(key="door_middlestair", device_class="door"),
        BinarySensorField(key="door_upstair", device_class="door"),
        BinarySensorField(key="door_downstair", device_class="door"),
        BinarySensorField(key="downstair_ispreheat", device_class="running"),
        BinarySensorField(key="upstair_ispreheat", device_class="running"),
        BinarySensorField(key="downstair_iscooling", device_class="running"),
        BinarySensorField(key="upstair_iscooling", device_class="running"),
        BinarySensorField(key="middlestair_ispreheat", device_class="running"),
        BinarySensorField(key="middlestair_iscooling", device_class="running"),
        BinarySensorField(key="lock", device_class="lock"),
        BinarySensorField(key="is_error", device_class="problem"),
        BinarySensorField(key="uv_disinfect", device_class="running"),
    ),
    selects=(
        SelectField(
            key="upstair_work_status",
            options={
                "power_off": {"upstair_work_status": "power_off"},
                "power_on": {"upstair_work_status": "power_on"},
                "working": {"upstair_work_status": "working"},
                "pause": {"upstair_work_status": "pause"},
                "finish": {"upstair_work_status": "finish"},
                "error": {"upstair_work_status": "error"},
            },
        ),
        SelectField(
            key="downstair_work_status",
            options={
                "power_off": {"downstair_work_status": "power_off"},
                "power_on": {"downstair_work_status": "power_on"},
                "working": {"downstair_work_status": "working"},
                "pause": {"downstair_work_status": "pause"},
                "finish": {"downstair_work_status": "finish"},
                "error": {"downstair_work_status": "error"},
            },
        ),
        SelectField(
            key="middlestair_work_status",
            options={
                "power_off": {"middlestair_work_status": "power_off"},
                "power_on": {"middlestair_work_status": "power_on"},
                "working": {"middlestair_work_status": "working"},
                "pause": {"middlestair_work_status": "pause"},
                "finish": {"middlestair_work_status": "finish"},
                "error": {"middlestair_work_status": "error"},
            },
        ),
        SelectField(
            key="upstair_mode",
            options={
                "off": {"upstair_mode": "0"},
                "bake": {"upstair_mode": "1"},
                "roast": {"upstair_mode": "2"},
                "grill": {"upstair_mode": "3"},
                "convection": {"upstair_mode": "4"},
                "defrost": {"upstair_mode": "5"},
            },
        ),
        SelectField(
            key="downstair_mode",
            options={
                "off": {"downstair_mode": "0"},
                "bake": {"downstair_mode": "1"},
                "roast": {"downstair_mode": "2"},
                "grill": {"downstair_mode": "3"},
                "convection": {"downstair_mode": "4"},
                "defrost": {"downstair_mode": "5"},
            },
        ),
        SelectField(
            key="middlestair_mode",
            options={
                "off": {"middlestair_mode": "0"},
                "bake": {"middlestair_mode": "1"},
                "roast": {"middlestair_mode": "2"},
                "grill": {"middlestair_mode": "3"},
                "convection": {"middlestair_mode": "4"},
                "defrost": {"middlestair_mode": "5"},
            },
        ),
    ),
)
