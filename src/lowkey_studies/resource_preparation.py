"""Prepare external resource candidates before persistent acquisition."""

import re
from collections.abc import Callable
from dataclasses import dataclass

from lowkey_studies.resource_requirements import ResourceRequirements
from lowkey_studies.resource_url import URLResource, classify_url

PROTECTED_PROPERTIES = frozenset(
    {
        "id",
        "filename",
        "url",
        "provider",
        "provider-id",
        "source",
        "source-path",
        "refresh",
    }
)

Prompt = Callable[[str], str]


@dataclass(frozen=True)
class PreparedResource:
    locator: URLResource
    properties: dict[str, str]


def parse_properties(
    arguments: tuple[str, ...],
) -> dict[str, str]:
    """Parse repeatable key=value arguments."""
    result: dict[str, str] = {}

    for argument in arguments:
        key, separator, value = argument.partition("=")

        if not separator or not key.strip() or key != key.strip():
            raise ValueError(f"Expected property key=value: {argument!r}")

        if key in PROTECTED_PROPERTIES:
            raise ValueError(f"Protected resource property: {key}")

        if key in result:
            raise ValueError(f"Duplicate resource property: {key}")

        result[key] = value

    return result


def _validate_properties(properties: dict[str, str]) -> None:
    for key in ("type", "title", "provider", "provider-id"):
        if key in properties and not properties[key].strip():
            raise ValueError(f"Invalid resource property: {key}")

    if "id-name" in properties:
        name = properties["id-name"]

        if not re.fullmatch(r"[A-Za-z0-9_-]+", name) or name.isdecimal():
            raise ValueError(f"Invalid resource ID-name: {name!r}")


def prepare_url_resource(
    url: str,
    arguments: tuple[str, ...],
    requirements: ResourceRequirements,
    prompt: Prompt,
) -> PreparedResource:
    """Resolve a candidate without modifying the repository."""
    locator = classify_url(url)
    properties = locator.properties()
    properties.update(parse_properties(arguments))

    resource_type = properties["type"]

    if not resource_type.strip():
        raise ValueError("Resource type cannot be blank")

    required = requirements.resolve(
        locator.provider,
        resource_type,
    )

    # Reject impossible requirements before asking any questions.
    for key in required:
        if key in PROTECTED_PROPERTIES and not properties.get(key, "").strip():
            raise ValueError(f"Required protected property unavailable: {key}")

    # Validate explicit ID-name before prompting.
    if "id-name" in properties:
        _validate_properties({"id-name": properties["id-name"]})

    for key in required:
        if properties.get(key, "").strip():
            continue

        value = prompt(key)

        if not value.strip():
            raise ValueError(f"Required resource property cannot be blank: {key}")

        properties[key] = value

    _validate_properties(properties)

    return PreparedResource(
        locator=locator,
        properties=properties,
    )
