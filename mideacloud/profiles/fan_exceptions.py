"""Per-model fan profile exceptions."""

from mideacloud.profiles.model import (
    Calculation,
    FanField,
    LockField,
    NumberField,
    ProfileExceptions,
    SelectField,
    SensorField,
    SpeedRange,
    SwitchField,
)

_MODELS_56011C99: ProfileExceptions = {
    "centralized": ("power", "gear"),
    "sensors": {
        "add": (
            SensorField(
                key="ud_swing_angle",
                device_class="wind_direction",
                unit="°",
                state_class="measurement",
            ),
        ),
        "remove": ("ud_current_angle", "temperature_feedback"),
    },
    "switches": {
        "add": (SwitchField(key="waterions", device_class="switch"),),
        "remove": ("anion", "temp_wind_switch"),
    },
    "selects": {
        "add": (
            SelectField(
                key="ud_swing",
                options={
                    "off": {"ud_swing": "off"},
                    "on": {"ud_swing": "on"},
                    "30": {"ud_swing": 30},
                    "60": {"ud_swing": 60},
                    "135": {"ud_swing": 135},
                },
                translation_key="ud_swing_angle",
            ),
            SelectField(
                key="lr_swing",
                options={
                    "off": {"lr_swing": "off"},
                    "on": {"lr_swing": "on"},
                    "30": {"lr_swing": 30},
                    "60": {"lr_swing": 60},
                    "120": {"lr_swing": 120},
                },
                translation_key="lr_swing_angle",
            ),
        ),
        "remove": ("lr_shake_switch", "ud_shake_switch"),
    },
    "numbers": {
        "remove": (
            "target_angle",
            "ud_target_angle",
            "lr_diy_angle_down",
            "lr_diy_angle_up",
            "ud_diy_angle_down",
            "ud_diy_angle_up",
            "area1_time",
            "area2_time",
            "area1_gear",
            "area2_gear",
        ),
    },
    "fans": {
        "add": (
            FanField(
                key="fan",
                power="power",
                speeds=SpeedRange(attribute="gear", low=1, high=9),
                preset_modes={
                    "normal": {"mode": "normal"},
                    "storm": {"mode": "storm"},
                    "self_selection": {"mode": "self_selection"},
                },
            ),
        ),
    },
}

