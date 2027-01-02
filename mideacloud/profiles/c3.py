# Copyright 2021 George Zhao and contributors
# SPDX-License-Identifier: MIT

"""Default profile of the 0xC3 appliance."""

from mideacloud.profiles.model import (
    ClimateField,
    DeviceProfile,
    SensorField,
    SwitchField,
)

C3_PROFILE = DeviceProfile(
    sensors=(
        SensorField(key="run_mode_set", device_class="enum", translation_key="mode"),
        SensorField(
            key="room_temp_set",
            device_class="temperature",
            unit="°C",
            state_class="measurement",
            translation_key="room_temperature",
        ),
        SensorField(
            key="t4",
            device_class="temperature",
            unit="°C",
            state_class="measurement",
            translation_key="outside_temperature",
        ),
        SensorField(
            key="tank_actual_temp",
            device_class="temperature",
            unit="°C",
            state_class="measurement",
            translation_key="cur_temperature",
        ),
    ),
    switches=(
        SwitchField(key="fastdhw_state", device_class="switch"),
        SwitchField(key="forcetbh_state", device_class="switch"),
    ),
    climates=(
        ClimateField(
            key="Zone1",
            translation_key="zone1",
            power="zone1_power_state",
            hvac_modes={
                "off": {"zone1_power_state": "off"},
                "heat": {"zone1_power_state": "on"},
            },
            target_temperature="zone1_temp_set",
            min_temp="zone1_heat_min_set_temp",
            max_temp="zone1_heat_max_set_temp",
            precision=0.5,
        ),
        ClimateField(
            key="DHW",
            translation_key="dhw",
            power="dhw_power_state",
            hvac_modes={
                "off": {"dhw_power_state": "off"},
                "heat": {"dhw_power_state": "on"},
            },
            target_temperature="dhw_temp_set",
            current_temperature="tank_actual_temp",
            min_temp="dhw_min_set_temp",
            max_temp="dhw_max_set_temp",
            precision=0.5,
        ),
    ),
)
