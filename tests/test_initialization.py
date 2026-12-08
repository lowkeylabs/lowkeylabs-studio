"""Contracts for creating missing study documents without overwriting content."""

from pathlib import Path

import pytest

from lowkey_studies.frontmatter import read_frontmatter
from lowkey_studies.initialization import initialize_studies


def test_initialize_empty_study(tmp_path: Path) -> None:
    study = tmp_path / "notebook/notes" / "note-crystal_focusing"
    study.mkdir(parents=True)
    document = study / "index.qmd"
    assert initialize_studies(tmp_path) == (document,)
    metadata = read_frontmatter(document)
    assert metadata["title"] == "Note Crystal Focusing"
    assert "date" not in metadata
    assert "fabrication" not in metadata
    assert "material" not in metadata
    assert "technologies" not in metadata
    assert "document-type" not in metadata


def test_initialize_native_study_without_extracting(tmp_path: Path) -> None:
    study = tmp_path / "notebook/notes" / "sample-provenance"
    study.mkdir(parents=True)
    native = study / "Provenance.xs"
    native.write_bytes(b"opaque native source")
    assert initialize_studies(tmp_path) == (study / "index.qmd",)
    assert native.read_bytes() == b"opaque native source"
    assert read_frontmatter(study / "index.qmd")["title"] == "Sample Provenance"


def test_existing_document_preserved_byte_for_byte(tmp_path: Path) -> None:
    study = tmp_path / "notebook/notes" / "existing"
    study.mkdir(parents=True)
    document = study / "index.qmd"
    original = b"\xef\xbb\xbf---\r\ntitle: Original # comment\r\n---\r\n\r\nBody\r\n"
    document.write_bytes(original)
    assert initialize_studies(tmp_path) == ()
    assert document.read_bytes() == original


def test_existing_empty_document_preserved(tmp_path: Path) -> None:
    study = tmp_path / "notebook/notes" / "empty-document"
    study.mkdir(parents=True)
    document = study / "index.qmd"
    document.touch()
    assert initialize_studies(tmp_path) == ()
    assert document.read_bytes() == b""


def test_multiple_studies_and_idempotence(tmp_path: Path) -> None:
    root = tmp_path / "notebook/notes"
    for name in ("z-last", "a-first", "existing"):
        (root / name).mkdir(parents=True)
    existing = root / "existing" / "index.qmd"
    existing.write_text("Existing narrative\n", encoding="utf-8")
    (root / "unrelated.txt").touch()
    expected = (root / "a-first/index.qmd", root / "z-last/index.qmd")
    assert initialize_studies(tmp_path) == expected
    snapshots = {path: path.read_bytes() for path in expected}
    assert initialize_studies(tmp_path) == ()
    assert all(path.read_bytes() == data for path, data in snapshots.items())
    assert existing.read_text(encoding="utf-8") == "Existing narrative\n"
    assert not (tmp_path / "local-projects").exists()


def test_title_with_yaml_special_characters(tmp_path: Path) -> None:
    study = tmp_path / "notebook/notes" / "notes: # glass"
    study.mkdir(parents=True)
    document = study / "index.qmd"
    assert initialize_studies(tmp_path) == (document,)
    assert read_frontmatter(document)["title"] == "Notes: # Glass"


def test_empty_collection(tmp_path: Path) -> None:
    (tmp_path / "notebook/notes").mkdir(parents=True)
    assert initialize_studies(tmp_path) == ()


def test_missing_collection(tmp_path: Path) -> None:
    with pytest.raises(FileNotFoundError):
        initialize_studies(tmp_path)
    assert not (tmp_path / "notebook").exists()


def test_invalid_document_preflight(tmp_path: Path) -> None:
    root = tmp_path / "notebook/notes"
    (root / "a-new").mkdir(parents=True)
    (root / "z-invalid/index.qmd").mkdir(parents=True)
    with pytest.raises(ValueError):
        initialize_studies(tmp_path)
    assert not (root / "a-new/index.qmd").exists()


def test_symlink_document_rejected(tmp_path: Path) -> None:
    study = tmp_path / "notebook/notes" / "linked"
    study.mkdir(parents=True)
    target = tmp_path / "outside.qmd"
    target.write_bytes(b"Outside")
    (study / "index.qmd").symlink_to(target)
    with pytest.raises(ValueError):
        initialize_studies(tmp_path)
    assert target.read_bytes() == b"Outside"
    assert (study / "index.qmd").is_symlink()
