# Copyright 2021 George Zhao and contributors
# SPDX-License-Identifier: MIT

"""Default profile of the 0x9B appliance."""

from mideacloud.profiles.model import (
    DeviceProfile,
    SensorField,
)

X9B_PROFILE = DeviceProfile(
    sensors=(SensorField(key="work_status", device_class="enum"),),
)
