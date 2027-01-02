# Copyright 2021 George Zhao and contributors
# SPDX-License-Identifier: MIT

"""Default profile of the 0xFB appliance."""

from mideacloud.profiles.model import (
    ClimateField,
    DeviceProfile,
    LockField,
    SelectField,
    SensorField,
    SwitchField,
)

FB_PROFILE = DeviceProfile(
    sensors=(
        SensorField(
            key="power_statistics",
            device_class="power",
            unit="W",
            state_class="measurement",
        ),
    ),
    switches=(
        SwitchField(key="screen_close", device_class="switch", rationale=("on", "off")),
    ),
    selects=(
        SelectField(key="gear", options={"low": {"gear": 1}, "high": {"gear": 3}}),
    ),
    locks=(LockField(key="lock", translation_key="child_lock"),),
    climates=(
        ClimateField(
            key="electric_heater",
            power="power",
            hvac_modes={"off": {"power": "off"}, "heat": {"power": "on"}},
            target_temperature="temperature",
            current_temperature="cur_temperature",
            min_temp=5,
            max_temp=35,
            precision=0.5,
        ),
    ),
)
