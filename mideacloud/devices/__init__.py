"""Midea cloud devices."""

from mideacloud.cloud import MideaCloud
from mideacloud.models import MideaCloudAppliance
from mideacloud.profiles import get_profile

from .base import ClimateAction, HumidifierAction, MideaCloudDevice, VacuumActivity


def get_cloud_device(
    cloud: MideaCloud,
    appliance: MideaCloudAppliance,
) -> MideaCloudDevice | None:
    """Return the device for a cloud appliance, or None if its type is unsupported."""
    if profile := get_profile(appliance):
        return MideaCloudDevice(cloud, appliance, profile)
    return None


__all__ = [
    "ClimateAction",
    "HumidifierAction",
    "MideaCloudDevice",
    "VacuumActivity",
    "get_cloud_device",
]
