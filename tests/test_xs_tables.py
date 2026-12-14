"""Contracts for concise, canvas-oriented XS process presentation."""

from pathlib import Path

from lowkey_studies.xs_presentation import canvas_summary, configuration_table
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


def test_fixed_summary_columns_and_values() -> None:
    markup = configuration_table(
        canvas(
            config("co2", {"power": 0, "frequency": 99, "airPump": False}),
            config("uv", {"power": 45, "frequency": 40, "speed": None}),
        )
    )
    for heading in (
        "Mode",
        "Process",
        "Power (%)",
        "Speed (mm/s)",
        "LPC",
        "Air assist",
    ):
        assert f">{heading}</th>" in markup
    assert "Frequency" not in markup
    assert "<td>0</td>" in markup
    assert "<td>No</td>" in markup
    assert "<td>45</td>" in markup
    assert "<td>-</td>" in markup
    assert markup.count("<table ") == 1
    assert markup.count("<tr") == 3  # Header and two process rows.


def test_inapplicable_parameters_not_reported() -> None:
    markup = configuration_table(canvas(config("co2", {"frequency": 99})))
    assert "Frequency" not in markup
    assert "99" not in markup
    assert "<td>-</td>" in markup


def test_escaping_and_unknown_parameter() -> None:
    markup = configuration_table(canvas(config("<laser>", {"<key>": "<value>"})))
    assert "&lt;laser&gt;" in markup
    assert "&lt;key&gt;" not in markup
    assert "&lt;value&gt;" not in markup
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
        expected = len(item.configurations) + sum(
            c.state == "ignored" for c in item.inactive_configurations
        )
        assert markup.count("<table ") == (1 if expected else 0)
        assert markup.count("<tbody>") == (1 if expected else 0)
        assert markup.count("<tr") == (expected + 1 if expected else 0)
    assert path.read_bytes() == before


def test_tk_shield_presentation() -> None:
    path = Path(__file__).parent / "assets" / "tk-shield.xs"
    before = path.read_bytes()
    sticker, coaster = extract_project(path).canvases
    markup = configuration_table(sticker)
    assert markup.count("<table ") == 1
    assert "Diode 20 W" in markup
    assert "<td>Cut</td>" in markup
    assert "Inkjet" in markup
    assert "Print (ignored)" in markup
    assert "Color density" not in markup
    assert "processHead" not in markup
    assert "powerCutoffType" not in markup
    assert markup.count("<tr") == 3
    markup = configuration_table(coaster)
    assert markup.count("<table ") == 1
    assert "Diode 10 W" in markup
    assert "<td>Score</td>" in markup
    assert "<td>Engrave</td>" in markup
    assert "<td>160</td>" in markup
    assert "(hidden)" not in markup
    assert "Engrave (hidden)" in configuration_table(coaster, diagnostic=True)
    assert path.read_bytes() == before


def test_canvas_summary_is_separate_and_has_no_false_preview() -> None:
    path = Path(__file__).parent / "assets" / "tk-shield.xs"
    sticker, coaster = extract_project(path).canvases
    for number, item, title in ((1, sticker, "Sticker"), (2, coaster, "Coaster")):
        markup = canvas_summary(item, number)
        assert f"<h4>{title}</h4>" in markup
        assert 'class="studio-xs-canvas"' in markup
        assert "Canvas preview unavailable" not in markup
        assert "<img" not in markup
        assert markup.count("<table ") == 1
