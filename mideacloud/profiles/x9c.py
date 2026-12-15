"""Default profile of the 0x9C appliance."""

from mideacloud.profiles.model import (
    DeviceProfile,
    NumberField,
    SelectField,
    SensorField,
    SwitchField,
)

X9C_PROFILE = DeviceProfile(
    sensors=(
        SensorField(key="b3_upstair_status", device_class="enum"),
        SensorField(
            key="b6_wind_pressure",
            device_class="pressure",
            unit="Pa",
            state_class="measurement",
        ),
        SensorField(key="b7_left_status", device_class="enum"),
        SensorField(key="b7_left_gear", device_class="enum"),
        SensorField(key="b7_right_status", device_class="enum"),
        SensorField(key="b7_right_gear", device_class="enum"),
    ),
    switches=(
        SwitchField(key="total_power", device_class="switch", translation_key="power"),
        SwitchField(key="total_lock", device_class="switch", translation_key="lock"),
        SwitchField(key="b6_light", device_class="switch"),
    ),
    selects=(
        SelectField(
            key="b3_function_control",
            options={
                "off": {"b3_work_cabinet_control": 1, "b3_function_control": 1},
                "disinfect": {
                    "b3_work_cabinet_control": 1,
                    "b3_function_control": 2,
                    "b3_work_destination_time": 60,
                },
                "dry": {
                    "b3_work_cabinet_control": 1,
                    "b3_function_control": 4,
                    "b3_work_destination_time": 120,
                },
            },
        ),
        SelectField(
            key="b6_gear",
            options={
                "off": {"b6_gear": "0"},
                "low": {"b6_gear": "1"},
                "medium": {"b6_gear": "2"},
                "high": {"b6_gear": "3"},
                "stir_fry": {"b6_gear": "4"},
            },
        ),
        SelectField(
            key="b6_power_on_light",
            options={
                "off": {"b6_power_on_light": "off", "b6_setting": "power_on_light"},
                "on": {"b6_power_on_light": "on", "b6_setting": "power_on_light"},
            },
        ),
        SelectField(
            key="b6_lock",
            options={
                "off": {"b6_lock": "off", "b6_setting": "lock"},
                "on": {"b6_lock": "on", "b6_setting": "lock"},
            },
        ),
        SelectField(
            key="b6_smoke_stove_linkage_gear",
            options={
                "level_1": {
                    "b6_smoke_stove_linkage_gear": 1,
                    "b6_setting": "smoke_stove_linkage",
                },
                "level_2": {
                    "b6_smoke_stove_linkage_gear": 2,
                    "b6_setting": "smoke_stove_linkage",
                },
                "level_3": {
                    "b6_smoke_stove_linkage_gear": 3,
                    "b6_setting": "smoke_stove_linkage",
                },
            },
        ),
        SelectField(
            key="b6_delay_gear_linkage_gear",
            options={
                "level_1": {
                    "b6_delay_gear_linkage_gear": 1,
                    "b6_setting": "delay_gear_linkage",
                },
                "level_2": {
                    "b6_delay_gear_linkage_gear": 2,
                    "b6_setting": "delay_gear_linkage",
                },
                "level_3": {
                    "b6_delay_gear_linkage_gear": 3,
                    "b6_setting": "delay_gear_linkage",
                },
            },
        ),
        SelectField(
            key="b6_delay_time_value",
            options={
                "off": {"b6_delay_time": "off", "b6_setting": "delay_time"},
                "1_minutes": {
                    "b6_delay_time": "on",
                    "b6_delay_time_value": 1,
                    "b6_setting": "delay_time",
                },
                "2_minutes": {
                    "b6_delay_time": "on",
                    "b6_delay_time_value": 2,
                    "b6_setting": "delay_time",
                },
                "3_minutes": {
                    "b6_delay_time": "on",
                    "b6_delay_time_value": 3,
                    "b6_setting": "delay_time",
                },
                "4_minutes": {
                    "b6_delay_time": "on",
                    "b6_delay_time_value": 4,
                    "b6_setting": "delay_time",
                },
                "5_minutes": {
                    "b6_delay_time": "on",
                    "b6_delay_time_value": 5,
                    "b6_setting": "delay_time",
                },
                "6_minutes": {
                    "b6_delay_time": "on",
                    "b6_delay_time_value": 6,
                    "b6_setting": "delay_time",
                },
                "7_minutes": {
                    "b6_delay_time": "on",
                    "b6_delay_time_value": 7,
                    "b6_setting": "delay_time",
                },
                "8_minutes": {
                    "b6_delay_time": "on",
                    "b6_delay_time_value": 8,
                    "b6_setting": "delay_time",
                },
                "9_minutes": {
                    "b6_delay_time": "on",
                    "b6_delay_time_value": 9,
                    "b6_setting": "delay_time",
                },
                "10_minutes": {
                    "b6_delay_time": "on",
                    "b6_delay_time_value": 10,
                    "b6_setting": "delay_time",
                },
            },
        ),
    ),
    numbers=(NumberField(key="b6_lightness", min=0, max=100, step=1),),
)
