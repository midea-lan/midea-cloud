# Copyright 2021 George Zhao and contributors
# SPDX-License-Identifier: MIT

"""Default profile of the 0xCD appliance."""

from mideacloud.profiles.model import (
    Calculation,
    ClimateField,
    DeviceProfile,
    SensorField,
    SwitchField,
)

CD_PROFILE = DeviceProfile(
    calculate=(
        Calculation(
            output="temperature",
            inputs=("set_temperature",),
            compute=lambda v: float((v["set_temperature"] - 106) / 74 * 37 + 38),
        ),
        Calculation(
            output="cur_temperature",
            inputs=("water_box_temperature",),
            compute=lambda v: float((v["water_box_temperature"] - 106) / 74 * 37 + 38),
        ),
    ),
    calculate_set=(
        Calculation(
            output="set_temperature",
            inputs=("temperature",),
            compute=lambda v: float((v["temperature"] - 38) / 37 * 74 + 106),
        ),
    ),
    sensors=(
        SensorField(
            key="cur_temperature",
            device_class="temperature",
            unit="°C",
            state_class="measurement",
        ),
    ),
    switches=(
        SwitchField(key="power", device_class="switch"),
        SwitchField(key="mute", device_class="switch"),
    ),
    climates=(
        ClimateField(
            key="water_heater",
            power="power",
            hvac_modes={"off": {"power": "off"}, "heat": {"power": "on"}},
            preset_modes={
                "standard": {"mode": "standard"},
                "energy_saving": {"mode": "energy"},
                "fast_heating": {"mode": "compatibilizing"},
            },
            target_temperature="temperature",
            current_temperature="cur_temperature",
            min_temp=38,
            max_temp=75,
            precision=1,
        ),
    ),
)
