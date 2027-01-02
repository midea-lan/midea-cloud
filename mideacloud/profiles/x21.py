# Copyright 2021 George Zhao and contributors
# SPDX-License-Identifier: MIT

"""Default profile of the 0x21 appliance."""

from mideacloud.profiles.model import (
    ClimateField,
    DeviceProfile,
    SensorField,
    SwitchField,
)

X21_PROFILE = DeviceProfile(
    sensors=(
        SensorField(
            key="room_temp",
            device_class="temperature",
            unit="°C",
            state_class="measurement",
            precision=0.5,
        ),
        SensorField(
            key="cool_temp_set",
            device_class="temperature",
            unit="°C",
            state_class="measurement",
            precision=0.5,
        ),
        SensorField(
            key="heat_temp_set",
            device_class="temperature",
            unit="°C",
            state_class="measurement",
            precision=0.5,
        ),
    ),
    switches=(
        SwitchField(key="is_lock_heat", device_class="switch", rationale=("0", "1")),
        SwitchField(key="is_lock_cool", device_class="switch", rationale=("0", "1")),
        SwitchField(key="fan_speed_lock", device_class="switch", rationale=("0", "1")),
        SwitchField(key="is_lock_rc", device_class="switch", rationale=("0", "1")),
    ),
    climates=(
        ClimateField(
            key="thermostat",
            hvac_modes={
                "off": {"run_mode": "0"},
                "fan_only": {"run_mode": "1"},
                "cool": {"run_mode": "2"},
                "heat": {"run_mode": "3"},
                "auto": {"run_mode": "4"},
                "dry": {"run_mode": "5"},
            },
            fan_modes={
                "off": {"fan_speed": "0"},
                "1": {"fan_speed": "1"},
                "2": {"fan_speed": "2"},
                "3": {"fan_speed": "3"},
                "4": {"fan_speed": "4"},
                "5": {"fan_speed": "5"},
                "6": {"fan_speed": "6"},
                "7": {"fan_speed": "7"},
                "auto": {"fan_speed": "8"},
            },
            preset_modes={
                "none": {"extflag": "0"},
                "electric_heat": {"extflag": "2"},
                "swing": {"extflag": "4"},
                "electric_heat_swing": {"extflag": "6"},
            },
            target_temperature="cool_temp_set",
            current_temperature="room_temp",
            min_temp=17,
            max_temp=30,
            precision=0.5,
        ),
    ),
)
