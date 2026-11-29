"""Permanent native regression fixtures; no private workspace required."""

from pathlib import Path

import pytest

from lowkey_xs import extract_project

ROOT = Path(__file__).resolve().parents[2]


@pytest.mark.parametrize(
    ("relative", "counts", "excluded", "configs", "technologies"),
    [
        (
            "studies/diode-cork-coasters/Baird-calavera.xs",
            (24, 30),
            (0, 0),
            (1, 1),
            {"diode"},
        ),
        (
            "studies/sample-created_by/created_by.xs",
            (45,),
            (0,),
            (2,),
            {"inkjet", "diode"},
        ),
        (
            "studies/sample-provenance/Provenance.xs",
            (38,),
            (0,),
            (2,),
            {"inkjet", "diode"},
        ),
        (
            "tests/assets/test-x1-multi.xs",
            (38, 18, 38),
            (0, 0, 0),
            (26, 10, 2),
            {"infrared", "uv", "mopa"},
        ),
        (
            "tests/assets/test-x1-operations.xs",
            (4, 4, 4, 4),
            (0, 0, 0, 0),
            (3, 3, 3, 3),
            {"co2", "diode", "mopa", "uv"},
        ),
        (
            "tests/assets/test-x1-operations-v2.xs",
            (4, 4, 4, 4, 4, 1),
            (0, 0, 2, 1, 4, 0),
            (4, 4, 2, 2, 0, 1),
            {"co2", "diode", "mopa", "uv"},
        ),
    ],
)
def test_native(
    relative: str,
    counts: tuple[int, ...],
    excluded: tuple[int, ...],
    configs: tuple[int, ...],
    technologies: set[str],
) -> None:
    path = ROOT / relative
    before = path.read_bytes()
    project = extract_project(path)
    assert tuple(len(c.artwork) for c in project.canvases) == counts
    assert tuple(len(c.excluded_ids) for c in project.canvases) == excluded
    assert tuple(len(c.configurations) for c in project.canvases) == configs
    assert {k.technology for c in project.canvases for k in c.configurations} == (
        technologies
    )
    for canvas in project.canvases:
        ids = [i for k in canvas.configurations for i in k.display_ids]
        assert len(ids) == len(set(ids))
        assert set(ids) == {a.id for a in canvas.artwork} - set(canvas.excluded_ids)
    assert path.read_bytes() == before


def test_x1_details() -> None:
    assets = ROOT / "tests/assets"
    v1 = extract_project(assets / "test-x1-operations.xs")
    v2 = extract_project(assets / "test-x1-operations-v2.xs")
    assert v1.metadata.raw["projectId"] == v2.metadata.raw["projectId"]
    assert [c.material["id"] for c in v2.canvases] == [1, 1, 1, 3888, 1, 3849]
    assert (
        sum(
            k.operation == "VECTOR_CUTTING"
            for c in v2.canvases
            for k in c.configurations
        )
        == 2
    )
    mopa = next(
        k for k in v2.canvases[2].configurations if k.operation == "BITMAP_ENGRAVING"
    )
    assert mopa.values["frequency"] == 200
    assert mopa.values["pulseWidth"] == 500
    inner = v2.canvases[-1]
    assert inner.mode == "INNER_LASER"
    assert inner.artwork[0].raw["type"] == "BITMAP_3D"
    config = inner.configurations[0]
    assert config.operation == "INNER_BITMAP_ENGRAVING"
    assert config.values["layer_h"] == 0.1
    assert config.values["compensationStrength"] == "standard"
    assert "compensationStrength" not in config.applicable
    multi = extract_project(assets / "test-x1-multi.xs")
    assert multi.canvases[2].material["id"] == 1102
    assert {k.values["frequency"] for k in multi.canvases[2].configurations} == {
        80,
        300,
    }
