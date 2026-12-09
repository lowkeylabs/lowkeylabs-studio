from pathlib import Path

import pytest

from lowkey_studies.config_loader import load_config
from lowkey_studies.resource_association import associate_resources

BASE = b'---\ntitle: "Note" # keep\n---\n\nNarrative.\n'


def test_append(tmp_path: Path) -> None:
    config = load_config(tmp_path)
    result = associate_resources(BASE, ("a.jpg", "b.xs"), config)
    assert b"filename: a.jpg" in result
    assert b"filename: b.xs" in result
    assert b"id: 2" in result
    assert b'title: "Note" # keep' in result
    assert result.endswith(b"---\n\nNarrative.\n")
    assert associate_resources(result, ("a.jpg",), config) == result


def test_preserve_record(tmp_path: Path) -> None:
    source = BASE.replace(
        b"---\n\nNarrative",
        b"studio-resources:\n  - id: 7\n    filename: a.jpg\n"
        b'    title: "Authored" # keep record\n    type: image\n'
        b"    description: custom\n---\n\nNarrative",
    )
    result = associate_resources(source, ("a.jpg", "b.jpg"), load_config(tmp_path))
    assert b"id: 8" in result
    assert b'title: "Authored"' in result
    assert b"# keep record" in result
    assert b"description: custom" in result


@pytest.mark.parametrize("value", ["", "null", "[]"])
def test_empty_collection(tmp_path: Path, value: str) -> None:
    source = BASE.replace(
        b"---\n\nNarrative", f"studio-resources: {value}\n---\n\nNarrative".encode()
    )
    result = associate_resources(source, ("a.jpg",), load_config(tmp_path))
    assert b"filename: a.jpg" in result


def test_custom(tmp_path: Path) -> None:
    result = associate_resources(
        BASE, ("a.jpg",), load_config(tmp_path), collection="photographs"
    )
    assert b"photographs:" in result
    assert b"studio-resources:" not in result


def test_image(tmp_path: Path) -> None:
    config = load_config(tmp_path)
    result = associate_resources(BASE, ("a.jpg",), config, collection="image")
    assert b'image: "a.jpg"' in result
    with pytest.raises(ValueError):
        associate_resources(result, ("b.jpg",), config, collection="image")
    changed = associate_resources(
        result, ("b.jpg",), config, collection="image", overwrite=True
    )
    assert b'image: "b.jpg"' in changed
    assert (
        associate_resources(
            result, ("a.jpg",), config, collection="image", overwrite=True
        )
        == result
    )


@pytest.mark.parametrize("names", [("a.jpg", "b.jpg"), ("../a.jpg",), ("a.xs",)])
def test_invalid_image(tmp_path: Path, names: tuple[str, ...]) -> None:
    with pytest.raises(ValueError):
        associate_resources(BASE, names, load_config(tmp_path), collection="image")


def test_noop(tmp_path: Path) -> None:
    assert associate_resources(BASE, (), load_config(tmp_path)) == BASE


def test_overwrite_collection(tmp_path: Path) -> None:
    with pytest.raises(ValueError):
        associate_resources(BASE, ("a.jpg",), load_config(tmp_path), overwrite=True)


@pytest.mark.parametrize("value", ["[a.jpg]", "{path: a.jpg}", "false"])
def test_invalid_existing_image(tmp_path: Path, value: str) -> None:
    source = BASE.replace(
        b"---\n\nNarrative", f"image: {value}\n---\n\nNarrative".encode()
    )
    with pytest.raises(ValueError):
        associate_resources(
            source,
            ("a.jpg",),
            load_config(tmp_path),
            collection="image",
            overwrite=True,
        )
