# Copyright 2021 George Zhao and contributors
# SPDX-License-Identifier: MIT

"""Default profile of the 0x17 appliance."""

from mideacloud.profiles.model import (
    CoverField,
    DeviceProfile,
    LightField,
    NumberField,
    SwitchField,
)

X17_PROFILE = DeviceProfile(
    switches=(
        SwitchField(key="laundry", device_class="switch"),
        SwitchField(key="offline_voice_function", device_class="switch"),
    ),
    numbers=(
        NumberField(key="custom_height", min=0, max=100, step=10),
        NumberField(key="custom_timing", min=0, max=180, step=5, unit="min"),
    ),
    lights=(
        LightField(
            key="common_light",
            power="light",
            brightness="light_brightness",
            brightness_range=(20, 100),
        ),
    ),
    covers=(
        CoverField(
            key="updown", open_value="up", close_value="down", stop_value="pause"
        ),
    ),
)
