# Copyright 2021 George Zhao and contributors
# SPDX-License-Identifier: MIT

"""Default profile of the 0xBC appliance."""

from mideacloud.profiles.model import (
    Calculation,
    DeviceProfile,
    SensorField,
)

BC_PROFILE = DeviceProfile(
    calculate=(
        Calculation(
            output="indoor_temperature",
            inputs=("temperature",),
            compute=lambda v: float(v["temperature"]) / 10,
        ),
    ),
    sensors=(
        SensorField(
            key="indoor_temperature",
            device_class="temperature",
            unit="°C",
            state_class="measurement",
        ),
        SensorField(
            key="humidity", device_class="humidity", unit="%", state_class="measurement"
        ),
        SensorField(
            key="co2_value",
            device_class="carbon_dioxide",
            unit="ppm",
            state_class="measurement",
            attribute="co2",
        ),
        SensorField(
            key="pm10_value",
            device_class="pm10",
            unit="μg/m³",
            state_class="measurement",
            attribute="pm10",
        ),
        SensorField(
            key="pm25_value",
            device_class="pm25",
            unit="μg/m³",
            state_class="measurement",
            attribute="pm25",
        ),
        SensorField(
            key="voltage",
            device_class="battery",
            unit="%",
            state_class="measurement",
            translation_key="battery_level",
        ),
    ),
)
