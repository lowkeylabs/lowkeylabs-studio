"""Source association contracts, independent of acquisition and rendering."""

from pathlib import Path

import pytest

from lowkey_studies.config_loader import load_config
from lowkey_studies.source_association import (
    SourceAssociation,
    association_state,
    identify_source,
    read_association,
)


def test_states() -> None:
    assert association_state(read_association({"filename": "a.xs"})) == "independent"
    record = {"source": "projects", "source-path": "a/b.xs"}
    assert association_state(read_association(record)) == "archived"
    live = read_association({**record, "refresh": True})
    assert live is not None
    assert association_state(live) == "live"
    assert read_association(live.metadata()) == live


@pytest.mark.parametrize(
    "path", ["", "/a", "../a", "a/../b", "a//b", "a/./b", "C:/a", "a\\b", "a/"]
)
def test_invalid_path(path: str) -> None:
    with pytest.raises(ValueError):
        SourceAssociation("projects", path)


@pytest.mark.parametrize(
    "record",
    [
        {"refresh": True},
        {"refresh": "true"},
        {"refresh": 1},
        {"refresh": None},
        {"source": "projects"},
        {"source-path": "a.xs"},
        {"source": "../projects", "source-path": "a.xs"},
    ],
)
def test_invalid_metadata(record: dict[str, object]) -> None:
    with pytest.raises(ValueError):
        read_association(record)


def test_containment(tmp_path: Path) -> None:
    (tmp_path / "projects/nested").mkdir(parents=True)
    (tmp_path / "camera").mkdir()
    (tmp_path / "projects-other").mkdir()
    (tmp_path / "studio.toml").write_text(
        '[sources.projects]\npath = "projects"\n'
        '[sources.zalias]\npath = "projects"\n'
        '[sources.nested]\npath = "projects/nested"\n'
        '[sources.camera]\npath = "camera"\n'
        '[sources.missing]\npath = "missing"\n',
        encoding="utf-8",
    )
    config = load_config(tmp_path)
    for relative, requested, expected in (
        ("projects/nested/a.xs", "projects", SourceAssociation("nested", "a.xs")),
        ("projects/a.xs", "zalias", SourceAssociation("zalias", "a.xs")),
        ("projects/a.xs", None, SourceAssociation("projects", "a.xs")),
        ("camera/a.jpg", "projects", SourceAssociation("camera", "a.jpg")),
        ("projects-other/a.xs", "projects", None),
    ):
        selected = tmp_path / relative
        selected.write_bytes(b"original")
        assert identify_source(config, selected, requested=requested) == expected
        assert selected.read_bytes() == b"original"


def test_resolved_containment(tmp_path: Path) -> None:
    root = tmp_path / "projects"
    root.mkdir()
    outside = tmp_path / "outside.xs"
    outside.touch()
    link = root / "link.xs"
    link.symlink_to(outside)
    (tmp_path / "studio.toml").write_text(
        '[sources.projects]\npath = "projects"\n', encoding="utf-8"
    )
    assert identify_source(load_config(tmp_path), link) is None
