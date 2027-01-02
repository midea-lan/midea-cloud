# Copyright 2021 George Zhao and contributors
# SPDX-License-Identifier: MIT

"""Per-model clothes dryer profile exceptions."""

from mideacloud.profiles.model import (
    BinarySensorField,
    LockField,
    NumberField,
    ProfileExceptions,
    SelectField,
    SensorField,
    SwitchField,
)

DC_EXCEPTIONS: dict[str, ProfileExceptions] = {
    "38211209": {
        "sensors": {
            "add": (
                SensorField(key="keep_fresh_status", device_class="enum"),
                SensorField(key="remote_control_flag", device_class="enum"),
            ),
            "remove": ("appointment_time", "dry_time"),
        },
        "binary_sensors": {
            "add": (
                BinarySensorField(
                    key="door_warn",
                    device_class="door",
                    translation_key="door_opened",
                    rationale=(0, 1),
                ),
                BinarySensorField(
                    key="water_box", device_class="problem", rationale=(0, 1)
                ),
            ),
        },
        "switches": {
            "add": (
                SwitchField(
                    key="power", device_class="switch", include_current=("program",)
                ),
                SwitchField(
                    key="control_status",
                    rationale=("pause", "start"),
                    command={"power": "on"},
                ),
                SwitchField(
                    key="steam_switch", device_class="switch", rationale=(0, 1)
                ),
                SwitchField(
                    key="eco_dry_switch", device_class="switch", rationale=(0, 1)
                ),
                SwitchField(
                    key="bucket_clean_switch", device_class="switch", rationale=(0, 1)
                ),
                SwitchField(key="appointment", device_class="switch", rationale=(0, 1)),
                SwitchField(
                    key="remind_sound", device_class="switch", rationale=(0, 1)
                ),
                SwitchField(
                    key="damp_dry_signal", device_class="switch", rationale=(0, 1)
                ),
                SwitchField(key="dry_night", device_class="switch", rationale=(0, 1)),
                SwitchField(
                    key="remove_static_electricity",
                    device_class="switch",
                    rationale=(0, 1),
                ),
                SwitchField(
                    key="intelligent_prevent_damp",
                    device_class="switch",
                    rationale=(0, 1),
                ),
                SwitchField(key="flash_dry", device_class="switch", rationale=(0, 1)),
            ),
        },
        "selects": {
            "add": (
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
                        "bedsheet": {"program": "bedsheet"},
                        "plush": {"program": "plush"},
                        "wool": {"program": "wool"},
                        "dehumidify": {"program": "dehumidify"},
                        "cold_air_fresh_air": {"program": "cold_air_fresh_air"},
                        "hot_air_dry": {"program": "hot_air_dry"},
                        "standard": {"program": "standard"},
                        "quick_dry": {"program": "quick_dry"},
                        "low_temp_dry": {"program": "low_temp_dry"},
                        "eco_dry": {"program": "eco_dry"},
                        "quick_dry_30": {"program": "quick_dry_30"},
                        "intelligent_dry": {"program": "intelligent_dry"},
                        "steam_care": {"program": "steam_care"},
                        "big": {"program": "big"},
                        "fixed_time_dry": {"program": "fixed_time_dry"},
                        "night_dry": {"program": "night_dry"},
                        "bracket_dry": {"program": "bracket_dry"},
                        "western_trouser": {"program": "western_trouser"},
                        "smart_dry": {"program": "smart_dry"},
                        "four_piece_suit": {"program": "four_piece_suit"},
                        "steam_sterilize": {"program": "steam_sterilize"},
                        "enzyme": {"program": "enzyme"},
                        "big_60": {"program": "big_60"},
                        "steam_no_iron": {"program": "steam_no_iron"},
                        "air_wash": {"program": "air_wash"},
                        "little_fast_dry": {"program": "little_fast_dry"},
                        "small_piece_dry": {"program": "small_piece_dry"},
                        "big_dry": {"program": "big_dry"},
                        "wool_nurse": {"program": "wool_nurse"},
                        "sun_quilt": {"program": "sun_quilt"},
                        "fresh_remove_smell": {"program": "fresh_remove_smell"},
                        "bucket_self_clean": {"program": "bucket_self_clean"},
                        "silk": {"program": "silk"},
                        "sterilize": {"program": "sterilize"},
                        "heavy_duty": {"program": "heavy_duty"},
                        "towel_warmer": {"program": "towel_warmer"},
                        "air_fluff": {"program": "air_fluff"},
                        "delicates": {"program": "delicates"},
                        "time_drying_30": {"program": "time_drying_30"},
                        "time_drying_60": {"program": "time_drying_60"},
                        "time_drying_90": {"program": "time_drying_90"},
                        "dry_softnurse": {"program": "dry_softnurse"},
                        "uniforms": {"program": "uniforms"},
                        "remove_electricity": {"program": "remove_electricity"},
                    },
                ),
                SelectField(
                    key="intensity",
                    options={
                        "0": {"intensity": 0},
                        "1": {"intensity": 1},
                        "2": {"intensity": 2},
                        "3": {"intensity": 3},
                        "4": {"intensity": 4},
                        "5": {"intensity": 5},
                    },
                ),
                SelectField(
                    key="dryness_level",
                    options={
                        "0": {"dryness_level": 0},
                        "1": {"dryness_level": 1},
                        "2": {"dryness_level": 2},
                        "3": {"dryness_level": 3},
                        "4": {"dryness_level": 4},
                    },
                ),
                SelectField(
                    key="prevent_wrinkle",
                    options={
                        "0": {"prevent_wrinkle": 0},
                        "1": {"prevent_wrinkle": 1},
                        "2": {"prevent_wrinkle": 2},
                        "3": {"prevent_wrinkle": 3},
                        "4": {"prevent_wrinkle": 4},
                        "5": {"prevent_wrinkle": 5},
                        "6": {"prevent_wrinkle": 6},
                        "7": {"prevent_wrinkle": 7},
                        "8": {"prevent_wrinkle": 8},
                    },
                ),
                SelectField(
                    key="steam",
                    options={
                        "0": {"steam": 0},
                        "1": {"steam": 1},
                        "2": {"steam": 2},
                        "3": {"steam": 3},
                        "4": {"steam": 4},
                    },
                ),
                SelectField(
                    key="material",
                    options={
                        "0": {"material": 0},
                        "1": {"material": 1},
                        "2": {"material": 2},
                        "3": {"material": 3},
                        "4": {"material": 4},
                        "5": {"material": 5},
                    },
                ),
                SelectField(
                    key="temperature_level",
                    options={
                        "0": {"temperature_level": 0},
                        "1": {"temperature_level": 1},
                        "2": {"temperature_level": 2},
                        "3": {"temperature_level": 3},
                        "4": {"temperature_level": 4},
                        "5": {"temperature_level": 5},
                    },
                ),
                SelectField(
                    key="smell",
                    options={
                        "0": {"smell": 0},
                        "1": {"smell": 1},
                        "2": {"smell": 2},
                        "3": {"smell": 3},
                        "4": {"smell": 4},
                        "5": {"smell": 5},
                    },
                ),
            ),
            "remove": ("forget_no_worry_time",),
        },
        "numbers": {
            "add": (
                NumberField(key="dry_time", min=0, max=240, step=1, unit="min"),
                NumberField(
                    key="appointment_time", min=0, max=1440, step=1, unit="min"
                ),
                NumberField(key="smell_time", min=0, max=60, step=1, unit="min"),
            ),
        },
        "locks": {
            "add": (
                LockField(
                    key="baby_lock", translation_key="child_lock", rationale=(0, 1)
                ),
            ),
        },
    },
    "38210622": {
        "sensors": {
            "add": (
                SensorField(key="keep_fresh_status", device_class="enum"),
                SensorField(key="remote_control_flag", device_class="enum"),
            ),
            "remove": ("appointment_time", "dry_time"),
        },
        "binary_sensors": {
            "add": (
                BinarySensorField(
                    key="door_warn",
                    device_class="door",
                    translation_key="door_opened",
                    rationale=(0, 1),
                ),
                BinarySensorField(
                    key="water_box", device_class="problem", rationale=(0, 1)
                ),
            ),
        },
        "switches": {
            "add": (
                SwitchField(
                    key="power", device_class="switch", include_current=("program",)
                ),
                SwitchField(
                    key="control_status",
                    rationale=("pause", "start"),
                    command={"power": "on"},
                ),
                SwitchField(
                    key="steam_switch", device_class="switch", rationale=(0, 1)
                ),
                SwitchField(
                    key="eco_dry_switch", device_class="switch", rationale=(0, 1)
                ),
                SwitchField(
                    key="bucket_clean_switch", device_class="switch", rationale=(0, 1)
                ),
                SwitchField(key="appointment", device_class="switch", rationale=(0, 1)),
                SwitchField(
                    key="remind_sound", device_class="switch", rationale=(0, 1)
                ),
                SwitchField(
                    key="damp_dry_signal", device_class="switch", rationale=(0, 1)
                ),
                SwitchField(key="dry_night", device_class="switch", rationale=(0, 1)),
                SwitchField(
                    key="remove_static_electricity",
                    device_class="switch",
                    rationale=(0, 1),
                ),
                SwitchField(
                    key="intelligent_prevent_damp",
                    device_class="switch",
                    rationale=(0, 1),
                ),
                SwitchField(key="flash_dry", device_class="switch", rationale=(0, 1)),
            ),
        },
        "selects": {
            "add": (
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
                        "bedsheet": {"program": "bedsheet"},
                        "plush": {"program": "plush"},
                        "wool": {"program": "wool"},
                        "dehumidify": {"program": "dehumidify"},
                        "cold_air_fresh_air": {"program": "cold_air_fresh_air"},
                        "hot_air_dry": {"program": "hot_air_dry"},
                        "standard": {"program": "standard"},
                        "quick_dry": {"program": "quick_dry"},
                        "low_temp_dry": {"program": "low_temp_dry"},
                        "eco_dry": {"program": "eco_dry"},
                        "quick_dry_30": {"program": "quick_dry_30"},
                        "intelligent_dry": {"program": "intelligent_dry"},
                        "steam_care": {"program": "steam_care"},
                        "big": {"program": "big"},
                        "fixed_time_dry": {"program": "fixed_time_dry"},
                        "night_dry": {"program": "night_dry"},
                        "bracket_dry": {"program": "bracket_dry"},
                        "western_trouser": {"program": "western_trouser"},
                        "smart_dry": {"program": "smart_dry"},
                        "four_piece_suit": {"program": "four_piece_suit"},
                        "steam_sterilize": {"program": "steam_sterilize"},
                        "enzyme": {"program": "enzyme"},
                        "big_60": {"program": "big_60"},
                        "steam_no_iron": {"program": "steam_no_iron"},
                        "air_wash": {"program": "air_wash"},
                        "little_fast_dry": {"program": "little_fast_dry"},
                        "small_piece_dry": {"program": "small_piece_dry"},
                        "big_dry": {"program": "big_dry"},
                        "wool_nurse": {"program": "wool_nurse"},
                        "sun_quilt": {"program": "sun_quilt"},
                        "fresh_remove_smell": {"program": "fresh_remove_smell"},
                        "bucket_self_clean": {"program": "bucket_self_clean"},
                        "silk": {"program": "silk"},
                        "sterilize": {"program": "sterilize"},
                        "heavy_duty": {"program": "heavy_duty"},
                        "towel_warmer": {"program": "towel_warmer"},
                        "air_fluff": {"program": "air_fluff"},
                        "delicates": {"program": "delicates"},
                        "time_drying_30": {"program": "time_drying_30"},
                        "time_drying_60": {"program": "time_drying_60"},
                        "time_drying_90": {"program": "time_drying_90"},
                        "dry_softnurse": {"program": "dry_softnurse"},
                        "uniforms": {"program": "uniforms"},
                        "remove_electricity": {"program": "remove_electricity"},
                    },
                ),
                SelectField(
                    key="intensity",
                    options={
                        "0": {"intensity": 0},
                        "1": {"intensity": 1},
                        "2": {"intensity": 2},
                        "3": {"intensity": 3},
                        "4": {"intensity": 4},
                        "5": {"intensity": 5},
                    },
                ),
                SelectField(
                    key="dryness_level",
                    options={
                        "0": {"dryness_level": 0},
                        "1": {"dryness_level": 1},
                        "2": {"dryness_level": 2},
                        "3": {"dryness_level": 3},
                        "4": {"dryness_level": 4},
                    },
                ),
                SelectField(
                    key="prevent_wrinkle",
                    options={
                        "0": {"prevent_wrinkle": 0},
                        "1": {"prevent_wrinkle": 1},
                        "2": {"prevent_wrinkle": 2},
                        "3": {"prevent_wrinkle": 3},
                        "4": {"prevent_wrinkle": 4},
                        "5": {"prevent_wrinkle": 5},
                        "6": {"prevent_wrinkle": 6},
                        "7": {"prevent_wrinkle": 7},
                        "8": {"prevent_wrinkle": 8},
                    },
                ),
                SelectField(
                    key="steam",
                    options={
                        "0": {"steam": 0},
                        "1": {"steam": 1},
                        "2": {"steam": 2},
                        "3": {"steam": 3},
                        "4": {"steam": 4},
                    },
                ),
                SelectField(
                    key="material",
                    options={
                        "0": {"material": 0},
                        "1": {"material": 1},
                        "2": {"material": 2},
                        "3": {"material": 3},
                        "4": {"material": 4},
                        "5": {"material": 5},
                    },
                ),
                SelectField(
                    key="temperature_level",
                    options={
                        "0": {"temperature_level": 0},
                        "1": {"temperature_level": 1},
                        "2": {"temperature_level": 2},
                        "3": {"temperature_level": 3},
                        "4": {"temperature_level": 4},
                        "5": {"temperature_level": 5},
                    },
                ),
                SelectField(
                    key="smell",
                    options={
                        "0": {"smell": 0},
                        "1": {"smell": 1},
                        "2": {"smell": 2},
                        "3": {"smell": 3},
                        "4": {"smell": 4},
                        "5": {"smell": 5},
                    },
                ),
            ),
            "remove": ("forget_no_worry_time",),
        },
        "numbers": {
            "add": (
                NumberField(key="dry_time", min=0, max=240, step=1, unit="min"),
                NumberField(
                    key="appointment_time", min=0, max=1440, step=1, unit="min"
                ),
                NumberField(key="smell_time", min=0, max=60, step=1, unit="min"),
            ),
        },
        "locks": {
            "add": (
                LockField(
                    key="baby_lock", translation_key="child_lock", rationale=(0, 1)
                ),
            ),
        },
    },
    "subtype:27958": {
        "sensors": {
            "add": (
                SensorField(key="keep_fresh_status", device_class="enum"),
                SensorField(key="remote_control_flag", device_class="enum"),
            ),
            "remove": ("appointment_time", "dry_time"),
        },
        "binary_sensors": {
            "add": (
                BinarySensorField(
                    key="door_warn",
                    device_class="door",
                    translation_key="door_opened",
                    rationale=(0, 1),
                ),
                BinarySensorField(
                    key="water_box", device_class="problem", rationale=(0, 1)
                ),
            ),
        },
        "switches": {
            "add": (
                SwitchField(
                    key="power", device_class="switch", include_current=("program",)
                ),
                SwitchField(
                    key="control_status",
                    rationale=("pause", "start"),
                    command={"power": "on"},
                ),
                SwitchField(
                    key="steam_switch", device_class="switch", rationale=(0, 1)
                ),
                SwitchField(
                    key="eco_dry_switch", device_class="switch", rationale=(0, 1)
                ),
                SwitchField(
                    key="bucket_clean_switch", device_class="switch", rationale=(0, 1)
                ),
                SwitchField(key="appointment", device_class="switch", rationale=(0, 1)),
                SwitchField(
                    key="remind_sound", device_class="switch", rationale=(0, 1)
                ),
                SwitchField(
                    key="damp_dry_signal", device_class="switch", rationale=(0, 1)
                ),
                SwitchField(key="dry_night", device_class="switch", rationale=(0, 1)),
                SwitchField(
                    key="remove_static_electricity",
                    device_class="switch",
                    rationale=(0, 1),
                ),
                SwitchField(
                    key="intelligent_prevent_damp",
                    device_class="switch",
                    rationale=(0, 1),
                ),
                SwitchField(key="flash_dry", device_class="switch", rationale=(0, 1)),
            ),
        },
        "selects": {
            "add": (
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
                        "bedsheet": {"program": "bedsheet"},
                        "plush": {"program": "plush"},
                        "wool": {"program": "wool"},
                        "dehumidify": {"program": "dehumidify"},
                        "cold_air_fresh_air": {"program": "cold_air_fresh_air"},
                        "hot_air_dry": {"program": "hot_air_dry"},
                        "standard": {"program": "standard"},
                        "quick_dry": {"program": "quick_dry"},
                        "low_temp_dry": {"program": "low_temp_dry"},
                        "eco_dry": {"program": "eco_dry"},
                        "quick_dry_30": {"program": "quick_dry_30"},
                        "intelligent_dry": {"program": "intelligent_dry"},
                        "steam_care": {"program": "steam_care"},
                        "big": {"program": "big"},
                        "fixed_time_dry": {"program": "fixed_time_dry"},
                        "night_dry": {"program": "night_dry"},
                        "bracket_dry": {"program": "bracket_dry"},
                        "western_trouser": {"program": "western_trouser"},
                        "smart_dry": {"program": "smart_dry"},
                        "four_piece_suit": {"program": "four_piece_suit"},
                        "steam_sterilize": {"program": "steam_sterilize"},
                        "enzyme": {"program": "enzyme"},
                        "big_60": {"program": "big_60"},
                        "steam_no_iron": {"program": "steam_no_iron"},
                        "air_wash": {"program": "air_wash"},
                        "little_fast_dry": {"program": "little_fast_dry"},
                        "small_piece_dry": {"program": "small_piece_dry"},
                        "big_dry": {"program": "big_dry"},
                        "wool_nurse": {"program": "wool_nurse"},
                        "sun_quilt": {"program": "sun_quilt"},
                        "fresh_remove_smell": {"program": "fresh_remove_smell"},
                        "bucket_self_clean": {"program": "bucket_self_clean"},
                        "silk": {"program": "silk"},
                        "sterilize": {"program": "sterilize"},
                        "heavy_duty": {"program": "heavy_duty"},
                        "towel_warmer": {"program": "towel_warmer"},
                        "air_fluff": {"program": "air_fluff"},
                        "delicates": {"program": "delicates"},
                        "time_drying_30": {"program": "time_drying_30"},
                        "time_drying_60": {"program": "time_drying_60"},
                        "time_drying_90": {"program": "time_drying_90"},
                        "dry_softnurse": {"program": "dry_softnurse"},
                        "uniforms": {"program": "uniforms"},
                        "remove_electricity": {"program": "remove_electricity"},
                    },
                ),
                SelectField(
                    key="intensity",
                    options={
                        "0": {"intensity": 0},
                        "1": {"intensity": 1},
                        "2": {"intensity": 2},
                        "3": {"intensity": 3},
                        "4": {"intensity": 4},
                        "5": {"intensity": 5},
                    },
                ),
                SelectField(
                    key="dryness_level",
                    options={
                        "0": {"dryness_level": 0},
                        "1": {"dryness_level": 1},
                        "2": {"dryness_level": 2},
                        "3": {"dryness_level": 3},
                        "4": {"dryness_level": 4},
                    },
                ),
                SelectField(
                    key="prevent_wrinkle",
                    options={
                        "0": {"prevent_wrinkle": 0},
                        "1": {"prevent_wrinkle": 1},
                        "2": {"prevent_wrinkle": 2},
                        "3": {"prevent_wrinkle": 3},
                        "4": {"prevent_wrinkle": 4},
                        "5": {"prevent_wrinkle": 5},
                        "6": {"prevent_wrinkle": 6},
                        "7": {"prevent_wrinkle": 7},
                        "8": {"prevent_wrinkle": 8},
                    },
                ),
                SelectField(
                    key="steam",
                    options={
                        "0": {"steam": 0},
                        "1": {"steam": 1},
                        "2": {"steam": 2},
                        "3": {"steam": 3},
                        "4": {"steam": 4},
                    },
                ),
                SelectField(
                    key="material",
                    options={
                        "0": {"material": 0},
                        "1": {"material": 1},
                        "2": {"material": 2},
                        "3": {"material": 3},
                        "4": {"material": 4},
                        "5": {"material": 5},
                    },
                ),
                SelectField(
                    key="temperature_level",
                    options={
                        "0": {"temperature_level": 0},
                        "1": {"temperature_level": 1},
                        "2": {"temperature_level": 2},
                        "3": {"temperature_level": 3},
                        "4": {"temperature_level": 4},
                        "5": {"temperature_level": 5},
                    },
                ),
                SelectField(
                    key="smell",
                    options={
                        "0": {"smell": 0},
                        "1": {"smell": 1},
                        "2": {"smell": 2},
                        "3": {"smell": 3},
                        "4": {"smell": 4},
                        "5": {"smell": 5},
                    },
                ),
            ),
            "remove": ("forget_no_worry_time",),
        },
        "numbers": {
            "add": (
                NumberField(key="dry_time", min=0, max=240, step=1, unit="min"),
                NumberField(
                    key="appointment_time", min=0, max=1440, step=1, unit="min"
                ),
                NumberField(key="smell_time", min=0, max=60, step=1, unit="min"),
            ),
        },
        "locks": {
            "add": (
                LockField(
                    key="baby_lock", translation_key="child_lock", rationale=(0, 1)
                ),
            ),
        },
    },
    "38204893": {
        "sensors": {
            "remove": ("dry_time",),
        },
        "selects": {
            "add": (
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
                        "bedsheet": {"program": "bedsheet"},
                        "plush": {"program": "plush"},
                        "wool": {"program": "wool"},
                        "dehumidify": {"program": "dehumidify"},
                        "cold_air_fresh_air": {"program": "cold_air_fresh_air"},
                        "hot_air_dry": {"program": "hot_air_dry"},
                        "standard": {"program": "standard"},
                        "quick_dry": {"program": "quick_dry"},
                        "low_temp_dry": {"program": "low_temp_dry"},
                        "eco_dry": {"program": "eco_dry"},
                        "quick_dry_30": {"program": "quick_dry_30"},
                        "intelligent_dry": {"program": "intelligent_dry"},
                        "steam_care": {"program": "steam_care"},
                        "big": {"program": "big"},
                        "fixed_time_dry": {"program": "fixed_time_dry"},
                        "night_dry": {"program": "night_dry"},
                        "bracket_dry": {"program": "bracket_dry"},
                        "western_trouser": {"program": "western_trouser"},
                        "smart_dry": {"program": "smart_dry"},
                        "four_piece_suit": {"program": "four_piece_suit"},
                        "steam_sterilize": {"program": "steam_sterilize"},
                        "enzyme": {"program": "enzyme"},
                        "big_60": {"program": "big_60"},
                        "steam_no_iron": {"program": "steam_no_iron"},
                        "air_wash": {"program": "air_wash"},
                        "little_fast_dry": {"program": "little_fast_dry"},
                        "small_piece_dry": {"program": "small_piece_dry"},
                        "big_dry": {"program": "big_dry"},
                        "wool_nurse": {"program": "wool_nurse"},
                        "sun_quilt": {"program": "sun_quilt"},
                        "fresh_remove_smell": {"program": "fresh_remove_smell"},
                        "bucket_self_clean": {"program": "bucket_self_clean"},
                        "silk": {"program": "silk"},
                        "sterilize": {"program": "sterilize"},
                        "heavy_duty": {"program": "heavy_duty"},
                        "towel_warmer": {"program": "towel_warmer"},
                        "air_fluff": {"program": "air_fluff"},
                        "delicates": {"program": "delicates"},
                        "time_drying_30": {"program": "time_drying_30"},
                        "time_drying_60": {"program": "time_drying_60"},
                        "time_drying_90": {"program": "time_drying_90"},
                    },
                ),
            ),
        },
        "numbers": {
            "add": (
                NumberField(
                    key="dry_time",
                    translation_key="dry_time_setting",
                    min=0,
                    max=240,
                    step=1,
                    unit="min",
                ),
            ),
        },
    },
}
