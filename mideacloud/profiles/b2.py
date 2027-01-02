# Copyright 2021 George Zhao and contributors
# SPDX-License-Identifier: MIT

"""Default profile of the 0xB2 appliance."""

from mideacloud.profiles.model import (
    BinarySensorField,
    DeviceProfile,
    SelectField,
    SensorField,
)

B2_PROFILE = DeviceProfile(
    centralized=(
        "work_status",
        "work_mode",
        "lock",
        "furnace_light",
        "dissipate_heat",
        "pre_heat",
        "door_open",
        "lack_water",
    ),
    sensors=(
        SensorField(
            key="work_hour",
            device_class="duration",
            unit="h",
            state_class="measurement",
        ),
        SensorField(
            key="work_minute",
            device_class="duration",
            unit="min",
            state_class="measurement",
        ),
        SensorField(
            key="work_second",
            device_class="duration",
            unit="s",
            state_class="measurement",
        ),
        SensorField(
            key="cur_temperature_above",
            device_class="temperature",
            unit="°C",
            state_class="measurement",
        ),
        SensorField(
            key="cur_temperature_underside",
            device_class="temperature",
            unit="°C",
            state_class="measurement",
        ),
        SensorField(
            key="temperature",
            device_class="temperature",
            unit="°C",
            state_class="measurement",
        ),
        SensorField(
            key="weight", device_class="weight", unit="g", state_class="measurement"
        ),
        SensorField(key="people_number", state_class="measurement"),
        SensorField(key="steam_quantity", device_class="enum"),
        SensorField(key="totalstep", device_class="enum"),
        SensorField(key="stepnum", device_class="enum"),
        SensorField(
            key="hour_set", device_class="duration", unit="h", state_class="measurement"
        ),
        SensorField(
            key="minute_set",
            device_class="duration",
            unit="min",
            state_class="measurement",
        ),
        SensorField(
            key="second_set",
            device_class="duration",
            unit="s",
            state_class="measurement",
        ),
        SensorField(key="ota", device_class="enum"),
        SensorField(key="error_code", device_class="enum"),
        SensorField(key="version", device_class="enum"),
        SensorField(key="cbs_version", device_class="enum"),
        SensorField(key="cloudmenuid", device_class="enum"),
    ),
    binary_sensors=(
        BinarySensorField(key="lock", device_class="lock"),
        BinarySensorField(key="furnace_light", device_class="light"),
        BinarySensorField(key="dissipate_heat", device_class="running"),
        BinarySensorField(key="pre_heat", device_class="running"),
        BinarySensorField(key="door_open", device_class="door"),
        BinarySensorField(key="lack_water", device_class="problem"),
        BinarySensorField(key="high_temperature_work", device_class="running"),
        BinarySensorField(key="lack_box", device_class="problem"),
        BinarySensorField(key="clean_sink_ponding", device_class="running"),
        BinarySensorField(key="clean_scale", device_class="running"),
        BinarySensorField(key="flip_side", device_class="running"),
        BinarySensorField(key="reaction", device_class="running"),
        BinarySensorField(key="ramadan", device_class="running"),
        BinarySensorField(key="change_water", device_class="running"),
        BinarySensorField(key="execute", device_class="running"),
    ),
    selects=(
        SelectField(
            key="work_status",
            options={
                "standby": {"work_status": "standby"},
                "working": {"work_status": "working"},
                "pause": {"work_status": "pause"},
                "finish": {"work_status": "finish"},
                "error": {"work_status": "error"},
            },
        ),
        SelectField(
            key="work_mode",
            options={
                "off": {"work_mode": "0"},
                "steam": {"work_mode": "1"},
                "cook": {"work_mode": "2"},
                "fry": {"work_mode": "3"},
                "bake": {"work_mode": "4"},
                "roast": {"work_mode": "5"},
                "stew": {"work_mode": "6"},
                "soup": {"work_mode": "7"},
                "rice": {"work_mode": "8"},
                "porridge": {"work_mode": "9"},
                "yogurt": {"work_mode": "10"},
                "ferment": {"work_mode": "11"},
                "defrost": {"work_mode": "12"},
                "keep_warm": {"work_mode": "13"},
                "clean": {"work_mode": "14"},
                "custom": {"work_mode": "ff"},
            },
        ),
    ),
)
