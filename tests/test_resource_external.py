from pathlib import Path

import pytest

from lowkey_studies.config_loader import load_config
from lowkey_studies.resource_external import (
    associate_external_resource,
    is_duplicate,
    plan_external_resource,
)

URL = "https://www.youtube.com/watch?v=oAnziJrQTBA"


def candidate() -> dict[str, object]:
    return {
        "url": URL,
        "type": "video",
        "provider": "youtube",
        "provider-id": "oAnziJrQTBA",
        "title": "Plate preparation",
    }


def test_first_external_resource(tmp_path: Path) -> None:
    metadata: dict[str, object] = {}

    record = plan_external_resource(
        metadata,
        candidate(),
        load_config(tmp_path),
    )

    assert record == {"id": 1, **candidate()}
    assert metadata == {}


def test_entry_wide_id(tmp_path: Path) -> None:
    metadata: dict[str, object] = {
        "studio-resources": [
            {
                "id": 2,
                "type": "image",
                "filename": "plate.png",
            },
        ],
        "references": [
            {
                "id": 7,
                "type": "book",
                "title": "Printmaking",
            },
        ],
    }

    record = plan_external_resource(
        metadata,
        candidate(),
        load_config(tmp_path),
    )

    assert record is not None
    assert record["id"] == 8


def test_exact_url_duplicate(tmp_path: Path) -> None:
    metadata: dict[str, object] = {
        "studio-resources": [
            {"id": 1, **candidate()},
        ],
    }

    assert is_duplicate(
        metadata,
        candidate(),
        load_config(tmp_path),
    )


def test_provider_duplicate(tmp_path: Path) -> None:
    metadata: dict[str, object] = {
        "studio-resources": [
            {"id": 1, **candidate()},
        ],
    }

    alternate = candidate()
    alternate["url"] = "https://youtu.be/oAnziJrQTBA"

    assert is_duplicate(
        metadata,
        alternate,
        load_config(tmp_path),
    )


def test_duplicate_is_collection_local(tmp_path: Path) -> None:
    metadata: dict[str, object] = {
        "references": [
            {"id": 1, **candidate()},
        ],
    }

    assert not is_duplicate(
        metadata,
        candidate(),
        load_config(tmp_path),
    )


def test_duplicate_id_name(tmp_path: Path) -> None:
    metadata: dict[str, object] = {
        "references": [
            {
                "id": 1,
                "type": "book",
                "id-name": "plate",
            },
        ],
    }

    new = candidate()
    new["id-name"] = "plate"

    with pytest.raises(ValueError, match="ID-name"):
        plan_external_resource(
            metadata,
            new,
            load_config(tmp_path),
        )


def test_duplicate_filename(tmp_path: Path) -> None:
    metadata: dict[str, object] = {
        "studio-resources": [
            {
                "id": 1,
                "type": "image",
                "filename": "plate.png",
            },
        ],
    }

    new: dict[str, object] = {
        "type": "image",
        "filename": "plate.png",
        "url": "https://example.com/plate.png",
    }

    with pytest.raises(ValueError, match="Duplicate filename"):
        plan_external_resource(
            metadata,
            new,
            load_config(tmp_path),
        )


def test_preserve_document(tmp_path: Path) -> None:
    source = (
        b"---\ntitle: Existing note\ncustom: retained\n---\n\nOriginal narrative.\n"
    )

    result = associate_external_resource(
        source,
        candidate(),
        load_config(tmp_path),
    )

    assert b"custom: retained" in result
    assert b"studio-resources:" in result
    assert result.endswith(b"\nOriginal narrative.\n")


def test_duplicate_document_noop(tmp_path: Path) -> None:
    config = load_config(tmp_path)
    source = b"---\ntitle: Example\n---\nBody\n"

    first = associate_external_resource(
        source,
        candidate(),
        config,
    )

    second = associate_external_resource(
        first,
        candidate(),
        config,
    )

    assert second == first


def test_custom_collection(tmp_path: Path) -> None:
    source = b"---\ntitle: Example\n---\nBody\n"

    result = associate_external_resource(
        source,
        candidate(),
        load_config(tmp_path),
        collection="references",
    )

    assert b"references:" in result
    assert b"studio-resources:" not in result
