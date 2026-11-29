"""Render structured inspection reports as readable plain text."""

from collections.abc import Mapping, Sequence
from typing import cast

LABELS = {
    "name": "Project",
    "equipment": "Equipment",
    "canvas_count": "Canvases",
    "artwork_count": "Artwork objects",
    "technologies": "Technologies",
    "title": "Title",
    "mode": "Mode",
    "material": "Material",
    "excluded_count": "Excluded objects",
    "operation": "Operation",
    "technology": "Technology",
    "nominal_power_w": "Nominal laser power",
    "object_count": "Objects",
    "applicable": "Processing settings",
    "resolved": "Resolved settings",
    "power": "Power",
    "speed": "Speed",
    "density": "Density",
    "repeat": "Passes",
    "airPump": "Air assist",
    "frequency": "Frequency",
    "pulseWidth": "Pulse width",
    "dpi": "DPI",
    "dpiX": "Horizontal DPI",
    "dpiY": "Vertical DPI",
    "bitmapMode": "Bitmap mode",
    "defocus_distance": "Defocus distance",
    "laser_id": "Native laser ID",
    "id": "ID",
    "project_id": "Project ID",
    "format_version": "Format version",
    "display_ids": "Artwork IDs",
    "excluded_ids": "Excluded artwork IDs",
    "cover_present": "Cover present",
    "native_project": "Native project record",
    "native_device": "Native device record",
    "native_canvas": "Native canvas record",
    "native_artwork": "Native artwork records",
}

TECHNOLOGIES = {
    "diode": "Diode",
    "co2": "CO2",
    "uv": "UV",
    "mopa": "MOPA",
    "fiber": "Fiber",
    "inkjet": "Inkjet",
}

OPERATIONS = {
    "VECTOR_CUTTING": "Vector cutting",
    "VECTOR_ENGRAVING": "Vector engraving",
    "FILL_VECTOR_ENGRAVING": "Filled vector engraving",
    "BITMAP_ENGRAVING": "Bitmap engraving",
    "INK_PRINT": "Inkjet printing",
}


def _safe(value: str) -> str:
    """Escape non-printable characters in native strings."""
    return "".join(
        character if character.isprintable() else f"\\u{ord(character):04x}"
        for character in value
    )


def _label(key: str) -> str:
    """Provide a readable label while retaining unknown field names."""
    return LABELS.get(key, _safe(key))


def _scalar(value: object, key: str = "") -> str:
    """Render a scalar without introducing fabrication defaults."""
    if value is None:
        return "Unknown"

    if isinstance(value, bool):
        return "Yes" if value else "No"

    if isinstance(value, str):
        if key in ("technology", "technologies"):
            value = TECHNOLOGIES.get(value, value)
        elif key == "operation":
            value = OPERATIONS.get(value, value)
        return _safe(value)

    if isinstance(value, (int, float)):
        if key == "nominal_power_w":
            return f"{value} W"
        return str(value)

    return _safe(str(value))


def _mapping(
    value: Mapping[str, object],
    depth: int,
) -> list[str]:
    lines: list[str] = []

    for key, item in value.items():
        lines.extend(_field(key, item, depth))

    return lines


def _sequence(
    key: str,
    values: Sequence[object],
    depth: int,
) -> list[str]:
    indent = "  " * depth
    label = _label(key)

    if not values:
        return [f"{indent}{label}: None"]

    if key == "canvases":
        lines: list[str] = []

        for number, value in enumerate(values, start=1):
            if isinstance(value, Mapping):
                canvas = cast(Mapping[str, object], value)
                title = canvas.get("title")

                if title is None:
                    title = str(number)

                lines.append("")
                lines.append(f"{indent}Canvas: {_scalar(title)}")

                fields = {
                    field: item for field, item in canvas.items() if field != "title"
                }

                lines.extend(_mapping(fields, depth + 1))
            else:
                lines.append(f"{indent}Canvas {number}: {_scalar(value)}")

        return lines

    if key == "configurations":
        lines = []

        for number, value in enumerate(values, start=1):
            lines.append("")
            lines.append(f"{indent}Configuration {number}")

            if isinstance(value, Mapping):
                lines.extend(
                    _mapping(
                        cast(Mapping[str, object], value),
                        depth + 1,
                    )
                )
            else:
                lines.append(f"{indent}  {_scalar(value)}")

        return lines

    if all(not isinstance(value, (Mapping, list, tuple)) for value in values):
        if key == "diagnostics" and len(values) > 1:
            return [
                f"{indent}Diagnostics:",
                *(f"{indent}  - {_scalar(value)}" for value in values),
            ]

        rendered = ", ".join(_scalar(value, key) for value in values)
        return [f"{indent}{label}: {rendered}"]

    lines = [f"{indent}{label}:"]

    for number, value in enumerate(values, start=1):
        lines.extend(_field(str(number), value, depth + 1))

    return lines


def _field(
    key: str,
    value: object,
    depth: int,
) -> list[str]:
    indent = "  " * depth
    label = _label(key)

    if key == "notice":
        return ["", f"{indent}{_scalar(value)}"]

    if isinstance(value, Mapping):
        fields = cast(Mapping[str, object], value)

        if not fields:
            return [f"{indent}{label}: None"]

        return [
            f"{indent}{label}:",
            *_mapping(fields, depth + 1),
        ]

    if isinstance(value, (list, tuple)):
        return _sequence(
            key,
            cast(Sequence[object], value),
            depth,
        )

    return [f"{indent}{label}: {_scalar(value, key)}"]


def render_text(report: Mapping[str, object]) -> str:
    """Render a report without exposing JSON serialization syntax."""
    return "\n".join(_mapping(report, 0))
