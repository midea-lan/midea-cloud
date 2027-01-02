# Copyright 2021 George Zhao and contributors
# SPDX-License-Identifier: MIT

"""Per-model heater profile exceptions."""

from mideacloud.profiles.model import (
    ClimateField,
    ProfileExceptions,
    SensorField,
    SwitchField,
)

FB_EXCEPTIONS: dict[str, ProfileExceptions] = {
    "570667EC": {
        "sensors": {
            "add": (
                SensorField(
                    key="cur_temperature",
                    device_class="temperature",
                    unit="°C",
                    state_class="measurement",
                ),
            ),
        },
        "switches": {
            "add": (
                SwitchField(key="auto_power_off", device_class="switch"),
                SwitchField(
                    key="humidification",
                    device_class="switch",
                    rationale=("off", "no_change"),
                ),
                SwitchField(
                    key="screen_close",
                    device_class="switch",
                    rationale=("on", "off"),
                    translation_key="display_on_off",
                ),
                SwitchField(
                    key="voice",
                    device_class="switch",
                    rationale=("close_buzzer", "open_buzzer"),
                    translation_key="buzzer",
                ),
            ),
        },
        "selects": {
            "remove": ("gear",),
        },
        "climates": {
            "add": (
                ClimateField(
                    key="electric_heater",
                    power="power",
                    hvac_modes={"off": {"power": "off"}, "heat": {"power": "on"}},
                    preset_modes={
                        "full_off": {"gear": 0},
                        "left_warm": {"gear": 1},
                        "right_warm": {"gear": 2},
                        "full_on": {"gear": 3},
                    },
                    target_temperature="temperature",
                    current_temperature="cur_temperature",
                    min_temp=5,
                    max_temp=35,
                    precision=1,
                ),
            ),
        },
    },
}
