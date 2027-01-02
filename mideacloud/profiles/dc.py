# Copyright 2021 George Zhao and contributors
# SPDX-License-Identifier: MIT

"""Default profile of the 0xDC appliance."""

from mideacloud.profiles.model import (
    BinarySensorField,
    DeviceProfile,
    SelectField,
    SensorField,
    SwitchField,
)

DC_PROFILE = DeviceProfile(
    sensors=(
        SensorField(key="running_status", device_class="enum"),
        SensorField(
            key="appointment_time",
            device_class="duration",
            unit="min",
            state_class="measurement",
        ),
        SensorField(
            key="remain_time",
            device_class="duration",
            unit="min",
            state_class="measurement",
        ),
        SensorField(key="progress", device_class="enum"),
        SensorField(key="error_code", device_class="enum"),
        SensorField(
            key="dry_time",
            device_class="duration",
            unit="min",
            state_class="measurement",
        ),
    ),
    binary_sensors=(
        BinarySensorField(
            key="door_warn", device_class="opening", translation_key="door_opened"
        ),
    ),
    switches=(
        SwitchField(key="power", device_class="switch"),
        SwitchField(key="control_status", rationale=("pause", "start")),
        SwitchField(key="ai_switch", device_class="switch", rationale=(0, 1)),
        SwitchField(key="light", device_class="switch", rationale=(0, 1)),
        SwitchField(key="sterilize", device_class="switch", rationale=(0, 1)),
        SwitchField(
            key="prevent_wrinkle_switch", device_class="switch", rationale=(0, 1)
        ),
    ),
    selects=(
        SelectField(
            key="program",
            options={
                "baby_clothes": {"program": "baby_clothes"},
                "bed_clothes": {"program": "bed_clothes"},
                "cotton": {"program": "cotton"},
                "dehumidification": {"program": "dehumidification"},
                "down_jacket": {"program": "down_jacket"},
                "fiber": {"program": "fiber"},
                "fresh_air": {"program": "fresh_air"},
                "jean": {"program": "jean"},
                "mixed_wash": {"program": "mixed_wash"},
                "outdoor": {"program": "outdoor"},
                "quick_dry_20": {"program": "quick_dry_20"},
                "shirt": {"program": "shirt"},
                "sport_clothes": {"program": "sport_clothes"},
                "towel": {"program": "towel"},
                "underwear": {"program": "underwear"},
                "warm_clothes": {"program": "warm_clothes"},
            },
        ),
        SelectField(
            key="intensity",
            options={
                "off": {"intensity": "1"},
                "10": {"intensity": "2"},
                "20": {"intensity": "3"},
                "30": {"intensity": "4"},
                "40": {"intensity": "5"},
            },
        ),
        SelectField(
            key="forget_no_worry_time",
            options={
                "off": {"forget_no_worry_time": "off"},
                "2": {"forget_no_worry_time": 2},
                "4": {"forget_no_worry_time": 4},
                "6": {"forget_no_worry_time": 6},
                "8": {"forget_no_worry_time": 8},
            },
        ),
    ),
)
