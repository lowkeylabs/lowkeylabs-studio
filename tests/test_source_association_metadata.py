from pathlib import Path

import pytest

from lowkey_studies.config_loader import load_config
from lowkey_studies.frontmatter import read_frontmatter
from lowkey_studies.resource_association import associate_resources
from lowkey_studies.resource_preparation import parse_properties, prepare_url_resource
from lowkey_studies.resource_requirements import ResourceRequirements
from lowkey_studies.source_association import SourceAssociation

BASE = b"---\ntitle: Note\n---\nNarrative.\n"


def test_new_associations(tmp_path: Path) -> None:
    config = load_config(tmp_path)
    association = SourceAssociation("projects", "nested/original.xs")
    result = associate_resources(
        BASE,
        ("copy.xs", "independent.jpg"),
        config,
        associations={"copy.xs": association},
    )
    path = tmp_path / "index.qmd"
    path.write_bytes(result)
    metadata = read_frontmatter(path)
    assert metadata["studio-resources"] == [
        {
            "id": 1,
            "filename": "copy.xs",
            "title": "copy",
            "type": "project",
            **association.metadata(),
        },
        {
            "id": 2,
            "filename": "independent.jpg",
            "title": "independent",
            "type": "image",
        },
    ]
    assert b"refresh: false" in result
    assert result.endswith(b"---\nNarrative.\n")
    assert (
        associate_resources(
            result,
            ("copy.xs",),
            config,
            associations={"copy.xs": SourceAssociation("other", "different.xs", True)},
        )
        == result
    )


def test_existing_independent_not_reassociated(tmp_path: Path) -> None:
    config = load_config(tmp_path)
    original = associate_resources(BASE, ("a.jpg",), config)
    assert (
        associate_resources(
            original,
            ("a.jpg",),
            config,
            associations={"a.jpg": SourceAssociation("camera", "a.jpg")},
        )
        == original
    )


@pytest.mark.parametrize("collection", ["image", "studio-resources"])
def test_invalid_association_target(tmp_path: Path, collection: str) -> None:
    with pytest.raises(ValueError, match="Associations require"):
        associate_resources(
            BASE,
            ("a.jpg",),
            load_config(tmp_path),
            collection=collection,
            associations={"b.jpg": SourceAssociation("camera", "b.jpg")},
        )


@pytest.mark.parametrize("key", ["source", "source-path", "refresh"])
def test_protected_source_properties(key: str) -> None:
    with pytest.raises(ValueError, match="Protected resource property"):
        parse_properties((f"{key}=value",))

    def prompt(name: str) -> str:
        pytest.fail(f"Unexpected prompt: {name}")

    with pytest.raises(ValueError, match="protected property"):
        prepare_url_resource(
            "https://example.com/",
            (),
            ResourceRequirements(default=(key,)),
            prompt,
        )
