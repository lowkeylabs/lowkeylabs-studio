"""SA.2d visual editor source association contract."""

from pathlib import Path
from typing import cast

import pytest

from lowkey_studies.cli_edit import page, update_document
from lowkey_studies.frontmatter import read_frontmatter

SOURCE = (
    b"---\ntitle: Sample\nstudio-resources:\n"
    b"- id: 1\n  filename: image.png\n  type: image\n"
    b"---\nAuthored body\n"
)


def resource(source: bytes, tmp_path: Path) -> dict[str, object]:
    path = tmp_path / "index.qmd"
    path.write_bytes(source)
    metadata = read_frontmatter(path)
    records = metadata["studio-resources"]
    assert isinstance(records, list)
    typed_records = cast(list[object], records)
    assert len(typed_records) == 1
    record = typed_records[0]
    assert isinstance(record, dict)
    return cast(dict[str, object], record)


def test_editor_exposes_source_fields(tmp_path: Path) -> None:
    html = page(
        tmp_path / "index.qmd",
        {
            "studio-resources": [
                {
                    "id": 1,
                    "filename": "image.png",
                    "source": "camera",
                    "source-path": "photos/image.png",
                    "refresh": True,
                }
            ]
        },
        "token",
    )
    assert b'data-key="source"' in html
    assert b'data-key="source-path"' in html
    assert b'data-key="refresh" checked' in html
    assert b"f.checked" in html
    assert b"fieldValue(f)" in html


def test_create_archive_and_enable_live(tmp_path: Path) -> None:
    archived = update_document(
        SOURCE,
        {
            "resources": {
                "0": {
                    "source": "camera",
                    "source-path": "photos/image.png",
                    "refresh": False,
                }
            }
        },
    )
    assert archived.endswith(b"Authored body\n")
    record = resource(archived, tmp_path)
    assert record["source"] == "camera"
    assert record["source-path"] == "photos/image.png"
    assert record["refresh"] is False
    live = update_document(archived, {"resources": {"0": {"refresh": True}}})
    assert resource(live, tmp_path)["refresh"] is True
    disabled = update_document(live, {"resources": {"0": {"refresh": False}}})
    assert resource(disabled, tmp_path)["refresh"] is False


def test_unrelated_edit_preserves_association(tmp_path: Path) -> None:
    associated = update_document(
        SOURCE,
        {
            "resources": {
                "0": {"source": "camera", "source-path": "image.png", "refresh": False}
            }
        },
    )
    changed = update_document(associated, {"resources": {"0": {"title": "New"}}})
    assert resource(changed, tmp_path)["source"] == "camera"
    assert resource(changed, tmp_path)["source-path"] == "image.png"
    assert resource(changed, tmp_path)["refresh"] is False


@pytest.mark.parametrize(
    "fields",
    [
        {"refresh": True},
        {"refresh": "true"},
        {"source": "camera"},
        {"source-path": "file.png"},
        {"source": "camera", "source-path": "../escape.png"},
        {"source": "camera", "source-path": "/absolute.png"},
        {"additional": "source: camera"},
    ],
)
def test_invalid_association_preserves_source(fields: dict[str, object]) -> None:
    with pytest.raises(ValueError):
        update_document(SOURCE, {"resources": {"0": fields}})


def test_independent_refresh_false_is_allowed(tmp_path: Path) -> None:
    changed = update_document(SOURCE, {"resources": {"0": {"refresh": False}}})
    assert resource(changed, tmp_path)["refresh"] is False
