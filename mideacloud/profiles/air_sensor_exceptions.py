# Copyright 2021 George Zhao and contributors
# SPDX-License-Identifier: MIT

"""Per-model air sensor profile exceptions."""

from mideacloud.profiles.model import (
    ProfileExceptions,
    SensorField,
)

BC_EXCEPTIONS: dict[str, ProfileExceptions] = {
    "79610129": {
        "calculate": (),
        "sensors": {
            "add": (
                SensorField(
                    key="env_temperature",
                    device_class="temperature",
                    unit="°C",
                    state_class="measurement",
                    translation_key="indoor_temperature",
                ),
                SensorField(
                    key="env_humidity",
                    device_class="humidity",
                    unit="%",
                    state_class="measurement",
                    translation_key="humidity",
                ),
                SensorField(
                    key="battery_level",
                    device_class="battery",
                    unit="%",
                    state_class="measurement",
                ),
            ),
            "remove": (
                "indoor_temperature",
                "humidity",
                "co2_value",
                "pm10_value",
                "pm25_value",
                "voltage",
            ),
        },
    },
}
