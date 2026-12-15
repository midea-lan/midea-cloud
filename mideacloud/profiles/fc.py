"""Default profile of the 0xFC appliance."""

from mideacloud.profiles.model import (
    DeviceProfile,
    LockField,
    NumberField,
    SelectField,
    SensorField,
    SwitchField,
)

FC_PROFILE = DeviceProfile(
    sensors=(
        SensorField(
            key="temperature_feedback",
            device_class="temperature",
            unit="°C",
            state_class="measurement",
        ),
        SensorField(
            key="humidify_feedback",
            device_class="humidity",
            unit="%",
            state_class="measurement",
        ),
        SensorField(
            key="hcho",
            device_class="volatile_organic_compounds",
            unit="μg/m³",
            state_class="measurement",
        ),
        SensorField(
            key="pm1", device_class="pm1", unit="μg/m³", state_class="measurement"
        ),
        SensorField(
            key="pm25", device_class="pm25", unit="μg/m³", state_class="measurement"
        ),
        SensorField(
            key="pm10", device_class="pm10", unit="μg/m³", state_class="measurement"
        ),
    ),
    switches=(
        SwitchField(key="power", device_class="switch"),
        SwitchField(key="anion", device_class="switch"),
        SwitchField(key="buzzer", device_class="switch"),
        SwitchField(key="waterions", device_class="switch"),
    ),
    selects=(
        SelectField(
            key="mode",
            options={
                "constant_humidity": {"mode": "constant_humidity"},
                "manual": {"mode": "manual"},
                "sleep": {"mode": "sleep"},
                "fast": {"mode": "fast"},
                "auto": {"mode": "auto"},
            },
        ),
        SelectField(
            key="bias_gear",
            options={
                "yoga_meditation": {
                    "mode": "auto",
                    "sub_mode": "denoise",
                    "bias_gear": -20,
                },
                "indoor_conversation": {
                    "mode": "auto",
                    "sub_mode": "denoise",
                    "bias_gear": -10,
                },
            },
        ),
        SelectField(
            key="bright",
            options={
                "full": {"bright": 0},
                "half": {"bright": 6},
                "off": {"bright": 7},
            },
        ),
        SelectField(
            key="gear",
            options={
                "low": {"wind_speed": 1},
                "medium": {"wind_speed": 2},
                "high": {"wind_speed": 3},
            },
        ),
        SelectField(
            key="humidity",
            options={
                "40_percent": {"humidity": 40},
                "50_percent": {"humidity": 50},
                "60_percent": {"humidity": 60},
                "70_percent": {"humidity": 70},
            },
        ),
    ),
    numbers=(
        NumberField(key="hosting_upper", min=10, max=75, step=1),
        NumberField(key="hosting_lower", min=10, max=75, step=1),
    ),
    locks=(LockField(key="lock", translation_key="child_lock"),),
)
