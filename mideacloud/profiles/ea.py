"""Default profile of the 0xEA appliance."""

from mideacloud.profiles.model import (
    BinarySensorField,
    Calculation,
    DeviceProfile,
    SelectField,
    SensorField,
)

EA_PROFILE = DeviceProfile(
    rationale=(0, 1),
    calculate=(
        Calculation(
            output="remaining_time",
            inputs=("left_time_hour", "left_time_min"),
            compute=lambda v: v["left_time_hour"] * 60 + v["left_time_min"],
        ),
        Calculation(
            output="warming_time",
            inputs=("warm_time_hour", "warm_time_min"),
            compute=lambda v: v["warm_time_hour"] * 60 + v["warm_time_min"],
        ),
        Calculation(
            output="delay_time",
            inputs=("order_time_hour", "order_time_min"),
            compute=lambda v: v["order_time_hour"] * 60 + v["order_time_min"],
        ),
    ),
    sensors=(
        SensorField(key="work_stage"),
        SensorField(
            key="voltage", device_class="voltage", unit="V", state_class="measurement"
        ),
        SensorField(
            key="top_temperature",
            device_class="temperature",
            unit="°C",
            state_class="measurement",
        ),
        SensorField(
            key="bottom_temperature",
            device_class="temperature",
            unit="°C",
            state_class="measurement",
        ),
        SensorField(key="remaining_time", unit="min"),
        SensorField(key="warming_time", unit="min"),
        SensorField(key="delay_time", unit="min"),
    ),
    binary_sensors=(
        BinarySensorField(key="top_hot", device_class="running"),
        BinarySensorField(key="flank_hot", device_class="running"),
        BinarySensorField(key="bottom_hot", device_class="running"),
    ),
    selects=(
        SelectField(
            key="mode",
            options={
                "essence_rice": {"mode": "essence_rice", "work_status": "cooking"},
                "porridge": {"mode": "gruel", "work_status": "cooking"},
                "reheat_rice": {"mode": "heat_rice", "work_status": "cooking"},
                "congee": {"mode": "boil_congee", "work_status": "cooking"},
                "soup": {"mode": "cook_soup", "work_status": "cooking"},
                "steam": {"mode": "stewing", "work_status": "cooking"},
            },
        ),
        SelectField(
            key="rice_type",
            options={
                "none": {"rice_type": "none"},
                "northeast_rice": {"rice_type": "northeast"},
                "long_grain_rice": {"rice_type": "longrain"},
                "fragrant_rice": {"rice_type": "fragrant"},
                "wuchang_rice": {"rice_type": "five"},
            },
        ),
        SelectField(
            key="work_status",
            options={
                "stop": {"work_status": "cancel"},
                "cooking": {"work_status": "cooking"},
                "keep_warm": {"work_status": "keep_warm"},
                "rice_awakening": {"work_status": "awakening_rice"},
                "scheduled": {"work_status": "schedule"},
            },
        ),
    ),
)
