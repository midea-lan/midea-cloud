"""Per-model air conditioner profile exceptions."""

from mideacloud.profiles.model import (
    Calculation,
    ClimateField,
    EqualCondition,
    FanField,
    NotCondition,
    NumberField,
    ProfileExceptions,
    SelectField,
    SensorField,
    SpeedRange,
    SwitchField,
)

_MODELS_22040055: ProfileExceptions = {
    "queries": (
        {},
        {"query_type": "prevent_straight_wind"},
        {"query_type": "prevent_super_cool"},
        {"query_type": "wind_swing_lr_angle"},
        {"query_type": "wind_swing_ud_angle"},
    ),
    "centralized": ("buzzer",),
    "calculate": (),
    "sensors": {
        "add": (
            SensorField(
                key="indoor_temperature",
                device_class="temperature",
                unit="°C",
                state_class="measurement",
                translation_key="cur_temperature",
            ),
            SensorField(
                key="outdoor_temperature",
                device_class="temperature",
                unit="°C",
                state_class="measurement",
            ),
        ),
        "remove": ("indoor_humidity", "real_time_power_value"),
    },
    "switches": {
        "add": (
            SwitchField(key="buzzer", device_class="switch", default_value="on"),
            SwitchField(
                key="screen_display",
                device_class="switch",
                translation_key="display_on_off",
                state_attribute="screen_display_now",
                rationale=(0, 100),
            ),
            SwitchField(
                key="prevent_straight_wind", device_class="switch", rationale=(1, 2)
            ),
            SwitchField(key="prevent_super_cool", device_class="switch"),
            SwitchField(key="ptc", device_class="switch", translation_key="aux_heat"),
        ),
        "remove": ("fresh_air_remove_odor", "aux_heat", "follow_body_sense"),
    },
    "selects": {
        "add": (
            SelectField(
                key="wind_swing_ud_angle",
                options={
                    "off": {"wind_swing_ud_angle": 0},
                    "top": {"wind_swing_ud_angle": 1},
                    "upper": {"wind_swing_ud_angle": 25},
                    "middle": {"wind_swing_ud_angle": 50},
                    "lower": {"wind_swing_ud_angle": 75},
                    "bottom": {"wind_swing_ud_angle": 100},
                },
            ),
            SelectField(
                key="wind_swing_lr_angle",
                options={
                    "off": {"wind_swing_lr_angle": 0},
                    "leftmost": {"wind_swing_lr_angle": 1},
                    "left": {"wind_swing_lr_angle": 25},
                    "middle": {"wind_swing_lr_angle": 50},
                    "right": {"wind_swing_lr_angle": 75},
                    "rightmost": {"wind_swing_lr_angle": 100},
                },
            ),
        ),
    },
    "climates": {
        "add": (
            ClimateField(
                key="thermostat",
                power="power",
                hvac_modes={
                    "off": {"power": "off"},
                    "heat": {"power": "on", "mode": "heat"},
                    "cool": {"power": "on", "mode": "cool"},
                    "auto": {"power": "on", "mode": "auto"},
                    "dry": {"power": "on", "mode": "dry"},
                    "fan_only": {"power": "on", "mode": "fan"},
                },
                preset_modes={
                    "none": {"eco": "off", "comfort_power_save": "off"},
                    "eco": {"eco": "on"},
                    "comfort": {"comfort_power_save": "on"},
                },
                swing_modes={
                    "off": {"wind_swing_lr": "off", "wind_swing_ud": "off"},
                    "both": {"wind_swing_lr": "on", "wind_swing_ud": "on"},
                    "horizontal": {"wind_swing_lr": "on", "wind_swing_ud": "off"},
                    "vertical": {"wind_swing_lr": "off", "wind_swing_ud": "on"},
                },
                fan_modes={
                    "auto": {"wind_speed": 102},
                    "low": {"wind_speed": 20},
                    "medium_low": {"wind_speed": 40},
                    "medium": {"wind_speed": 60},
                    "high": {"wind_speed": 80},
                    "max": {"wind_speed": 100},
                },
                target_temperature=("temperature", "small_temperature"),
                current_temperature="indoor_temperature",
                pre_mode="mode",
                aux_heat="ptc",
                min_temp=17,
                max_temp=30,
                precision=0.5,
            ),
        ),
    },
    "fans": {
        "remove": ("fan",),
    },
}

_MODELS_22396505: ProfileExceptions = {
    "queries": (
        {},
        {"query_type": "indoor_temperature"},
        {"query_type": "indoor_humidity"},
        {"query_type": "prevent_super_cool"},
        {"query_type": "run_status"},
    ),
    "calculate": (),
    "sensors": {
        "add": (
            SensorField(
                key="indoor_temperature",
                device_class="temperature",
                unit="°C",
                state_class="measurement",
                translation_key="cur_temperature",
            ),
            SensorField(
                key="indoor_humidity",
                device_class="humidity",
                unit="%",
                state_class="measurement",
                translation_key="cur_humidity",
            ),
            SensorField(
                key="outdoor_temperature",
                device_class="temperature",
                unit="°C",
                state_class="measurement",
            ),
        ),
        "remove": ("real_time_power_value",),
    },
    "switches": {
        "add": (
            SwitchField(key="power", device_class="switch"),
            SwitchField(
                key="prevent_super_cool", device_class="switch", rationale=(0, 1)
            ),
            SwitchField(key="dry", device_class="switch", translation_key="ac_dry"),
        ),
        "remove": ("fresh_air_remove_odor", "prevent_straight_wind", "aux_heat"),
    },
    "climates": {
        "add": (
            ClimateField(
                key="thermostat",
                power="power",
                hvac_modes={
                    "off": {"power": "off"},
                    "heat": {"power": "on", "mode": "heat"},
                    "cool": {"power": "on", "mode": "cool"},
                    "auto": {"power": "on", "mode": "auto"},
                    "dry": {"power": "on", "mode": "dry"},
                    "fan_only": {"power": "on", "mode": "fan"},
                },
                preset_modes={
                    "none": {"strong_wind": "off"},
                    "boost": {"strong_wind": "on"},
                },
                fan_modes={
                    "auto": {"wind_speed": 102},
                    "low": {"wind_speed": 20},
                    "medium_low": {"wind_speed": 40},
                    "medium": {"wind_speed": 60},
                    "high": {"wind_speed": 80},
                    "max": {"wind_speed": 100},
                },
                target_temperature=("temperature", "small_temperature"),
                current_temperature="indoor_temperature",
                pre_mode="mode",
                aux_heat="ptc",
                min_temp=17,
                max_temp=30,
                precision=0.5,
            ),
        ),
    },
    "fans": {
        "remove": ("fan",),
    },
}

_MODELS_22019031: ProfileExceptions = {
    "queries": (
        {},
        {"query_type": "fresh_air"},
        {"query_type": "indoor_humidity"},
        {"query_type": "indoor_temperature"},
        {"query_type": "outdoor_temperature"},
    ),
    "calculate": (),
    "sensors": {
        "add": (
            SensorField(
                key="outdoor_temperature",
                device_class="temperature",
                unit="°C",
                state_class="measurement",
            ),
            SensorField(
                key="fresh_air_temp",
                device_class="temperature",
                unit="°C",
                state_class="measurement",
            ),
        ),
        "remove": ("real_time_power_value",),
    },
    "switches": {
        "remove": ("follow_body_sense",),
    },
    "fans": {
        "add": (
            FanField(
                key="fan",
                power="fresh_air",
                speeds=(
                    {"fresh_air": "on", "fresh_air_fan_speed": 40},
                    {"fresh_air": "on", "fresh_air_fan_speed": 60},
                    {"fresh_air": "on", "fresh_air_fan_speed": 80},
                    {"fresh_air": "on", "fresh_air_fan_speed": 100},
                ),
            ),
        ),
    },
}

