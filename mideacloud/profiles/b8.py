# Copyright 2021 George Zhao and contributors
# SPDX-License-Identifier: MIT

"""Default profile of the 0xB8 appliance."""

from mideacloud.profiles.model import (
    BinarySensorField,
    ButtonField,
    DeviceProfile,
    NumberField,
    SelectField,
    SensorField,
    SwitchField,
    VacuumField,
)

B8_PROFILE = DeviceProfile(
    queries=({}, {"query_type": "disturb"}, {"query_type": "parts"}),
    sensors=(
        SensorField(key="mop", device_class="enum"),
        SensorField(key="sub_work_status", device_class="enum"),
        SensorField(key="move_direction", device_class="enum"),
        SensorField(key="dust_count", device_class="enum"),
        SensorField(
            key="area", device_class="area", unit="m²", state_class="measurement"
        ),
        SensorField(key="switch_status", device_class="enum"),
        SensorField(key="water_station_status", device_class="enum"),
        SensorField(
            key="work_time",
            device_class="duration",
            unit="min",
            state_class="measurement",
        ),
        SensorField(
            key="battery_percent",
            device_class="battery",
            unit="%",
            state_class="measurement",
        ),
        SensorField(key="planner_status", device_class="enum"),
        SensorField(
            key="sweep_then_mop_mode_progress", unit="%", state_class="measurement"
        ),
        SensorField(key="error_desc", device_class="enum"),
        SensorField(key="sweep_mop_mode", device_class="enum"),
        SensorField(key="work_status", device_class="enum"),
    ),
    binary_sensors=(
        BinarySensorField(
            key="set_status", device_class="running", translation_key="disturb"
        ),
        BinarySensorField(key="have_reserve_task", device_class="running"),
    ),
    switches=(
        SwitchField(
            key="carpet_switch",
            device_class="switch",
            rationale=(0, 1),
            command={"work_status": "switch"},
        ),
    ),
    selects=(
        SelectField(
            key="set_status",
            command={"work_status": "disturb"},
            options={
                "on": {
                    "disturb_switch": "on",
                    "disturb_start_time": "00:00",
                    "disturb_end_time": "00:00",
                },
                "off": {"disturb_switch": "off"},
            },
            translation_key="disturb",
        ),
        SelectField(
            key="speed",
            command={"work_status": "switch"},
            options={"low": {"speed": "low"}, "high": {"speed": "high"}},
        ),
        SelectField(
            key="fan_setting",
            command={"work_status": "switch"},
            include_current=("fan_level", "water_level"),
            options={
                "off": {"fan_level": "off"},
                "soft": {"fan_level": "soft"},
                "low": {"fan_level": "low"},
                "normal": {"fan_level": "normal"},
                "high": {"fan_level": "high"},
                "super": {"fan_level": "super"},
            },
        ),
        SelectField(
            key="water_level",
            command={"work_status": "switch"},
            include_current=("fan_level", "water_level"),
            options={
                "dry": {"water_level": "off"},
                "low": {"water_level": "low"},
                "normal": {"water_level": "normal"},
                "high": {"water_level": "high"},
            },
        ),
        SelectField(
            key="sweep_mop_mode",
            options={
                "sweep_and_mop": {"sweep_mop_mode": "sweep_and_mop"},
                "sweep": {"sweep_mop_mode": "sweep"},
                "mop": {"sweep_mop_mode": "mop"},
                "sweep_then_mop": {"sweep_mop_mode": "sweep_then_mop"},
            },
        ),
        SelectField(
            key="work_mode",
            command={"work_status": "work"},
            options={
                "sweep_and_mop": {"work_mode": "sweep_and_mop"},
                "sweep": {"work_mode": "sweep"},
                "mop": {"work_mode": "mop"},
                "sweep_then_mop": {"work_mode": "sweep_then_mop"},
                "error": {"work_mode": "error"},
                "random": {"work_mode": "random"},
                "arc": {"work_mode": "arc"},
                "edge": {"work_mode": "edge"},
                "emphases": {"work_mode": "emphases"},
                "screw": {"work_mode": "screw"},
                "bed": {"work_mode": "bed"},
                "wide_screw": {"work_mode": "wide_screw"},
                "auto": {"work_mode": "auto"},
                "area": {"work_mode": "area"},
                "zone_index": {"work_mode": "zone_index"},
                "zone_rect": {"work_mode": "zone_rect"},
                "path": {"work_mode": "path"},
            },
        ),
        SelectField(
            key="work_status",
            options={
                "charge": {"work_status": "charge"},
                "charge_pause": {"work_status": "charge_pause"},
                "charge_continue": {"work_status": "charge_continue"},
                "auto_clean": {"work_status": "auto_clean"},
                "auto_clean_pause": {"work_status": "auto_clean_pause"},
                "auto_clean_continue": {"work_status": "auto_clean_continue"},
                "pause": {"work_status": "pause"},
                "stop": {"work_status": "stop"},
                "work": {"work_status": "work"},
                "video_cruise_start": {"work_status": "video_cruise_start"},
                "video_cruise_pause": {"work_status": "video_cruise_pause"},
                "mop_clean": {
                    "mop_clean_setting.mode_type": "common",
                    "mop_clean_setting.clean_level": "normal",
                },
                "dry_mop_on": {"work_status": "dry_mop", "switch": "on"},
                "dry_mop_off": {"work_status": "dry_mop", "switch": "off"},
            },
        ),
        SelectField(
            key="water_tank_setting",
            options={
                "low": {"level": "low"},
                "normal": {"level": "normal"},
                "high": {"level": "high"},
            },
        ),
    ),
    numbers=(
        NumberField(
            key="voice_level",
            min=1,
            max=100,
            step=1,
            command={"work_status": "voice", "voice_level": "{value}"},
        ),
    ),
    buttons=(ButtonField(key="find", command={"query_type": "find"}),),
    vacuums=(
        VacuumField(
            key="vacuum",
            control="work_status",
            fan_speed_command={"work_status": "switch"},
            fan_speeds={
                "soft": {"fan_level": "soft"},
                "normal": {"fan_level": "normal"},
                "high": {"fan_level": "high"},
                "super": {"fan_level": "super"},
            },
        ),
    ),
)
