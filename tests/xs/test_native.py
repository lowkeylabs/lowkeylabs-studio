"""Native regression checks; optional X1 files remain local until authorized."""

import os
from pathlib import Path

import pytest

from lowkey_xs import extract_project

ROOT = Path(__file__).resolve().parents[2]


@pytest.mark.parametrize(
    ("relative", "local", "counts", "technologies"),
    [
        (
            "studies/diode-cork-coasters/Baird-calavera.xs",
            "Baird-calavera.xs",
            (24, 30),
            {"diode"},
        ),
        (
            "studies/sample-created_by/created_by.xs",
            "Ornament By.xs",
            (45,),
            {"inkjet", "diode"},
        ),
        (
            "studies/sample-provenance/Provenance.xs",
            "Provenance.xs",
            (38,),
            {"inkjet", "diode"},
        ),
        ("", "Baird-cat-coaster.xs", (4,), {"co2"}),
        ("", "test-x1-multi.xs", (38, 18, 38), {"infrared", "uv", "mopa"}),
    ],
)
def test_native(
    relative: str, local: str, counts: tuple[int, ...], technologies: set[str]
) -> None:
    directory = os.environ.get("LKS_XS_FIXTURES")
    path = Path(directory) / local if directory else ROOT / relative
    if not directory and not relative:
        pytest.skip("Set LKS_XS_FIXTURES for local X1 fixtures")
    before = path.read_bytes()
    project = extract_project(path)
    assert tuple(len(c.artwork) for c in project.canvases) == counts
    assert {
        k.technology for c in project.canvases for k in c.configurations
    } == technologies
    assert (
        tuple(
            sum(len(k.display_ids) for k in c.configurations) for c in project.canvases
        )
        == counts
    )
    assert path.read_bytes() == before
    if local == "Baird-cat-coaster.xs":
        canvas = project.canvases[0]
        assert canvas.material["id"] == 145
        assert {k.values["speed"] for k in canvas.configurations} == {280, 600}
    if local == "test-x1-multi.xs":
        assert project.canvases[2].material["id"] == 1102
        assert {k.values["frequency"] for k in project.canvases[2].configurations} == {
            80,
            300,
        }