_MODELS_22013167: ProfileExceptions = {
    "queries": ({}, {"query_type": "run_status"}),
    "centralized": (
        "power",
        "temperature",
        "small_temperature",
        "mode",
        "eco",
        "comfort_power_save",
        "strong_wind",
        "wind_swing_lr",
        "wind_swing_ud",
        "wind_speed",
        "ptc",
        "ptc_default_rule",
        "cool_power_saving",
        "dry",
        "screen_display",
        "natural_wind",
        "inner_purifier",
        "purifier",
        "self_clean",
        "wind_swing_lr_left",
        "wind_swing_lr_right",
        "wind_swing_ud_left",
        "wind_swing_ud_right",
        "light_sensitive",
        "buzzer_all",
        "buzzer_off_status",
        "prevent_super_cool",
        "prevent_straight_wind",
    ),
    "calculate": (),
    "sensors": {
        "remove": ("mode", "indoor_humidity", "real_time_power_value"),
    },
    "switches": {
        "add": (
            SwitchField(key="power", device_class="switch"),
            SwitchField(key="ptc", device_class="switch"),
            SwitchField(key="cool_power_saving", device_class="switch"),
            SwitchField(key="buzzer_all", device_class="switch"),
            SwitchField(key="buzzer_off_status", device_class="switch"),
            SwitchField(key="prevent_super_cool", device_class="switch"),
            SwitchField(key="prevent_straight_wind", device_class="switch"),
        ),
        "remove": ("fresh_air_remove_odor", "aux_heat", "follow_body_sense"),
    },
    "selects": {
        "add": (
            SelectField(
                key="ptc_default_rule",
                options={
                    "auto_mode_one": {"ptc_default_rule": 0},
                    "auto_mode_two": {"ptc_default_rule": 1},
                },
            ),
            SelectField(
                key="light_sensitive",
                options={
                    "off": {"light_sensitive": "0"},
                    "low": {"light_sensitive": "1"},
                    "medium": {"light_sensitive": "2"},
                    "high": {"light_sensitive": "3"},
                },
            ),
            SelectField(
                key="wind_swing_ud_angle",
                options={
                    "off": {"wind_swing_ud_angle": 0, "left_ud_wind_angle": 0},
                    "top": {"wind_swing_ud_angle": 1, "left_ud_wind_angle": 1},
                    "upper": {"wind_swing_ud_angle": 25, "left_ud_wind_angle": 25},
                    "middle": {"wind_swing_ud_angle": 50, "left_ud_wind_angle": 50},
                    "lower": {"wind_swing_ud_angle": 75, "left_ud_wind_angle": 75},
                    "bottom": {"wind_swing_ud_angle": 100, "left_ud_wind_angle": 100},
                },
            ),
            SelectField(
                key="wind_swing_lr_angle",
                options={
                    "off": {"wind_swing_lr_angle": 0, "left_lr_wind_angle": 0},
                    "leftmost": {"wind_swing_lr_angle": 1, "left_lr_wind_angle": 1},
                    "left": {"wind_swing_lr_angle": 25, "left_lr_wind_angle": 25},
                    "middle": {"wind_swing_lr_angle": 50, "left_lr_wind_angle": 50},
                    "right": {"wind_swing_lr_angle": 75, "left_lr_wind_angle": 75},
                    "rightmost": {
                        "wind_swing_lr_angle": 100,
                        "left_lr_wind_angle": 100,
                    },
                },
            ),
        ),
    },
    "climates": {
        "add": (
            ClimateField(
                key="thermostat",
                power="power",
                hvac_modes={
                    "off": {"power": "off"},
                    "heat": {"power": "on", "mode": "heat"},
                    "cool": {"power": "on", "mode": "cool"},
                    "auto": {"power": "on", "mode": "auto"},
                    "dry": {"power": "on", "mode": "dry"},
                    "fan_only": {"power": "on", "mode": "fan"},
                },
                preset_modes={
                    "none": {
                        "eco": "off",
                        "comfort_power_save": "off",
                        "strong_wind": "off",
                        "natural_wind": "off",
                    },
                    "eco": {"eco": "on"},
                    "comfort": {"comfort_power_save": "on"},
                    "boost": {"strong_wind": "on"},
                    "nature": {"natural_wind": "on"},
                },
                swing_modes={
                    "off": {
                        "wind_swing_lr": "off",
                        "wind_swing_lr_right": "off",
                        "wind_swing_lr_left": "off",
                        "wind_swing_ud": "off",
                        "wind_swing_ud_left": "off",
                        "wind_swing_ud_right": "off",
                        "left_lr_wind_angle": 50,
                        "left_ud_wind_angle": 50,
                        "wind_swing_lr_angle": 50,
                        "wind_swing_ud_angle": 50,
                    },
                    "both": {
                        "wind_swing_lr": "on",
                        "wind_swing_lr_right": "on",
                        "wind_swing_lr_left": "on",
                        "wind_swing_ud": "on",
                        "wind_swing_ud_left": "on",
                        "wind_swing_ud_right": "on",
                        "left_lr_wind_angle": 0,
                        "left_ud_wind_angle": 0,
                        "wind_swing_lr_angle": 0,
                        "wind_swing_ud_angle": 0,
                    },
                    "horizontal": {
                        "wind_swing_lr": "on",
                        "wind_swing_lr_right": "on",
                        "wind_swing_lr_left": "on",
                        "wind_swing_ud": "off",
                        "wind_swing_ud_left": "off",
                        "wind_swing_ud_right": "off",
                        "left_lr_wind_angle": 0,
                        "left_ud_wind_angle": 50,
                        "wind_swing_lr_angle": 0,
                        "wind_swing_ud_angle": 50,
                    },
                    "vertical": {
                        "wind_swing_lr": "off",
                        "wind_swing_lr_right": "off",
                        "wind_swing_lr_left": "off",
                        "wind_swing_ud": "on",
                        "wind_swing_ud_left": "on",
                        "wind_swing_ud_right": "on",
                        "left_lr_wind_angle": 50,
                        "left_ud_wind_angle": 0,
                        "wind_swing_lr_angle": 50,
                        "wind_swing_ud_angle": 0,
                    },
                },
                fan_modes={
                    "silent": {"wind_speed": 20},
                    "low": {"wind_speed": 40},
                    "medium": {"wind_speed": 60},
                    "high": {"wind_speed": 80},
                    "full": {"wind_speed": 100},
                    "auto": {"wind_speed": 102},
                },
                target_temperature="temperature",
                current_temperature="indoor_temperature",
                pre_mode="mode",
                aux_heat="ptc",
                min_temp=16,
                max_temp=30,
                precision=0.5,
            ),
        ),
    },
    "fans": {
        "remove": ("fan",),
    },
}

_MODELS_22396961: ProfileExceptions = {
    "queries": ({}, {"query_type": "run_status"}),
    "calculate": (
        Calculation(
            output="total_elec_value",
            inputs=("total_elec",),
            compute=lambda v: float(v["total_elec"]) / 1000,
        ),
    ),
    "sensors": {
        "add": (
            SensorField(
                key="wind_speed_real",
                device_class="wind_speed",
                unit="%",
                state_class="measurement",
            ),
            SensorField(
                key="total_elec_value",
                device_class="energy",
                unit="kWh",
                state_class="total_increasing",
            ),
        ),
        "remove": ("real_time_power_value",),
    },
    "switches": {
        "add": (SwitchField(key="power", device_class="switch"),),
        "remove": ("fresh_air_remove_odor", "dry", "prevent_straight_wind", "aux_heat"),
    },
    "climates": {
        "add": (
            ClimateField(
                key="thermostat",
                translation_key="colmo_turing_central_ac_climate",
                power="power",
                hvac_modes={
                    "off": {"power": "off"},
                    "heat": {"power": "on", "mode": "heat"},
                    "cool": {"power": "on", "mode": "cool"},
                    "fan_only": {"power": "on", "mode": "fan"},
                    "dry": {"power": "on", "mode": "dryauto"},
                    "auto": {"power": "on", "mode": "dryconstant"},
                },
                preset_modes={
                    "none": {"energy_save": "off"},
                    "sleep": {"energy_save": "on"},
                },
                fan_modes={
                    "silent": {"wind_speed": 20},
                    "low": {"wind_speed": 40},
                    "medium": {"wind_speed": 60},
                    "high": {"wind_speed": 80},
                    "full": {"wind_speed": 100},
                    "auto": {"wind_speed": 102},
                },
                target_temperature=("temperature", "small_temperature"),
                current_temperature="indoor_temperature",
                target_humidity="dehumidity",
                current_humidity="indoor_humidity",
                pre_mode="mode",
                aux_heat="ptc",
                min_temp=16,
                max_temp=30,
                min_humidity=45,
                max_humidity=65,
                precision=0.5,
            ),
        ),
    },
    "fans": {
        "remove": ("fan",),
    },
}

_MODELS_22012369: ProfileExceptions = {
    "queries": (
        {},
        {"query_type": "prevent_straight_wind"},
        {"query_type": "prevent_super_cool"},
        {"query_type": "wind_swing_ud_angle"},
        {"query_type": "wind_swing_lr_angle"},
    ),
    "centralized": ("buzzer",),
    "calculate": (),
    "sensors": {
        "add": (
            SensorField(
                key="outdoor_temperature",
                device_class="temperature",
                unit="°C",
                state_class="measurement",
            ),
        ),
        "remove": ("indoor_humidity", "real_time_power_value"),
    },
    "switches": {
        "add": (
            SwitchField(
                key="buzzer",
                device_class="switch",
                default_value="on",
                translation_key="voice",
            ),
            SwitchField(
                key="screen_display",
                device_class="switch",
                translation_key="screen_close",
                state_attribute="screen_display_now",
                rationale=(0, 100),
            ),
            SwitchField(
                key="prevent_straight_wind", device_class="switch", rationale=(1, 2)
            ),
            SwitchField(key="prevent_super_cool", device_class="switch"),
            SwitchField(key="ptc", device_class="switch", translation_key="aux_heat"),
        ),
        "remove": ("fresh_air_remove_odor", "aux_heat", "follow_body_sense"),
    },
    "selects": {
        "add": (
            SelectField(
                key="wind_swing_ud_angle",
                options={
                    "off": {"wind_swing_ud_angle": 0},
                    "top": {"wind_swing_ud_angle": 1},
                    "up": {"wind_swing_ud_angle": 25},
                    "center": {"wind_swing_ud_angle": 50},
                    "down": {"wind_swing_ud_angle": 75},
                    "bottom": {"wind_swing_ud_angle": 100},
                },
            ),
            SelectField(
                key="wind_swing_lr_angle",
                options={
                    "off": {"wind_swing_lr_angle": 0},
                    "far_left": {"wind_swing_lr_angle": 1},
                    "left": {"wind_swing_lr_angle": 25},
                    "center": {"wind_swing_lr_angle": 50},
                    "right": {"wind_swing_lr_angle": 75},
                    "far_right": {"wind_swing_lr_angle": 100},
                },
            ),
        ),
    },
    "climates": {
        "add": (
            ClimateField(
                key="thermostat",
                power="power",
                hvac_modes={
                    "off": {"power": "off"},
                    "heat": {"power": "on", "mode": "heat"},
                    "cool": {"power": "on", "mode": "cool"},
                    "auto": {"power": "on", "mode": "auto"},
                    "dry": {"power": "on", "mode": "dry"},
                    "fan_only": {"power": "on", "mode": "fan"},
                },
                preset_modes={
                    "none": {"eco": "off", "comfort_power_save": "off"},
                    "eco": {"eco": "on"},
                    "comfort": {"comfort_power_save": "on"},
                },
                swing_modes={
                    "off": {"wind_swing_lr": "off", "wind_swing_ud": "off"},
                    "both": {"wind_swing_lr": "on", "wind_swing_ud": "on"},
                    "horizontal": {"wind_swing_lr": "on", "wind_swing_ud": "off"},
                    "vertical": {"wind_swing_lr": "off", "wind_swing_ud": "on"},
                },
                fan_modes={
                    "silent": {"wind_speed": 20},
                    "low": {"wind_speed": 40},
                    "medium": {"wind_speed": 60},
                    "high": {"wind_speed": 80},
                    "full": {"wind_speed": 100},
                    "auto": {"wind_speed": 102},
                },
                target_temperature=("temperature", "small_temperature"),
                current_temperature="indoor_temperature",
                pre_mode="mode",
                aux_heat="ptc",
                min_temp=17,
                max_temp=30,
                precision=0.5,
            ),
        ),
    },
    "fans": {
        "remove": ("fan",),
    },
}

