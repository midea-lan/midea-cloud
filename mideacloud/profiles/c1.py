# Copyright 2021 George Zhao and contributors
# SPDX-License-Identifier: MIT

"""Default profile of the 0xC1 appliance."""

from mideacloud.profiles.model import (
    BinarySensorField,
    Calculation,
    ClimateField,
    DeviceProfile,
    NumberField,
    SelectField,
    SensorField,
    SwitchField,
    WaterHeaterField,
)

C1_PROFILE = DeviceProfile(
    calculate=(
        Calculation(
            output="rated_power",
            inputs=("rate_high", "rate_lower"),
            compute=lambda v: v["rate_high"] * 256 + v["rate_lower"],
        ),
        Calculation(
            output="current_power",
            inputs=("cur_rate_high", "cur_rate_lower"),
            compute=lambda v: v["cur_rate_high"] * 256 + v["cur_rate_lower"],
        ),
    ),
    sensors=(
        SensorField(
            key="in_temperature",
            device_class="temperature",
            unit="°C",
            state_class="measurement",
        ),
        SensorField(
            key="out_temperature",
            device_class="temperature",
            unit="°C",
            state_class="measurement",
        ),
        SensorField(
            key="bash_temperature",
            device_class="temperature",
            unit="°C",
            state_class="measurement",
        ),
        SensorField(
            key="bash_target_temperature",
            device_class="temperature",
            unit="°C",
            state_class="measurement",
        ),
        SensorField(
            key="heating_temperature",
            device_class="temperature",
            unit="°C",
            state_class="measurement",
        ),
        SensorField(
            key="heating_target_temperature",
            device_class="temperature",
            unit="°C",
            state_class="measurement",
        ),
        SensorField(
            key="heating_gap_temperature",
            device_class="temperature",
            unit="°C",
            state_class="measurement",
        ),
        SensorField(
            key="user_mode_target_temperature",
            device_class="temperature",
            unit="°C",
            state_class="measurement",
        ),
        SensorField(
            key="activity_mode_target_temperature",
            device_class="temperature",
            unit="°C",
            state_class="measurement",
        ),
        SensorField(
            key="sleep_mode_target_temperature",
            device_class="temperature",
            unit="°C",
            state_class="measurement",
        ),
        SensorField(
            key="rated_power", device_class="power", unit="W", state_class="measurement"
        ),
        SensorField(
            key="current_power",
            device_class="power",
            unit="W",
            state_class="measurement",
        ),
        SensorField(
            key="flow_volume",
            device_class="volume_flow_rate",
            unit="L/min",
            state_class="measurement",
        ),
        SensorField(
            key="last_time",
            device_class="duration",
            unit="h",
            state_class="measurement",
        ),
        SensorField(key="bash_mode", device_class="enum"),
        SensorField(key="heating_mode", device_class="enum"),
        SensorField(key="hot_style", device_class="enum"),
        SensorField(key="bash_function", device_class="enum"),
        SensorField(key="three_way_mode", device_class="enum"),
        SensorField(key="heating_unit_type", device_class="enum"),
        SensorField(key="light_gear", device_class="enum"),
    ),
    binary_sensors=(
        BinarySensorField(key="wait_power", device_class="running"),
        BinarySensorField(key="hot_power", device_class="running"),
        BinarySensorField(key="warm_power", device_class="running"),
        BinarySensorField(key="cold_power", device_class="running"),
        BinarySensorField(key="sleep_power", device_class="running"),
        BinarySensorField(key="appoint_power", device_class="running"),
    ),
    switches=(
        SwitchField(key="power", device_class="switch"),
        SwitchField(key="buzzer", device_class="switch"),
        SwitchField(key="pump", device_class="switch"),
        SwitchField(key="wait_power", device_class="switch"),
        SwitchField(key="hot_power", device_class="switch"),
        SwitchField(key="warm_power", device_class="switch"),
        SwitchField(key="cold_power", device_class="switch"),
        SwitchField(key="sleep_power", device_class="switch"),
        SwitchField(key="appoint_power", device_class="switch"),
    ),
    selects=(
        SelectField(
            key="hot_style", options={"1": {"hot_style": 1}, "2": {"hot_style": 2}}
        ),
        SelectField(
            key="bash_mode",
            options={
                "0": {"bash_mode": 0},
                "1": {"bash_mode": 1},
                "2": {"bash_mode": 2},
                "3": {"bash_mode": 3},
            },
        ),
        SelectField(
            key="heating_mode",
            options={
                "0": {"heating_mode": 0},
                "1": {"heating_mode": 1},
                "2": {"heating_mode": 2},
                "3": {"heating_mode": 3},
            },
        ),
        SelectField(
            key="three_way_mode",
            options={
                "heating": {"three_way_mode": "heating"},
                "bath": {"three_way_mode": "bath"},
            },
        ),
        SelectField(
            key="heating_unit_type",
            options={
                "floor_heating": {"heating_unit_type": "floor_heating"},
                "radiator": {"heating_unit_type": "radiator"},
            },
        ),
    ),
    numbers=(
        NumberField(key="bash_target_temperature", min=30, max=75, step=1, unit="°C"),
        NumberField(key="bash_gap_temperature", min=0, max=10, step=1, unit="°C"),
        NumberField(
            key="heating_target_temperature", min=30, max=75, step=1, unit="°C"
        ),
        NumberField(key="heating_gap_temperature", min=0, max=10, step=1, unit="°C"),
        NumberField(key="last_time", min=0, max=255, step=1, unit="h"),
        NumberField(
            key="user_mode_target_temperature", min=30, max=75, step=1, unit="°C"
        ),
        NumberField(
            key="activity_mode_target_temperature", min=30, max=75, step=1, unit="°C"
        ),
        NumberField(
            key="sleep_mode_target_temperature", min=30, max=75, step=1, unit="°C"
        ),
        NumberField(key="light_gear", min=0, max=7, step=1),
    ),
    climates=(
        ClimateField(
            key="heating",
            power="power",
            hvac_modes={
                "off": {"power": "off"},
                "heat": {"power": "on", "heating_mode": 1},
            },
            target_temperature="heating_target_temperature",
            current_temperature="heating_temperature",
            min_temp=30,
            max_temp=75,
        ),
    ),
    water_heaters=(
        WaterHeaterField(
            key="water_heater",
            power="power",
            operations={"off": {"power": "off"}, "heat": {"power": "on"}},
            target_temperature="bash_target_temperature",
            current_temperature="bash_temperature",
            min_temp=30,
            max_temp=75,
        ),
    ),
)
