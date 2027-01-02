# Copyright 2021 George Zhao and contributors
# SPDX-License-Identifier: MIT

"""Per-model ducted controller profile exceptions."""

from mideacloud.profiles.model import (
    ClimateField,
    LockField,
    ProfileExceptions,
    SelectField,
    SensorField,
    SwitchField,
)

_MODELS_000K86JB: ProfileExceptions = {
    "queries": ({}, {"query_type": "run_status"}),
    "sensors": {
        "add": (
            SensorField(key="mode", device_class="enum"),
            SensorField(
                key="room_temperature",
                device_class="temperature",
                unit="°C",
                state_class="measurement",
                attribute="indoor_temperature",
            ),
            SensorField(
                key="evaporator_entrance_temperature",
                device_class="temperature",
                unit="°C",
                state_class="measurement",
            ),
            SensorField(
                key="evaporator_exit_temperature",
                device_class="temperature",
                unit="°C",
                state_class="measurement",
            ),
        ),
        "remove": (
            "outside_temperature",
            "co2_value",
            "hcho_value",
            "pm25_value",
            "wind_speed_level",
            "timer_on_timeout",
            "timer_off_timeout",
            "selfclean_time_left",
            "backup_time",
            "cur_fault_code",
        ),
    },
    "switches": {
        "add": (
            SwitchField(key="eco", device_class="switch"),
            SwitchField(
                key="light", device_class="switch", attribute="digit_display_switch"
            ),
            SwitchField(key="sleep", device_class="switch", attribute="sleep_switch"),
            SwitchField(key="exhaust", device_class="switch"),
        ),
        "remove": (
            "strong",
            "selfclean",
            "diagnose",
            "idu_silent",
            "idu_light",
            "idu_sleep",
            "filter_notification",
        ),
    },
    "selects": {
        "add": (
            SelectField(
                key="ptc",
                options={
                    "on": {"ptc_setting": "ptc_setting_on", "eco": "off"},
                    "off": {"ptc_setting": "ptc_setting_off"},
                    "auto": {"ptc_setting": "ptc_setting_auto"},
                },
                status_attribute="ptc_setting",
            ),
            SelectField(
                key="ud_swing_angle",
                options={
                    "swing_ud_no_site": {"wind_swing_ud_site": "swing_ud_no_site"},
                    "swing_ud_site_1": {"wind_swing_ud_site": "swing_ud_site_1"},
                    "swing_ud_site_2": {"wind_swing_ud_site": "swing_ud_site_2"},
                    "swing_ud_site_3": {"wind_swing_ud_site": "swing_ud_site_3"},
                    "swing_ud_site_4": {"wind_swing_ud_site": "swing_ud_site_4"},
                    "swing_ud_site_5": {"wind_swing_ud_site": "swing_ud_site_5"},
                    "swing_ud_site_6": {"wind_swing_ud_site": "swing_ud_site_6"},
                },
                attribute="wind_swing_ud_site",
            ),
            SelectField(
                key="lr_swing_angle",
                options={
                    "swing_lr_no_site": {"wind_swing_lr_site": "swing_lr_no_site"},
                    "swing_lr_site_1": {"wind_swing_lr_site": "swing_lr_site_1"},
                    "swing_lr_site_2": {"wind_swing_lr_site": "swing_lr_site_2"},
                    "swing_lr_site_3": {"wind_swing_lr_site": "swing_lr_site_3"},
                    "swing_lr_site_4": {"wind_swing_lr_site": "swing_lr_site_4"},
                    "swing_lr_site_5": {"wind_swing_lr_site": "swing_lr_site_5"},
                    "swing_lr_site_6": {"wind_swing_lr_site": "swing_lr_site_6"},
                },
                attribute="wind_swing_lr_site",
            ),
        ),
        "remove": (
            "mode",
            "wind_feeling_mode",
            "swing_louver",
            "swing_horizontal",
            "swing_vertical",
        ),
    },
    "locks": {
        "add": (
            LockField(
                key="lock",
                attribute="wirectrl_child_lock",
                rationale=("wirectrl_child_unlocked", "wirectrl_child_locked"),
                translation_key="child_lock",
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
                    "dry": {"power": "on", "mode": "dry"},
                    "fan_only": {"power": "on", "mode": "fan"},
                },
                fan_modes={
                    "power": {"wind_speed": "power"},
                    "super_high": {"wind_speed": "super_high"},
                    "high": {"wind_speed": "high"},
                    "middle": {"wind_speed": "middle"},
                    "low": {"wind_speed": "low"},
                    "micron": {"wind_speed": "micron"},
                    "sleep": {"wind_speed": "sleep"},
                    "auto": {"wind_speed": "auto"},
                },
                swing_modes={
                    "off": {"wind_swing_lr": "off", "wind_swing_ud": "off"},
                    "both": {"wind_swing_lr": "on", "wind_swing_ud": "on"},
                    "horizontal": {"wind_swing_lr": "on", "wind_swing_ud": "off"},
                    "vertical": {"wind_swing_lr": "off", "wind_swing_ud": "on"},
                },
                target_temperature=("temperature", "small_temperature"),
                current_temperature="indoor_temperature",
                pre_mode="mode",
                min_temp=17,
                max_temp=30,
                precision=0.5,
            ),
        ),
    },
}

