"""Per-model water softener profile exceptions."""

from mideacloud.profiles.model import (
    BinarySensorField,
    Calculation,
    LockField,
    NumberField,
    ProfileExceptions,
    SelectField,
    SensorField,
    SwitchField,
)

ED_EXCEPTIONS: dict[str, ProfileExceptions] = {
    "category:water_purifier": {
        "centralized": ("custom_temperature_1",),
        "sensors": {
            "add": (
                SensorField(
                    key="current_temperature",
                    device_class="temperature",
                    unit="°C",
                    state_class="measurement",
                ),
                SensorField(
                    key="input_temperature_Sensing",
                    device_class="temperature",
                    unit="°C",
                    state_class="measurement",
                    translation_key="input_temperature_sensing",
                ),
                SensorField(
                    key="hot_pot_temperature",
                    device_class="temperature",
                    unit="°C",
                    state_class="measurement",
                ),
                SensorField(
                    key="cool_target_temperature",
                    device_class="temperature",
                    unit="°C",
                    state_class="measurement",
                ),
                SensorField(
                    key="water_consumption",
                    device_class="volume",
                    unit="L",
                    state_class="total_increasing",
                ),
                SensorField(
                    key="water_consumption_ml",
                    device_class="volume",
                    unit="mL",
                    state_class="total_increasing",
                ),
                SensorField(
                    key="keep_warm_time",
                    device_class="duration",
                    unit="min",
                    state_class="measurement",
                ),
                SensorField(
                    key="warm_left_time",
                    device_class="duration",
                    unit="min",
                    state_class="measurement",
                ),
                SensorField(
                    key="salt_alarm_threshold",
                    device_class="weight",
                    unit="kg",
                    state_class="measurement",
                ),
                SensorField(
                    key="left_salt",
                    device_class="battery",
                    unit="%",
                    state_class="measurement",
                ),
                SensorField(
                    key="water_consumption_today",
                    device_class="volume",
                    unit="L",
                    state_class="total_increasing",
                ),
                SensorField(
                    key="water_consumption_average",
                    device_class="volume",
                    unit="L",
                    state_class="total_increasing",
                ),
                SensorField(key="regeneration_count", device_class="enum"),
                SensorField(
                    key="use_days",
                    device_class="duration",
                    unit="d",
                    state_class="total_increasing",
                ),
                SensorField(
                    key="flushing_days",
                    device_class="duration",
                    unit="d",
                    state_class="measurement",
                ),
                SensorField(
                    key="pre_regeneration_days",
                    device_class="duration",
                    unit="d",
                    state_class="measurement",
                ),
                SensorField(
                    key="remind_maintenance_days",
                    device_class="duration",
                    unit="d",
                    state_class="measurement",
                ),
                SensorField(key="micro_leak_protection_value", device_class="enum"),
                SensorField(key="velocity", device_class="enum"),
                SensorField(
                    key="life_1",
                    translation_key="life_fcb",
                    device_class="battery",
                    unit="%",
                ),
                SensorField(
                    key="life_2",
                    translation_key="life_ro",
                    device_class="battery",
                    unit="%",
                ),
                SensorField(
                    key="in_tds",
                    device_class="water",
                    unit="mg/L",
                    state_class="measurement",
                ),
                SensorField(
                    key="out_tds",
                    device_class="water",
                    unit="mg/L",
                    state_class="measurement",
                ),
            ),
        },
        "binary_sensors": {
            "add": (
                BinarySensorField(key="heat_status", device_class="running"),
                BinarySensorField(key="lack_water", device_class="problem"),
                BinarySensorField(key="standby_status", device_class="running"),
                BinarySensorField(
                    key="chlorine_sterilization_error", device_class="problem"
                ),
                BinarySensorField(key="rtc_error", device_class="problem"),
                BinarySensorField(key="low_salt", device_class="problem"),
                BinarySensorField(key="no_salt", device_class="problem"),
                BinarySensorField(key="low_battery", device_class="battery"),
                BinarySensorField(key="flowmeter_error", device_class="problem"),
                BinarySensorField(
                    key="salt_level_sensor_error", device_class="problem"
                ),
                BinarySensorField(key="leak_water", device_class="problem"),
                BinarySensorField(key="micro_leak", device_class="problem"),
                BinarySensorField(key="maintenance_remind", device_class="problem"),
            ),
        },
        "switches": {
            "add": (
                SwitchField(key="power", device_class="switch"),
                SwitchField(key="heat", device_class="switch"),
                SwitchField(key="cool", device_class="switch"),
                SwitchField(key="sleep", device_class="switch"),
                SwitchField(key="keep_warm", device_class="switch"),
                SwitchField(key="germicidal", device_class="switch"),
                SwitchField(key="drainage", device_class="switch"),
                SwitchField(key="wash", device_class="switch"),
                SwitchField(key="soften", device_class="switch"),
                SwitchField(key="regeneration", device_class="switch"),
                SwitchField(key="maintenance_reminder_switch", device_class="switch"),
                SwitchField(key="leak_water_protection", device_class="switch"),
                SwitchField(key="micro_leak_protection", device_class="switch"),
                SwitchField(key="cl_sterilization", device_class="switch"),
            ),
        },
        "selects": {
            "add": (
                SelectField(
                    key="heat_start",
                    options={"start": {"heat_start": 1}, "stop": {"heat_start": 0}},
                ),
                SelectField(
                    key="cur_quantify",
                    options={
                        "off_quantify": {"cur_quantify": 0},
                        "small_amount": {"cur_quantify": 21},
                        "normal_amount": {"cur_quantify": 22},
                        "large_amount": {"cur_quantify": 23},
                    },
                ),
            ),
        },
        "numbers": {
            "add": (
                NumberField(
                    key="custom_temperature_1",
                    min=87,
                    max=100,
                    step=1,
                    unit="°C",
                    translation_key="target_temperature",
                    command={"heat_start": 1},
                ),
                NumberField(
                    key="keep_warm_time",
                    min=1,
                    max=24,
                    step=1,
                    unit="h",
                    command={"keep_warm": "on"},
                ),
                NumberField(key="quantify_21", min=500, max=5000, step=500, unit="mL"),
                NumberField(key="quantify_22", min=500, max=5000, step=500, unit="mL"),
                NumberField(key="quantify_23", min=500, max=5000, step=500, unit="mL"),
            ),
        },
        "locks": {
            "add": (LockField(key="lock", translation_key="child_lock"),),
        },
    },
    "632009F5": {
        "sensors": {
            "add": (
                SensorField(key="in_tds", unit="mg/L", state_class="measurement"),
                SensorField(key="out_tds", unit="mg/L", state_class="measurement"),
                SensorField(
                    key="life_1",
                    unit="%",
                    state_class="measurement",
                    translation_key="life_ro",
                ),
                SensorField(
                    key="life_2",
                    unit="%",
                    state_class="measurement",
                    translation_key="life_pcb",
                ),
                SensorField(
                    key="hot_pot_temperature",
                    device_class="temperature",
                    unit="°C",
                    state_class="measurement",
                    translation_key="cur_temperature",
                ),
            ),
        },
        "switches": {
            "add": (
                SwitchField(key="wash", device_class="switch"),
                SwitchField(key="antifreeze", device_class="switch"),
                SwitchField(key="heat", device_class="switch"),
            ),
        },
        "selects": {
            "add": (
                SelectField(
                    key="no_obsolete_water",
                    options={
                        "water_saving": {"no_obsolete_water": "off", "save_mode": "on"},
                        "water_quality": {
                            "no_obsolete_water": "on",
                            "save_mode": "off",
                        },
                    },
                ),
                SelectField(
                    key="hydration_setting",
                    options={
                        "empty": {"hydration_setting": 1},
                        "half": {"hydration_setting": 2},
                        "full": {"hydration_setting": 3},
                    },
                ),
            ),
        },
        "numbers": {
            "add": (
                NumberField(key="quantify_21", min=300, max=500, step=100, unit="mL"),
                NumberField(key="quantify_22", min=500, max=1000, step=100, unit="mL"),
                NumberField(key="quantify_23", min=1000, max=1500, step=100, unit="mL"),
            ),
        },
    },
    "category:pipeline_machine": {
        "sensors": {
            "add": (
                SensorField(
                    key="germicidal_left_time",
                    device_class="duration",
                    unit="min",
                    state_class="measurement",
                ),
                SensorField(
                    key="current_temperature",
                    device_class="temperature",
                    unit="°C",
                    state_class="measurement",
                    translation_key="cur_temperature",
                ),
                SensorField(
                    key="germicidal_countdown",
                    device_class="duration",
                    unit="d",
                    state_class="measurement",
                ),
            ),
        },
        "switches": {
            "add": (
                SwitchField(key="germicidal", device_class="switch"),
                SwitchField(key="drainage", device_class="switch"),
                SwitchField(key="cool", device_class="switch"),
                SwitchField(key="human_sensing_switch", device_class="switch"),
                SwitchField(key="set_germicidal_countdown", device_class="switch"),
            ),
        },
        "selects": {
            "add": (
                SelectField(
                    key="cur_quantify",
                    options={
                        "off_quantify": {"cur_quantify": 0},
                        "small_amount": {"cur_quantify": 1},
                        "normal_amount": {"cur_quantify": 2},
                        "large_amount": {"cur_quantify": 3},
                    },
                ),
                SelectField(
                    key="quantify_1",
                    options={
                        "50": {"quantify_1": 5},
                        "100": {"quantify_1": 10},
                        "150": {"quantify_1": 15},
                        "200": {"quantify_1": 20},
                        "250": {"quantify_1": 25},
                        "300": {"quantify_1": 30},
                    },
                ),
                SelectField(
                    key="quantify_2",
                    options={
                        "150": {"quantify_2": 15},
                        "200": {"quantify_2": 20},
                        "250": {"quantify_2": 25},
                        "300": {"quantify_2": 30},
                        "400": {"quantify_2": 40},
                        "500": {"quantify_2": 50},
                    },
                ),
                SelectField(
                    key="quantify_3",
                    options={
                        "300": {"quantify_3": 30},
                        "400": {"quantify_3": 40},
                        "500": {"quantify_3": 50},
                        "600": {"quantify_3": 60},
                        "700": {"quantify_3": 70},
                    },
                ),
                SelectField(
                    key="screenout_time",
                    options={
                        "10": {"screenout_time": 10},
                        "30": {"screenout_time": 30},
                        "60": {"screenout_time": 60},
                        "120": {"screenout_time": 120},
                        "180": {"screenout_time": 180},
                        "300": {"screenout_time": 300},
                    },
                ),
            ),
        },
        "numbers": {
            "add": (
                NumberField(
                    key="custom_temperature_1", min=35, max=95, step=5, unit="°C"
                ),
            ),
        },
        "locks": {
            "add": (LockField(key="lock", translation_key="child_lock"),),
        },
    },
    "63000629": {
        "queries": ({"query_type": 6},),
        "sensors": {
            "add": (
                SensorField(
                    key="current_temperature",
                    device_class="temperature",
                    unit="°C",
                    state_class="measurement",
                ),
                SensorField(
                    key="water_consumption",
                    device_class="volume",
                    unit="L",
                    state_class="total_increasing",
                ),
                SensorField(
                    key="keep_warm_time",
                    device_class="duration",
                    unit="h",
                    state_class="measurement",
                ),
                SensorField(key="ice_gall_status", device_class="enum"),
            ),
        },
        "binary_sensors": {
            "add": (
                BinarySensorField(key="heat_status", device_class="running"),
                BinarySensorField(key="out_water", device_class="running"),
                BinarySensorField(key="out_hot_water", device_class="running"),
                BinarySensorField(key="standby_status", device_class="running"),
                BinarySensorField(key="lack_water", device_class="problem"),
            ),
        },
        "switches": {
            "add": (
                SwitchField(
                    key="sleep", device_class="switch", translation_key="screen_off"
                ),
                SwitchField(key="keep_warm", device_class="switch"),
            ),
        },
        "selects": {
            "add": (
                SelectField(
                    key="heat_start",
                    options={"start": {"heat_start": 1}, "stop": {"heat_start": 0}},
                ),
                SelectField(
                    key="custom_temperature_1",
                    options={
                        "45_c": {"custom_temperature_1": 45},
                        "50_c": {"custom_temperature_1": 50},
                        "55_c": {"custom_temperature_1": 55},
                        "80_c": {"custom_temperature_1": 80},
                        "90_c": {"custom_temperature_1": 90},
                        "95_c": {"custom_temperature_1": 95},
                        "100_c": {"custom_temperature_1": 100},
                    },
                    translation_key="custom_temperature",
                ),
                SelectField(
                    key="keep_warm_time",
                    options={
                        "1h": {"keep_warm_time": 1},
                        "2h": {"keep_warm_time": 2},
                        "3h": {"keep_warm_time": 3},
                        "4h": {"keep_warm_time": 4},
                        "5h": {"keep_warm_time": 5},
                        "6h": {"keep_warm_time": 6},
                        "7h": {"keep_warm_time": 7},
                        "8h": {"keep_warm_time": 8},
                        "9h": {"keep_warm_time": 9},
                        "10h": {"keep_warm_time": 10},
                        "11h": {"keep_warm_time": 11},
                        "12h": {"keep_warm_time": 12},
                        "13h": {"keep_warm_time": 13},
                        "14h": {"keep_warm_time": 14},
                        "15h": {"keep_warm_time": 15},
                        "16h": {"keep_warm_time": 16},
                        "17h": {"keep_warm_time": 17},
                        "18h": {"keep_warm_time": 18},
                        "19h": {"keep_warm_time": 19},
                        "20h": {"keep_warm_time": 20},
                        "21h": {"keep_warm_time": 21},
                        "22h": {"keep_warm_time": 22},
                        "23h": {"keep_warm_time": 23},
                        "24h": {"keep_warm_time": 24},
                    },
                    command={"keep_warm": "on"},
                ),
            ),
        },
        "locks": {
            "add": (LockField(key="lock", translation_key="child_lock"),),
        },
    },
    "63200854": {
        "sensors": {
            "add": (
                SensorField(
                    key="input_temperature_Sensing",
                    device_class="temperature",
                    unit="°C",
                    state_class="measurement",
                    translation_key="input_temperature_sensing",
                ),
                SensorField(
                    key="input_pressure_Sensing",
                    device_class="pressure",
                    unit="kPa",
                    state_class="measurement",
                    translation_key="water_gage",
                ),
                SensorField(
                    key="all_water_consumption",
                    device_class="volume",
                    unit="L",
                    state_class="measurement",
                    translation_key="water_consumption_big",
                ),
                SensorField(
                    key="water_flow",
                    device_class="volume_flow_rate",
                    unit="L/min",
                    state_class="measurement",
                ),
                SensorField(
                    key="clean_water_consumption_next_remaining", device_class="enum"
                ),
                SensorField(
                    key="clean_interval_next_days_remaining",
                    device_class="duration",
                    unit="D",
                    state_class="measurement",
                ),
            ),
        },
        "switches": {
            "add": (
                SwitchField(key="open_close_switch", device_class="switch"),
                SwitchField(
                    key="leak_water_protect",
                    device_class="switch",
                    translation_key="leak_water_protection",
                ),
                SwitchField(key="start_clean", device_class="switch"),
            ),
        },
        "selects": {
            "add": (
                SelectField(
                    key="clean_interval",
                    options={
                        "off": {"clean_interval": "0"},
                        "7_days": {"clean_interval": "7"},
                        "15_days": {"clean_interval": "15"},
                        "30_days": {"clean_interval": "30"},
                    },
                ),
            ),
        },
        "numbers": {
            "add": (NumberField(key="clean_water_consumption", min=0, max=60, step=1),),
        },
    },
    "632009EN": {
        "sensors": {
            "add": (
                SensorField(
                    key="in_tds",
                    device_class="water",
                    unit="mg/L",
                    state_class="measurement",
                ),
                SensorField(
                    key="out_tds",
                    device_class="water",
                    unit="mg/L",
                    state_class="measurement",
                ),
                SensorField(
                    key="life_1",
                    device_class="battery",
                    unit="%",
                    state_class="measurement",
                ),
                SensorField(
                    key="life_2",
                    translation_key="life_2_pcb",
                    device_class="battery",
                    unit="%",
                    state_class="measurement",
                ),
                SensorField(
                    key="water_consumption",
                    device_class="volume",
                    unit="mL",
                    state_class="measurement",
                ),
                SensorField(
                    key="hot_pot_temperature",
                    device_class="temperature",
                    unit="°C",
                    state_class="measurement",
                ),
                SensorField(key="heat_start", device_class="enum"),
            ),
        },
        "binary_sensors": {
            "add": (
                BinarySensorField(key="out_water", device_class="running"),
                BinarySensorField(key="out_hot_water", device_class="running"),
            ),
        },
        "switches": {
            "add": (
                SwitchField(
                    key="heat", device_class="switch", translation_key="heat_function"
                ),
                SwitchField(key="antifreeze", device_class="switch"),
                SwitchField(
                    key="wash",
                    device_class="switch",
                    translation_key="filter_element_flushing",
                ),
                SwitchField(key="no_obsolete_water", device_class="switch"),
                SwitchField(key="save_mode", device_class="switch"),
            ),
        },
        "numbers": {
            "add": (
                NumberField(key="quantify_21", min=300, max=500, step=100, unit="mL"),
                NumberField(key="quantify_22", min=500, max=1000, step=100, unit="mL"),
                NumberField(key="quantify_23", min=1000, max=1500, step=100, unit="mL"),
            ),
        },
    },
    "632009C6": {
        "sensors": {
            "add": (
                SensorField(
                    key="in_tds",
                    device_class="water",
                    unit="mg/L",
                    state_class="measurement",
                ),
                SensorField(
                    key="out_tds",
                    device_class="water",
                    unit="mg/L",
                    state_class="measurement",
                ),
                SensorField(
                    key="life_1",
                    translation_key="life_ro",
                    device_class="battery",
                    unit="%",
                    state_class="measurement",
                ),
                SensorField(
                    key="life_2",
                    translation_key="life_pcb",
                    device_class="battery",
                    unit="%",
                    state_class="measurement",
                ),
                SensorField(
                    key="hot_pot_temperature",
                    device_class="temperature",
                    unit="°C",
                    state_class="measurement",
                ),
                SensorField(
                    key="water_consumption",
                    device_class="volume",
                    unit="mL",
                    state_class="total_increasing",
                ),
                SensorField(key="error", device_class="enum"),
            ),
        },
        "binary_sensors": {
            "add": (
                BinarySensorField(key="heat_status", device_class="running"),
                BinarySensorField(key="out_water", device_class="running"),
                BinarySensorField(key="out_hot_water", device_class="running"),
                BinarySensorField(key="lack_water", device_class="problem"),
                BinarySensorField(key="full", device_class="problem"),
                BinarySensorField(key="leaking_protect_status", device_class="problem"),
            ),
        },
        "switches": {
            "add": (
                SwitchField(key="power", device_class="switch"),
                SwitchField(
                    key="heat", device_class="switch", translation_key="heat_function"
                ),
                SwitchField(key="reheating", device_class="switch"),
                SwitchField(
                    key="wash",
                    device_class="switch",
                    translation_key="filter_element_flushing",
                ),
                SwitchField(key="save_mode", device_class="switch"),
                SwitchField(key="smart_no_obsolete_water", device_class="switch"),
                SwitchField(
                    key="sleep", device_class="switch", translation_key="screen_off"
                ),
                SwitchField(key="gesture", device_class="switch"),
                SwitchField(key="buzzer", device_class="switch"),
                SwitchField(key="antifreeze", device_class="switch"),
                SwitchField(key="filter_wash", device_class="switch"),
                SwitchField(key="autoclean_ctrl", device_class="switch"),
                SwitchField(key="voice_power", device_class="switch"),
            ),
        },
        "selects": {
            "add": (
                SelectField(
                    key="cur_quantify",
                    options={
                        "small_amount": {"cur_quantify": 21},
                        "normal_amount": {"cur_quantify": 22},
                        "large_amount": {"cur_quantify": 23},
                    },
                ),
                SelectField(
                    key="no_obsolete_water",
                    options={
                        "water_saving": {"no_obsolete_water": "off", "save_mode": "on"},
                        "water_quality": {
                            "no_obsolete_water": "on",
                            "save_mode": "off",
                        },
                    },
                    translation_key="no_obsolete_water_mode",
                ),
            ),
        },
        "numbers": {
            "add": (
                NumberField(key="quantify_21", min=300, max=1500, step=100, unit="mL"),
                NumberField(key="quantify_22", min=300, max=1500, step=100, unit="mL"),
                NumberField(key="quantify_23", min=300, max=1500, step=100, unit="mL"),
            ),
        },
        "locks": {
            "add": (LockField(key="lock", translation_key="child_lock"),),
        },
    },
    "63600118": {
        "sensors": {
            "add": (
                SensorField(key="error", device_class="enum"),
                SensorField(
                    key="soft_available_big", unit="L", state_class="measurement"
                ),
                SensorField(
                    key="battery_voltage",
                    device_class="voltage",
                    unit="V",
                    state_class="measurement",
                ),
                SensorField(
                    key="supply_voltage",
                    device_class="voltage",
                    unit="V",
                    state_class="measurement",
                ),
                SensorField(
                    key="flushing_days",
                    device_class="duration",
                    unit="d",
                    state_class="measurement",
                ),
                SensorField(
                    key="days_since_last_regeneration",
                    device_class="duration",
                    unit="d",
                    state_class="measurement",
                ),
                SensorField(
                    key="days_since_last_two_regeneration",
                    device_class="duration",
                    unit="d",
                    state_class="measurement",
                ),
                SensorField(key="standby_status", device_class="enum"),
                SensorField(
                    key="water_hardness", unit="mg/L", state_class="measurement"
                ),
                SensorField(
                    key="life_1",
                    translation_key="life_fcb",
                    unit="%",
                    state_class="measurement",
                ),
                SensorField(
                    key="life_2",
                    translation_key="life_ro",
                    unit="%",
                    state_class="measurement",
                ),
            ),
        },
        "binary_sensors": {
            "add": (
                BinarySensorField(key="full", device_class="problem"),
                BinarySensorField(key="backflow", device_class="problem"),
                BinarySensorField(
                    key="chlorine_sterilization_error", device_class="problem"
                ),
                BinarySensorField(key="flowmeter_error", device_class="problem"),
                BinarySensorField(key="stew_heat_status", device_class="running"),
                BinarySensorField(key="bubble_status", device_class="problem"),
            ),
        },
        "switches": {
            "add": (
                SwitchField(key="soften", device_class="switch"),
                SwitchField(key="germicidal", device_class="switch"),
                SwitchField(key="drainage", device_class="switch"),
                SwitchField(key="filter_wash", device_class="switch"),
                SwitchField(key="filter_self_cleaning", device_class="switch"),
                SwitchField(key="autoclean_ctrl", device_class="switch"),
                SwitchField(key="antifreeze", device_class="switch"),
                SwitchField(key="cool", device_class="switch"),
                SwitchField(key="extreme_mode", device_class="switch"),
                SwitchField(key="auto_fill_water", device_class="switch"),
                SwitchField(key="smart_ro_obsolete_water", device_class="switch"),
                SwitchField(key="buzzer", device_class="switch"),
                SwitchField(key="gesture", device_class="switch"),
                SwitchField(
                    key="sleep", device_class="switch", translation_key="screen_off"
                ),
            ),
        },
        "selects": {
            "add": (
                SelectField(
                    key="cur_quantify",
                    options={
                        "off_quantify": {"cur_quantify": 0},
                        "small_amount": {"cur_quantify": 21},
                        "normal_amount": {"cur_quantify": 22},
                        "large_amount": {"cur_quantify": 23},
                    },
                ),
            ),
        },
        "numbers": {
            "add": (
                NumberField(
                    key="timing_regeneration_hour", min=0, max=23, step=1, unit="h"
                ),
                NumberField(
                    key="timing_regeneration_min", min=0, max=59, step=1, unit="min"
                ),
            ),
        },
    },
    "632009BF": {
        "centralized": ("custom_temperature_1",),
        "calculate": (
            Calculation(
                output="water_consumption_l",
                inputs=("water_consumption",),
                compute=lambda v: float(v["water_consumption"]) / 1000,
            ),
        ),
        "sensors": {
            "add": (
                SensorField(
                    key="current_temperature",
                    device_class="temperature",
                    unit="°C",
                    state_class="measurement",
                ),
                SensorField(
                    key="input_temperature_Sensing",
                    device_class="temperature",
                    unit="°C",
                    state_class="measurement",
                    translation_key="input_temperature_sensing",
                ),
                SensorField(
                    key="hot_pot_temperature",
                    device_class="temperature",
                    unit="°C",
                    state_class="measurement",
                ),
                SensorField(
                    key="cool_target_temperature",
                    device_class="temperature",
                    unit="°C",
                    state_class="measurement",
                ),
                SensorField(
                    key="water_consumption",
                    attribute="water_consumption_l",
                    device_class="volume",
                    unit="L",
                    state_class="total_increasing",
                ),
                SensorField(
                    key="water_consumption_ml",
                    device_class="volume",
                    unit="mL",
                    state_class="total_increasing",
                ),
                SensorField(
                    key="keep_warm_time",
                    device_class="duration",
                    unit="min",
                    state_class="measurement",
                ),
                SensorField(
                    key="warm_left_time",
                    device_class="duration",
                    unit="min",
                    state_class="measurement",
                ),
                SensorField(
                    key="salt_alarm_threshold",
                    device_class="weight",
                    unit="kg",
                    state_class="measurement",
                ),
                SensorField(
                    key="left_salt",
                    device_class="battery",
                    unit="%",
                    state_class="measurement",
                ),
                SensorField(
                    key="water_consumption_today",
                    device_class="volume",
                    unit="L",
                    state_class="total_increasing",
                ),
                SensorField(
                    key="water_consumption_average",
                    device_class="volume",
                    unit="L",
                    state_class="total_increasing",
                ),
                SensorField(key="regeneration_count", device_class="enum"),
                SensorField(
                    key="use_days",
                    device_class="duration",
                    unit="d",
                    state_class="total_increasing",
                ),
                SensorField(
                    key="flushing_days",
                    device_class="duration",
                    unit="d",
                    state_class="measurement",
                ),
                SensorField(
                    key="pre_regeneration_days",
                    device_class="duration",
                    unit="d",
                    state_class="measurement",
                ),
                SensorField(
                    key="remind_maintenance_days",
                    device_class="duration",
                    unit="d",
                    state_class="measurement",
                ),
                SensorField(key="micro_leak_protection_value", device_class="enum"),
                SensorField(key="velocity", device_class="enum"),
                SensorField(
                    key="life_1",
                    translation_key="life_fcb",
                    device_class="battery",
                    unit="%",
                ),
                SensorField(
                    key="life_2",
                    translation_key="life_ro",
                    device_class="battery",
                    unit="%",
                ),
                SensorField(
                    key="in_tds",
                    device_class="water",
                    unit="mg/L",
                    state_class="measurement",
                ),
                SensorField(
                    key="out_tds",
                    device_class="water",
                    unit="mg/L",
                    state_class="measurement",
                ),
            ),
        },
        "binary_sensors": {
            "add": (
                BinarySensorField(key="heat_status", device_class="running"),
                BinarySensorField(key="lack_water", device_class="problem"),
                BinarySensorField(key="standby_status", device_class="running"),
                BinarySensorField(
                    key="chlorine_sterilization_error", device_class="problem"
                ),
                BinarySensorField(key="rtc_error", device_class="problem"),
                BinarySensorField(key="low_salt", device_class="problem"),
                BinarySensorField(key="no_salt", device_class="problem"),
                BinarySensorField(key="low_battery", device_class="battery"),
                BinarySensorField(key="flowmeter_error", device_class="problem"),
                BinarySensorField(
                    key="salt_level_sensor_error", device_class="problem"
                ),
                BinarySensorField(key="leak_water", device_class="problem"),
                BinarySensorField(key="micro_leak", device_class="problem"),
                BinarySensorField(key="maintenance_remind", device_class="problem"),
            ),
        },
        "switches": {
            "add": (
                SwitchField(key="power", device_class="switch"),
                SwitchField(key="heat", device_class="switch"),
                SwitchField(key="cool", device_class="switch"),
                SwitchField(key="sleep", device_class="switch"),
                SwitchField(key="keep_warm", device_class="switch"),
                SwitchField(key="germicidal", device_class="switch"),
                SwitchField(key="drainage", device_class="switch"),
                SwitchField(key="wash", device_class="switch"),
                SwitchField(key="soften", device_class="switch"),
                SwitchField(key="regeneration", device_class="switch"),
                SwitchField(key="maintenance_reminder_switch", device_class="switch"),
                SwitchField(key="leak_water_protection", device_class="switch"),
                SwitchField(key="micro_leak_protection", device_class="switch"),
                SwitchField(key="cl_sterilization", device_class="switch"),
            ),
        },
        "selects": {
            "add": (
                SelectField(
                    key="heat_start",
                    options={"start": {"heat_start": 1}, "stop": {"heat_start": 0}},
                ),
                SelectField(
                    key="cur_quantify",
                    options={
                        "off_quantify": {"cur_quantify": 0},
                        "small_amount": {"cur_quantify": 21},
                        "normal_amount": {"cur_quantify": 22},
                        "large_amount": {"cur_quantify": 23},
                    },
                ),
            ),
        },
        "numbers": {
            "add": (
                NumberField(
                    key="custom_temperature_1",
                    min=87,
                    max=100,
                    step=1,
                    unit="°C",
                    translation_key="target_temperature",
                    command={"heat_start": 1},
                ),
                NumberField(
                    key="keep_warm_time",
                    min=1,
                    max=24,
                    step=1,
                    unit="h",
                    command={"keep_warm": "on"},
                ),
                NumberField(key="quantify_21", min=500, max=5000, step=500, unit="mL"),
                NumberField(key="quantify_22", min=500, max=5000, step=500, unit="mL"),
                NumberField(key="quantify_23", min=500, max=5000, step=500, unit="mL"),
            ),
        },
        "locks": {
            "add": (LockField(key="lock", translation_key="child_lock"),),
        },
    },
}
