"""Exercise editorial policy using isolated repository configuration."""

from pathlib import Path

import pytest

from lowkey_studies.metadata_policy import (
    DEFAULT,
    load_metadata_policy,
    resolve_expectations,
)


def test_defaults(tmp_path: Path) -> None:
    assert load_metadata_policy(tmp_path) == DEFAULT
    assert DEFAULT.creation_prompts == ("title",)
    assert not list(tmp_path.iterdir())
    config = tmp_path / "studio.toml"
    config.write_text('[resource.types]\nimage = [".png"]\n', encoding="utf-8")
    assert load_metadata_policy(tmp_path) == DEFAULT


def test_overrides(tmp_path: Path) -> None:
    config = tmp_path / "studio.toml"
    config.write_text(
        '[metadata.default]\nrequired = ["title"]\nrecommended = []\n'
        "[metadata.category.creation]\nnamed-images = []\n"
        'required = ["abstract", "title"]\n'
        '[metadata.category.Custom]\nrecommended = ["abstract", "image"]\n'
        '[metadata.defaults]\nauthor = "Example"\n'
        '[metadata.creation]\nprompt-fields = ["title", "categories"]\n',
        encoding="utf-8",
    )
    before = config.read_bytes()
    policy = load_metadata_policy(tmp_path)
    result = resolve_expectations(policy, ("CUSTOM", "Creation", "creation"))
    assert result.required == ("title", "abstract")
    assert result.recommended == ("image",)
    assert result.named_images == ()
    assert dict(policy.defaults)["author"] == "Example"
    assert policy.creation_prompts == ("title", "categories")
    assert config.read_bytes() == before
    assert result == resolve_expectations(policy, ("creation", "custom"))


def test_combined_defaults(tmp_path: Path) -> None:
    policy = load_metadata_policy(tmp_path)
    result = resolve_expectations(policy, ("Study", "CREATION", "Equipment"))
    assert result.required == DEFAULT.default.required
    assert result.recommended == ("image", "abstract")
    assert result.named_images == ("before", "after")


@pytest.mark.parametrize(
    "source",
    [
        "metadata = 1",
        '[metadata.default]\nrequired = "title"',
        "[metadata.default]\nrequired = [1]",
        "[metadata.default]\nunknown = []",
        '[metadata.category.Creation]\nnamed-images = ["123"]',
        "[metadata.category.Creation]\n[metadata.category.creation]",
        '[metadata.defaults]\nauthor = ""',
        '[metadata.normalization]\nfield-order = ["bad name"]',
        '[metadata.creation]\nprompt-fields = ["description"]',
        '[metadata.creation]\nprompt-fields = ["title", "image"]',
        '[metadata.creation]\nprompt-fields = "title"',
        '[metadata.creation]\nprompt-fields = ["title", 2]',
    ],
)
def test_invalid_policy(tmp_path: Path, source: str) -> None:
    (tmp_path / "studio.toml").write_text(source, encoding="utf-8")
    with pytest.raises(ValueError, match="studio.toml"):
        load_metadata_policy(tmp_path)
