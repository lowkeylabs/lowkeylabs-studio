from pathlib import Path

import pytest

from lowkey_studies.resource_requirements import (
    load_requirements,
)


def test_defaults(tmp_path: Path) -> None:
    requirements = load_requirements(tmp_path)

    assert requirements.resolve(None, "webpage") == ("title",)
    assert requirements.resolve("youtube", "video") == ("title",)
    assert not list(tmp_path.iterdir())


def test_precedence(tmp_path: Path) -> None:
    (tmp_path / "studio.toml").write_text(
        """
[resource.required]
default = ["description"]

[resource.required.provider]
youtube = ["url", "title", "note"]

[resource.required.type]
video = ["title"]
image = ["url", "caption"]
""",
        encoding="utf-8",
    )

    requirements = load_requirements(tmp_path)

    assert requirements.resolve("youtube", "video") == (
        "url",
        "title",
        "note",
    )

    assert requirements.resolve("unknown", "video") == ("title",)

    assert requirements.resolve(None, "image") == (
        "url",
        "caption",
    )

    assert requirements.resolve(None, "webpage") == ("description",)


def test_explicit_empty_requirements(tmp_path: Path) -> None:
    (tmp_path / "studio.toml").write_text(
        """
[resource.required]
default = ["title"]

[resource.required.provider]
youtube = []

[resource.required.type]
image = []
""",
        encoding="utf-8",
    )

    requirements = load_requirements(tmp_path)

    assert requirements.resolve("youtube", "video") == ()
    assert requirements.resolve(None, "image") == ()
    assert requirements.resolve(None, "webpage") == ("title",)


def test_unrelated_configuration(tmp_path: Path) -> None:
    (tmp_path / "studio.toml").write_text(
        """
[sources.camera]
path = "/unavailable/example"

[resource.types]
model = [".ply"]
""",
        encoding="utf-8",
    )

    requirements = load_requirements(tmp_path)

    assert requirements.resolve(None, "image") == ("title",)


def test_reload_configuration(tmp_path: Path) -> None:
    configuration = tmp_path / "studio.toml"

    configuration.write_text(
        '[resource.required]\ndefault = ["title"]\n',
        encoding="utf-8",
    )

    assert load_requirements(tmp_path).default == ("title",)

    configuration.write_text(
        '[resource.required]\ndefault = ["note", "author"]\n',
        encoding="utf-8",
    )

    assert load_requirements(tmp_path).default == (
        "note",
        "author",
    )


def test_configuration_independent_of_cwd(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    repository = tmp_path / "repository"
    unrelated = tmp_path / "unrelated"

    repository.mkdir()
    unrelated.mkdir()

    (repository / "studio.toml").write_text(
        '[resource.required]\ndefault = ["title"]\n',
        encoding="utf-8",
    )

    (unrelated / "studio.toml").write_text(
        '[resource.required]\ndefault = ["different"]\n',
        encoding="utf-8",
    )

    monkeypatch.chdir(unrelated)

    assert load_requirements(repository).default == ("title",)


@pytest.mark.parametrize(
    "configuration",
    [
        "[broken",
        "[resource.required]\ndefault = true",
        '[resource.required]\ndefault = "title"',
        '[resource.required]\ndefault = [""]',
        '[resource.required]\ndefault = ["title", "title"]',
        "[resource.required]\ndefault = [1]",
        '[resource.required]\ndefault = [" title"]',
        '[resource.required]\ndefault = ["a=b"]',
        '[resource.required]\nunknown = ["title"]',
        '[resource.required]\nprovider = "youtube"',
        '[resource.required.provider]\nyoutube = "title"',
        "[resource.required.type]\nimage = false",
    ],
)
def test_invalid_configuration(
    tmp_path: Path,
    configuration: str,
) -> None:
    (tmp_path / "studio.toml").write_text(
        configuration,
        encoding="utf-8",
    )

    with pytest.raises(ValueError, match="studio.toml"):
        load_requirements(tmp_path)
