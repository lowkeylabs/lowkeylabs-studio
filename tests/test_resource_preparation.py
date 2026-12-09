from pathlib import Path

import pytest

from lowkey_studies.resource_preparation import (
    parse_properties,
    prepare_url_resource,
)
from lowkey_studies.resource_requirements import (
    ResourceRequirements,
    load_requirements,
)

YOUTUBE_URL = "https://www.youtube.com/watch?v=oAnziJrQTBA"
IMAGE_URL = "https://example.com/images/copper.png"


def unexpected_prompt(key: str) -> str:
    pytest.fail(f"Unexpected prompt: {key}")


def test_parse_properties() -> None:
    assert parse_properties(
        (
            "title=Copper plate",
            "note=a=b",
            "description=Example",
        )
    ) == {
        "title": "Copper plate",
        "note": "a=b",
        "description": "Example",
    }


@pytest.mark.parametrize(
    "arguments",
    [
        ("title",),
        ("=value",),
        (" title=value",),
        ("title=one", "title=two"),
        ("id=1",),
        ("filename=image.png",),
        ("url=https://example.com",),
        ("provider=youtube",),
        ("provider-id=123",),
    ],
)
def test_invalid_properties(
    arguments: tuple[str, ...],
) -> None:
    with pytest.raises(ValueError):
        parse_properties(arguments)


def test_default_prompt() -> None:
    prompts: list[str] = []

    def prompt(key: str) -> str:
        prompts.append(key)
        return "Plate preparation"

    result = prepare_url_resource(
        YOUTUBE_URL,
        (),
        ResourceRequirements(),
        prompt,
    )

    assert prompts == ["title"]

    assert result.properties == {
        "url": YOUTUBE_URL,
        "type": "video",
        "provider": "youtube",
        "provider-id": "oAnziJrQTBA",
        "title": "Plate preparation",
    }


def test_noninteractive_preparation() -> None:
    requirements = ResourceRequirements(
        providers={
            "youtube": ("url", "title", "note"),
        },
    )

    result = prepare_url_resource(
        YOUTUBE_URL,
        (
            "title=Plate preparation",
            "note=Investigate laser alternatives",
            "id-name=plate-preparation",
        ),
        requirements,
        unexpected_prompt,
    )

    assert result.properties["title"] == "Plate preparation"
    assert result.properties["note"] == ("Investigate laser alternatives")
    assert result.properties["id-name"] == "plate-preparation"
    assert "id" not in result.properties


def test_prompt_order(tmp_path: Path) -> None:
    (tmp_path / "studio.toml").write_text(
        """
[resource.required.provider]
youtube = ["url", "note", "title", "description"]
""",
        encoding="utf-8",
    )

    prompts: list[str] = []

    def prompt(key: str) -> str:
        prompts.append(key)
        return f"Authored {key}"

    result = prepare_url_resource(
        YOUTUBE_URL,
        ("title=Explicit title",),
        load_requirements(tmp_path),
        prompt,
    )

    assert prompts == ["note", "description"]
    assert result.properties["title"] == "Explicit title"


def test_type_override() -> None:
    requirements = ResourceRequirements(
        types={"tutorial": ("note",)},
    )

    result = prepare_url_resource(
        "https://example.com/tutorial",
        ("type=tutorial", "note=Useful"),
        requirements,
        unexpected_prompt,
    )

    assert result.properties["type"] == "tutorial"
    assert result.properties["note"] == "Useful"


def test_provider_precedence_after_type_override() -> None:
    requirements = ResourceRequirements(
        providers={"youtube": ("note",)},
        types={"tutorial": ("description",)},
    )

    result = prepare_url_resource(
        YOUTUBE_URL,
        ("type=tutorial", "note=Useful"),
        requirements,
        unexpected_prompt,
    )

    assert result.properties["type"] == "tutorial"
    assert "description" not in result.properties


def test_empty_requirements() -> None:
    result = prepare_url_resource(
        YOUTUBE_URL,
        (),
        ResourceRequirements(default=()),
        unexpected_prompt,
    )

    assert "title" not in result.properties


def test_blank_required_property() -> None:
    with pytest.raises(ValueError, match="cannot be blank"):
        prepare_url_resource(
            YOUTUBE_URL,
            (),
            ResourceRequirements(),
            lambda key: " ",
        )


def test_blank_explicit_required_property() -> None:
    result = prepare_url_resource(
        YOUTUBE_URL,
        ("title=",),
        ResourceRequirements(),
        lambda key: "Replacement title",
    )

    assert result.properties["title"] == "Replacement title"


@pytest.mark.parametrize(
    "property_name",
    ["id", "filename", "provider", "provider-id"],
)
def test_unavailable_protected_requirement(
    property_name: str,
) -> None:
    with pytest.raises(ValueError, match="protected property"):
        prepare_url_resource(
            "https://example.com/",
            (),
            ResourceRequirements(
                default=("title", property_name),
            ),
            unexpected_prompt,
        )


@pytest.mark.parametrize(
    "argument",
    [
        "type=",
        "id-name=123",
        "id-name=two words",
        "id-name=",
    ],
)
def test_invalid_explicit_metadata(argument: str) -> None:
    with pytest.raises(ValueError):
        prepare_url_resource(
            YOUTUBE_URL,
            (argument,),
            ResourceRequirements(default=()),
            unexpected_prompt,
        )


def test_cancellation() -> None:
    def cancel(key: str) -> str:
        raise KeyboardInterrupt

    with pytest.raises(KeyboardInterrupt):
        prepare_url_resource(
            YOUTUBE_URL,
            (),
            ResourceRequirements(),
            cancel,
        )


def test_image_preparation(tmp_path: Path) -> None:
    configuration = tmp_path / "studio.toml"

    configuration.write_text(
        """
[resource.required.type]
image = ["url", "title", "note"]
""",
        encoding="utf-8",
    )

    original = configuration.read_bytes()

    result = prepare_url_resource(
        IMAGE_URL,
        (
            "title=Copper plate",
            "note=Reference image",
        ),
        load_requirements(tmp_path),
        unexpected_prompt,
    )

    assert result.locator.image_filename == "copper.png"

    assert result.properties == {
        "url": IMAGE_URL,
        "type": "image",
        "title": "Copper plate",
        "note": "Reference image",
    }

    assert configuration.read_bytes() == original
    assert list(tmp_path.iterdir()) == [configuration]
