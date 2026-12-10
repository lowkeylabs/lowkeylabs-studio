"""Audit named image availability and calendar date validation."""

from pathlib import Path

from lowkey_studies.config_loader import load_config
from lowkey_studies.metadata_audit import audit_entry
from lowkey_studies.metadata_policy import DEFAULT
from lowkey_studies.notebook import NotebookEntry


def test_named_images(tmp_path: Path) -> None:
    (tmp_path / "before.png").write_bytes(b"fixture")
    entry = NotebookEntry(
        Path("a"),
        {
            "title": "A",
            "description": "Example",
            "author": "lowkeylabs",
            "date": "2026-02-30",
            "categories": ["Creation"],
            "studio-resources": [
                {
                    "id": 1,
                    "id-name": "before",
                    "type": "image",
                    "filename": "before.png",
                },
                {
                    "id": 2,
                    "id-name": "after",
                    "type": "video",
                    "url": "https://example.com",
                },
            ],
        },
    )
    findings = audit_entry(entry, tmp_path, DEFAULT, load_config(tmp_path))
    assert any(f.field == "date" and f.severity == "invalid" for f in findings)
    assert any(f.field == "after" for f in findings)
    assert not any(f.field == "before" for f in findings)
