"""Per-model heat pump profile exceptions."""

from mideacloud.profiles.model import (
    ClimateField,
    NumberField,
    ProfileExceptions,
    SensorField,
    SwitchField,
)

C3_EXCEPTIONS: dict[str, ProfileExceptions] = {
    "171000AU": {
        "queries": ({}, {"query_type": 2}),
        "sensors": {
            "add": (
                SensorField(key="mode", device_class="enum"),
                SensorField(
                    key="set_temperature",
                    device_class="temperature",
                    unit="°C",
                    state_class="measurement",
                ),
                SensorField(
                    key="twin_temp",
                    device_class="temperature",
                    unit="°C",
                    state_class="measurement",
                    translation_key="inlet_water_temperature",
                ),
                SensorField(
                    key="twout_temp",
                    device_class="temperature",
                    unit="°C",
                    state_class="measurement",
                    translation_key="outlet_water_temperature",
                ),
                SensorField(
                    key="t4_temp",
                    device_class="temperature",
                    unit="°C",
                    state_class="measurement",
                    translation_key="outside_temperature",
                ),
                SensorField(
                    key="total_kwh",
                    device_class="energy",
                    unit="kWh",
                    state_class="total_increasing",
                ),
            ),
            "remove": ("run_mode_set", "room_temp_set", "t4", "tank_actual_temp"),
        },
        "switches": {
            "add": (
                SwitchField(key="force_heat", device_class="switch"),
                SwitchField(key="mute_en", device_class="switch"),
            ),
            "remove": ("fastdhw_state", "forcetbh_state"),
        },
        "climates": {
            "add": (
                ClimateField(
                    key="Water",
                    translation_key="water",
                    power="mode",
                    hvac_modes={
                        "off": {"mode": "off"},
                        "heat": {"mode": "heat"},
                        "cool": {"mode": "cool"},
                    },
                    target_temperature="set_temperature",
                    current_temperature="twout_temp",
                    min_temp="t5s_min",
                    max_temp="t5s_max",
                    precision=1,
                    preset_modes={"pump": {"mode": "waterpump"}},
                ),
            ),
            "remove": ("Zone1", "DHW"),
        },
    },
    "subtype:513": {
        "queries": ({}, {"query_type": 2}),
        "sensors": {
            "add": (
                SensorField(key="mode", device_class="enum"),
                SensorField(
                    key="set_temperature",
                    device_class="temperature",
                    unit="°C",
                    state_class="measurement",
                ),
                SensorField(
                    key="twin_temp",
                    device_class="temperature",
                    unit="°C",
                    state_class="measurement",
                    translation_key="inlet_water_temperature",
                ),
                SensorField(
                    key="twout_temp",
                    device_class="temperature",
                    unit="°C",
                    state_class="measurement",
                    translation_key="outlet_water_temperature",
                ),
                SensorField(
                    key="t4_temp",
                    device_class="temperature",
                    unit="°C",
                    state_class="measurement",
                    translation_key="outside_temperature",
                ),
                SensorField(
                    key="total_kwh",
                    device_class="energy",
                    unit="kWh",
                    state_class="total_increasing",
                ),
            ),
            "remove": ("run_mode_set", "room_temp_set", "t4", "tank_actual_temp"),
        },
        "switches": {
            "add": (
                SwitchField(key="force_heat", device_class="switch"),
                SwitchField(key="mute_en", device_class="switch"),
            ),
            "remove": ("fastdhw_state", "forcetbh_state"),
        },
        "climates": {
            "add": (
                ClimateField(
                    key="Water",
                    translation_key="water",
                    power="mode",
                    hvac_modes={
                        "off": {"mode": "off"},
                        "heat": {"mode": "heat"},
                        "cool": {"mode": "cool"},
                    },
                    target_temperature="set_temperature",
                    current_temperature="twout_temp",
                    min_temp="t5s_min",
                    max_temp="t5s_max",
                    precision=1,
                    preset_modes={"pump": {"mode": "waterpump"}},
                ),
            ),
            "remove": ("Zone1", "DHW"),
        },
    },
    "17100003": {
        "numbers": {
            "add": (
                NumberField(
                    key="zone1_cooling_temperature",
                    attribute="zone1_temp_set",
                    min="zone1_cool_min_set_temp",
                    max="zone1_cool_max_set_temp",
                    step=1,
                    unit="°C",
                    device_class="temperature",
                ),
                NumberField(
                    key="zone2_cooling_temperature",
                    attribute="zone2_temp_set",
                    min="zone2_cool_min_set_temp",
                    max="zone2_cool_max_set_temp",
                    step=1,
                    unit="°C",
                    device_class="temperature",
                ),
            ),
        },
        "climates": {
            "add": (
                ClimateField(
                    key="Zone2",
                    translation_key="zone2",
                    power="zone2_power_state",
                    hvac_modes={
                        "off": {"zone2_power_state": "off"},
                        "heat": {"zone2_power_state": "on"},
                    },
                    target_temperature="zone2_temp_set",
                    min_temp="zone2_heat_min_set_temp",
                    max_temp="zone2_heat_max_set_temp",
                    precision=0.5,
                ),
            ),
        },
    },
}
