"""Per-model dishwasher profile exceptions."""

from mideacloud.profiles.model import (
    BinarySensorField,
    LockField,
    NumberField,
    ProfileExceptions,
    SelectField,
    SensorField,
    SwitchField,
)

E1_EXCEPTIONS: dict[str, ProfileExceptions] = {
    "760001EC": {
        "centralized": ("additional", "wash_region", "door_auto_open"),
        "sensors": {
            "add": (
                SensorField(key="mode"),
                SensorField(key="work_status"),
                SensorField(key="operator"),
                SensorField(key="additional"),
                SensorField(key="wash_stage", device_class="enum"),
                SensorField(key="error_code", device_class="enum"),
                SensorField(
                    key="temperature",
                    device_class="temperature",
                    unit="°C",
                    state_class="measurement",
                    translation_key="cur_temperature",
                ),
                SensorField(
                    key="left_time",
                    device_class="duration",
                    unit="min",
                    state_class="measurement",
                    translation_key="remain_time",
                ),
                SensorField(
                    key="air_set_hour",
                    device_class="duration",
                    unit="h",
                    state_class="measurement",
                ),
                SensorField(
                    key="dry_set_min",
                    device_class="duration",
                    unit="min",
                    state_class="measurement",
                ),
            ),
            "remove": ("bright", "softwater"),
        },
        "binary_sensors": {
            "add": (
                BinarySensorField(key="doorswitch"),
                BinarySensorField(key="door_auto_open"),
            ),
            "remove": ("wash_stage", "diy_main_wash", "diy_piao_wash", "diy_times"),
        },
        "switches": {
            "add": (
                SwitchField(key="airswitch", device_class="switch"),
                SwitchField(key="auto_release_switch", device_class="switch"),
                SwitchField(
                    key="dry_step_switch", device_class="switch", rationale=(1, 0)
                ),
                SwitchField(key="dryswitch", device_class="switch"),
            ),
        },
        "selects": {
            "add": (
                SelectField(
                    key="wash_mode",
                    options={
                        "neutral_gear": {"work_status": "cancel", "mode": "null"},
                        "auto_wash": {"work_status": "work", "mode": "auto"},
                        "strong_wash": {"work_status": "work", "mode": "intensive"},
                        "standard_wash": {"work_status": "work", "mode": "normal"},
                        "eco_wash": {"work_status": "work", "mode": "eco"},
                        "glass_wash": {"work_status": "work", "mode": "glass"},
                        "90min_wash": {"work_status": "work", "mode": "90min"},
                        "fast_wash": {"work_status": "work", "mode": "rapid"},
                        "soak_wash": {"work_status": "work", "mode": "soak"},
                        "hour_wash": {"work_status": "work", "mode": "1hour"},
                        "3in1": {"work_status": "work", "mode": "3in1"},
                        "auto_heavy": {"work_status": "work", "mode": "auto_heavy"},
                        "party": {"work_status": "work", "mode": "party"},
                        "quietnight_wash": {"work_status": "work", "mode": "quiet"},
                        "auto_daily": {"work_status": "work", "mode": "auto_daily"},
                        "germ": {"work_status": "work", "mode": "hygiene"},
                        "self_clean": {"work_status": "work", "mode": "self_clean"},
                        "auto_glass": {"work_status": "work", "mode": "auto_glass"},
                        "baby_care": {"work_status": "work", "mode": "baby_care"},
                        "fruit_wash": {"work_status": "work", "mode": "fruit"},
                        "45min_wash": {"work_status": "work", "mode": "45min"},
                        "anion1": {"work_status": "work", "mode": "anion1"},
                        "anion2": {"work_status": "work", "mode": "anion2"},
                        "anion3": {"work_status": "work", "mode": "anion3"},
                        "low_degree": {"work_status": "work", "mode": "low_degree"},
                        "dry_only": {"work_status": "work", "mode": "dry_only"},
                        "dry_only_2h": {"work_status": "work", "mode": "dry_only_2h"},
                        "dry_only_3h": {"work_status": "work", "mode": "dry_only_3h"},
                        "dry_only_4h": {"work_status": "work", "mode": "dry_only_4h"},
                        "hot_air_1": {"work_status": "work", "mode": "hot_air_1"},
                        "hot_air_2": {"work_status": "work", "mode": "hot_air_2"},
                        "hot_air_3": {"work_status": "work", "mode": "hot_air_3"},
                    },
                ),
                SelectField(
                    key="wash_region",
                    options={
                        "1": {"wash_region": 1},
                        "2": {"wash_region": 2},
                        "3": {"wash_region": 3},
                    },
                ),
                SelectField(
                    key="softwater",
                    options={
                        "1": {"softwater": 1},
                        "2": {"softwater": 2},
                        "3": {"softwater": 3},
                        "4": {"softwater": 4},
                        "5": {"softwater": 5},
                        "6": {"softwater": 6},
                    },
                ),
                SelectField(
                    key="rinse_aid",
                    attribute="bright",
                    options={
                        "1": {"bright": 1},
                        "2": {"bright": 2},
                        "3": {"bright": 3},
                        "4": {"bright": 4},
                        "5": {"bright": 5},
                    },
                ),
            ),
            "remove": ("airswitch", "dryswitch", "dry_step_switch", "air_set_hour"),
        },
        "locks": {
            "add": (LockField(key="lock", translation_key="child_lock"),),
        },
    },
    "7600016L": {
        "centralized": ("additional", "wash_region", "door_auto_open"),
        "sensors": {
            "add": (
                SensorField(key="mode"),
                SensorField(key="work_status"),
                SensorField(key="operator"),
                SensorField(key="additional"),
                SensorField(key="wash_region"),
                SensorField(key="wash_stage", device_class="enum"),
                SensorField(key="error_code", device_class="enum"),
                SensorField(
                    key="temperature",
                    device_class="temperature",
                    unit="°C",
                    state_class="measurement",
                    translation_key="cur_temperature",
                ),
                SensorField(
                    key="left_time",
                    device_class="duration",
                    unit="min",
                    state_class="measurement",
                    translation_key="remain_time",
                ),
            ),
            "remove": ("bright", "softwater", "air_left_hour"),
        },
        "binary_sensors": {
            "add": (
                BinarySensorField(key="doorswitch"),
                BinarySensorField(key="door_auto_open"),
            ),
            "remove": (
                "air_status",
                "wash_stage",
                "diy_flag",
                "diy_main_wash",
                "diy_piao_wash",
                "diy_times",
            ),
        },
        "switches": {
            "remove": ("waterswitch", "uvswitch"),
        },
        "selects": {
            "add": (
                SelectField(
                    key="wash_mode",
                    options={
                        "eco_wash": {"work_status": "work", "mode": "eco"},
                        "auto_wash": {"work_status": "work", "mode": "auto"},
                        "strong_wash": {"work_status": "work", "mode": "intensive"},
                        "90min_wash": {"work_status": "work", "mode": "90min"},
                        "fast_wash": {"work_status": "work", "mode": "rapid"},
                        "germ": {"work_status": "work", "mode": "hygiene"},
                        "quietnight_wash": {"work_status": "work", "mode": "quiet"},
                        "glass_wash": {"work_status": "work", "mode": "glass"},
                        "self_clean": {"work_status": "work", "mode": "self_clean"},
                        "hour_wash": {"work_status": "work", "mode": "1hour"},
                    },
                ),
                SelectField(
                    key="softwater",
                    options={
                        "1": {"softwater": 1},
                        "2": {"softwater": 2},
                        "3": {"softwater": 3},
                        "4": {"softwater": 4},
                        "5": {"softwater": 5},
                        "6": {"softwater": 6},
                    },
                ),
                SelectField(
                    key="rinse_aid",
                    attribute="bright",
                    options={
                        "1": {"bright": 1},
                        "2": {"bright": 2},
                        "3": {"bright": 3},
                        "4": {"bright": 4},
                        "5": {"bright": 5},
                    },
                ),
            ),
            "remove": ("airswitch", "dryswitch", "dry_step_switch", "air_set_hour"),
        },
        "locks": {
            "add": (LockField(key="lock", translation_key="child_lock"),),
        },
    },
    "7600020L": {
        "selects": {
            "add": (
                SelectField(
                    key="wash_mode",
                    options={
                        "auto_wash": {"work_status": "work", "mode": "auto"},
                        "strong_wash": {"work_status": "work", "mode": "intensive"},
                        "standard_wash": {"work_status": "work", "mode": "normal"},
                        "eco_wash": {"work_status": "work", "mode": "eco"},
                        "glass_wash": {"work_status": "work", "mode": "glass"},
                        "90min_wash": {"work_status": "work", "mode": "90min"},
                        "fast_wash": {"work_status": "work", "mode": "rapid"},
                        "soak_wash": {"work_status": "work", "mode": "soak"},
                        "hour_wash": {"work_status": "work", "mode": "1hour"},
                        "quietnight_wash": {"work_status": "work", "mode": "quiet"},
                        "germ": {"work_status": "work", "mode": "hygiene"},
                        "self_clean": {"work_status": "work", "mode": "self_clean"},
                        "fruit_wash": {"work_status": "work", "mode": "fruit"},
                    },
                ),
            ),
        },
    },
    "76006481": {
        "selects": {
            "remove": ("dry_step_switch", "air_set_hour"),
        },
        "numbers": {
            "add": (NumberField(key="air_set_hour", min=1, max=72, step=1, unit="h"),),
        },
    },
    "7600649Q": {},
    "7600V1E7": {
        "sensors": {
            "remove": ("softwater", "air_left_hour"),
        },
        "binary_sensors": {
            "remove": (
                "doorswitch",
                "air_status",
                "water_lack",
                "softwater_lack",
                "wash_stage",
                "bright_lack",
                "diy_flag",
                "diy_main_wash",
                "diy_piao_wash",
                "diy_times",
            ),
        },
        "switches": {
            "remove": ("waterswitch", "uvswitch"),
        },
        "selects": {
            "add": (
                SelectField(
                    key="wash_mode",
                    options={
                        "auto_wash": {"work_status": "work", "mode": "auto_wash"},
                        "strong_wash": {"work_status": "work", "mode": "strong_wash"},
                        "standard_wash": {
                            "work_status": "work",
                            "mode": "standard_wash",
                        },
                        "eco_wash": {"work_status": "work", "mode": "eco_wash"},
                        "soft_wash": {"work_status": "work", "mode": "glass_wash"},
                        "fast_wash": {"work_status": "work", "mode": "fast_wash"},
                        "soak_wash": {"work_status": "work", "mode": "soak_wash"},
                        "self_clean": {"work_status": "work", "mode": "self_clean"},
                        "fruit_wash": {"work_status": "work", "mode": "fruit_wash"},
                    },
                ),
            ),
            "remove": ("dryswitch", "dry_step_switch", "air_set_hour"),
        },
        "numbers": {
            "add": (NumberField(key="air_set_hour", min=1, max=72, step=1, unit="h"),),
        },
        "locks": {
            "add": (LockField(key="lock", translation_key="child_lock"),),
        },
    },
    "760Y0026": {
        "centralized": ("additional",),
        "sensors": {
            "add": (
                SensorField(key="error_code", device_class="enum"),
                SensorField(
                    key="temperature",
                    device_class="temperature",
                    unit="°C",
                    state_class="measurement",
                    translation_key="cur_temperature",
                ),
                SensorField(
                    key="left_time",
                    device_class="duration",
                    unit="min",
                    state_class="measurement",
                    translation_key="remain_time",
                ),
                SensorField(key="wash_stage", device_class="enum"),
            ),
            "remove": ("bright", "softwater"),
        },
        "binary_sensors": {
            "remove": (
                "water_lack",
                "wash_stage",
                "diy_flag",
                "diy_main_wash",
                "diy_piao_wash",
                "diy_times",
            ),
        },
        "switches": {
            "add": (SwitchField(key="airswitch", device_class="switch"),),
            "remove": ("waterswitch", "uvswitch"),
        },
        "selects": {
            "add": (
                SelectField(
                    key="wash_mode",
                    options={
                        "neutral_gear": {
                            "work_status": "cancel",
                            "mode": "neutral_gear",
                        },
                        "strong_wash": {"work_status": "work", "mode": "strong_wash"},
                        "standard_wash": {
                            "work_status": "work",
                            "mode": "standard_wash",
                        },
                        "single_disinfect": {
                            "work_status": "work",
                            "mode": "single_disinfect",
                        },
                        "eco_wash": {"work_status": "work", "mode": "eco_wash"},
                        "glass_wash": {"work_status": "work", "mode": "glass_wash"},
                        "fast_wash": {"work_status": "work", "mode": "fast_wash"},
                        "soak_wash": {"work_status": "work", "mode": "soak_wash"},
                        "self_clean": {"work_status": "work", "mode": "self_clean"},
                        "fruit_wash": {"work_status": "work", "mode": "fruit_wash"},
                        "germ": {"work_status": "work", "mode": "germ"},
                        "seafood_wash": {"work_status": "work", "mode": "seafood_wash"},
                        "hotpot_wash": {"work_status": "work", "mode": "hotpot_wash"},
                    },
                ),
                SelectField(
                    key="softwater",
                    options={
                        "1": {"softwater": 1},
                        "2": {"softwater": 2},
                        "3": {"softwater": 3},
                        "4": {"softwater": 4},
                        "5": {"softwater": 5},
                        "6": {"softwater": 6},
                    },
                ),
                SelectField(
                    key="rinse_aid",
                    options={
                        "1": {"bright": 1},
                        "2": {"bright": 2},
                        "3": {"bright": 3},
                        "4": {"bright": 4},
                        "5": {"bright": 5},
                    },
                ),
                SelectField(
                    key="additional",
                    options={
                        "none": {"additional": 0},
                        "extra_rinse_1": {"additional": 9},
                        "extra_rinse_2": {"additional": 10},
                        "few_dishes_extra_rinse_1": {"additional": 13},
                        "few_dishes_extra_rinse_2": {"additional": 14},
                    },
                ),
            ),
            "remove": ("airswitch", "dryswitch", "dry_step_switch", "air_set_hour"),
        },
        "numbers": {
            "add": (NumberField(key="air_set_hour", min=0, max=72, step=1, unit="h"),),
        },
        "locks": {
            "add": (LockField(key="lock", translation_key="child_lock"),),
        },
    },
}
