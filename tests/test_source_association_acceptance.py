"""SA.3 acceptance: acquisition, editing and source association boundaries."""

from pathlib import Path
from typing import cast

import pytest

from lowkey_studies.cli_edit import update_document
from lowkey_studies.config_loader import load_config
from lowkey_studies.frontmatter import read_frontmatter
from lowkey_studies.resource_transaction import acquire_resources
from lowkey_studies.source_association import read_association


def setup_workspace(tmp_path: Path) -> tuple[Path, Path, Path, Path]:
    entry = tmp_path / "notebook" / "notes" / "sample"
    entry.mkdir(parents=True)
    document = entry / "index.qmd"
    document.write_bytes(b"---\ntitle: Sample\ncustom: retained\n---\nAuthored body\n")
    outer = tmp_path / "camera"
    nested = outer / "nested"
    nested.mkdir(parents=True)
    photo = nested / "photo.jpg"
    photo.write_bytes(b"original pixels")
    (tmp_path / "studio.toml").write_text(
        '[sources.outer]\npath = "camera"\n'
        '[sources.alpha]\npath = "camera/nested"\n'
        '[sources.beta]\npath = "camera/nested"\n',
        encoding="utf-8",
    )
    return entry, document, photo, outer


def resource(document: Path, index: int = 0) -> dict[str, object]:
    metadata = read_frontmatter(document)
    raw = metadata.get("studio-resources")
    assert isinstance(raw, list)
    items = cast(list[object], raw)
    item = items[index]
    assert isinstance(item, dict)
    return cast(dict[str, object], item)


@pytest.mark.parametrize(
    ("requested", "expected"),
    [("outer", "alpha"), ("beta", "beta"), (None, "alpha")],
)
def test_acquire_edit_archive_live_round_trip(
    tmp_path: Path, requested: str | None, expected: str
) -> None:
    entry, document, photo, _ = setup_workspace(tmp_path)
    result = acquire_resources(
        entry, (photo,), load_config(tmp_path), requested_source=requested
    )
    assert result.created == (entry / "photo.jpg",)
    assert (entry / "photo.jpg").read_bytes() == photo.read_bytes()
    original = document.read_bytes()
    assert b"Authored body\n" in original
    assert b"custom: retained" in original
    assert resource(document)["source"] == expected
    assert resource(document)["source-path"] == "photo.jpg"
    assert resource(document)["refresh"] is False
    archived = update_document(
        original, {"resources": {"0": {"title": "Reviewed", "refresh": False}}}
    )
    assert archived.endswith(b"Authored body\n")
    document.write_bytes(archived)
    assert resource(document)["source"] == expected
    assert resource(document)["title"] == "Reviewed"
    live = update_document(archived, {"resources": {"0": {"refresh": True}}})
    document.write_bytes(live)
    association = read_association(resource(document))
    assert association is not None
    assert association.refresh is True
    assert association.source == expected
    assert photo.read_bytes() == b"original pixels"
    assert (entry / "photo.jpg").read_bytes() == b"original pixels"
    # Authorizing refresh does not itself perform any file replacement.
    photo.write_bytes(b"changed external bytes")
    assert (entry / "photo.jpg").read_bytes() == b"original pixels"


def test_changed_dialog_location_is_independent(tmp_path: Path) -> None:
    entry, document, _, _ = setup_workspace(tmp_path)
    outside = tmp_path / "outside.jpg"
    outside.write_bytes(b"outside")
    acquire_resources(entry, (outside,), load_config(tmp_path), requested_source="beta")
    record = resource(document)
    assert "source" not in record
    assert "source-path" not in record
    assert read_association(record) is None
    assert (entry / "outside.jpg").read_bytes() == b"outside"


def test_missing_external_source_preserves_archived_record(tmp_path: Path) -> None:
    entry, document, photo, _ = setup_workspace(tmp_path)
    acquire_resources(entry, (photo,), load_config(tmp_path))
    original_copy = (entry / "photo.jpg").read_bytes()
    photo.unlink()
    before = document.read_bytes()
    changed = update_document(
        before, {"resources": {"0": {"note": "Reviewed while offline"}}}
    )
    document.write_bytes(changed)
    association = read_association(resource(document))
    assert association is not None and association.refresh is False
    assert (entry / "photo.jpg").read_bytes() == original_copy
    assert changed.endswith(b"Authored body\n")


@pytest.mark.parametrize(
    "invalid",
    [
        {"refresh": "true"},
        {"source-path": "../escape.jpg"},
        {"source": ""},
        {"source-path": "/absolute.jpg"},
    ],
)
def test_invalid_editor_change_keeps_document_unchanged(
    tmp_path: Path, invalid: dict[str, object]
) -> None:
    entry, document, photo, _ = setup_workspace(tmp_path)
    acquire_resources(entry, (photo,), load_config(tmp_path))
    before = document.read_bytes()
    local_copy = (entry / "photo.jpg").read_bytes()
    with pytest.raises(ValueError):
        update_document(before, {"resources": {"0": invalid}})
    assert document.read_bytes() == before
    assert (entry / "photo.jpg").read_bytes() == local_copy


def test_collision_does_not_change_existing_record(tmp_path: Path) -> None:
    entry, document, photo, _ = setup_workspace(tmp_path)
    acquire_resources(entry, (photo,), load_config(tmp_path))
    before = document.read_bytes()
    existing_copy = (entry / "photo.jpg").read_bytes()
    photo.write_bytes(b"different pixels")
    with pytest.raises(ValueError, match="collision"):
        acquire_resources(entry, (photo,), load_config(tmp_path))
    assert document.read_bytes() == before
    assert (entry / "photo.jpg").read_bytes() == existing_copy


def test_existing_independent_record_remains_independent(tmp_path: Path) -> None:
    entry, document, photo, _ = setup_workspace(tmp_path)
    outside = tmp_path / "outside.jpg"
    outside.write_bytes(b"outside")
    acquire_resources(entry, (outside,), load_config(tmp_path))
    acquire_resources(entry, (photo,), load_config(tmp_path), requested_source="beta")
    assert read_association(resource(document, 0)) is None
    associated = read_association(resource(document, 1))
    assert associated is not None and associated.source == "beta"
    before = document.read_bytes()
    changed = update_document(before, {"resources": {"1": {"refresh": True}}})
    document.write_bytes(changed)
    assert read_association(resource(document, 0)) is None
    assert resource(document, 0)["filename"] == "outside.jpg"
