# Copyright 2021 George Zhao and contributors
# SPDX-License-Identifier: MIT

"""Default profile of the 0xAC appliance."""

from mideacloud.profiles.model import (
    Calculation,
    ClimateField,
    DeviceProfile,
    FanField,
    SensorField,
    SpeedRange,
    SwitchField,
)

AC_PROFILE = DeviceProfile(
    queries=(
        {},
        {"query_type": "run_status"},
        {"query_type": "indoor_humidity"},
        {"query_type": "indoor_temperature"},
        {"query_type": "group_data_four"},
    ),
    calculate=(
        Calculation(
            output="real_time_power_value",
            inputs=("real_time_power",),
            compute=lambda v: float(v["real_time_power"]) / 10,
        ),
    ),
    sensors=(
        SensorField(key="mode", device_class="enum"),
        SensorField(
            key="indoor_temperature",
            device_class="temperature",
            unit="°C",
            state_class="measurement",
        ),
        SensorField(
            key="indoor_humidity",
            device_class="humidity",
            unit="%",
            state_class="measurement",
        ),
        SensorField(
            key="real_time_power_value",
            device_class="power",
            unit="W",
            state_class="measurement",
            translation_key="real_time_power",
        ),
    ),
    switches=(
        SwitchField(
            key="fresh_air_remove_odor", device_class="switch", rationale=(0, 1)
        ),
        SwitchField(key="dry", device_class="switch"),
        SwitchField(
            key="prevent_straight_wind", device_class="switch", rationale=(0, 1)
        ),
        SwitchField(key="aux_heat", device_class="switch"),
        SwitchField(
            key="follow_body_sense",
            device_class="switch",
            command={"follow_body_sense_enable": 1},
            rationale=("off", "on"),
        ),
    ),
    climates=(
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
    fans=(
        FanField(
            key="fan",
            power="new_wind_machine",
            speeds=SpeedRange(attribute="fresh_air_fan_speed", low=1, high=100),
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
)
