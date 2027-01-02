# Copyright 2021 George Zhao and contributors
# SPDX-License-Identifier: MIT

"""Default profile of the 0xCC appliance."""

from mideacloud.profiles.model import (
    ClimateField,
    DeviceProfile,
    SelectField,
    SensorField,
    SwitchField,
)

CC_PROFILE = DeviceProfile(
    sensors=(
        SensorField(key="mode", device_class="enum", attribute="mode.current"),
        SensorField(
            key="room_temperature",
            device_class="temperature",
            unit="°C",
            state_class="measurement",
            attribute="temperature.room",
        ),
        SensorField(
            key="outside_temperature",
            device_class="temperature",
            unit="°C",
            state_class="measurement",
            attribute="temperature.outside",
        ),
        SensorField(
            key="co2_value",
            device_class="carbon_dioxide",
            unit="ppm",
            state_class="measurement",
            attribute="co2.value",
        ),
        SensorField(
            key="hcho_value",
            device_class="volatile_organic_compounds",
            unit="μg/m³",
            state_class="measurement",
            attribute="hcho.value",
        ),
        SensorField(
            key="pm25_value",
            device_class="pm25",
            unit="μg/m³",
            state_class="measurement",
            attribute="pm2_5.value",
        ),
        SensorField(
            key="wind_speed_level", device_class="enum", attribute="wind_speed.level"
        ),
        SensorField(
            key="timer_on_timeout",
            device_class="duration",
            unit="min",
            state_class="measurement",
            attribute="timer.on.timeout",
        ),
        SensorField(
            key="timer_off_timeout",
            device_class="duration",
            unit="min",
            state_class="measurement",
            attribute="timer.off.timeout",
        ),
        SensorField(
            key="selfclean_time_left",
            device_class="duration",
            unit="min",
            state_class="measurement",
            attribute="selfclean.time_left",
        ),
        SensorField(
            key="backup_time",
            device_class="duration",
            unit="min",
            state_class="measurement",
            attribute="backup.time",
        ),
        SensorField(
            key="cur_fault_code", device_class="enum", attribute="cur_fault.code"
        ),
    ),
    switches=(
        SwitchField(key="eco", device_class="switch", attribute="eco.status"),
        SwitchField(key="strong", device_class="switch", attribute="strong.status"),
        SwitchField(
            key="selfclean", device_class="switch", attribute="selfclean.status"
        ),
        SwitchField(key="diagnose", device_class="switch", attribute="diagnose.status"),
        SwitchField(
            key="idu_silent", device_class="switch", attribute="idu_silent.status"
        ),
        SwitchField(key="idu_light", device_class="switch", attribute="idu_light"),
        SwitchField(
            key="idu_sleep", device_class="switch", attribute="idu_sleep.status"
        ),
        SwitchField(
            key="filter_notification",
            device_class="switch",
            attribute="filter_notification.status",
        ),
    ),
    selects=(
        SelectField(
            key="mode",
            options={
                "cool": {"mode.current": "cool"},
                "dry": {"mode.current": "dry"},
                "fan": {"mode.current": "fan"},
                "heat": {"mode.current": "heat"},
            },
            attribute="mode.current",
        ),
        SelectField(
            key="ptc",
            options={
                "auto": {"ptc.status": "auto"},
                "on": {"ptc.status": "on"},
                "off": {"ptc.status": "off"},
                "separate": {"ptc.status": "separate"},
            },
            attribute="ptc.status",
        ),
        SelectField(
            key="wind_feeling_mode",
            options={
                "close": {"wind_feeling.current": "close"},
                "soft": {"wind_feeling.current": "soft"},
            },
            attribute="wind_feeling.current",
        ),
        SelectField(
            key="swing_louver",
            options={
                "1": {"swing.louver1": "1"},
                "2": {"swing.louver1": "2"},
                "3": {"swing.louver1": "3"},
                "4": {"swing.louver1": "4"},
                "5": {"swing.louver1": "5"},
            },
            attribute="swing.louver1",
        ),
        SelectField(
            key="swing_horizontal",
            options={
                "1": {"swing.louver_horizontal.level": "1"},
                "2": {"swing.louver_horizontal.level": "2"},
                "3": {"swing.louver_horizontal.level": "3"},
                "4": {"swing.louver_horizontal.level": "4"},
                "5": {"swing.louver_horizontal.level": "5"},
            },
            attribute="swing.louver_horizontal.level",
        ),
        SelectField(
            key="swing_vertical",
            options={
                "1": {"swing.louver_vertical.level": "1"},
                "2": {"swing.louver_vertical.level": "2"},
                "3": {"swing.louver_vertical.level": "3"},
                "4": {"swing.louver_vertical.level": "4"},
                "5": {"swing.louver_vertical.level": "5"},
            },
            attribute="swing.louver_vertical.level",
        ),
    ),
    climates=(
        ClimateField(
            key="thermostat",
            power="power",
            hvac_modes={
                "off": {"power": "off"},
                "heat": {"power": "on", "mode.current": "heat"},
                "cool": {"power": "on", "mode.current": "cool"},
                "dry": {"power": "on", "mode.current": "dry"},
                "fan_only": {"power": "on", "mode.current": "fan"},
            },
            preset_modes={
                "none": {
                    "eco.status": "off",
                    "strong.status": "off",
                    "sterilize.status": "off",
                    "selfclean.status": "off",
                    "humidification.value": "0",
                },
                "eco": {"eco.status": "on"},
                "boost": {"strong.status": "on"},
                "sterilize": {"sterilize.status": "on"},
                "selfclean": {"selfclean.status": "on"},
                "humidify": {"humidification.value": "1"},
            },
            swing_modes={
                "off": {
                    "swing.multiple": "false",
                    "swing.louver_horizontal.enable": "false",
                    "swing.louver_vertical.enable": "false",
                },
                "both": {"swing.multiple": "true"},
                "horizontal": {
                    "swing.multiple": "false",
                    "swing.louver_horizontal.enable": "true",
                    "swing.louver_vertical.enable": "false",
                },
                "vertical": {
                    "swing.multiple": "false",
                    "swing.louver_horizontal.enable": "false",
                    "swing.louver_vertical.enable": "true",
                },
            },
            fan_modes={
                "silent": {"wind_speed.level": 1},
                "low": {"wind_speed.level": 2},
                "medium": {"wind_speed.level": 3},
                "high": {"wind_speed.level": 4},
                "full": {"wind_speed.level": 5},
                "auto": {"wind_speed.level": 6},
            },
            target_temperature="temperature.current",
            current_temperature="temperature.room",
            pre_mode="mode",
            min_temp=17,
            max_temp=30,
            precision=0.5,
        ),
    ),
)
