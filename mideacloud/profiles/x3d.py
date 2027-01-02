# Copyright 2021 George Zhao and contributors
# SPDX-License-Identifier: MIT

"""Default profile of the 0x3D appliance."""

from mideacloud.profiles.model import (
    DeviceProfile,
    SelectField,
    SensorField,
    SwitchField,
)

X3D_PROFILE = DeviceProfile(
    sensors=(
        SensorField(
            key="cur_temp",
            device_class="temperature",
            unit="°C",
            state_class="measurement",
        ),
    ),
    switches=(
        SwitchField(
            key="work_switch", device_class="switch", rationale=("cancel", "work")
        ),
    ),
    selects=(
        SelectField(
            key="warm_target_temp",
            options={
                "45_c": {"warm_target_temp": "45"},
                "55_c": {"warm_target_temp": "55"},
                "65_c": {"warm_target_temp": "65"},
                "75_c": {"warm_target_temp": "75"},
                "85_c": {"warm_target_temp": "85"},
            },
        ),
        SelectField(
            key="boil_target_temp",
            options={
                "45_c": {"boil_target_temp": "45"},
                "55_c": {"boil_target_temp": "55"},
                "65_c": {"boil_target_temp": "65"},
                "75_c": {"boil_target_temp": "75"},
                "85_c": {"boil_target_temp": "85"},
            },
        ),
    ),
)
