"""Default profile of the 0xFA appliance."""

from mideacloud.profiles.model import (
    DeviceProfile,
    FanField,
    NumberField,
    SelectField,
    SensorField,
    SpeedRange,
    SwitchField,
)

FA_PROFILE = DeviceProfile(
    centralized=(
        "power",
        "gear",
        "lr_shake_switch",
        "ud_shake_switch",
        "lr_diy_angle_down",
        "lr_diy_angle_up",
        "ud_diy_angle_down",
        "ud_diy_angle_up",
        "area1_time",
        "area2_time",
        "area1_gear",
        "area2_gear",
    ),
    sensors=(
        SensorField(key="real_gear", device_class="enum", state_class="measurement"),
        SensorField(
            key="dust_life_time",
            device_class="duration",
            unit="h",
            state_class="measurement",
        ),
        SensorField(
            key="filter_life_time",
            device_class="duration",
            unit="h",
            state_class="measurement",
        ),
        SensorField(
            key="current_angle",
            device_class="wind_direction",
            unit="°",
            state_class="measurement",
            translation_key="lr_current_angle",
        ),
        SensorField(
            key="ud_current_angle",
            device_class="wind_direction",
            unit="°",
            state_class="measurement",
        ),
        SensorField(
            key="temperature_feedback",
            device_class="temperature",
            unit="°C",
            state_class="measurement",
            translation_key="indoor_temperature",
        ),
    ),
    switches=(
        SwitchField(
            key="display_on_off", device_class="switch", rationale=("on", "off")
        ),
        SwitchField(key="anion", device_class="switch"),
        SwitchField(key="temp_wind_switch", device_class="switch"),
    ),
    selects=(
        SelectField(
            key="lr_shake_switch",
            options={
                "off": {"lr_shake_switch": "off"},
                "default": {"lr_shake_switch": "default"},
                "30": {"lr_shake_switch": "normal", "lr_angle": 30},
                "60": {"lr_shake_switch": "normal", "lr_angle": 60},
                "120": {"lr_shake_switch": "normal", "lr_angle": 120},
                "diy": {"lr_shake_switch": "diy"},
            },
            translation_key="lr_swing_angle",
        ),
        SelectField(
            key="ud_shake_switch",
            options={
                "off": {"ud_shake_switch": "off"},
                "default": {"ud_shake_switch": "default"},
                "30": {"ud_shake_switch": "normal", "ud_angle": 30},
                "60": {"ud_shake_switch": "normal", "ud_angle": 60},
                "135": {"ud_shake_switch": "normal", "ud_angle": 135},
                "diy": {"ud_shake_switch": "diy"},
            },
            translation_key="ud_swing_angle",
        ),
        SelectField(
            key="voice",
            options={
                "open_buzzer": {"voice": "open_buzzer"},
                "close_buzzer": {"voice": "close_buzzer"},
                "mute": {"voice": "mute"},
            },
        ),
    ),
    numbers=(
        NumberField(
            key="target_angle",
            min=0,
            max=120,
            step=1,
            unit="°",
            default_value=60,
            translation_key="lr_target_angle",
        ),
        NumberField(
            key="ud_target_angle", min=0, max=135, step=1, unit="°", default_value=60
        ),
        NumberField(key="lr_diy_angle_down", min=0, max=120, step=1, unit="°"),
        NumberField(key="lr_diy_angle_up", min=0, max=120, step=1, unit="°"),
        NumberField(key="ud_diy_angle_down", min=0, max=120, step=1, unit="°"),
        NumberField(key="ud_diy_angle_up", min=0, max=120, step=1, unit="°"),
        NumberField(key="area1_time", min=3, max=10, step=1, unit="s"),
        NumberField(key="area2_time", min=3, max=10, step=1, unit="s"),
        NumberField(key="area1_gear", min=1, max=12, step=1),
        NumberField(key="area2_gear", min=1, max=12, step=1),
    ),
    fans=(
        FanField(
            key="fan",
            power="power",
            speeds=SpeedRange(attribute="gear", low=1, high=12),
            oscillate="lr_shake_switch",
            oscillate_rationale=("off", "default"),
            preset_modes={
                "normal": {"mode": "normal"},
                "natural": {"mode": "natural"},
                "sleep": {"mode": "sleep"},
                "comfort": {"mode": "comfort"},
                "baby": {"mode": "baby"},
                "strong": {"mode": "strong"},
                "self_selection": {"mode": "self_selection"},
                "sleeping_wind": {"mode": "sleeping_wind"},
                "ai_smart": {"mode": "ai_smart"},
                "double_area": {
                    "mode": "double_area",
                    "area1_time": 3,
                    "area2_time": 3,
                    "area1_gear": 1,
                    "area2_gear": 1,
                    "lr_shake_switch": "diy",
                },
            },
        ),
    ),
)
