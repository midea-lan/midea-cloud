# Copyright 2021 George Zhao and contributors
# SPDX-License-Identifier: MIT

"""Default profile of the 0xB6 appliance."""

from mideacloud.profiles.model import (
    ButtonField,
    Calculation,
    DeviceProfile,
    NumberField,
    SelectField,
    SensorField,
    SwitchField,
)

B6_PROFILE = DeviceProfile(
    centralized=("lightness",),
    calculate=(
        Calculation(
            output="b7_vbattery",
            inputs=("b7_vbatt",),
            compute=lambda v: float(v["b7_vbatt"] / 1000.0),
        ),
        Calculation(
            output="total_energy_consumption",
            inputs=("total_working_time",),
            compute=lambda v: float(v["total_working_time"] / 60 * 0.14),
        ),
    ),
    sensors=(
        SensorField(key="b7_left_status", device_class="enum"),
        SensorField(key="b7_right_status", device_class="enum"),
        SensorField(
            key="b7_vbattery",
            device_class="voltage",
            unit="V",
            state_class="measurement",
            translation_key="battery_voltage",
        ),
        SensorField(
            key="total_working_time",
            device_class="duration",
            unit="min",
            state_class="total_increasing",
        ),
        SensorField(
            key="total_energy_consumption",
            device_class="energy",
            unit="kWh",
            state_class="total_increasing",
            translation_key="total_elec_value",
        ),
        SensorField(
            key="wind_pressure",
            device_class="pressure",
            unit="Pa",
            state_class="measurement",
        ),
    ),
    switches=(
        SwitchField(key="power", device_class="switch"),
        SwitchField(key="light", device_class="switch"),
        SwitchField(key="wisdom_wind", device_class="switch"),
    ),
    selects=(
        SelectField(
            key="wind_pressure",
            options={
                "off": {"wind_pressure": "0"},
                "low": {"wind_pressure": "1"},
                "medium": {"wind_pressure": "2"},
                "high": {"wind_pressure": "3"},
                "extreme": {"wind_pressure": "4"},
            },
        ),
        SelectField(
            key="gear",
            options={
                "off": {"gear": 0},
                "low": {"gear": 1},
                "medium": {"gear": 2},
                "high": {"gear": 3},
                "extreme": {"gear": 4},
            },
        ),
        SelectField(
            key="gesture",
            options={"off": {"gesture": "off"}, "on": {"gesture": "on"}},
            command={
                "electronic_control_version": 2,
                "type": "b6",
                "b6_action": "setting",
                "setting": "gesture",
            },
        ),
        SelectField(
            key="gesture_value",
            options={
                "power_toggle": {"gesture_value": 1},
                "adjust_speed": {"gesture_value": 2},
                "light_toggle": {"gesture_value": 3},
                "power_and_speed": {"gesture_value": 4},
            },
            command={
                "electronic_control_version": 2,
                "type": "b6",
                "b6_action": "setting",
                "setting": "gesture",
            },
        ),
        SelectField(
            key="gesture_sensitivity_value",
            options={
                "low": {"gesture_sensitivity_value": 1},
                "medium": {"gesture_sensitivity_value": 2},
                "high": {"gesture_sensitivity_value": 3},
            },
            command={
                "electronic_control_version": 2,
                "type": "b6",
                "b6_action": "setting",
                "setting": "gesture",
            },
        ),
        SelectField(
            key="inverter",
            options={"off": {"inverter": "off"}, "on": {"inverter": "on"}},
            command={
                "electronic_control_version": 2,
                "type": "b6",
                "b6_action": "control",
            },
        ),
        SelectField(
            key="light",
            options={"off": {"light": "off"}, "on": {"light": "on"}},
            command={
                "electronic_control_version": 2,
                "type": "b6",
                "b6_action": "setting",
                "setting": "light",
            },
        ),
    ),
    numbers=(
        NumberField(
            key="lightness",
            min=10,
            max=100,
            step=5,
            command={
                "electronic_control_version": 2,
                "type": "b6",
                "b6_action": "setting",
                "setting": "light",
                "lightness": "{value}",
            },
        ),
    ),
    buttons=(
        ButtonField(
            key="left_stove_off",
            command={
                "electronic_control_version": 2,
                "type": "b7",
                "b7_work_burner_control": 1,
                "b7_function_control": 1,
            },
        ),
        ButtonField(
            key="right_stove_off",
            command={
                "electronic_control_version": 2,
                "type": "b7",
                "b7_work_burner_control": 2,
                "b7_function_control": 1,
            },
        ),
        ButtonField(
            key="middle_stove_off",
            command={
                "electronic_control_version": 2,
                "type": "b7",
                "b7_work_burner_control": 3,
                "b7_function_control": 1,
            },
        ),
    ),
)
