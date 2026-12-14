"""Independent XS viewer composition contracts."""

from pathlib import Path
from shutil import copyfile

import pytest

from lowkey_studies.xs_viewer import xs_viewer


def test_empty_viewer(tmp_path: Path) -> None:
    host = tmp_path / "index.qmd"
    assert xs_viewer({}, host, {}) == ""
    assert xs_viewer({}, host, {"mode": "all"}) == ""
    diagnostic = xs_viewer({}, host, {"mode": "diagnostic"})
    assert "## Xtool XS Project Files" in diagnostic
    assert "available: 0" in diagnostic


def test_disabled_viewer(tmp_path: Path) -> None:
    settings = {"sections": {"xs-viewer": {"enabled": False}}}
    assert xs_viewer({"studio-resources": 42}, tmp_path / "index.qmd", settings) == ""


@pytest.mark.parametrize("value", ["false", 0, None])
def test_invalid_notes_setting(tmp_path: Path, value: object) -> None:
    settings = {"sections": {"xs-viewer": {"show-notes": value}}}
    with pytest.raises(ValueError, match="show-notes"):
        xs_viewer({}, tmp_path / "index.qmd", settings)


def test_multiple_projects_and_failure(tmp_path: Path) -> None:
    fixture = Path(__file__).parent / "assets" / "test-x1-multi.xs"
    for name in ("first.xs", "last.XS"):
        copyfile(fixture, tmp_path / name)
    (tmp_path / "broken.xs").write_bytes(b"invalid")
    metadata = {
        "studio-resources": [
            {"type": "project", "filename": name}
            for name in ("first.xs", "broken.xs", "missing.xs", "last.XS")
        ]
    }
    host = tmp_path / "index.qmd"
    before = {p.name: p.read_bytes() for p in tmp_path.iterdir()}
    output = xs_viewer(metadata, host, {})
    assert output.index("first.xs") < output.index("last.XS")
    assert "broken.xs" not in output
    assert "missing.xs" not in output
    assert output.count("<table ") >= 2
    assert output.count('class="studio-xs-canvas"') >= 2
    assert "Canvas preview unavailable" not in output
    assert output.count("<style>") == 1
    assert "## Xtool XS Project Files" in output
    diagnostic = xs_viewer(metadata, host, {"mode": "diagnostic"})
    assert "available: 2" in diagnostic
    assert "broken.xs" in diagnostic
    assert "missing.xs" in diagnostic
    assert str(tmp_path) not in diagnostic
    assert before == {p.name: p.read_bytes() for p in tmp_path.iterdir()}