AC_EXCEPTIONS: dict[str, ProfileExceptions] = {
    "subtype:524": {
        "queries": (
            {},
            {"query_type": "run_status"},
            {"query_type": "indoor_temperature"},
            {"query_type": "group_data_four"},
        ),
        "sensors": {
            "remove": ("indoor_humidity",),
        },
        "switches": {
            "add": (
                SwitchField(
                    key="screen_display",
                    device_class="switch",
                    translation_key="display_on_off",
                    state_attribute="screen_display_now",
                ),
            ),
            "remove": (
                "fresh_air_remove_odor",
                "prevent_straight_wind",
                "follow_body_sense",
            ),
        },
        "climates": {
            "add": (
                ClimateField(
                    key="thermostat",
                    power="power",
                    hvac_modes={
                        "off": {"power": "off"},
                        "heat": {"power": "on", "mode": "heat"},
                        "cool": {"power": "on", "mode": "cool"},
                        "auto": {"power": "on", "mode": "auto"},
                        "dry": {"power": "on", "mode": "dry"},
                        "fan_only": {"power": "on", "mode": "fan"},
                    },
                    preset_modes={
                        "none": {
                            "eco": "off",
                            "comfort_power_save": "off",
                            "cool_power_saving": 0,
                            "strong_wind": "off",
                        },
                        "eco": {"eco": "on", "cool_power_saving": 1},
                        "comfort": {"comfort_power_save": "on"},
                        "boost": {"strong_wind": "on"},
                    },
                    swing_modes={
                        "off": {"wind_swing_lr": "off", "wind_swing_ud": "off"},
                        "vertical": {"wind_swing_lr": "off", "wind_swing_ud": "on"},
                    },
                    fan_modes={
                        "silent": {"wind_speed": 20},
                        "low": {"wind_speed": 40},
                        "medium": {"wind_speed": 60},
                        "high": {"wind_speed": 80},
                        "full": {"wind_speed": 100},
                        "auto": {"wind_speed": 102},
                    },
                    target_temperature=("temperature", "small_temperature"),
                    current_temperature="indoor_temperature",
                    pre_mode="mode",
                    aux_heat="ptc",
                    min_temp=16,
                    max_temp=30,
                    precision=1,
                ),
            ),
        },
        "fans": {
            "remove": ("fan",),
        },
    },
    "22012895": {
        "queries": ({},),
        "centralized": (
            "power",
            "mode",
            "temperature",
            "small_temperature",
            "wind_speed",
            "eco",
            "comfort_power_save",
            "strong_wind",
            "wind_swing_lr",
            "wind_swing_ud",
            "ptc",
            "dry",
        ),
        "switches": {
            "remove": ("fresh_air_remove_odor", "follow_body_sense"),
        },
        "fans": {
            "remove": ("fan",),
        },
    },
    "category:wall_air_conditioner": {
        "queries": (
            {},
            {"query_type": "no_wind_sense"},
            {"query_type": "prevent_straight_wind"},
            {"query_type": "prevent_super_cool"},
            {"query_type": "wind_swing_lr_angle"},
            {"query_type": "wind_swing_ud_angle"},
            {"query_type": "group_data_four"},
        ),
        "centralized": ("buzzer",),
        "sensors": {
            "add": (
                SensorField(
                    key="indoor_temperature",
                    device_class="temperature",
                    unit="°C",
                    state_class="measurement",
                    translation_key="cur_temperature",
                ),
                SensorField(
                    key="outdoor_temperature",
                    device_class="temperature",
                    unit="°C",
                    state_class="measurement",
                ),
            ),
        },
        "switches": {
            "add": (
                SwitchField(key="buzzer", device_class="switch", default_value="on"),
                SwitchField(
                    key="screen_display",
                    device_class="switch",
                    translation_key="display_on_off",
                    state_attribute="screen_display_now",
                    rationale=(0, 100),
                ),
                SwitchField(
                    key="prevent_straight_wind", device_class="switch", rationale=(1, 2)
                ),
                SwitchField(key="prevent_super_cool", device_class="switch"),
                SwitchField(
                    key="ptc", device_class="switch", translation_key="aux_heat"
                ),
            ),
            "remove": ("aux_heat",),
        },
        "selects": {
            "add": (
                SelectField(
                    key="wind_swing_ud_angle",
                    options={
                        "off": {"wind_swing_ud_angle": 0},
                        "top": {"wind_swing_ud_angle": 1},
                        "upper": {"wind_swing_ud_angle": 25},
                        "middle": {"wind_swing_ud_angle": 50},
                        "lower": {"wind_swing_ud_angle": 75},
                        "bottom": {"wind_swing_ud_angle": 100},
                    },
                ),
                SelectField(
                    key="wind_swing_lr_angle",
                    options={
                        "off": {"wind_swing_lr_angle": 0},
                        "leftmost": {"wind_swing_lr_angle": 1},
                        "left": {"wind_swing_lr_angle": 25},
                        "middle": {"wind_swing_lr_angle": 50},
                        "right": {"wind_swing_lr_angle": 75},
                        "rightmost": {"wind_swing_lr_angle": 100},
                    },
                ),
                SelectField(
                    key="no_wind_sense",
                    options={
                        "off": {"no_wind_sense": 0},
                        "up_down_no_wind": {"no_wind_sense": 1},
                        "up_no_wind": {"no_wind_sense": 2},
                        "down_no_wind": {"no_wind_sense": 3},
                    },
                ),
            ),
        },
        "fans": {
            "remove": ("fan",),
        },
    },
    "22040055": _MODELS_22040055,
    "22040023": _MODELS_22040055,
    "22040053": _MODELS_22040055,
    "category:central_air_conditioner": {
        "queries": (
            {},
            {"query_type": "indoor_temperature"},
            {"query_type": "indoor_humidity"},
            {"query_type": "prevent_super_cool"},
            {"query_type": "run_status"},
        ),
        "calculate": (
            Calculation(
                output="total_elec_value",
                inputs=("total_elec",),
                compute=lambda v: float(v["total_elec"]) / 1000,
            ),
        ),
        "sensors": {
            "add": (
                SensorField(
                    key="indoor_temperature",
                    device_class="temperature",
                    unit="°C",
                    state_class="measurement",
                    translation_key="cur_temperature",
                ),
                SensorField(
                    key="total_elec_value",
                    device_class="energy",
                    unit="kWh",
                    state_class="total_increasing",
                ),
            ),
            "remove": ("real_time_power_value",),
        },
        "switches": {
            "add": (
                SwitchField(
                    key="fengguan_remove_odor",
                    device_class="switch",
                    rationale=("on", "off"),
                ),
                SwitchField(key="power", device_class="switch"),
                SwitchField(key="prevent_super_cool", device_class="switch"),
                SwitchField(
                    key="ptc", device_class="switch", translation_key="aux_heat"
                ),
            ),
            "remove": (
                "fresh_air_remove_odor",
                "dry",
                "prevent_straight_wind",
                "aux_heat",
            ),
        },
        "climates": {
            "add": (
                ClimateField(
                    key="thermostat",
                    power="power",
                    hvac_modes={
                        "off": {"power": "off"},
                        "heat": {"power": "on", "mode": "heat"},
                        "cool": {"power": "on", "mode": "cool"},
                        "auto": {"power": "on", "mode": "auto"},
                        "dry": {"power": "on", "mode": "dry"},
                        "fan_only": {"power": "on", "mode": "fan"},
                    },
                    preset_modes={
                        "none": {
                            "eco": "off",
                            "cool_power_saving": 0,
                            "strong_wind": "off",
                        },
                        "eco": {"eco": "on", "cool_power_saving": 1},
                        "boost": {"strong_wind": "on"},
                    },
                    fan_modes={
                        "auto": {"wind_speed": 102},
                        "low": {"wind_speed": 20},
                        "medium_low": {"wind_speed": 40},
                        "medium": {"wind_speed": 60},
                        "high": {"wind_speed": 80},
                        "max": {"wind_speed": 100},
                    },
                    target_temperature=("temperature", "small_temperature"),
                    current_temperature="indoor_temperature",
                    pre_mode="mode",
                    aux_heat="ptc",
                    min_temp=17,
                    max_temp=30,
                    precision=0.5,
                ),
            ),
        },
        "fans": {
            "remove": ("fan",),
        },
    },
    "22396505": _MODELS_22396505,
    "22396517": _MODELS_22396505,
    "22396521": _MODELS_22396505,
    "22396525": _MODELS_22396505,
    "22396533": _MODELS_22396505,
    "23096245": {
        "queries": ({}, {"query_type": "indoor_temperature"}),
        "calculate": (),
        "sensors": {
            "add": (
                SensorField(
                    key="indoor_temperature",
                    device_class="temperature",
                    unit="°C",
                    state_class="measurement",
                    translation_key="cur_temperature",
                ),
            ),
            "remove": ("indoor_humidity", "real_time_power_value"),
        },
        "switches": {
            "add": (
                SwitchField(key="power", device_class="switch"),
                SwitchField(
                    key="ptc", device_class="switch", translation_key="aux_heat"
                ),
            ),
            "remove": (
                "fresh_air_remove_odor",
                "dry",
                "prevent_straight_wind",
                "aux_heat",
                "follow_body_sense",
            ),
        },
        "climates": {
            "add": (
                ClimateField(
                    key="thermostat",
                    power="power",
                    hvac_modes={
                        "off": {"power": "off"},
                        "heat": {"power": "on", "mode": "heat"},
                        "cool": {"power": "on", "mode": "cool"},
                        "auto": {"power": "on", "mode": "auto"},
                        "dry": {"power": "on", "mode": "dry"},
                        "fan_only": {"power": "on", "mode": "fan"},
                    },
                    fan_modes={
                        "auto": {"wind_speed": 102},
                        "low": {"wind_speed": 20},
                        "medium_low": {"wind_speed": 40},
                        "medium": {"wind_speed": 60},
                        "high": {"wind_speed": 80},
                        "max": {"wind_speed": 100},
                    },
                    target_temperature=("temperature",),
                    current_temperature="indoor_temperature",
                    pre_mode="mode",
                    aux_heat="ptc",
                    min_temp=17,
                    max_temp=30,
                    precision=1,
                ),
            ),
        },
        "fans": {
            "remove": ("fan",),
        },
    },
    "category:central_fresh_air": {
        "queries": (
            {},
            {"query_type": "fresh_air_mode"},
            {"query_type": "fresh_filter_time"},
            {"query_type": "indoor_temperature"},
            {"query_type": "new_wind_humidity"},
            {"query_type": "run_status"},
            {"query_type": "wind_strength"},
        ),
        "calculate": (),
        "sensors": {
            "add": (
                SensorField(
                    key="fresh_filter_time", unit="%", state_class="measurement"
                ),
                SensorField(
                    key="new_wind_outdoor_temperature",
                    device_class="temperature",
                    unit="°C",
                    state_class="measurement",
                ),
                SensorField(
                    key="new_wind_humidity",
                    device_class="humidity",
                    unit="%",
                    state_class="measurement",
                ),
            ),
            "remove": ("mode", "indoor_humidity", "real_time_power_value"),
        },
        "switches": {
            "remove": ("dry", "prevent_straight_wind", "aux_heat", "follow_body_sense"),
        },
        "climates": {
            "remove": ("thermostat",),
        },
        "fans": {
            "add": (
                FanField(
                    key="fan",
                    translation_key="fresh_air_fan",
                    power="new_wind_machine",
                    speeds=SpeedRange(attribute="fresh_air_fan_speed", low=1, high=100),
                    preset_modes={
                        "normal": {"fresh_air_mode": 1},
                        "smooth_in": {
                            "fresh_air_mode": 2,
                            "exhaust_strength": 0,
                            "wind_strength": 0,
                        },
                        "rough_in": {
                            "fresh_air_mode": 2,
                            "exhaust_strength": 0,
                            "wind_strength": 1,
                        },
                        "smooth_out": {
                            "fresh_air_mode": 3,
                            "exhaust_strength": 0,
                            "wind_strength": 0,
                        },
                        "rough_out": {
                            "fresh_air_mode": 3,
                            "exhaust_strength": 1,
                            "wind_strength": 0,
                        },
                        "auto": {"fresh_air_mode": 4},
                        "innercycle": {"fresh_air_mode": 5},
                        "innercycle_auto": {"fresh_air_mode": 6},
                    },
                ),
            ),
        },
    },
    "21293193": {
        "queries": ({}, {"query_type": "query_all"}),
        "calculate": (),
        "sensors": {
            "remove": (
                "indoor_temperature",
                "indoor_humidity",
                "real_time_power_value",
            ),
        },
        "switches": {
            "add": (
                SwitchField(
                    key="out_mode",
                    device_class="switch",
                    rationale=(0, 1),
                    translation_key="water_model_go_out",
                ),
                SwitchField(
                    key="mute_voice",
                    device_class="switch",
                    rationale=(0, 1),
                    translation_key="mute",
                ),
                SwitchField(key="eco", device_class="switch"),
                SwitchField(
                    key="temperature_control_switch",
                    device_class="switch",
                    rationale=(0, 1),
                    translation_key="room_temp_ctrl",
                ),
            ),
            "remove": (
                "fresh_air_remove_odor",
                "dry",
                "prevent_straight_wind",
                "aux_heat",
                "follow_body_sense",
            ),
        },
        "numbers": {
            "add": (
                NumberField(
                    key="temperature",
                    min=16,
                    max=30,
                    step=0.5,
                    translation_key="heating_target_temperature",
                ),
            ),
        },
        "climates": {
            "add": (
                ClimateField(
                    key="thermostat",
                    power="power",
                    hvac_modes={
                        "off": {"power": "off"},
                        "heat": {"power": "on", "mode": "heat"},
                        "cool": {"power": "on", "mode": "cool"},
                        "auto": {"power": "on", "mode": "smart_mode"},
                    },
                    preset_modes={
                        "auto": {
                            "water_model_temperature_auto": "on",
                            "temperature_control_switch": 0,
                        },
                        "manual": {
                            "water_model_temperature_auto": "off",
                            "temperature_control_switch": 0,
                        },
                        "link": {
                            "water_model_temperature_auto": "on",
                            "temperature_control_switch": 1,
                        },
                    },
                    target_temperature="effluent_temperature",
                    pre_mode="mode",
                    min_temp=25,
                    max_temp=60,
                    precision=0.5,
                ),
            ),
        },
        "fans": {
            "remove": ("fan",),
        },
    },
    "22259015": {
        "queries": (
            {},
            {"query_type": "run_status"},
            {"query_type": "module_30"},
            {"query_type": "module_31"},
            {"query_type": "module_32"},
        ),
        "calculate": (
            Calculation(
                output="indoor_humidity",
                inputs=("humidity_value",),
                compute=lambda v: v["humidity_value"],
            ),
            Calculation(
                output="indoor_temperature",
                inputs=("t1_temp",),
                compute=lambda v: v["t1_temp"],
            ),
            Calculation(
                output="co2_value",
                inputs=("co2_concentration",),
                compute=lambda v: v["co2_concentration"],
            ),
            Calculation(
                output="pm25_value",
                inputs=("dust_co2",),
                compute=lambda v: v["dust_co2"],
            ),
        ),
        "sensors": {
            "add": (
                SensorField(
                    key="co2_value",
                    device_class="carbon_dioxide",
                    unit="ppm",
                    state_class="measurement",
                ),
                SensorField(
                    key="pm25_value",
                    device_class="pm25",
                    unit="μg/m³",
                    state_class="measurement",
                ),
            ),
            "remove": ("real_time_power_value",),
        },
        "switches": {
            "add": (
                SwitchField(key="elec_dust_remove", device_class="switch"),
                SwitchField(
                    key="auto_comfort_fresh_air",
                    device_class="switch",
                    rationale=(0, 1),
                ),
                SwitchField(
                    key="auto_fresh_off_co2", device_class="switch", rationale=(0, 1)
                ),
                SwitchField(
                    key="comfort_fresh_air", device_class="switch", rationale=(0, 1)
                ),
                SwitchField(key="manul_humi", device_class="switch"),
                SwitchField(
                    key="remove_arofene", device_class="switch", rationale=(0, 1)
                ),
                SwitchField(key="disinfect", device_class="switch"),
                SwitchField(
                    key="remove_peculiar_smell",
                    device_class="switch",
                    rationale=(0, 1),
                    condition=NotCondition(attributes=("air_exhaust",)),
                ),
                SwitchField(
                    key="air_exhaust",
                    device_class="switch",
                    rationale=(0, 1),
                    condition=NotCondition(attributes=("remove_peculiar_smell",)),
                ),
                SwitchField(
                    key="down_wind_left_switch",
                    device_class="switch",
                    rationale=(1, 0),
                    condition=EqualCondition(
                        attribute="down_wind_right_switch", value=1
                    ),
                ),
                SwitchField(
                    key="down_wind_right_switch",
                    device_class="switch",
                    rationale=(1, 0),
                    condition=EqualCondition(
                        attribute="down_wind_left_switch", value=1
                    ),
                ),
            ),
            "remove": ("fresh_air_remove_odor", "follow_body_sense"),
        },
        "selects": {
            "add": (
                SelectField(
                    key="fresh_air_fan_speed",
                    device_class="enum",
                    options={
                        "low": {"fresh_air_fan_speed": 40},
                        "medium": {"fresh_air_fan_speed": 60},
                        "high": {"fresh_air_fan_speed": 80},
                        "full": {"fresh_air_fan_speed": 100},
                    },
                ),
                SelectField(
                    key="fresh_air_setting_mode",
                    device_class="enum",
                    options={
                        "mixed_circulation": {"fresh_air_setting_mode": 0},
                        "outer_circulation": {"fresh_air_setting_mode": 1},
                    },
                    condition=EqualCondition(attribute="comfort_fresh_air", value=1),
                ),
            ),
        },
        "numbers": {
            "add": (
                NumberField(
                    key="manul_humi_value",
                    device_class="humidity",
                    min=40,
                    max=70,
                    step=1,
                    unit="%",
                    mode="slider",
                ),
                NumberField(
                    key="auto_purifier_on_pm",
                    device_class="pm25",
                    min=75,
                    max=180,
                    step=1,
                    unit="μg/m³",
                    mode="slider",
                    icon="mdi:air-filter",
                ),
            ),
        },
        "fans": {
            "remove": ("fan",),
        },
    },
    "22019031": _MODELS_22019031,
    "22019035": _MODELS_22019031,
    "22019045": _MODELS_22019031,
    "17497071": {
        "queries": ({}, {"query_type": "water_model_run_status"}),
        "calculate": (),
        "sensors": {
            "add": (
                SensorField(
                    key="tw1_in_water_temp",
                    device_class="temperature",
                    unit="°C",
                    state_class="measurement",
                ),
                SensorField(
                    key="tw1_out_water_temp",
                    device_class="temperature",
                    unit="°C",
                    state_class="measurement",
                ),
                SensorField(
                    key="temperature",
                    device_class="temperature",
                    unit="°C",
                    state_class="measurement",
                ),
                SensorField(
                    key="humidity",
                    device_class="humidity",
                    unit="%",
                    state_class="measurement",
                ),
            ),
            "remove": (
                "mode",
                "indoor_temperature",
                "indoor_humidity",
                "real_time_power_value",
            ),
        },
        "switches": {
            "add": (
                SwitchField(key="water_model_power_save", device_class="switch"),
                SwitchField(key="water_model_go_out", device_class="switch"),
                SwitchField(
                    key="water_model_ptc",
                    device_class="switch",
                    translation_key="aux_heat",
                ),
            ),
            "remove": (
                "fresh_air_remove_odor",
                "dry",
                "prevent_straight_wind",
                "aux_heat",
                "follow_body_sense",
            ),
        },
        "climates": {
            "add": (
                ClimateField(
                    key="thermostat",
                    power="water_model_power",
                    hvac_modes={
                        "off": {"water_model_power": "off"},
                        "heat": {"water_model_power": "on"},
                    },
                    preset_modes={
                        "auto": {
                            "water_model_temperature_auto": "on",
                            "water_temp_linkage_switch": 0,
                        },
                        "link": {
                            "water_model_temperature_auto": "off",
                            "water_temp_linkage_switch": 1,
                        },
                        "manual": {
                            "water_model_temperature_auto": "off",
                            "water_temp_linkage_switch": 0,
                        },
                    },
                    target_temperature="water_model_temperature_set",
                    current_temperature=("temperature", "small_temperature"),
                    pre_mode="mode",
                    aux_heat="water_model_ptc",
                    min_temp=25,
                    max_temp=60,
                    precision=0.5,
                ),
            ),
        },
        "fans": {
            "remove": ("fan",),
        },
    },
    "10693145": {
        "queries": ({}, {"query_type": "water_model_run_status"}),
        "calculate": (),
        "sensors": {
            "add": (
                SensorField(
                    key="tw1_in_water_temp",
                    device_class="temperature",
                    unit="°C",
                    state_class="measurement",
                ),
                SensorField(
                    key="tw_out_water_temp",
                    device_class="temperature",
                    unit="°C",
                    state_class="measurement",
                ),
            ),
            "remove": (
                "mode",
                "indoor_temperature",
                "indoor_humidity",
                "real_time_power_value",
            ),
        },
        "switches": {
            "add": (
                SwitchField(key="water_model_power", device_class="switch"),
                SwitchField(key="water_model_power_save", device_class="switch"),
                SwitchField(key="water_model_go_out", device_class="switch"),
            ),
            "remove": (
                "fresh_air_remove_odor",
                "dry",
                "prevent_straight_wind",
                "aux_heat",
                "follow_body_sense",
            ),
        },
        "climates": {
            "add": (
                ClimateField(
                    key="thermostat",
                    power="water_model_power",
                    hvac_modes={
                        "off": {"water_model_power": "off"},
                        "heat": {"water_model_power": "on"},
                    },
                    preset_modes={
                        "auto": {
                            "water_model_temperature_auto": "on",
                            "water_temp_linkage_switch": 0,
                        },
                        "link": {
                            "water_model_temperature_auto": "off",
                            "water_temp_linkage_switch": 1,
                        },
                        "manual": {
                            "water_model_temperature_auto": "off",
                            "water_temp_linkage_switch": 0,
                        },
                    },
                    target_temperature="water_model_temperature_set",
                    current_temperature=("tw_out_water_temp", "small_temperature"),
                    pre_mode="mode",
                    aux_heat="water_model_ptc",
                    min_temp=25,
                    max_temp=60,
                    precision=0.5,
                ),
            ),
        },
        "fans": {
            "remove": ("fan",),
        },
    },
    "106J6363": {
        "queries": ({},),
        "calculate": (),
        "sensors": {
            "remove": (
                "mode",
                "indoor_temperature",
                "indoor_humidity",
                "real_time_power_value",
            ),
        },
        "switches": {
            "remove": (
                "fresh_air_remove_odor",
                "dry",
                "prevent_straight_wind",
                "aux_heat",
                "follow_body_sense",
            ),
        },
        "climates": {
            "add": (
                ClimateField(
                    key="thermostat",
                    power="water_model_power",
                    hvac_modes={
                        "off": {"water_model_power": "off"},
                        "heat": {
                            "water_model_power": "on",
                            "water_model_temperature_auto": "off",
                        },
                        "auto": {
                            "water_model_power": "on",
                            "water_model_temperature_auto": "on",
                        },
                    },
                    preset_modes={
                        "none": {"water_model_go_out": "off"},
                        "away": {"water_model_go_out": "on"},
                    },
                    target_temperature="water_model_temperature_set",
                    min_temp=25,
                    max_temp=60,
                    precision=1,
                ),
            ),
        },
        "fans": {
            "remove": ("fan",),
        },
    },
    "26093137": {
        "queries": ({}, {"query_type": "fresh_air"}, {"query_type": "degerming"}),
        "centralized": (
            "fresh_air",
            "fresh_air_mode",
            "fresh_air_fan_speed",
            "fresh_air_temp",
        ),
        "calculate": (),
        "sensors": {
            "remove": (
                "mode",
                "indoor_temperature",
                "indoor_humidity",
                "real_time_power_value",
            ),
        },
        "switches": {
            "add": (
                SwitchField(
                    key="degerming",
                    device_class="switch",
                    rationale=("off", "on"),
                    translation_key="disinfect",
                ),
            ),
            "remove": (
                "fresh_air_remove_odor",
                "dry",
                "prevent_straight_wind",
                "aux_heat",
                "follow_body_sense",
            ),
        },
        "climates": {
            "remove": ("thermostat",),
        },
        "fans": {
            "add": (
                FanField(
                    key="fan",
                    translation_key="fresh_air_fan",
                    power="fresh_air",
                    rationale=(0, 3),
                    speeds=SpeedRange(
                        attribute="fresh_air_fan_speed",
                        low=1,
                        high=100,
                        command={"fresh_air": 3},
                    ),
                    preset_modes={
                        "heat_exchange": {"fresh_air_mode": 1},
                        "rough_in": {"fresh_air_mode": 2},
                        "smooth_in": {"fresh_air_mode": 3},
                        "rough_out": {"fresh_air_mode": 4},
                        "smooth_out": {"fresh_air_mode": 5},
                    },
                ),
            ),
        },
    },
    "26093139": {
        "rationale": (0, 3),
        "queries": ({}, {"query_type": "run_status"}),
        "centralized": (
            "fresh_air",
            "fresh_air_mode",
            "fresh_air_fan_speed",
            "fresh_air_temp",
        ),
        "calculate": (),
        "sensors": {
            "remove": (
                "mode",
                "indoor_temperature",
                "indoor_humidity",
                "real_time_power_value",
            ),
        },
        "switches": {
            "remove": (
                "fresh_air_remove_odor",
                "dry",
                "prevent_straight_wind",
                "aux_heat",
                "follow_body_sense",
            ),
        },
        "climates": {
            "remove": ("thermostat",),
        },
        "fans": {
            "add": (
                FanField(
                    key="fan",
                    power="fresh_air",
                    speeds=SpeedRange(
                        attribute="fresh_air_fan_speed",
                        low=1,
                        high=100,
                        command={"fresh_air": 3},
                    ),
                    preset_modes={
                        "heat_exchange": {"fresh_air_mode": 1, "wind_strength": 0},
                        "smooth_in": {"fresh_air_mode": 2, "wind_strength": 0},
                        "rough_in": {"fresh_air_mode": 2, "wind_strength": 1},
                        "smooth_out": {"fresh_air_mode": 3, "wind_strength": 0},
                        "rough_out": {"fresh_air_mode": 3, "wind_strength": 1},
                        "auto": {"fresh_air_mode": 4, "wind_strength": 0},
                        "innercycle": {"fresh_air_mode": 5, "wind_strength": 0},
                    },
                ),
            ),
        },
    },
    "22012227": {
        "queries": ({},),
        "centralized": (
            "power",
            "temperature",
            "small_temperature",
            "mode",
            "eco",
            "comfort_power_save",
            "strong_wind",
            "wind_swing_lr",
            "wind_swing_ud",
            "wind_speed",
            "ptc",
            "dry",
        ),
        "calculate": (),
        "sensors": {
            "add": (
                SensorField(
                    key="outdoor_temperature",
                    device_class="temperature",
                    unit="°C",
                    state_class="measurement",
                ),
            ),
            "remove": ("indoor_humidity", "real_time_power_value"),
        },
        "switches": {
            "add": (
                SwitchField(
                    key="prevent_straight_wind", device_class="switch", rationale=(1, 2)
                ),
            ),
            "remove": ("fresh_air_remove_odor", "follow_body_sense"),
        },
        "climates": {
            "add": (
                ClimateField(
                    key="thermostat",
                    power="power",
                    hvac_modes={
                        "off": {"power": "off"},
                        "heat": {"power": "on", "mode": "heat"},
                        "cool": {"power": "on", "mode": "cool"},
                        "auto": {"power": "on", "mode": "auto"},
                        "dry": {"power": "on", "mode": "dry"},
                        "fan_only": {"power": "on", "mode": "fan"},
                    },
                    preset_modes={
                        "none": {
                            "eco": "off",
                            "comfort_power_save": "off",
                            "strong_wind": "off",
                        },
                        "eco": {"eco": "on"},
                        "comfort": {"comfort_power_save": "on"},
                        "boost": {"strong_wind": "on"},
                    },
                    swing_modes={
                        "off": {"wind_swing_lr": "off", "wind_swing_ud": "off"},
                        "both": {"wind_swing_lr": "on", "wind_swing_ud": "on"},
                        "horizontal": {"wind_swing_lr": "on", "wind_swing_ud": "off"},
                        "vertical": {"wind_swing_lr": "off", "wind_swing_ud": "on"},
                    },
                    fan_modes={
                        "silent": {"wind_speed": 20},
                        "low": {"wind_speed": 40},
                        "medium": {"wind_speed": 60},
                        "high": {"wind_speed": 80},
                        "full": {"wind_speed": 100},
                        "auto": {"wind_speed": 102},
                    },
                    target_temperature=("temperature", "small_temperature"),
                    current_temperature="indoor_temperature",
                    pre_mode="mode",
                    aux_heat="ptc",
                    min_temp=17,
                    max_temp=30,
                    precision=0.5,
                ),
            ),
        },
        "fans": {
            "remove": ("fan",),
        },
    },
    "22013167": _MODELS_22013167,
    "22013285": _MODELS_22013167,
    "22251749": {
        "queries": ({}, {"query_type": "run_status"}),
        "centralized": (
            "power",
            "temperature",
            "small_temperature",
            "mode",
            "eco",
            "comfort_power_save",
            "strong_wind",
            "wind_swing_lr",
            "wind_swing_ud",
            "wind_speed",
            "ptc",
            "ptc_default_rule",
            "cool_power_saving",
            "dry",
            "screen_display",
            "natural_wind",
            "inner_purifier",
            "purifier",
            "self_clean",
            "wind_swing_lr_left",
            "wind_swing_lr_right",
            "wind_swing_ud_left",
            "wind_swing_ud_right",
            "light_sensitive",
            "buzzer_all",
            "buzzer_off_status",
            "prevent_super_cool",
            "prevent_straight_wind",
        ),
        "calculate": (),
        "sensors": {
            "remove": ("mode", "indoor_humidity", "real_time_power_value"),
        },
        "switches": {
            "add": (
                SwitchField(key="power", device_class="switch"),
                SwitchField(key="ptc", device_class="switch"),
                SwitchField(key="cool_power_saving", device_class="switch"),
                SwitchField(key="buzzer_all", device_class="switch"),
                SwitchField(key="buzzer_off_status", device_class="switch"),
                SwitchField(key="prevent_super_cool", device_class="switch"),
                SwitchField(key="prevent_straight_wind", device_class="switch"),
            ),
            "remove": ("fresh_air_remove_odor", "aux_heat", "follow_body_sense"),
        },
        "selects": {
            "add": (
                SelectField(
                    key="ptc_default_rule",
                    options={
                        "auto_mode_one": {"ptc_default_rule": 0},
                        "auto_mode_two": {"ptc_default_rule": 1},
                    },
                ),
                SelectField(
                    key="wind_swing_ud_angle",
                    options={
                        "off": {
                            "wind_swing_ud_angle": 0,
                            "wind_swing_ud": "off",
                            "wind_swing_ud_left": "off",
                            "wind_swing_ud_right": "off",
                        },
                        "on": {
                            "wind_swing_ud_angle": 0,
                            "wind_swing_ud": "on",
                            "wind_swing_ud_left": "on",
                            "wind_swing_ud_right": "on",
                        },
                        "top": {
                            "wind_swing_ud_angle": 1,
                            "left_ud_wind_angle": 1,
                            "wind_swing_ud": "off",
                            "wind_swing_ud_left": "off",
                            "wind_swing_ud_right": "off",
                        },
                        "upper": {
                            "wind_swing_ud_angle": 25,
                            "left_ud_wind_angle": 25,
                            "wind_swing_ud": "off",
                            "wind_swing_ud_left": "off",
                            "wind_swing_ud_right": "off",
                        },
                        "middle": {
                            "wind_swing_ud_angle": 50,
                            "left_ud_wind_angle": 50,
                            "wind_swing_ud": "off",
                            "wind_swing_ud_left": "off",
                            "wind_swing_ud_right": "off",
                        },
                        "lower": {
                            "wind_swing_ud_angle": 75,
                            "left_ud_wind_angle": 75,
                            "wind_swing_ud": "off",
                            "wind_swing_ud_left": "off",
                            "wind_swing_ud_right": "off",
                        },
                        "bottom": {
                            "wind_swing_ud_angle": 100,
                            "left_ud_wind_angle": 100,
                            "wind_swing_ud": "off",
                            "wind_swing_ud_left": "off",
                            "wind_swing_ud_right": "off",
                        },
                    },
                ),
                SelectField(
                    key="wind_swing_lr_angle",
                    options={
                        "off": {
                            "wind_swing_lr_angle": 0,
                            "wind_swing_lr": "off",
                            "wind_swing_lr_left": "off",
                            "wind_swing_lr_right": "off",
                            "wind_swing_lr_under": "off",
                        },
                        "on": {
                            "wind_swing_lr_angle": 0,
                            "wind_swing_lr": "on",
                            "wind_swing_lr_left": "on",
                            "wind_swing_lr_right": "on",
                            "wind_swing_lr_under": "on",
                        },
                        "leftmost": {
                            "wind_swing_lr_angle": 1,
                            "left_lr_wind_angle": 1,
                            "wind_swing_lr": "off",
                        },
                        "left": {
                            "wind_swing_lr_angle": 25,
                            "left_lr_wind_angle": 25,
                            "wind_swing_lr": "off",
                        },
                        "middle": {
                            "wind_swing_lr_angle": 50,
                            "left_lr_wind_angle": 50,
                            "wind_swing_lr": "off",
                        },
                        "right": {
                            "wind_swing_lr_angle": 75,
                            "left_lr_wind_angle": 75,
                            "wind_swing_lr": "off",
                        },
                        "rightmost": {
                            "wind_swing_lr_angle": 100,
                            "left_lr_wind_angle": 100,
                            "wind_swing_lr": "off",
                        },
                    },
                ),
            ),
        },
        "climates": {
            "add": (
                ClimateField(
                    key="thermostat",
                    power="power",
                    hvac_modes={
                        "off": {"power": "off"},
                        "heat": {"power": "on", "mode": "heat"},
                        "cool": {"power": "on", "mode": "cool"},
                        "auto": {"power": "on", "mode": "auto"},
                        "dry": {"power": "on", "mode": "dry"},
                        "fan_only": {"power": "on", "mode": "fan"},
                    },
                    preset_modes={
                        "none": {
                            "eco": "off",
                            "comfort_power_save": "off",
                            "strong_wind": "off",
                            "natural_wind": "off",
                        },
                        "eco": {"eco": "on"},
                        "comfort": {"comfort_power_save": "on"},
                        "boost": {"strong_wind": "on"},
                        "nature": {"natural_wind": "on"},
                    },
                    swing_modes={
                        "off": {
                            "wind_swing_ud_angle": 0,
                            "wind_swing_ud": "off",
                            "wind_swing_ud_left": "off",
                            "wind_swing_ud_right": "off",
                            "wind_swing_lr_angle": 0,
                            "wind_swing_lr": "off",
                            "wind_swing_lr_left": "off",
                            "wind_swing_lr_right": "off",
                            "wind_swing_lr_under": "off",
                        },
                        "both": {
                            "wind_swing_ud_angle": 0,
                            "wind_swing_ud": "on",
                            "wind_swing_ud_left": "on",
                            "wind_swing_ud_right": "on",
                            "wind_swing_lr_angle": 0,
                            "wind_swing_lr": "on",
                            "wind_swing_lr_left": "on",
                            "wind_swing_lr_right": "on",
                            "wind_swing_lr_under": "on",
                        },
                        "horizontal": {
                            "wind_swing_ud_angle": 0,
                            "wind_swing_ud": "off",
                            "wind_swing_ud_left": "off",
                            "wind_swing_ud_right": "off",
                            "wind_swing_lr_angle": 0,
                            "wind_swing_lr": "on",
                            "wind_swing_lr_left": "on",
                            "wind_swing_lr_right": "on",
                            "wind_swing_lr_under": "on",
                        },
                        "vertical": {
                            "wind_swing_ud_angle": 0,
                            "wind_swing_ud": "on",
                            "wind_swing_ud_left": "on",
                            "wind_swing_ud_right": "on",
                            "wind_swing_lr_angle": 0,
                            "wind_swing_lr": "off",
                            "wind_swing_lr_left": "off",
                            "wind_swing_lr_right": "off",
                            "wind_swing_lr_under": "off",
                        },
                    },
                    fan_modes={
                        "silent": {"wind_speed": 20},
                        "low": {"wind_speed": 40},
                        "medium": {"wind_speed": 60},
                        "high": {"wind_speed": 80},
                        "full": {"wind_speed": 100},
                        "auto": {"wind_speed": 102},
                    },
                    target_temperature="temperature",
                    current_temperature="indoor_temperature",
                    pre_mode="mode",
                    aux_heat="ptc",
                    min_temp=16,
                    max_temp=30,
                    precision=0.5,
                ),
            ),
        },
        "fans": {
            "remove": ("fan",),
        },
    },
    "22396961": _MODELS_22396961,
    "22396963": _MODELS_22396961,
    "22396965": _MODELS_22396961,
    "22396969": _MODELS_22396961,
    "22396973": _MODELS_22396961,
    "22397057": _MODELS_22396961,
    "22397059": _MODELS_22396961,
    "22397061": _MODELS_22396961,
    "22397063": _MODELS_22396961,
    "22397065": _MODELS_22396961,
    "22397067": _MODELS_22396961,
    "22397091": {
        "queries": (
            {},
            {"query_type": "indoor_temperature"},
            {"query_type": "indoor_humidity"},
            {"query_type": "run_status"},
        ),
        "calculate": (
            Calculation(
                output="total_elec_value",
                inputs=("total_elec",),
                compute=lambda v: float(v["total_elec"]) / 1000,
            ),
        ),
        "sensors": {
            "add": (
                SensorField(
                    key="indoor_temperature",
                    device_class="temperature",
                    unit="°C",
                    state_class="measurement",
                    translation_key="cur_temperature",
                ),
                SensorField(
                    key="total_elec_value",
                    device_class="energy",
                    unit="kWh",
                    state_class="total_increasing",
                ),
                SensorField(
                    key="wind_speed_real",
                    device_class="wind_speed",
                    unit="%",
                    state_class="measurement",
                ),
            ),
            "remove": ("real_time_power_value",),
        },
        "switches": {
            "add": (
                SwitchField(
                    key="fengguan_remove_odor",
                    device_class="switch",
                    rationale=("on", "off"),
                ),
                SwitchField(key="power", device_class="switch"),
                SwitchField(key="prevent_super_cool", device_class="switch"),
                SwitchField(
                    key="ptc", device_class="switch", translation_key="aux_heat"
                ),
                SwitchField(
                    key="prepare_food", device_class="switch", rationale=(0, 1)
                ),
                SwitchField(key="quick_fry", device_class="switch", rationale=(0, 1)),
            ),
            "remove": (
                "fresh_air_remove_odor",
                "dry",
                "prevent_straight_wind",
                "aux_heat",
            ),
        },
        "numbers": {
            "add": (
                NumberField(
                    key="quick_prepare_food_angle", min=0, max=100, step=1, unit="%"
                ),
            ),
        },
        "climates": {
            "add": (
                ClimateField(
                    key="thermostat",
                    translation_key="colmo_turing_central_ac_climate",
                    power="power",
                    hvac_modes={
                        "off": {"power": "off"},
                        "heat": {"power": "on", "mode": "heat"},
                        "cool": {"power": "on", "mode": "cool"},
                        "fan_only": {"power": "on", "mode": "fan"},
                        "dry": {"power": "on", "mode": "dryauto"},
                        "auto": {"power": "on", "mode": "dryconstant"},
                    },
                    preset_modes={
                        "none": {"energy_save": "off"},
                        "sleep": {"energy_save": "on"},
                    },
                    fan_modes={
                        "silent": {"wind_speed": 20},
                        "low": {"wind_speed": 40},
                        "medium": {"wind_speed": 60},
                        "high": {"wind_speed": 80},
                        "full": {"wind_speed": 100},
                        "auto": {"wind_speed": 102},
                    },
                    target_temperature=("temperature", "small_temperature"),
                    current_temperature="indoor_temperature",
                    target_humidity="dehumidity",
                    current_humidity="indoor_humidity",
                    pre_mode="mode",
                    aux_heat="ptc",
                    min_temp=16,
                    max_temp=30,
                    min_humidity=45,
                    max_humidity=65,
                    precision=0.5,
                ),
            ),
        },
        "fans": {
            "remove": ("fan",),
        },
    },
    "23096653": {
        "queries": (
            {},
            {"query_type": "run_status"},
            {"query_type": "indoor_humidity"},
            {"query_type": "indoor_temperature"},
        ),
        "calculate": (
            Calculation(
                output="total_elec_value",
                inputs=("total_elec",),
                compute=lambda v: float(v["total_elec"]) / 1000,
            ),
        ),
        "sensors": {
            "add": (
                SensorField(
                    key="indoor_temperature",
                    device_class="temperature",
                    unit="°C",
                    state_class="measurement",
                    translation_key="cur_temperature",
                ),
                SensorField(
                    key="total_elec_value",
                    device_class="energy",
                    unit="kWh",
                    state_class="total_increasing",
                ),
            ),
            "remove": ("indoor_humidity", "real_time_power_value"),
        },
        "switches": {
            "add": (
                SwitchField(
                    key="fengguan_remove_odor",
                    device_class="switch",
                    rationale=("on", "off"),
                    translation_key="disinfect",
                ),
                SwitchField(key="power", device_class="switch"),
                SwitchField(
                    key="ptc", device_class="switch", translation_key="aux_heat"
                ),
            ),
            "remove": (
                "fresh_air_remove_odor",
                "dry",
                "prevent_straight_wind",
                "aux_heat",
            ),
        },
        "climates": {
            "add": (
                ClimateField(
                    key="thermostat",
                    power="power",
                    hvac_modes={
                        "off": {"power": "off"},
                        "heat": {"power": "on", "mode": "heat"},
                        "cool": {"power": "on", "mode": "cool"},
                        "auto": {"power": "on", "mode": "auto"},
                        "dry": {"power": "on", "mode": "dry"},
                        "fan_only": {"power": "on", "mode": "fan"},
                    },
                    preset_modes={
                        "none": {
                            "eco": "off",
                            "cool_power_saving": 0,
                            "strong_wind": "off",
                        },
                        "eco": {"eco": "on", "cool_power_saving": 1},
                        "boost": {"strong_wind": "on"},
                    },
                    fan_modes={
                        "silent": {"wind_speed": 20},
                        "low": {"wind_speed": 40},
                        "medium": {"wind_speed": 60},
                        "high": {"wind_speed": 80},
                        "full": {"wind_speed": 100},
                        "auto": {"wind_speed": 102},
                    },
                    target_temperature=("temperature", "small_temperature"),
                    current_temperature="indoor_temperature",
                    pre_mode="mode",
                    aux_heat="ptc",
                    min_temp=17,
                    max_temp=30,
                    precision=0.5,
                ),
            ),
        },
        "fans": {
            "remove": ("fan",),
        },
    },
    "23096633": {
        "queries": (
            {},
            {"query_type": "run_status"},
            {"query_type": "indoor_humidity"},
            {"query_type": "indoor_temperature"},
        ),
        "calculate": (
            Calculation(
                output="total_elec_value",
                inputs=("total_elec",),
                compute=lambda v: float(v["total_elec"]) / 1000,
            ),
        ),
        "sensors": {
            "add": (
                SensorField(
                    key="total_elec_value",
                    device_class="energy",
                    unit="kWh",
                    state_class="total_increasing",
                ),
            ),
            "remove": ("real_time_power_value",),
        },
        "switches": {
            "add": (
                SwitchField(key="power", device_class="switch"),
                SwitchField(
                    key="ptc", device_class="switch", translation_key="aux_heat"
                ),
            ),
            "remove": (
                "fresh_air_remove_odor",
                "dry",
                "prevent_straight_wind",
                "aux_heat",
            ),
        },
        "selects": {
            "add": (
                SelectField(
                    key="new_wind_model_intake_enable",
                    options={
                        "off": {"new_wind_model_intake_switch": "off"},
                        "low": {
                            "new_wind_model_intake_switch": "on",
                            "new_wind_model_intake_wind": "40",
                        },
                        "medium": {
                            "new_wind_model_intake_switch": "on",
                            "new_wind_model_intake_wind": "60",
                        },
                        "high": {
                            "new_wind_model_intake_switch": "on",
                            "new_wind_model_intake_wind": "80",
                        },
                        "full": {
                            "new_wind_model_intake_switch": "on",
                            "new_wind_model_intake_wind": "100",
                        },
                    },
                ),
                SelectField(
                    key="new_wind_model_exhaust_enable",
                    options={
                        "off": {"new_wind_model_exhaust_switch": "off"},
                        "silent": {
                            "new_wind_model_exhaust_switch": "on",
                            "new_wind_model_exhaust_wind": "20",
                        },
                        "high": {
                            "new_wind_model_exhaust_switch": "on",
                            "new_wind_model_exhaust_wind": "80",
                        },
                        "full": {
                            "new_wind_model_exhaust_switch": "on",
                            "new_wind_model_exhaust_wind": "100",
                        },
                    },
                ),
            ),
        },
        "climates": {
            "add": (
                ClimateField(
                    key="thermostat",
                    power="power",
                    hvac_modes={
                        "off": {"power": "off"},
                        "heat": {"power": "on", "mode": "heat"},
                        "cool": {"power": "on", "mode": "cool"},
                        "auto": {"power": "on", "mode": "auto"},
                        "dry": {"power": "on", "mode": "dry"},
                        "fan_only": {"power": "on", "mode": "fan"},
                    },
                    preset_modes={
                        "none": {
                            "eco": "off",
                            "cool_power_saving": 0,
                            "strong_wind": "off",
                        },
                        "eco": {"eco": "on", "cool_power_saving": 1},
                        "boost": {"strong_wind": "on"},
                    },
                    fan_modes={
                        "silent": {"wind_speed": 20},
                        "low": {"wind_speed": 40},
                        "medium": {"wind_speed": 60},
                        "high": {"wind_speed": 80},
                        "full": {"wind_speed": 100},
                        "auto": {"wind_speed": 102},
                    },
                    target_temperature=("temperature", "small_temperature"),
                    current_temperature="indoor_temperature",
                    pre_mode="mode",
                    aux_heat="ptc",
                    min_temp=17,
                    max_temp=30,
                    precision=0.5,
                ),
            ),
        },
        "fans": {
            "remove": ("fan",),
        },
    },
    "26096947": {
        "queries": ({}, {"query_type": "run_status"}),
        "calculate": (),
        "sensors": {
            "add": (
                SensorField(
                    key="fresh_filter_time", device_class="percentage", unit="%"
                ),
                SensorField(key="new_wind_humidity", device_class="humidity", unit="%"),
                SensorField(
                    key="new_wind_outdoor_temperature",
                    device_class="temperature",
                    unit="°C",
                ),
            ),
            "remove": (
                "mode",
                "indoor_temperature",
                "indoor_humidity",
                "real_time_power_value",
            ),
        },
        "switches": {
            "add": (
                SwitchField(key="new_wind_machine", device_class="switch"),
                SwitchField(
                    key="anion_status", device_class="switch", rationale=(0, 1)
                ),
            ),
            "remove": (
                "fresh_air_remove_odor",
                "dry",
                "prevent_straight_wind",
                "aux_heat",
                "follow_body_sense",
            ),
        },
        "selects": {
            "add": (
                SelectField(
                    key="fresh_air_mode_select",
                    device_class="enum",
                    options={
                        "normal": {"fresh_air_mode": 1},
                        "smart": {"fresh_air_mode": 4},
                        "manual_recirculation": {"fresh_air_mode": 5},
                        "auto_recirculation": {"fresh_air_mode": 6},
                        "supply_air_gentle": {"fresh_air_mode": 2, "wind_strength": 0},
                        "supply_air_fast": {"fresh_air_mode": 2, "wind_strength": 1},
                        "exhaust_air_gentle": {"fresh_air_mode": 3, "wind_strength": 0},
                        "exhaust_air_fast": {"fresh_air_mode": 3, "wind_strength": 1},
                    },
                ),
            ),
        },
        "numbers": {
            "add": (
                NumberField(
                    key="fresh_air_fan_speed", unit="%", min=1, max=100, step=1
                ),
            ),
        },
        "climates": {
            "remove": ("thermostat",),
        },
        "fans": {
            "remove": ("fan",),
        },
    },
    "22012369": _MODELS_22012369,
    "22270043": _MODELS_22012369,
    "22251077": {
        "queries": (
            {},
            {"query_type": "no_wind_sense"},
            {"query_type": "prevent_super_cool"},
            {"query_type": "wind_swing_ud_angle"},
            {"query_type": "wind_swing_lr_angle"},
        ),
        "centralized": ("buzzer",),
        "calculate": (),
        "sensors": {
            "add": (
                SensorField(
                    key="outdoor_temperature",
                    device_class="temperature",
                    unit="°C",
                    state_class="measurement",
                ),
            ),
            "remove": ("indoor_humidity", "real_time_power_value"),
        },
        "switches": {
            "add": (
                SwitchField(
                    key="buzzer",
                    device_class="switch",
                    default_value="on",
                    translation_key="voice",
                ),
                SwitchField(
                    key="screen_display",
                    device_class="switch",
                    translation_key="screen_close",
                    state_attribute="screen_display_now",
                    rationale=(0, 100),
                ),
                SwitchField(key="prevent_super_cool", device_class="switch"),
                SwitchField(
                    key="ptc", device_class="switch", translation_key="aux_heat"
                ),
            ),
            "remove": (
                "fresh_air_remove_odor",
                "prevent_straight_wind",
                "aux_heat",
                "follow_body_sense",
            ),
        },
        "selects": {
            "add": (
                SelectField(
                    key="wind_swing_ud_angle",
                    options={
                        "off": {"wind_swing_ud_angle": 0},
                        "top": {"wind_swing_ud_angle": 1},
                        "up": {"wind_swing_ud_angle": 25},
                        "center": {"wind_swing_ud_angle": 50},
                        "down": {"wind_swing_ud_angle": 75},
                        "bottom": {"wind_swing_ud_angle": 100},
                    },
                ),
                SelectField(
                    key="wind_swing_lr_angle",
                    options={
                        "off": {"wind_swing_lr_angle": 0},
                        "far_left": {"wind_swing_lr_angle": 1},
                        "left": {"wind_swing_lr_angle": 25},
                        "center": {"wind_swing_lr_angle": 50},
                        "right": {"wind_swing_lr_angle": 75},
                        "far_right": {"wind_swing_lr_angle": 100},
                    },
                ),
                SelectField(
                    key="no_wind_sense",
                    options={
                        "off": {"no_wind_sense": 0},
                        "upper_and_lower": {"no_wind_sense": 1},
                        "upper": {"no_wind_sense": 2},
                        "lower": {"no_wind_sense": 3},
                    },
                ),
            ),
        },
        "climates": {
            "add": (
                ClimateField(
                    key="thermostat",
                    power="power",
                    hvac_modes={
                        "off": {"power": "off"},
                        "heat": {"power": "on", "mode": "heat"},
                        "cool": {"power": "on", "mode": "cool"},
                        "auto": {"power": "on", "mode": "auto"},
                        "dry": {"power": "on", "mode": "dry"},
                        "fan_only": {"power": "on", "mode": "fan"},
                    },
                    preset_modes={"none": {"eco": "off"}, "eco": {"eco": "on"}},
                    swing_modes={
                        "off": {
                            "wind_swing_lr": "off",
                            "wind_swing_lr_under": "off",
                            "wind_swing_ud": "off",
                        },
                        "both": {
                            "wind_swing_lr": "on",
                            "wind_swing_lr_under": "on",
                            "wind_swing_ud": "on",
                        },
                        "horizontal_upper_only": {
                            "wind_swing_lr": "on",
                            "wind_swing_lr_under": "off",
                            "wind_swing_ud": "off",
                        },
                        "horizontal_under_only": {
                            "wind_swing_lr": "off",
                            "wind_swing_lr_under": "on",
                            "wind_swing_ud": "off",
                        },
                        "horizontal_upper_under": {
                            "wind_swing_lr": "on",
                            "wind_swing_lr_under": "on",
                            "wind_swing_ud": "off",
                        },
                        "horizontal_upper_vertical": {
                            "wind_swing_lr": "on",
                            "wind_swing_lr_under": "off",
                            "wind_swing_ud": "on",
                        },
                        "horizontal_under_vertical": {
                            "wind_swing_lr": "off",
                            "wind_swing_lr_under": "on",
                            "wind_swing_ud": "on",
                        },
                        "vertical_only": {
                            "wind_swing_lr": "off",
                            "wind_swing_lr_under": "off",
                            "wind_swing_ud": "on",
                        },
                    },
                    fan_modes={
                        "silent": {"wind_speed": 20},
                        "low": {"wind_speed": 40},
                        "medium": {"wind_speed": 60},
                        "high": {"wind_speed": 80},
                        "full": {"wind_speed": 100},
                        "auto": {"wind_speed": 102},
                    },
                    target_temperature=("temperature", "small_temperature"),
                    current_temperature="indoor_temperature",
                    pre_mode="mode",
                    aux_heat="ptc",
                    min_temp=17,
                    max_temp=30,
                    precision=0.5,
                ),
            ),
        },
        "fans": {
            "remove": ("fan",),
        },
    },
    "subtype:8": {
        "switches": {
            "add": (
                SwitchField(
                    key="screen_display",
                    device_class="switch",
                    translation_key="display_on_off",
                    state_attribute="screen_display_now",
                ),
            ),
        },
    },
}
