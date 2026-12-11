"""Safe, targeted, in-memory metadata repair."""

from pathlib import Path

import pytest

from lowkey_studies.metadata_repair import parse_answer, repair_document


def test_repairs_preserve_other_fields_body_and_resource_ids() -> None:
    before = (
        b"---\nstatus: active\nstudio-resources:\n  - id: 7\n"
        b"    type: image\n    filename: before.jpg\n---\nBody\n"
    )
    after = repair_document(before, {"date": "2026-11-28", "description": "Study"})
    assert b'date: "2026-11-28"' in after
    assert b"status: active" in after
    assert b"id: 7" in after
    assert after.endswith(b"---\nBody\n")
    assert repair_document(after, {"date": "2026-11-28"}) == after


def test_empty_update_is_exact_noop() -> None:
    source = b"---\n# retained\ntitle: Example\n---\nBody\r\n"
    assert repair_document(source, {}) == source


def test_category_csv_and_deduplication(tmp_path: Path) -> None:
    assert parse_answer("categories", 'Study, "Laser: UV", study', tmp_path) == [
        "Study",
        "Laser: UV",
    ]


@pytest.mark.parametrize("value", ["2026-02-30", "11-05-2026", "today", "2026-2-1"])
def test_reject_ambiguous_or_invalid_dates(tmp_path: Path, value: str) -> None:
    with pytest.raises(ValueError, match="ISO date"):
        parse_answer("date", value, tmp_path)


def test_reject_missing_image_and_symlink(tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="does not exist"):
        parse_answer("image", "missing.webp", tmp_path)
    (tmp_path / "asset.webp").write_bytes(b"image")
    assert parse_answer("image", "asset.webp", tmp_path) == "asset.webp"
    (tmp_path / "link.webp").symlink_to(tmp_path / "asset.webp")
    with pytest.raises(ValueError, match="symbolic"):
        parse_answer("image", "link.webp", tmp_path)


def test_reject_path_traversal(tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="inside"):
        parse_answer("image", "../image.jpg", tmp_path)


def test_reject_unknown_field() -> None:
    with pytest.raises(ValueError, match="Unsupported repair fields"):
        repair_document(b"---\ntitle: X\n---\n", {"studio-resources": []})
