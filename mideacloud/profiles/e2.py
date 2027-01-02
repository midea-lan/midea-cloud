# Copyright 2021 George Zhao and contributors
# SPDX-License-Identifier: MIT

"""Default profile of the 0xE2 appliance."""

from mideacloud.profiles.model import (
    BinarySensorField,
    ClimateField,
    DeviceProfile,
    NumberField,
    SensorField,
    SwitchField,
)

E2_PROFILE = DeviceProfile(
    sensors=(
        SensorField(
            key="temperature",
            device_class="temperature",
            unit="°C",
            state_class="measurement",
        ),
        SensorField(
            key="cur_temperature",
            device_class="temperature",
            unit="°C",
            state_class="measurement",
        ),
        SensorField(
            key="top_temp",
            device_class="temperature",
            unit="°C",
            state_class="measurement",
        ),
        SensorField(
            key="bottom_temp",
            device_class="temperature",
            unit="°C",
            state_class="measurement",
        ),
        SensorField(
            key="in_temperature",
            device_class="temperature",
            unit="°C",
            state_class="measurement",
        ),
        SensorField(
            key="passwater_lowbyte", device_class="water", unit="L", state_class="total"
        ),
        SensorField(
            key="passwater_highbyte",
            device_class="water",
            unit="L",
            state_class="total",
        ),
        SensorField(key="rate", device_class="enum"),
        SensorField(key="cur_rate", device_class="enum"),
        SensorField(
            key="sterilize_left_days",
            device_class="duration",
            unit="d",
            state_class="measurement",
        ),
        SensorField(
            key="uv_sterilize_minute",
            device_class="duration",
            unit="min",
            state_class="measurement",
        ),
        SensorField(
            key="uv_sterilize_second",
            device_class="duration",
            unit="s",
            state_class="measurement",
        ),
        SensorField(
            key="screen_light",
            device_class="illuminance",
            unit="lx",
            state_class="measurement",
        ),
        SensorField(
            key="morning_night_bash",
            device_class="duration",
            unit="min",
            state_class="measurement",
        ),
        SensorField(key="tds_value", device_class="enum"),
        SensorField(key="heat_water_level", device_class="enum"),
        SensorField(key="flow", device_class="enum"),
        SensorField(
            key="end_time_hour",
            device_class="duration",
            unit="h",
            state_class="measurement",
        ),
        SensorField(
            key="end_time_minute",
            device_class="duration",
            unit="min",
            state_class="measurement",
        ),
        SensorField(
            key="wash_temperature",
            device_class="temperature",
            unit="°C",
            state_class="measurement",
        ),
        SensorField(key="sterilize_cycle_index", device_class="enum"),
        SensorField(key="discharge_status", device_class="enum"),
        SensorField(key="error_code", device_class="enum"),
        SensorField(key="water_system", device_class="enum"),
        SensorField(
            key="discharge_left_time",
            device_class="duration",
            unit="min",
            state_class="measurement",
        ),
        SensorField(key="mg_remain", device_class="enum"),
        SensorField(
            key="waterday_lowbyte", device_class="water", unit="L", state_class="total"
        ),
        SensorField(
            key="waterday_highbyte", device_class="water", unit="L", state_class="total"
        ),
    ),
    binary_sensors=(
        BinarySensorField(key="door_status", device_class="door"),
        BinarySensorField(key="limit_error", device_class="problem"),
        BinarySensorField(key="sensor_error", device_class="problem"),
        BinarySensorField(key="communication_error", device_class="problem"),
        BinarySensorField(key="ele_exception", device_class="problem"),
        BinarySensorField(key="elec_warning", device_class="problem"),
    ),
    switches=(
        SwitchField(key="power", device_class="switch"),
        SwitchField(key="ti_protect", device_class="switch"),
        SwitchField(key="auto_off", device_class="switch"),
        SwitchField(key="protect", device_class="switch"),
        SwitchField(key="sleep", device_class="switch"),
        SwitchField(key="memory", device_class="switch"),
        SwitchField(key="safe", device_class="switch"),
        SwitchField(key="water_flow", device_class="switch"),
        SwitchField(key="sterilization", device_class="switch"),
    ),
    numbers=(NumberField(key="water_quality", min=0, max=3, step=1),),
    climates=(
        ClimateField(
            key="water_heater",
            power="power",
            hvac_modes={"off": {"power": "off"}, "heat": {"power": "on"}},
            target_temperature="temperature",
            current_temperature="cur_temperature",
            min_temp=30,
            max_temp=80,
            precision=1,
        ),
    ),
)
