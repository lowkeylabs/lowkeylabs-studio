"""Contracts for resolved XS configuration presentation."""

from pathlib import Path

from lowkey_studies.xs_presentation import configuration_table
from lowkey_xs import Canvas, Configuration, extract_project
from lowkey_xs.parameters import applicable_parameters


def config(technology: str, values: dict[str, object]) -> Configuration:
    operation = "FILL_VECTOR_ENGRAVING"
    return Configuration(
        operation,
        None,
        technology,
        55 if technology == "co2" else 5,
        values,
        applicable_parameters(values, technology, operation),
        ("a", "b"),
    )


def canvas(*configs: Configuration) -> Canvas:
    return Canvas("c", {}, (), "LASER_PLANE", {}, {}, configs, (), ())


def test_dynamic_columns_and_states() -> None:
    markup = configuration_table(
        canvas(
            config("co2", {"power": 0, "frequency": 99, "airPump": False}),
            config("uv", {"power": 45, "frequency": 40, "speed": None}),
        )
    )
    assert "Power (%)" in markup
    assert "Frequency (kHz)" in markup
    assert "Air assist (unit unverified)" in markup
    assert "<td>0</td>" in markup
    assert "<td>No (?)</td>" in markup
    assert "<td>—</td>" in markup
    assert "<td>Missing</td>" in markup
    assert "<td>Unknown</td>" in markup
    assert "<td>40</td>" in markup
    assert "<td>99</td>" not in markup
    assert markup.count("<tr>") == 3


def test_inapplicable_only_column_omitted() -> None:
    markup = configuration_table(canvas(config("co2", {"frequency": 99})))
    assert "Frequency" not in markup


def test_escaping_and_unknown_parameter() -> None:
    markup = configuration_table(canvas(config("<laser>", {"<key>": "<value>"})))
    assert "&lt;laser&gt;" in markup
    assert "&lt;key&gt;" in markup
    assert "&lt;value&gt; (?)" in markup
    assert "<value>" not in markup


def test_empty_canvas() -> None:
    assert "No resolved processing configurations" in configuration_table(canvas())


def test_native_table_is_deterministic() -> None:
    path = Path(__file__).parent / "assets" / "test-x1-multi.xs"
    before = path.read_bytes()
    project = extract_project(path)
    for item in project.canvases:
        markup = configuration_table(item)
        assert markup == configuration_table(item)
        if item.configurations:
            assert markup.count("<tr>") == len(item.configurations) + 1
    assert path.read_bytes() == before
