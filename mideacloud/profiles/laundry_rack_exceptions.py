# Copyright 2021 George Zhao and contributors
# SPDX-License-Identifier: MIT

"""Per-model laundry rack profile exceptions."""

from mideacloud.profiles.model import (
    BinarySensorField,
    NumberField,
    ProfileExceptions,
    SensorField,
    SwitchField,
)

X17_EXCEPTIONS: dict[str, ProfileExceptions] = {
    "category:laundry_rack": {
        "numbers": {
            "add": (
                NumberField(
                    key="custom_height",
                    min=0,
                    max=100,
                    step=10,
                    translation_key="laundry_height",
                ),
            ),
        },
    },
    "M1100014": {
        "sensors": {
            "add": (
                SensorField(key="current_height", state_class="measurement", unit="cm"),
                SensorField(
                    key="location_status",
                    device_class="enum",
                    options=("normal", "upper_limit", "lower_limit"),
                ),
                SensorField(key="error_code", state_class="measurement"),
            ),
        },
        "binary_sensors": {
            "add": (BinarySensorField(key="body_induction", device_class="motion"),),
        },
        "switches": {
            "add": (
                SwitchField(key="set_light_off", device_class="switch"),
                SwitchField(key="mic_switch", device_class="switch"),
                SwitchField(key="horn_switch", device_class="switch"),
                SwitchField(key="wakeup_free_switch", device_class="switch"),
                SwitchField(key="continuous_dialogue_switch", device_class="switch"),
                SwitchField(
                    key="remote_control_broadcast_switch", device_class="switch"
                ),
                SwitchField(key="lift_up_switch", device_class="switch"),
                SwitchField(key="wifi_light_switch", device_class="switch"),
            ),
        },
        "numbers": {
            "add": (
                NumberField(
                    key="timing_light_off", min=0, max=1440, step=1, unit="min"
                ),
                NumberField(key="voice_set", min=0, max=100, step=1),
            ),
        },
    },
}
