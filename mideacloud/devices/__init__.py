# Copyright 2021 George Zhao and contributors
# SPDX-License-Identifier: MIT

"""Midea cloud devices."""

from mideacloud.cloud import MeijuCloud, MideaCloud
from mideacloud.models import MideaCloudAppliance
from mideacloud.profiles import get_profile

from .base import ClimateAction, HumidifierAction, MideaCloudDevice, VacuumActivity
from .gateway_node import MideaGatewayNodeDevice

# 0x21 nodes sit behind a gateway that only the Meiju cloud reaches.
_GATEWAY_NODE_TYPE = 0x21


def get_cloud_device(
    cloud: MideaCloud,
    appliance: MideaCloudAppliance,
) -> MideaCloudDevice | None:
    """Return the device for a cloud appliance, or None if its type is unsupported."""
    if appliance.appliance_type == _GATEWAY_NODE_TYPE:
        if not isinstance(cloud, MeijuCloud):
            return None
        return MideaGatewayNodeDevice(cloud, appliance, get_profile(appliance))
    if profile := get_profile(appliance):
        return MideaCloudDevice(cloud, appliance, profile)
    return None


__all__ = [
    "ClimateAction",
    "HumidifierAction",
    "MideaCloudDevice",
    "MideaGatewayNodeDevice",
    "VacuumActivity",
    "get_cloud_device",
]
