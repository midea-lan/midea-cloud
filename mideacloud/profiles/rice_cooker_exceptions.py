"""Per-model rice cooker profile exceptions."""

from mideacloud.profiles.model import (
    ProfileExceptions,
)

EA_EXCEPTIONS: dict[str, ProfileExceptions] = {
    "61001527": {
        "binary_sensors": {
            "remove": ("top_hot", "flank_hot", "bottom_hot"),
        },
    },
}
