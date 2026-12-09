from copy import deepcopy
from pathlib import Path

import pytest

from lowkey_studies.config_loader import load_config
from lowkey_studies.resource_metadata import plan_resources


def record(number: int, filename: str) -> dict[str, object]:
    return {"id": number, "filename": filename, "title": "Authored", "type": "file"}


def test_defaults(tmp_path: Path) -> None:
    config = load_config(tmp_path)
    assert plan_resources({}, ("my-photo.JPG", "design.xs"), config) == (
        {"id": 1, "filename": "my-photo.JPG", "title": "my-photo", "type": "image"},
        {"id": 2, "filename": "design.xs", "title": "design", "type": "project"},
    )


def test_cross_collection_and_preservation(tmp_path: Path) -> None:
    metadata: dict[str, object] = {
        "studio-resources": [record(2, "a.jpg")],
        "photographs": [{**record(9, "b.jpg"), "id-name": "portrait", "extra": [1]}],
        "resources": ["native.jpg"],
        "other": [{"id": 99, "title": "Unrelated"}],
    }
    before = deepcopy(metadata)
    result = plan_resources(
        metadata, ("a.jpg", "c.jpg", "c.jpg"), load_config(tmp_path)
    )
    assert result == ({"id": 10, "filename": "c.jpg", "title": "c", "type": "image"},)
    assert metadata == before


def test_custom_collection(tmp_path: Path) -> None:
    metadata: dict[str, object] = {
        "studio-resources": [record(4, "a.jpg")],
        "photos": None,
    }
    result = plan_resources(
        metadata, ("a.jpg",), load_config(tmp_path), collection="photos"
    )
    assert result[0]["id"] == 5


@pytest.mark.parametrize("bad_id", [0, -1, True, "1", 1.5, None])
def test_invalid_id(tmp_path: Path, bad_id: object) -> None:
    with pytest.raises(ValueError):
        plan_resources(
            {"studio-resources": [{**record(1, "a"), "id": bad_id}]},
            (),
            load_config(tmp_path),
        )


@pytest.mark.parametrize("bad", ["abc", {}, ["a"], [{"id": 1}], [record(1, "../a")]])
def test_invalid_collection(tmp_path: Path, bad: object) -> None:
    with pytest.raises(ValueError):
        plan_resources({"studio-resources": bad}, (), load_config(tmp_path))


@pytest.mark.parametrize("field,value", [("id", 1), ("id-name", "portrait")])
def test_duplicate_identity(tmp_path: Path, field: str, value: object) -> None:
    first = {**record(1, "a"), "id-name": "portrait"}
    second = {**record(2, "b"), field: value}
    with pytest.raises(ValueError):
        plan_resources(
            {"studio-resources": [first], "photos": [second]},
            (),
            load_config(tmp_path),
        )


@pytest.mark.parametrize("name", ["123", "two words", "", "a/b", None])
def test_invalid_name(tmp_path: Path, name: object) -> None:
    with pytest.raises(ValueError):
        plan_resources(
            {"studio-resources": [{**record(1, "a"), "id-name": name}]},
            (),
            load_config(tmp_path),
        )


@pytest.mark.parametrize(
    "filename", ["", "../a", "/a", "a/b", "a\\b", ".", "..", "a\0b"]
)
def test_unsafe_filename(tmp_path: Path, filename: str) -> None:
    with pytest.raises(ValueError):
        plan_resources({}, (filename,), load_config(tmp_path))


@pytest.mark.parametrize("collection", ["resources", "image", "title", "categories"])
def test_reserved_collection(tmp_path: Path, collection: str) -> None:
    with pytest.raises(ValueError):
        plan_resources({}, ("a.jpg",), load_config(tmp_path), collection=collection)


def test_override(tmp_path: Path) -> None:
    (tmp_path / "studio.toml").write_text('[resource.types]\nmodel = [".ply"]\n')
    assert plan_resources({}, ("dog.PLY",), load_config(tmp_path))[0]["type"] == "model"
