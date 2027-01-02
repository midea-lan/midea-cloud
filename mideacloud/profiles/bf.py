# Copyright 2021 George Zhao and contributors
# SPDX-License-Identifier: MIT

"""Default profile of the 0xBF appliance."""

from mideacloud.profiles.model import (
    BinarySensorField,
    Calculation,
    DeviceProfile,
    SensorField,
)

BF_PROFILE = DeviceProfile(
    calculate=(
        Calculation(
            output="work_time",
            inputs=("work_second", "work_minute", "work_hour"),
            compute=lambda v: (
                v["work_second"] + 60 * v["work_minute"] + 3600 * v["work_hour"]
            ),
        ),
        Calculation(
            output="set_time",
            inputs=("second_set", "minute_set", "hour_set"),
            compute=lambda v: (
                v["second_set"] + 60 * v["minute_set"] + 3600 * v["hour_set"]
            ),
        ),
    ),
    sensors=(
        SensorField(key="error_code"),
        SensorField(
            key="temperature",
            device_class="temperature",
            unit="°C",
            state_class="measurement",
        ),
        SensorField(
            key="temperature_above",
            device_class="temperature",
            unit="°C",
            state_class="measurement",
        ),
        SensorField(
            key="temperature_underside",
            device_class="temperature",
            unit="°C",
            state_class="measurement",
        ),
        SensorField(key="fire_power"),
        SensorField(key="work_mode"),
        SensorField(key="mouthfeel"),
        SensorField(key="execute"),
        SensorField(key="steam_quantity"),
        SensorField(key="stepnum"),
        SensorField(key="totalstep"),
        SensorField(key="people_number"),
        SensorField(key="weight"),
        SensorField(key="version"),
        SensorField(key="cbs_version"),
        SensorField(key="work_status", device_class="enum"),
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
            key="work_time",
            device_class="duration",
            unit="s",
            state_class="measurement",
        ),
        SensorField(
            key="set_time", device_class="duration", unit="s", state_class="measurement"
        ),
    ),
    binary_sensors=(
        BinarySensorField(key="clean_scale", device_class="problem", rationale=(0, 1)),
        BinarySensorField(
            key="clean_sink_ponding", device_class="problem", rationale=(0, 1)
        ),
        BinarySensorField(key="lack_box", device_class="problem", rationale=(0, 1)),
        BinarySensorField(key="dissipate_heat", device_class="running"),
        BinarySensorField(key="flip_side", device_class="running", rationale=(0, 1)),
        BinarySensorField(
            key="high_temperature_work", device_class="running", rationale=(0, 1)
        ),
        BinarySensorField(key="pre_heat", device_class="running"),
        BinarySensorField(key="camera_status", device_class="running"),
        BinarySensorField(key="live_video_status", device_class="running"),
        BinarySensorField(key="lack_water", device_class="running", rationale=(0, 1)),
        BinarySensorField(key="door_open", device_class="running"),
        BinarySensorField(key="change_water", device_class="running", rationale=(0, 1)),
    ),
)
