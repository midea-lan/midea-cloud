"""Midea cloud profile tests."""

from dataclasses import replace

import pytest

from mideacloud import MeijuCloud
from mideacloud.devices import MideaCloudDevice, get_cloud_device
from mideacloud.profiles import (
    PROFILES,
    DeviceProfile,
    ProfileExceptions,
    SensorField,
    apply_exceptions,
    get_profile,
    select_profile,
)

from .common import MockedCloud, mock_meiju_login, reply
from .const import APPLIANCE, MEIJU_STATUS

TEMPERATURE = SensorField(key="temperature")
HUMIDITY = SensorField(key="humidity")
DEFAULT = DeviceProfile(sensors=(TEMPERATURE, HUMIDITY))
EXCEPTIONS: dict[str, ProfileExceptions] = {
    "subtype:12": {"manufacturer": "subtype"},
    "00000Q1F": {"manufacturer": "sn8"},
    "category:wall_air_conditioner": {"manufacturer": "category"},
}


def test_apply_exceptions() -> None:
    """Test exceptions replace settings and add, replace or remove fields."""
    renamed = SensorField(key="temperature", translation_key="room_temperature")
    power = SensorField(key="power")

    profile = apply_exceptions(
        DEFAULT,
        {
            "queries": ({"query_type": "power"},),
            "sensors": {"add": (renamed, power), "remove": ("humidity",)},
        },
    )

    assert profile.queries == ({"query_type": "power"},)
    assert profile.sensors == (renamed, power)
    assert profile.switches == ()


@pytest.mark.parametrize(
    ("model_number", "sn8", "category", "manufacturer"),
    [
        pytest.param("12", "00000Q1F", "wall-air-conditioner", "subtype", id="subtype"),
        pytest.param("0", "00000Q1F", "wall-air-conditioner", "sn8", id="sn8"),
        pytest.param(
            "0",
            "00000000",
            "wall-air-conditioner",
            "category",
            id="category_without_sn8",
        ),
        pytest.param("0", "00000ABC", None, "Midea", id="default"),
    ],
)
def test_select_profile(
    model_number: str,
    sn8: str,
    category: str | None,
    manufacturer: str,
) -> None:
    """Test the most specific exceptions of an appliance apply."""
    appliance = replace(
        APPLIANCE,
        model_number=model_number,
        sn8=sn8,
        category=category,
    )

    profile = select_profile(DEFAULT, EXCEPTIONS, appliance)

    assert profile.manufacturer == manufacturer


def test_get_profile_unknown_type() -> None:
    """Test types without a profile have none."""
    assert get_profile(replace(APPLIANCE, appliance_type=0x01)) is None


@pytest.mark.asyncio
async def test_air_sensor_model_profile(
    mocked: MockedCloud,
    meiju: MeijuCloud,
) -> None:
    """Test an air sensor model reads its own fields."""
    appliance = replace(APPLIANCE, appliance_type=0xBC, sn8="79610129")
    device = get_cloud_device(meiju, appliance)
    assert isinstance(device, MideaCloudDevice)
    mock_meiju_login(mocked)
    mocked.post(MEIJU_STATUS, payload=reply({"env_temperature": "21.5"}))

    await device.async_refresh()

    assert [field.key for field in device.profile.sensors] == [
        "env_temperature",
        "env_humidity",
        "battery_level",
    ]
    assert device.sensor_value(device.profile.sensors[0]) == 21.5


@pytest.mark.asyncio
async def test_air_sensor_default_profile(
    mocked: MockedCloud,
    meiju: MeijuCloud,
) -> None:
    """Test the air sensor derives its indoor temperature."""
    device = MideaCloudDevice(meiju, APPLIANCE, PROFILES[0xBC][0])
    mock_meiju_login(mocked)
    mocked.post(MEIJU_STATUS, payload=reply({"temperature": 215, "co2": 600}))

    await device.async_refresh()

    sensors = {field.key: field for field in device.profile.sensors}
    assert device.sensor_value(sensors["indoor_temperature"]) == 21.5
    assert device.sensor_value(sensors["co2_value"]) == 600
