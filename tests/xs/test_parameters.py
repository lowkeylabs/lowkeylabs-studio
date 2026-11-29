from lowkey_xs.parameters import (
    applicable_parameters,
    parameter_applicability,
    parameter_definition,
)
from lowkey_xs.records import Record


def test_parameter_definitions() -> None:
    density = parameter_definition("density")
    assert density is not None and density.unit == "lines/cm"
    pulse = parameter_definition("pulseWidth")
    assert pulse is not None and pulse.unit is None
    assert parameter_definition("unknown") is None


def test_conditional_parameters() -> None:
    values: Record = {
        "frequency": 40,
        "pulseWidth": 200,
        "enableKerf": False,
        "kerfDistance": 0.26,
        "ramp": False,
        "ramp_length": 0.5,
        "defocus": False,
        "defocus_distance": 8,
        "unknown": 17,
    }
    before = values.copy()
    result = applicable_parameters(values, "co2", "VECTOR_CUTTING")
    assert result == {
        "enableKerf": False,
        "ramp": False,
        "defocus": False,
        "unknown": 17,
    }
    assert values == before
    values["enableKerf"] = True
    assert (
        applicable_parameters(values, "co2", "VECTOR_CUTTING")["kerfDistance"] == 0.26
    )


def test_unverified_dot_semantics() -> None:
    values: Record = {"speed": 80, "bitmapEngraveMode": "dot", "frequency": 40}
    op = "INNER_BITMAP_ENGRAVING"
    assert parameter_applicability("speed", values, "uv", op) == "undetermined"
    assert parameter_applicability("frequency", values, "uv", op) == "applicable"
    assert applicable_parameters(values, "uv", op) == values
