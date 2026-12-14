"""Explicit viewer parameter selection, independent of raw extraction."""

from lowkey_xs.models import Configuration
from lowkey_xs.parameters import parameter_applicability

LABELS = {
    "colorDensity": "Color density (%)",
    "brightness": "Brightness (%)",
    "dpiX": "Horizontal resolution (dpi)",
    "dpiY": "Vertical resolution (dpi)",
    "bitmapScanMode": "Scan mode",
    "scanAngle": "Scan angle (unit unverified)",
}


def parameter_keys(config: Configuration) -> tuple[str, ...]:
    """Select known relevant fields without inventing absent settings."""
    operation = config.operation
    technology = config.technology
    if operation == "INK_PRINT":
        keys = (
            "colorDensity",
            "brightness",
            "dpi",
            "dpiX",
            "dpiY",
            "repeat",
            "bitmapMode",
        )
    elif technology in {"co2", "diode", "mopa", "uv", "infrared"}:
        keys = ("power", "speed", "repeat")
        if operation in {"FILL_VECTOR_ENGRAVING", "BITMAP_ENGRAVING"}:
            keys += ("density", "dpi", "dpiX", "dpiY", "bitmapScanMode", "scanAngle")
        if operation == "BITMAP_ENGRAVING":
            keys += ("bitmapMode", "bitmapEngraveMode")
        if technology in {"mopa", "uv", "infrared"}:
            keys += ("frequency",)
        if technology == "mopa":
            keys += ("pulseWidth",)
        if technology in {"co2", "diode"}:
            keys += ("airPump",)
        keys += ("defocus_distance",)
        if operation == "VECTOR_CUTTING":
            keys += ("kerfDistance",)
        if operation == "INNER_BITMAP_ENGRAVING":
            keys += ("dotDuration", "layer_h", "compensationStrength")
    else:
        keys = ()
    return tuple(
        key
        for key in keys
        if key in config.values
        and parameter_applicability(key, config.values, technology, operation)
        != "inapplicable"
    )
