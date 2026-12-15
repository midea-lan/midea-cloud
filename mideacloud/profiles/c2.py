"""Default profile of the 0xC2 appliance."""

from mideacloud.profiles.model import (
    BinarySensorField,
    DeviceProfile,
    SelectField,
    SensorField,
    SwitchField,
)

C2_PROFILE = DeviceProfile(
    sensors=(
        SensorField(
            key="filter_use_per",
            device_class="battery",
            unit="%",
            state_class="measurement",
        ),
    ),
    binary_sensors=(BinarySensorField(key="on_seat", device_class="running"),),
    switches=(
        SwitchField(key="power", device_class="switch"),
        SwitchField(key="auto_rinse", device_class="switch"),
        SwitchField(key="dry", device_class="switch"),
        SwitchField(key="auto_deodorization", device_class="switch"),
        SwitchField(key="light_sensor", device_class="switch"),
        SwitchField(key="auto_eco", device_class="switch"),
        SwitchField(key="sedentary_remind", device_class="switch"),
    ),
    selects=(
        SelectField(
            key="clean_mode",
            options={
                "none": {"clean_mode": "invalid"},
                "rear_wash": {"clean_mode": "normal"},
                "feminine_wash": {"clean_mode": "woman"},
                "nozzle_maintenance": {"clean_mode": "maintain"},
            },
        ),
        SelectField(
            key="dry_gear",
            options={
                "off": {"dry_gear": 0},
                "low": {"dry_gear": 1},
                "medium": {"dry_gear": 2},
                "high": {"dry_gear": 3},
            },
        ),
        SelectField(
            key="water_gear",
            options={
                "off": {"water_gear": 0},
                "low": {"water_gear": 1},
                "medium_low": {"water_gear": 2},
                "medium": {"water_gear": 3},
                "medium_high": {"water_gear": 4},
                "high": {"water_gear": 5},
            },
        ),
        SelectField(
            key="seat_gear",
            options={
                "off": {"seat_gear": 0},
                "low": {"seat_gear": 1},
                "medium_low": {"seat_gear": 2},
                "medium": {"seat_gear": 3},
                "medium_high": {"seat_gear": 4},
                "high": {"seat_gear": 5},
            },
        ),
        SelectField(
            key="rinse_volume",
            options={
                "full_flush": {"rinse_volume": "full"},
                "half_flush": {"rinse_volume": "half"},
                "none": {"rinse_volume": "invalid"},
            },
        ),
        SelectField(
            key="injector_position_normal",
            options={
                "off": {"injector_position_normal": 0},
                "back": {"injector_position_normal": 1},
                "middle_back": {"injector_position_normal": 2},
                "medium": {"injector_position_normal": 3},
                "middle_front": {"injector_position_normal": 4},
                "front": {"injector_position_normal": 5},
            },
        ),
        SelectField(
            key="injector_position_woman",
            options={
                "off": {"injector_position_woman": 0},
                "back": {"injector_position_woman": 1},
                "middle_back": {"injector_position_woman": 2},
                "medium": {"injector_position_woman": 3},
                "middle_front": {"injector_position_woman": 4},
                "front": {"injector_position_woman": 5},
            },
        ),
        SelectField(
            key="water_pressure_normal",
            options={
                "off": {"water_pressure_normal": 0},
                "low": {"water_pressure_normal": 1},
                "medium_low": {"water_pressure_normal": 2},
                "medium": {"water_pressure_normal": 3},
                "medium_high": {"water_pressure_normal": 4},
                "high": {"water_pressure_normal": 5},
            },
        ),
        SelectField(
            key="water_pressure_woman",
            options={
                "off": {"water_pressure_woman": 0},
                "low": {"water_pressure_woman": 1},
                "medium_low": {"water_pressure_woman": 2},
                "medium": {"water_pressure_woman": 3},
                "medium_high": {"water_pressure_woman": 4},
                "high": {"water_pressure_woman": 5},
            },
        ),
    ),
)
