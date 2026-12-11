from datetime import datetime
from pathlib import Path

import pytest

from lowkey_studies.creation import create_note, note_folder


@pytest.mark.parametrize(
    ("name", "expected"),
    [
        (None, "note-20261208-053142"),
        ("UV copper deep engrave", "uv-copper-deep-engrave"),
        ("  Copper & UV  ", "copper-uv"),
    ],
)
def test_folder(name: str | None, expected: str) -> None:
    assert note_folder(name, now=datetime(2026, 12, 8, 5, 31, 42)) == expected


@pytest.mark.parametrize("name", ["", "../escape", "a/b", "a\\b", "!!!"])
def test_invalid_folder(name: str) -> None:
    with pytest.raises(ValueError):
        note_folder(name)


def test_copy(tmp_path: Path) -> None:
    notes = tmp_path / "notes"
    notes.mkdir()
    template = notes / "_index.qmd"
    original = b"---\r\ntitle: prompt\r\n---\r\n\r\nBody\r\n"
    template.write_bytes(original)
    result = create_note(tmp_path, "Copper")
    assert result == notes / "copper" / "index.qmd"
    assert result.read_bytes() == original
    assert template.read_bytes() == original
    second = create_note(tmp_path, "Copper")
    assert second == notes / "copper-1" / "index.qmd"
    assert second.read_bytes() == original
    assert result.read_bytes() == original


@pytest.mark.parametrize(
    "source",
    [
        None,
        b"body",
        b"---\n[bad]\n---\n",
        b"---\ntitle: x\ntitle: y\n---\n",
        b"---\ntitle: x\n",
    ],
)
def test_bad_template(tmp_path: Path, source: bytes | None) -> None:
    notes = tmp_path / "notes"
    notes.mkdir()
    if source is not None:
        (notes / "_index.qmd").write_bytes(source)
    with pytest.raises((ValueError, FileNotFoundError)):
        create_note(tmp_path, "Copper")
    assert not (notes / "copper").exists()


def test_symlink(tmp_path: Path) -> None:
    notes = tmp_path / "notes"
    notes.mkdir()
    target = tmp_path / "template.qmd"
    target.write_text("---\ntitle: prompt\n---\n")
    (notes / "_index.qmd").symlink_to(target)
    with pytest.raises(ValueError):
        create_note(tmp_path, "Copper")
    assert not (notes / "copper").exists()


@pytest.mark.parametrize("name", [None, "Copper"])
def test_occupied_paths(tmp_path: Path, name: str | None) -> None:
    notes = tmp_path / "notes"
    notes.mkdir()
    (notes / "_index.qmd").write_text("---\n{}\n---\n")
    now = datetime(2026, 12, 11)
    base = note_folder(name, now=now)
    (notes / base).mkdir()
    (notes / f"{base}-1").write_bytes(b"occupied")
    (notes / f"{base}-2").symlink_to(notes / "missing")
    (notes / f"{base}-4").mkdir()
    result = create_note(tmp_path, name, now=now)
    assert result.parent.name == f"{base}-3"
    assert (notes / f"{base}-1").read_bytes() == b"occupied"
    assert (notes / f"{base}-2").is_symlink()
