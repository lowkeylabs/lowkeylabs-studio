"""Normalization transaction tests."""

from pathlib import Path

import pytest

from lowkey_studies.metadata_policy import DEFAULT
from lowkey_studies.normalization_apply import apply_normalization, plan_normalization


def test_preview_and_apply(tmp_path: Path) -> None:
    path = tmp_path / "index.qmd"
    before = b"---\ntitle: A\n---\nBody\n"
    path.write_bytes(before)
    changes = plan_normalization((path,), DEFAULT)
    assert len(changes) == 1
    assert path.read_bytes() == before
    assert apply_normalization(changes) == 1
    assert path.read_bytes() == changes[0].after
    assert plan_normalization((path,), DEFAULT) == ()


def test_stale_batch(tmp_path: Path) -> None:
    paths = (tmp_path / "a.qmd", tmp_path / "b.qmd")
    before = b"---\ntitle: A\n---\n"
    for path in paths:
        path.write_bytes(before)
    changes = plan_normalization(paths, DEFAULT)
    paths[1].write_bytes(before + b"New body\n")
    with pytest.raises(ValueError, match="changed since preview"):
        apply_normalization(changes)
    assert paths[0].read_bytes() == before


def test_symlink_rejected(tmp_path: Path) -> None:
    target = tmp_path / "target.qmd"
    target.write_bytes(b"---\ntitle: A\n---\n")
    link = tmp_path / "index.qmd"
    link.symlink_to(target)
    with pytest.raises(ValueError, match="regular document"):
        plan_normalization((link,), DEFAULT)
