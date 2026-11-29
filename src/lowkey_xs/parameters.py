"""Conservative parameter semantics; never substitute manufacturing defaults."""

from dataclasses import dataclass
from typing import Literal

from lowkey_xs.records import Record

Applicability = Literal["applicable", "inapplicable", "undetermined"]


@dataclass(frozen=True)
class ParameterDefinition:
    label: str
    unit: str | None = None


DEFINITIONS: dict[str, ParameterDefinition] = {
    "power": ParameterDefinition("Power", "%"),
    "speed": ParameterDefinition("Speed", "mm/s"),
    "repeat": ParameterDefinition("Passes", "count"),
    "density": ParameterDefinition("Density", "lines/cm"),
    "dpi": ParameterDefinition("Resolution", "dots/inch"),
    "frequency": ParameterDefinition("Frequency", "kHz"),
    "pulseWidth": ParameterDefinition("Pulse width"),
    "airPump": ParameterDefinition("Air assist"),
    "dotDuration": ParameterDefinition("Dot duration"),
    "layer_h": ParameterDefinition("Layer height"),
    "defocus_distance": ParameterDefinition("Defocus distance"),
    "kerfDistance": ParameterDefinition("Kerf distance"),
    "compensationStrength": ParameterDefinition("Compensation strength"),
    "bitmapMode": ParameterDefinition("Bitmap mode"),
    "bitmapEngraveMode": ParameterDefinition("Bitmap engraving mode"),
}


def parameter_definition(name: str) -> ParameterDefinition | None:
    return DEFINITIONS.get(name)


def parameter_applicability(
    name: str, values: Record, technology: str | None, operation: str
) -> Applicability:
    """Classify only supported rules; unknowns are not silently discarded."""
    if name in {"frequency", "pulseWidth"} and technology in {"co2", "diode", "inkjet"}:
        return "inapplicable"
    dependencies = {
        "defocus_distance": "defocus",
        "kerfDistance": "enableKerf",
        "compensationStrength": "depthCompensation",
        "ramp_length": "ramp",
        "ramp_min_power": "ramp",
        "ramp_outer_edge": "ramp",
    }
    flag = dependencies.get(name)
    if flag is not None and values.get(flag) is False:
        return "inapplicable"
    if name not in values or values[name] is None:
        return "undetermined"
    if name in {"power", "repeat"} and technology in {
        "co2",
        "diode",
        "mopa",
        "uv",
        "infrared",
    }:
        return "applicable"
    if name == "frequency" and technology in {"mopa", "uv", "infrared"}:
        return "applicable"
    if name == "pulseWidth" and technology == "mopa":
        return "applicable"
    if name == "speed" and operation in {
        "VECTOR_ENGRAVING",
        "VECTOR_CUTTING",
        "FILL_VECTOR_ENGRAVING",
    }:
        return "applicable"
    if name == "density" and operation == "FILL_VECTOR_ENGRAVING":
        return "applicable"
    return "undetermined"


def applicable_parameters(
    values: Record, technology: str | None, operation: str
) -> Record:
    """Compatibility projection: retain undetermined fields pending evidence."""
    return {
        name: value
        for name, value in values.items()
        if parameter_applicability(name, values, technology, operation)
        != "inapplicable"
    }
