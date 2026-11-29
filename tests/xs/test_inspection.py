import json
from pathlib import Path

import pytest

from lowkey_studies.inspection import (
    inspect_project,
    report,
)
from lowkey_studies.reporting import render_text
from lowkey_xs import extract_project


@pytest.mark.parametrize("level", ["summary", "detail", "raw"])
def test_inspection(xs_path: Path, level: str) -> None:
    before = xs_path.read_bytes()

    output = inspect_project(xs_path, level, "json")

    assert output == inspect_project(xs_path, level, "json")
    assert xs_path.read_bytes() == before
    assert '"artwork_count": 4' in output
    assert '"technology": "uv"' in output
    assert '"power": 30' in output
    assert '"excluded_count": 2' in output
    assert ('"resolved"' in output) == (level != "summary")
    assert ('"native_device"' in output) == (level == "raw")
    assert '"preview"' not in output
    assert json.dumps(json.loads(output), sort_keys=True)


@pytest.mark.parametrize("level", ["summary", "detail", "raw"])
def test_text_inspection(xs_path: Path, level: str) -> None:
    before = xs_path.read_bytes()

    output = inspect_project(xs_path, level, "text")

    assert output == inspect_project(xs_path, level, "text")
    assert xs_path.read_bytes() == before
    assert "Artwork objects: 4" in output
    assert "Technology: UV" in output
    assert "Power: 30" in output
    assert "Excluded objects: 2" in output
    assert "Saved fabrication configuration" in output
    assert "canvases: [" not in output
    assert '"technology":' not in output
    assert ("Resolved settings:" in output) == (level != "summary")
    assert ("Native device record:" in output) == (level == "raw")


def test_summary_selection(xs_path: Path) -> None:
    project = extract_project(xs_path)

    summary = json.dumps(report(project, "summary"))
    detail = json.dumps(report(project, "detail"))

    assert '"laser_id"' not in summary
    assert '"display_ids"' not in summary
    assert '"resolved"' not in summary

    assert '"laser_id"' in detail
    assert '"display_ids"' in detail
    assert '"resolved"' in detail

    assert "1 inactive binding" in summary
    assert "Inactive binding:" not in summary
    assert "Inactive binding:" in detail


def test_text_summary_exact() -> None:
    data: dict[str, object] = {
        "name": "Example",
        "equipment": "M2",
        "canvas_count": 1,
        "artwork_count": 24,
        "technologies": ["diode"],
        "canvases": [
            {
                "title": "Front",
                "material": {"id": 145},
                "mode": "LASER_FIXTURE",
                "artwork_count": 24,
                "excluded_count": 0,
                "configurations": [
                    {
                        "operation": "FILL_VECTOR_ENGRAVING",
                        "technology": "diode",
                        "nominal_power_w": 20,
                        "object_count": 24,
                        "applicable": {
                            "power": 20,
                            "speed": 260,
                            "density": 100,
                            "repeat": 1,
                            "airPump": 50,
                        },
                    }
                ],
                "diagnostics": ["11 inactive bindings"],
            }
        ],
        "notice": ("Saved fabrication configuration, not evidence of execution."),
    }

    expected = """Project: Example
Equipment: M2
Canvases: 1
Artwork objects: 24
Technologies: Diode

Canvas: Front
  Material:
    ID: 145
  Mode: LASER_FIXTURE
  Artwork objects: 24
  Excluded objects: 0

  Configuration 1
    Operation: Filled vector engraving
    Technology: Diode
    Nominal laser power: 20 W
    Objects: 24
    Processing settings:
      Power: 20
      Speed: 260
      Density: 100
      Passes: 1
      Air assist: 50
  diagnostics: 11 inactive bindings

Saved fabrication configuration, not evidence of execution."""

    assert render_text(data) == expected


def test_unknown_values() -> None:
    data: dict[str, object] = {
        "technology": "unknown-laser",
        "operation": "UNKNOWN_OPERATION",
        "speed": None,
        "enabled": False,
        "diagnostics": [],
    }

    assert render_text(data) == (
        "Technology: unknown-laser\n"
        "Operation: UNKNOWN_OPERATION\n"
        "Speed: Unknown\n"
        "enabled: No\n"
        "diagnostics: None"
    )


def test_control_characters() -> None:
    data: dict[str, object] = {
        "name": "Example\x1b[31m\nProject",
    }

    assert render_text(data) == ("Project: Example\\u001b[31m\\u000aProject")


def test_invalid_level(xs_path: Path) -> None:
    with pytest.raises(ValueError, match="Unknown inspection level"):
        inspect_project(xs_path, "invalid", "text")


def test_invalid_format(xs_path: Path) -> None:
    with pytest.raises(ValueError, match="Unknown inspection format"):
        inspect_project(xs_path, "summary", "invalid")
