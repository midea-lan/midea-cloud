"""Default profile of the 0xE1 appliance."""

from mideacloud.profiles.model import (
    BinarySensorField,
    DeviceProfile,
    SelectField,
    SensorField,
    SwitchField,
)

E1_PROFILE = DeviceProfile(
    rationale=(0, 1),
    sensors=(
        SensorField(key="bright", device_class="enum"),
        SensorField(
            key="temperature",
            device_class="temperature",
            unit="°C",
            state_class="measurement",
        ),
        SensorField(key="softwater", device_class="enum"),
        SensorField(
            key="left_time",
            device_class="duration",
            unit="min",
            state_class="measurement",
        ),
        SensorField(
            key="air_left_hour",
            device_class="duration",
            unit="h",
            state_class="measurement",
        ),
    ),
    binary_sensors=(
        BinarySensorField(key="doorswitch", device_class="running"),
        BinarySensorField(key="air_status", device_class="running"),
        BinarySensorField(key="water_lack", device_class="problem"),
        BinarySensorField(key="softwater_lack", device_class="problem"),
        BinarySensorField(key="wash_stage", device_class="running"),
        BinarySensorField(key="bright_lack", device_class="problem"),
        BinarySensorField(key="diy_flag", device_class="running"),
        BinarySensorField(key="diy_main_wash", device_class="running"),
        BinarySensorField(key="diy_piao_wash", device_class="running"),
        BinarySensorField(key="diy_times", device_class="running"),
    ),
    switches=(
        SwitchField(key="waterswitch", device_class="switch"),
        SwitchField(key="uvswitch", device_class="switch"),
    ),
    selects=(
        SelectField(
            key="airswitch",
            options={
                "cancel": {"airswitch": 0},
                "waiting": {"airswitch": 1},
                "running": {"airswitch": 2},
            },
        ),
        SelectField(
            key="dryswitch",
            options={
                "cancel": {"dryswitch": 0},
                "waiting": {"dryswitch": 1},
                "running": {"dryswitch": 2},
            },
        ),
        SelectField(
            key="dry_step_switch",
            options={
                "cancel": {"dry_step_switch": 0},
                "waiting": {"dry_step_switch": 1},
                "running": {"dry_step_switch": 2},
            },
        ),
        SelectField(
            key="air_set_hour",
            options={
                "12": {"air_set_hour": "12"},
                "24": {"air_set_hour": "24"},
                "36": {"air_set_hour": "36"},
                "48": {"air_set_hour": "48"},
                "60": {"air_set_hour": "60"},
                "72": {"air_set_hour": "72"},
            },
        ),
        SelectField(
            key="work_status",
            options={
                "power_off": {"work_status": "power_off"},
                "power_on": {"work_status": "power_on"},
                "cancel": {"work_status": "cancel"},
                "pause": {"operator": "pause"},
                "resume": {"operator": "start"},
            },
        ),
        SelectField(
            key="wash_mode",
            options={
                "auto_wash": {"work_status": "work", "mode": "auto_wash"},
                "strong_wash": {"work_status": "work", "mode": "strong_wash"},
                "standard_wash": {"work_status": "work", "mode": "standard_wash"},
                "eco_wash": {"work_status": "work", "mode": "eco_wash"},
                "glass_wash": {"work_status": "work", "mode": "glass_wash"},
                "90min_wash": {"work_status": "work", "mode": "90min_wash"},
                "fast_wash": {"work_status": "work", "mode": "fast_wash"},
                "soak_wash": {"work_status": "work", "mode": "soak_wash"},
                "hour_wash": {"work_status": "work", "mode": "hour_wash"},
                "quietnight_wash": {"work_status": "work", "mode": "quietnight_wash"},
                "germ": {"work_status": "work", "mode": "germ"},
                "self_clean": {"work_status": "work", "mode": "self_clean"},
                "fruit_wash": {"work_status": "work", "mode": "fruit_wash"},
            },
        ),
    ),
)