CC_EXCEPTIONS: dict[str, ProfileExceptions] = {
    "171PNL01": {
        "sensors": {
            "add": (
                SensorField(
                    key="mode_current", device_class="enum", translation_key="mode"
                ),
                SensorField(
                    key="temperature_room",
                    device_class="temperature",
                    unit="°C",
                    state_class="measurement",
                    translation_key="room_temperature",
                ),
                SensorField(
                    key="temperature_outside",
                    device_class="temperature",
                    unit="°C",
                    state_class="measurement",
                    translation_key="outside_temperature",
                ),
                SensorField(
                    key="co2_value",
                    device_class="carbon_dioxide",
                    unit="ppm",
                    state_class="measurement",
                ),
                SensorField(key="wind_speed_level", device_class="enum"),
                SensorField(
                    key="selfclean_time_left",
                    device_class="duration",
                    unit="min",
                    state_class="measurement",
                ),
                SensorField(key="back_up_status", device_class="enum"),
                SensorField(key="cur_fault_code", device_class="enum"),
            ),
            "remove": (
                "mode",
                "room_temperature",
                "outside_temperature",
                "hcho_value",
                "pm25_value",
                "timer_on_timeout",
                "timer_off_timeout",
                "backup_time",
            ),
        },
        "switches": {
            "add": (
                SwitchField(
                    key="sterilize_status",
                    device_class="switch",
                    translation_key="sterilize",
                ),
                SwitchField(
                    key="eco_status", device_class="switch", translation_key="eco"
                ),
                SwitchField(
                    key="selfclean_status",
                    device_class="switch",
                    translation_key="selfclean",
                ),
                SwitchField(
                    key="idu_silent_status",
                    device_class="switch",
                    translation_key="idu_silent",
                ),
                SwitchField(key="idu_light", device_class="switch"),
                SwitchField(
                    key="idu_sleep_status",
                    device_class="switch",
                    translation_key="idu_sleep",
                ),
            ),
            "remove": (
                "eco",
                "strong",
                "selfclean",
                "diagnose",
                "idu_silent",
                "idu_sleep",
                "filter_notification",
            ),
        },
        "selects": {
            "add": (
                SelectField(
                    key="mode_current",
                    options={
                        "cool": {"mode_current": "cool"},
                        "dry": {"mode_current": "dry"},
                        "fan": {"mode_current": "fan"},
                        "heat": {"mode_current": "heat"},
                    },
                    translation_key="mode",
                ),
                SelectField(
                    key="ptc_status",
                    options={
                        "auto": {"ptc_status": "auto"},
                        "on": {"ptc_status": "on"},
                        "off": {"ptc_status": "off"},
                        "separate": {"ptc_status": "separate"},
                    },
                    translation_key="ptc",
                ),
                SelectField(
                    key="wind_feeling_current",
                    options={
                        "close": {"wind_feeling_current": "close"},
                        "soft": {"wind_feeling_current": "soft"},
                        "follow": {"wind_feeling_current": "follow"},
                        "avoid": {"wind_feeling_current": "avoid"},
                        "strong": {"wind_feeling_current": "strong"},
                    },
                    translation_key="wind_feeling_mode",
                ),
                SelectField(
                    key="swing_louver_horizontal_level",
                    options={
                        "1": {"swing_louver_horizontal_level": "1"},
                        "2": {"swing_louver_horizontal_level": "2"},
                        "3": {"swing_louver_horizontal_level": "3"},
                        "4": {"swing_louver_horizontal_level": "4"},
                        "5": {"swing_louver_horizontal_level": "5"},
                        "close": {"swing_louver_horizontal_level": "close"},
                        "auto": {"swing_louver_horizontal_level": "auto"},
                    },
                    translation_key="swing_horizontal",
                ),
                SelectField(
                    key="swing_louver_vertical_level",
                    options={
                        "1": {"swing_louver_vertical_level": "1"},
                        "2": {"swing_louver_vertical_level": "2"},
                        "3": {"swing_louver_vertical_level": "3"},
                        "4": {"swing_louver_vertical_level": "4"},
                        "5": {"swing_louver_vertical_level": "5"},
                        "close": {"swing_louver_vertical_level": "close"},
                        "auto": {"swing_louver_vertical_level": "auto"},
                    },
                    translation_key="swing_vertical",
                ),
            ),
            "remove": (
                "mode",
                "ptc",
                "wind_feeling_mode",
                "swing_louver",
                "swing_horizontal",
                "swing_vertical",
            ),
        },
        "climates": {
            "add": (
                ClimateField(
                    key="thermostat",
                    power="power",
                    hvac_modes={
                        "off": {"power": "off"},
                        "heat": {"power": "on", "mode_current": "heat"},
                        "cool": {"power": "on", "mode_current": "cool"},
                        "dry": {"power": "on", "mode_current": "dry"},
                        "fan_only": {"power": "on", "mode_current": "fan"},
                    },
                    preset_modes={
                        "none": {
                            "eco_status": "off",
                            "sterilize_status": "off",
                            "selfclean_status": "off",
                            "humidification_enable": "false",
                        },
                        "eco": {"eco_status": "on"},
                        "sterilize": {"sterilize_status": "on"},
                        "selfclean": {"selfclean_status": "on"},
                        "humidify": {"humidification_enable": "true"},
                    },
                    swing_modes={
                        "off": {
                            "swing_multiple": "false",
                            "swing_louver_horizontal_enable": "false",
                            "swing_louver_vertical_enable": "false",
                        },
                        "both": {"swing_multiple": "true"},
                        "horizontal": {
                            "swing_multiple": "false",
                            "swing_louver_horizontal_enable": "true",
                            "swing_louver_vertical_enable": "false",
                        },
                        "vertical": {
                            "swing_multiple": "false",
                            "swing_louver_horizontal_enable": "false",
                            "swing_louver_vertical_enable": "true",
                        },
                    },
                    fan_modes={
                        "1": {"wind_speed_level": "1"},
                        "2": {"wind_speed_level": "2"},
                        "3": {"wind_speed_level": "3"},
                        "4": {"wind_speed_level": "4"},
                        "5": {"wind_speed_level": "5"},
                        "6": {"wind_speed_level": "6"},
                        "7": {"wind_speed_level": "7"},
                        "auto": {"wind_speed_level": "auto"},
                    },
                    target_temperature="temperature_current",
                    current_temperature="temperature_room",
                    pre_mode="mode_current",
                    min_temp=17,
                    max_temp=30,
                    precision=0.5,
                ),
            ),
        },
    },
    "000K86JB": _MODELS_000K86JB,
    "793777GT": _MODELS_000K86JB,
}