FA_EXCEPTIONS: dict[str, ProfileExceptions] = {
    "56011CBE": {},
    "56011CEN": {
        "centralized": (
            "power",
            "gear",
            "mode",
            "lr_shake_switch",
            "ud_shake_switch",
            "lr_angle",
            "ud_angle",
            "lr_diy_angle_down",
            "lr_diy_angle_up",
            "ud_diy_angle_down",
            "ud_diy_angle_up",
            "area1_time",
            "area2_time",
            "area1_gear",
            "area2_gear",
        ),
        "switches": {
            "add": (SwitchField(key="waterions", device_class="switch"),),
        },
        "numbers": {
            "add": (
                NumberField(key="area1_gear", min=1, max=100, step=1),
                NumberField(key="area2_gear", min=1, max=100, step=1),
            ),
        },
        "fans": {
            "add": (
                FanField(
                    key="fan",
                    power="power",
                    speeds=SpeedRange(attribute="gear", low=1, high=100),
                    oscillate="lr_shake_switch",
                    oscillate_rationale=("off", "default"),
                    preset_modes={
                        "normal": {"mode": "normal"},
                        "natural": {"mode": "natural"},
                        "sleep": {"mode": "sleep"},
                        "comfort": {"mode": "comfort"},
                        "mute": {"mode": "mute"},
                        "baby": {"mode": "baby"},
                        "feel": {"mode": "feel"},
                        "storm": {"mode": "storm"},
                        "strong": {"mode": "strong"},
                        "soft": {"mode": "soft"},
                        "customize": {"mode": "customize"},
                        "warm": {"mode": "warm"},
                        "smart": {"mode": "smart"},
                        "self_selection": {"mode": "self_selection"},
                        "sleeping_wind": {"mode": "sleeping_wind"},
                        "ai_smart": {"mode": "ai_smart"},
                        "ecology": {"mode": "ecology"},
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
        },
    },
    "56011CH9": {
        "centralized": (
            "power",
            "gear",
            "lr_shake_switch",
            "ud_shake_switch",
            "lr_angle",
            "ud_angle",
            "lr_diy_angle_down",
            "lr_diy_angle_up",
            "ud_diy_angle_down",
            "ud_diy_angle_up",
            "area1_time",
            "area2_time",
            "area1_gear",
            "area2_gear",
        ),
        "selects": {
            "add": (
                SelectField(
                    key="lr_shake_switch",
                    options={
                        "off": {"lr_shake_switch": "off"},
                        "30": {"lr_shake_switch": "normal", "lr_angle": "30"},
                        "60": {"lr_shake_switch": "normal", "lr_angle": "60"},
                        "120": {"lr_shake_switch": "normal", "lr_angle": "120"},
                    },
                    translation_key="lr_swing_angle",
                ),
                SelectField(
                    key="ud_shake_switch",
                    options={
                        "off": {"ud_shake_switch": "off"},
                        "default": {"ud_shake_switch": "default"},
                        "normal": {"ud_shake_switch": "normal"},
                        "diy": {"ud_shake_switch": "diy"},
                    },
                    translation_key="ud_swing_angle",
                ),
            ),
        },
        "numbers": {
            "remove": ("target_angle", "ud_target_angle"),
        },
        "fans": {
            "add": (
                FanField(
                    key="fan",
                    power="power",
                    speeds=SpeedRange(attribute="gear", low=1, high=12),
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
        },
    },
    "category:fan": {
        "centralized": ("power", "gear"),
        "sensors": {
            "add": (
                SensorField(
                    key="ud_swing_angle",
                    device_class="wind_direction",
                    unit="°",
                    state_class="measurement",
                ),
            ),
            "remove": ("ud_current_angle", "temperature_feedback"),
        },
        "switches": {
            "add": (SwitchField(key="waterions", device_class="switch"),),
            "remove": ("anion", "temp_wind_switch"),
        },
        "selects": {
            "add": (
                SelectField(
                    key="ud_swing",
                    options={
                        "off": {"ud_swing": "off"},
                        "on": {"ud_swing": "on"},
                        "30": {"ud_swing": 30},
                        "60": {"ud_swing": 60},
                        "135": {"ud_swing": 135},
                    },
                    translation_key="ud_swing_angle",
                ),
                SelectField(
                    key="lr_swing",
                    options={
                        "off": {"lr_swing": "off"},
                        "on": {"lr_swing": "on"},
                        "30": {"lr_swing": 30},
                        "60": {"lr_swing": 60},
                        "120": {"lr_swing": 120},
                    },
                    translation_key="lr_swing_angle",
                ),
            ),
            "remove": ("lr_shake_switch", "ud_shake_switch"),
        },
        "numbers": {
            "remove": (
                "target_angle",
                "ud_target_angle",
                "lr_diy_angle_down",
                "lr_diy_angle_up",
                "ud_diy_angle_down",
                "ud_diy_angle_up",
                "area1_time",
                "area2_time",
                "area1_gear",
                "area2_gear",
            ),
        },
        "fans": {
            "add": (
                FanField(
                    key="fan",
                    power="power",
                    speeds=SpeedRange(attribute="gear", low=1, high=9),
                    preset_modes={
                        "normal": {"mode": "normal"},
                        "storm": {"mode": "storm"},
                        "self_selection": {"mode": "self_selection"},
                    },
                ),
            ),
        },
    },
    "56011C99": _MODELS_56011C99,
    "56011C8T": _MODELS_56011C99,
    "56001177": {
        "centralized": ("power", "swing", "display_on_off", "temp_wind_switch"),
        "sensors": {
            "add": (
                SensorField(
                    key="temperature_feedback",
                    device_class="temperature",
                    unit="°C",
                    state_class="measurement",
                ),
                SensorField(
                    key="water_feedback", device_class="enum", state_class="measurement"
                ),
                SensorField(
                    key="pm25",
                    device_class="pm25",
                    unit="μg/m³",
                    state_class="measurement",
                ),
                SensorField(
                    key="ud_swing_angle", device_class="enum", state_class="measurement"
                ),
                SensorField(
                    key="lr_diy_down_percent",
                    device_class="battery",
                    unit="%",
                    state_class="measurement",
                ),
                SensorField(
                    key="lr_diy_up_percent",
                    device_class="battery",
                    unit="%",
                    state_class="measurement",
                ),
                SensorField(
                    key="ud_diy_down_percent",
                    device_class="battery",
                    unit="%",
                    state_class="measurement",
                ),
                SensorField(
                    key="ud_diy_up_percent",
                    device_class="battery",
                    unit="%",
                    state_class="measurement",
                ),
            ),
            "remove": ("current_angle", "ud_current_angle"),
        },
        "switches": {
            "remove": ("anion",),
        },
        "selects": {
            "add": (
                SelectField(
                    key="swing_angle",
                    options={
                        "unknown": {"swing_angle": "unknown"},
                        "30": {"swing_angle": "30"},
                        "60": {"swing_angle": "60"},
                        "90": {"swing_angle": "90"},
                        "120": {"swing_angle": "120"},
                        "150": {"swing_angle": "150"},
                        "180": {"swing_angle": "180"},
                    },
                ),
                SelectField(
                    key="swing_direction",
                    options={
                        "unknown": {"swing_direction": "unknown"},
                        "horizontal": {"swing_direction": "horizontal"},
                        "vertical": {"swing_direction": "vertical"},
                        "both": {"swing_direction": "both"},
                    },
                ),
                SelectField(
                    key="sleep_sensor",
                    options={
                        "none": {"sleep_sensor": "none"},
                        "light": {"sleep_sensor": "light"},
                        "sound": {"sleep_sensor": "sound"},
                        "both": {"sleep_sensor": "both"},
                    },
                ),
            ),
            "remove": ("lr_shake_switch", "ud_shake_switch"),
        },
        "numbers": {
            "remove": (
                "target_angle",
                "ud_target_angle",
                "lr_diy_angle_down",
                "lr_diy_angle_up",
                "ud_diy_angle_down",
                "ud_diy_angle_up",
                "area1_time",
                "area2_time",
                "area1_gear",
                "area2_gear",
            ),
        },
        "fans": {
            "add": (
                FanField(
                    key="fan",
                    power="power",
                    speeds=SpeedRange(attribute="gear", low=1, high=9),
                    oscillate="swing",
                    preset_modes={
                        "normal": {"mode": "normal"},
                        "sleep": {"mode": "sleep"},
                        "baby": {"mode": "baby"},
                    },
                ),
            ),
        },
    },
    "560000AG": {
        "centralized": (
            "power",
            "swing",
            "display_on_off",
            "temp_wind_switch",
            "anion",
        ),
        "sensors": {
            "add": (
                SensorField(
                    key="temperature_feedback",
                    device_class="temperature",
                    unit="°C",
                    state_class="measurement",
                ),
                SensorField(
                    key="water_feedback", device_class="enum", state_class="measurement"
                ),
                SensorField(
                    key="pm25",
                    device_class="pm25",
                    unit="μg/m³",
                    state_class="measurement",
                ),
                SensorField(
                    key="ud_swing_angle", device_class="enum", state_class="measurement"
                ),
                SensorField(
                    key="lr_diy_down_percent",
                    device_class="battery",
                    unit="%",
                    state_class="measurement",
                ),
                SensorField(
                    key="lr_diy_up_percent",
                    device_class="battery",
                    unit="%",
                    state_class="measurement",
                ),
                SensorField(
                    key="ud_diy_down_percent",
                    device_class="battery",
                    unit="%",
                    state_class="measurement",
                ),
                SensorField(
                    key="ud_diy_up_percent",
                    device_class="battery",
                    unit="%",
                    state_class="measurement",
                ),
            ),
            "remove": ("current_angle", "ud_current_angle"),
        },
        "selects": {
            "add": (
                SelectField(
                    key="swing_angle",
                    options={
                        "unknown": {"swing_angle": "unknown"},
                        "30": {"swing_angle": "30"},
                        "60": {"swing_angle": "60"},
                        "90": {"swing_angle": "90"},
                        "120": {"swing_angle": "120"},
                        "150": {"swing_angle": "150"},
                        "180": {"swing_angle": "180"},
                    },
                ),
                SelectField(
                    key="swing_direction",
                    options={
                        "unknown": {"swing_direction": "unknown"},
                        "horizontal": {"swing_direction": "horizontal"},
                        "vertical": {"swing_direction": "vertical"},
                        "both": {"swing_direction": "both"},
                    },
                ),
                SelectField(
                    key="sleep_sensor",
                    options={
                        "none": {"sleep_sensor": "none"},
                        "light": {"sleep_sensor": "light"},
                        "sound": {"sleep_sensor": "sound"},
                        "both": {"sleep_sensor": "both"},
                    },
                ),
            ),
            "remove": ("lr_shake_switch", "ud_shake_switch"),
        },
        "numbers": {
            "remove": (
                "target_angle",
                "ud_target_angle",
                "lr_diy_angle_down",
                "lr_diy_angle_up",
                "ud_diy_angle_down",
                "ud_diy_angle_up",
                "area1_time",
                "area2_time",
                "area1_gear",
                "area2_gear",
            ),
        },
        "fans": {
            "add": (
                FanField(
                    key="fan",
                    power="power",
                    speeds=SpeedRange(attribute="gear", low=1, high=10),
                    oscillate="swing",
                    preset_modes={
                        "normal": {"mode": "normal"},
                        "sleep": {"mode": "sleep"},
                        "baby": {"mode": "baby"},
                        "ai_smart": {"mode": "ai_smart"},
                        "natural": {"mode": "natural"},
                        "comfort": {"mode": "comfort"},
                    },
                ),
            ),
        },
    },
    "560001F4": {
        "centralized": (
            "power",
            "gear",
            "mode",
            "lr_shake_switch",
            "ud_shake_switch",
            "ud_angle",
        ),
        "sensors": {
            "add": (
                SensorField(key="gear", device_class="enum", state_class="measurement"),
            ),
            "remove": (
                "dust_life_time",
                "filter_life_time",
                "current_angle",
                "ud_current_angle",
                "temperature_feedback",
            ),
        },
        "switches": {
            "add": (
                SwitchField(
                    key="display_on_off",
                    device_class="switch",
                    rationale=("on", "off"),
                    translation_key="screen_close",
                ),
                SwitchField(key="auto_power_off", device_class="switch"),
                SwitchField(
                    key="voice",
                    device_class="switch",
                    attribute="voice",
                    rationale=("close_buzzer", "open_buzzer"),
                ),
            ),
            "remove": ("anion",),
        },
        "selects": {
            "add": (
                SelectField(
                    key="ud_swing_angle",
                    options={
                        "off": {"ud_shake_switch": "off"},
                        "default": {"ud_shake_switch": "default"},
                        "30": {"ud_shake_switch": "normal", "ud_angle": 30},
                        "60": {"ud_shake_switch": "normal", "ud_angle": 60},
                        "135": {"ud_shake_switch": "normal", "ud_angle": 135},
                    },
                ),
            ),
            "remove": ("lr_shake_switch", "ud_shake_switch", "voice"),
        },
        "numbers": {
            "remove": (
                "target_angle",
                "ud_target_angle",
                "lr_diy_angle_down",
                "lr_diy_angle_up",
                "ud_diy_angle_down",
                "ud_diy_angle_up",
                "area1_time",
                "area2_time",
                "area1_gear",
                "area2_gear",
            ),
        },
        "fans": {
            "add": (
                FanField(
                    key="fan",
                    power="power",
                    speeds=SpeedRange(attribute="gear", low=1, high=9),
                    oscillate="lr_shake_switch",
                    oscillate_rationale=("off", "on"),
                    preset_modes={
                        "normal": {"mode": "normal"},
                        "natural": {"mode": "natural"},
                        "sleep": {"mode": "sleep"},
                        "comfort": {"mode": "comfort"},
                        "mute": {"mode": "mute"},
                        "baby": {"mode": "baby"},
                    },
                ),
            ),
        },
    },
    "BGF10000": {
        "centralized": ("power", "gear"),
        "calculate": (
            Calculation(
                output="timer_off",
                inputs=("timer_off_hour", "timer_off_minute"),
                compute=lambda v: v["timer_off_hour"] * 60 + v["timer_off_minute"],
            ),
            Calculation(
                output="timer_on",
                inputs=("timer_on_hour", "timer_on_minute"),
                compute=lambda v: v["timer_on_hour"] * 60 + v["timer_on_minute"],
            ),
        ),
        "sensors": {
            "add": (
                SensorField(
                    key="timer_off",
                    device_class="duration",
                    unit="min",
                    state_class="measurement",
                    translation_key="timer_off_minute",
                ),
                SensorField(
                    key="timer_on",
                    device_class="duration",
                    unit="min",
                    state_class="measurement",
                    translation_key="timer_on_minute",
                ),
            ),
            "remove": (
                "real_gear",
                "dust_life_time",
                "filter_life_time",
                "current_angle",
                "ud_current_angle",
                "temperature_feedback",
            ),
        },
        "switches": {
            "add": (SwitchField(key="swing", device_class="switch"),),
            "remove": ("anion",),
        },
        "selects": {
            "remove": ("lr_shake_switch", "ud_shake_switch"),
        },
        "numbers": {
            "remove": (
                "target_angle",
                "ud_target_angle",
                "lr_diy_angle_down",
                "lr_diy_angle_up",
                "ud_diy_angle_down",
                "ud_diy_angle_up",
                "area1_time",
                "area2_time",
                "area1_gear",
                "area2_gear",
            ),
        },
        "locks": {
            "add": (LockField(key="lock", translation_key="child_lock"),),
        },
        "fans": {
            "add": (
                FanField(
                    key="fan",
                    power="power",
                    speeds=SpeedRange(attribute="gear", low=1, high=12),
                    preset_modes={
                        "normal": {"mode": "normal"},
                        "comfort": {"mode": "comfort"},
                        "sleep": {"mode": "sleep"},
                        "strong": {"mode": "strong"},
                    },
                ),
            ),
        },
    },
    "5600119Z": {
        "centralized": (),
        "sensors": {
            "add": (
                SensorField(
                    key="water_feedback", device_class="enum", state_class="measurement"
                ),
            ),
            "remove": (
                "real_gear",
                "dust_life_time",
                "filter_life_time",
                "current_angle",
                "ud_current_angle",
                "temperature_feedback",
            ),
        },
        "switches": {
            "add": (
                SwitchField(
                    key="display_on_off",
                    device_class="switch",
                    rationale=("on", "off"),
                    translation_key="screen_close",
                ),
                SwitchField(
                    key="humidify", device_class="switch", rationale=("off", "1")
                ),
                SwitchField(
                    key="waterions", device_class="switch", translation_key="anion"
                ),
            ),
            "remove": ("anion", "temp_wind_switch"),
        },
        "selects": {
            "remove": ("lr_shake_switch", "ud_shake_switch", "voice"),
        },
        "numbers": {
            "remove": (
                "target_angle",
                "ud_target_angle",
                "lr_diy_angle_down",
                "lr_diy_angle_up",
                "ud_diy_angle_down",
                "ud_diy_angle_up",
                "area1_time",
                "area2_time",
                "area1_gear",
                "area2_gear",
            ),
        },
        "fans": {
            "add": (
                FanField(
                    key="fan",
                    power="power",
                    speeds=SpeedRange(attribute="gear", low=1, high=3),
                    oscillate="swing",
                    preset_speeds={
                        "normal": SpeedRange(attribute="gear", low=1, high=3),
                        "sleep": ({"gear": 1}, {"gear": 2}),
                        "baby": ({"gear": 1},),
                    },
                    preset_modes={
                        "normal": {"mode": "normal"},
                        "sleep": {"mode": "sleep"},
                        "baby": {"mode": "baby"},
                    },
                ),
            ),
        },
    },
}
