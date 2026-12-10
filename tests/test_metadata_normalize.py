"""Tests for deterministic Notebook metadata normalization."""

from pathlib import Path

from lowkey_studies.frontmatter import read_frontmatter
from lowkey_studies.metadata_normalize import normalize_document
from lowkey_studies.metadata_policy import DEFAULT


def test_field_order() -> None:
    source = b"---\ncategories: [Study]\ndescription: Example\ntitle: Test\n---\nBody\n"

    result = normalize_document(source, DEFAULT)

    assert result.index(b"title:") < result.index(b"description:")
    assert result.index(b"description:") < result.index(b"author:")
    assert result.index(b"author:") < result.index(b"categories:")


def test_missing_author_default(tmp_path: Path) -> None:
    source = b"---\ntitle: Test\n---\nBody\n"

    document = tmp_path / "index.qmd"
    document.write_bytes(normalize_document(source, DEFAULT))

    metadata = read_frontmatter(document)

    assert metadata["author"] == "lowkeylabs"


def test_existing_author_preserved(tmp_path: Path) -> None:
    source = b"---\ntitle: Test\nauthor: Jane Smith\n---\n"

    document = tmp_path / "index.qmd"
    document.write_bytes(normalize_document(source, DEFAULT))

    assert read_frontmatter(document)["author"] == "Jane Smith"


def test_missing_date_not_invented(tmp_path: Path) -> None:
    source = b"---\ntitle: Test\n---\n"

    document = tmp_path / "index.qmd"
    document.write_bytes(normalize_document(source, DEFAULT))

    metadata = read_frontmatter(document)

    assert "date" not in metadata
    assert "date-modified" not in metadata


def test_historical_date_preserved(tmp_path: Path) -> None:
    source = (
        b"---\ntitle: Equipment\ndate: 2025-06-15\ndate-modified: 2026-01-20\n---\n"
    )

    document = tmp_path / "index.qmd"
    document.write_bytes(normalize_document(source, DEFAULT))

    metadata = read_frontmatter(document)

    assert metadata["date"] == "2025-06-15"
    assert metadata["date-modified"] == "2026-01-20"


def test_invalid_date_preserved(tmp_path: Path) -> None:
    source = b"---\ntitle: Test\ndate: unknown\n---\n"

    document = tmp_path / "index.qmd"
    document.write_bytes(normalize_document(source, DEFAULT))

    assert read_frontmatter(document)["date"] == "unknown"


def test_scalar_category_normalized(tmp_path: Path) -> None:
    source = b'---\ntitle: Test\ncategories: "Laser: UV"\n---\n'

    document = tmp_path / "index.qmd"
    document.write_bytes(normalize_document(source, DEFAULT))

    assert read_frontmatter(document)["categories"] == ["Laser: UV"]


def test_category_names_preserved(tmp_path: Path) -> None:
    source = (
        b"---\n"
        b"title: Test\n"
        b"categories:\n"
        b"  - Creation\n"
        b'  - "Laser: UV"\n'
        b'  - "Mat: Copper"\n'
        b"---\n"
    )

    document = tmp_path / "index.qmd"
    document.write_bytes(normalize_document(source, DEFAULT))

    assert read_frontmatter(document)["categories"] == [
        "Creation",
        "Laser: UV",
        "Mat: Copper",
    ]


def test_unknown_fields_preserved(tmp_path: Path) -> None:
    source = (
        b"---\ncustom-first: 123\ntitle: Test\ncustom-second:\n  enabled: true\n---\n"
    )

    result = normalize_document(source, DEFAULT)

    document = tmp_path / "index.qmd"
    document.write_bytes(result)

    metadata = read_frontmatter(document)

    assert metadata["custom-first"] == 123
    assert metadata["custom-second"] == {"enabled": True}

    assert result.index(b"custom-first:") < result.index(b"custom-second:")


def test_resource_property_order() -> None:
    source = (
        b"---\n"
        b"title: Test\n"
        b"author: lowkeylabs\n"
        b"studio-resources:\n"
        b"  - filename: before.jpg\n"
        b"    type: image\n"
        b"    id-name: before\n"
        b"    id: 7\n"
        b"---\n"
    )

    result = normalize_document(source, DEFAULT)

    assert result.index(b"id: 7") < result.index(b"id-name:")
    assert result.index(b"id-name:") < result.index(b"type:")
    assert result.index(b"type:") < result.index(b"filename:")


def test_resource_identities_preserved(tmp_path: Path) -> None:
    source = (
        b"---\n"
        b"title: Test\n"
        b"studio-resources:\n"
        b"  - filename: before.jpg\n"
        b"    type: image\n"
        b"    id-name: before\n"
        b"    id: 7\n"
        b"  - filename: after.jpg\n"
        b"    type: image\n"
        b"    id-name: after\n"
        b"    id: 12\n"
        b"---\n"
    )

    document = tmp_path / "index.qmd"
    document.write_bytes(normalize_document(source, DEFAULT))

    assert read_frontmatter(document)["studio-resources"] == [
        {
            "id": 7,
            "id-name": "before",
            "type": "image",
            "filename": "before.jpg",
        },
        {
            "id": 12,
            "id-name": "after",
            "type": "image",
            "filename": "after.jpg",
        },
    ]


def test_document_body_preserved() -> None:
    body = b"\n## Overview\n\nOriginal narrative.\n\n```{python}\nprint('hello')\n```\n"

    source = b"---\ntitle: Test\n---\n" + body

    result = normalize_document(source, DEFAULT)

    assert result.endswith(body)


def test_crlf_preserved() -> None:
    source = b"---\r\ntitle: Test\r\n---\r\nBody\r\n"

    result = normalize_document(source, DEFAULT)

    assert result.endswith(b"---\r\nBody\r\n")
    assert b"\n" not in result.replace(b"\r\n", b"")


def test_utf8_bom_preserved() -> None:
    source = b"\xef\xbb\xbf---\ntitle: Test\n---\nBody\n"

    result = normalize_document(source, DEFAULT)

    assert result.startswith(b"\xef\xbb\xbf---\n")


def test_normalization_idempotent() -> None:
    source = (
        b"---\n"
        b"categories: Study\n"
        b"date: 2026-12-10\n"
        b"title: Test\n"
        b"studio-resources:\n"
        b"  - filename: example.jpg\n"
        b"    type: image\n"
        b"    id: 4\n"
        b"---\n"
        b"Body\n"
    )

    first = normalize_document(source, DEFAULT)
    second = normalize_document(first, DEFAULT)

    assert first != source
    assert second == first


def test_already_normalized_document_unchanged() -> None:
    source = (
        b"---\ntitle: Test\nauthor: lowkeylabs\ncategories:\n  - Study\n---\nBody\n"
    )

    assert normalize_document(source, DEFAULT) == source
