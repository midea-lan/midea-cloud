"""Default profile of the 0xD9 appliance."""

from mideacloud.profiles.model import (
    BinarySensorField,
    Calculation,
    DeviceProfile,
    LockField,
    SelectField,
    SensorField,
    SwitchField,
)

D9_PROFILE = DeviceProfile(
    queries=({"query_type": "db"},),
    calculate=(
        Calculation(
            output="remaining_time",
            inputs=("db_remain_time",),
            compute=lambda v: v["db_remain_time"],
        ),
    ),
    sensors=(
        SensorField(
            key="db_remain_time",
            device_class="duration",
            unit="min",
            state_class="measurement",
        ),
        SensorField(
            key="db_progress",
            device_class="battery",
            unit="%",
            state_class="measurement",
        ),
        SensorField(
            key="db_running_status",
            device_class="enum",
            translation_key="running_status",
        ),
        SensorField(key="db_error_code", device_class="enum"),
    ),
    binary_sensors=(
        BinarySensorField(
            key="db_door_opened", device_class="opening", translation_key="door_opened"
        ),
        BinarySensorField(
            key="db_bucket_water_overheating",
            device_class="problem",
            translation_key="bucket_water_overheating",
        ),
        BinarySensorField(
            key="db_drying_tunnel_overheating",
            device_class="problem",
            translation_key="drying_tunnel_overheating",
        ),
        BinarySensorField(
            key="db_detergent_needed",
            device_class="problem",
            translation_key="detergent_lack",
        ),
    ),
    switches=(
        SwitchField(key="db_power", device_class="switch"),
        SwitchField(
            key="db_control_status",
            device_class="switch",
            rationale=("pause", "start"),
            translation_key="control_status",
        ),
    ),
    selects=(
        SelectField(
            key="db_location_selection",
            options={
                "left": {"db_location_selection": "left"},
                "right": {"db_location_selection": "right"},
            },
        ),
        SelectField(
            key="db_program",
            options={
                "baby_clothes": {"db_program": "baby_clothes"},
                "baby_clothes_dry": {"db_program": 151},
                "clean_stains": {"db_program": "clean_stains"},
                "cold_wash": {"db_program": "cold_wash"},
                "cook_wash": {"db_program": "cook_wash"},
                "fast_wash": {"db_program": 137},
                "hot_wind_dry": {"db_program": 153},
                "rinsing_dehydration": {"db_program": "rinsing_dehydration"},
                "self_wash_5": {"db_program": "self_wash_5"},
                "single_dehytration": {"db_program": "single_dehytration"},
                "single_drying": {"db_program": "single_drying"},
                "small_wash_dry": {"db_program": 138},
                "socks": {"db_program": 148},
                "standard": {"db_program": "standard"},
                "underpants": {"db_program": 156},
                "underwear": {"db_program": "underwear"},
                "water_ssp": {"db_program": "water_ssp"},
            },
        ),
        SelectField(
            key="db_temperature",
            options={
                "cold": {"db_temperature": 0},
                "30_c": {"db_temperature": 3},
                "40_c": {"db_temperature": 4},
                "60_c": {"db_temperature": 5},
                "95_c": {"db_temperature": 6},
            },
            translation_key="temperature",
        ),
        SelectField(
            key="db_detergent",
            options={
                "off": {"db_detergent": 0},
                "level_1": {"db_detergent": 1},
                "level_2": {"db_detergent": 2},
                "level_3": {"db_detergent": 3},
            },
            translation_key="detergent",
        ),
        SelectField(
            key="db_dehydration_speed",
            options={
                "no_spin": {"db_dehydration_speed": 0},
                "800_rpm": {"db_dehydration_speed": 3},
                "1000_rpm": {"db_dehydration_speed": 4},
            },
            translation_key="dehydration_speed",
        ),
        SelectField(
            key="db_rinse_count",
            options={
                "1_times": {"db_rinse_count": 1},
                "2_times": {"db_rinse_count": 2},
                "3_times": {"db_rinse_count": 3},
                "4_times": {"db_rinse_count": 4},
                "5_times": {"db_rinse_count": 5},
            },
            translation_key="soak_count",
        ),
        SelectField(
            key="db_dry",
            options={
                "off": {"db_dry": 0},
                "smart": {"db_dry": 1},
                "timer_240": {"db_dry": 12},
                "timer_180": {"db_dry": 11},
                "timer_120": {"db_dry": 7},
                "timer_60": {"db_dry": 5},
                "timer_30": {"db_dry": 4},
            },
        ),
    ),
    locks=(
        LockField(key="db_baby_lock", rationale=(0, 1), translation_key="child_lock"),
    ),
)
