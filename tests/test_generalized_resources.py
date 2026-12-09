from pathlib import Path

import pytest

from lowkey_studies.config_loader import load_config
from lowkey_studies.resource_metadata import plan_resources


def test_mixed(tmp_path: Path) -> None:
    metadata: dict[str, object] = {
        "studio-resources": [{"id": 1, "type": "note", "note": "hello"}],
        "references": [{"id": 9, "type": "video", "url": "https://example.org/v"}],
        "other": [{"id": 99, "title": "unrelated"}],
    }
    assert plan_resources(metadata, ("a.jpg",), load_config(tmp_path))[0]["id"] == 10


@pytest.mark.parametrize(
    "fields",
    [
        {"url": "file:///tmp/a"},
        {"url": "https://user@example.org"},
        {"title": ""},
        {"filename": "../a"},
        {"provider": ""},
        {"provider-id": 1},
        {"url": "https://"},
    ],
)
def test_invalid_optional(tmp_path: Path, fields: dict[str, object]) -> None:
    with pytest.raises(ValueError):
        plan_resources(
            {"studio-resources": [{"id": 1, "type": "note", **fields}]},
            (),
            load_config(tmp_path),
        )


def test_duplicate_inline_id(tmp_path: Path) -> None:
    with pytest.raises(ValueError):
        plan_resources(
            {
                "studio-resources": [{"id": 1, "type": "note"}],
                "notes": [{"id": 1, "type": "question"}],
            },
            (),
            load_config(tmp_path),
        )


@pytest.mark.parametrize("same_collection", [True, False])
def test_external_identity(tmp_path: Path, same_collection: bool) -> None:
    first = {
        "id": 1,
        "type": "video",
        "provider": "youtube",
        "provider-id": "abc",
        "url": "https://youtu.be/abc",
    }
    second = {**first, "id": 2, "url": "https://youtube.com/watch?v=abc"}
    metadata: dict[str, object] = {"studio-resources": [first]}
    if same_collection:
        metadata["studio-resources"] = [first, second]
        with pytest.raises(ValueError):
            plan_resources(metadata, (), load_config(tmp_path))
    else:
        metadata["references"] = [second]
        assert plan_resources(metadata, ("a.jpg",), load_config(tmp_path))[0]["id"] == 3
