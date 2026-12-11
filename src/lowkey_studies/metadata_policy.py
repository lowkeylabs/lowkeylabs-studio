"""Read-only editorial policy shared by Notebook maintenance actions."""

import re
import tomllib
from dataclasses import dataclass
from pathlib import Path
from typing import cast


@dataclass(frozen=True)
class MetadataExpectations:
    required: tuple[str, ...] = ()
    recommended: tuple[str, ...] = ()
    named_images: tuple[str, ...] = ()


@dataclass(frozen=True)
class MetadataPolicy:
    default: MetadataExpectations
    categories: tuple[tuple[str, MetadataExpectations], ...]
    defaults: tuple[tuple[str, str], ...]
    creation_defaults: tuple[tuple[str, str], ...]
    creation_prompts: tuple[str, ...]
    field_order: tuple[str, ...]
    resource_field_order: tuple[str, ...]


DEFAULT = MetadataPolicy(
    MetadataExpectations(
        ("title", "description", "author", "date", "categories"),
        ("image", "abstract"),
    ),
    (
        ("creation", MetadataExpectations(named_images=("before", "after"))),
        ("equipment", MetadataExpectations(recommended=("image", "abstract"))),
        ("study", MetadataExpectations(recommended=("abstract",))),
    ),
    (("author", "lowkeylabs"),),
    (("date", "today"),),
    ("title",),
    (
        "title",
        "subtitle",
        "description",
        "author",
        "date",
        "date-modified",
        "categories",
        "image",
        "image-alt",
        "abstract-title",
        "abstract",
        "studio-resources",
    ),
    (
        "id",
        "id-name",
        "type",
        "filename",
        "url",
        "provider",
        "provider-id",
        "title",
        "note",
    ),
)


def _table(value: object, label: str) -> dict[str, object]:
    if not isinstance(value, dict):
        raise ValueError(f"{label} must be a table")
    return cast(dict[str, object], value)


def _keys(table: dict[str, object], allowed: set[str], label: str) -> None:
    unknown = table.keys() - allowed
    if unknown:
        raise ValueError(f"Unknown {label} keys: {', '.join(sorted(unknown))}")


def _names(value: object, label: str) -> tuple[str, ...]:
    if not isinstance(value, (list, tuple)):
        raise ValueError(f"{label} must be a list")
    result: list[str] = []
    for item in cast(tuple[object, ...] | list[object], value):
        if not isinstance(item, str) or not re.fullmatch(r"[A-Za-z0-9_-]+", item):
            raise ValueError(f"Invalid name in {label}: {item!r}")
        if label.endswith("named-images") and item.isdecimal():
            raise ValueError(f"Invalid resource name: {item}")
        if item not in result:
            result.append(item)
    return tuple(result)


def _expectations(
    value: object, base: MetadataExpectations, label: str
) -> MetadataExpectations:
    table = _table(value, label)
    _keys(table, {"required", "recommended", "named-images"}, label)
    return MetadataExpectations(
        _names(table.get("required", base.required), f"{label}.required"),
        _names(table.get("recommended", base.recommended), f"{label}.recommended"),
        _names(table.get("named-images", base.named_images), f"{label}.named-images"),
    )


def _defaults(
    value: object, base: tuple[tuple[str, str], ...], label: str
) -> tuple[tuple[str, str], ...]:
    result = dict(base)
    for key, item in _table(value, label).items():
        _names([key], label)
        if not isinstance(item, str) or not item.strip():
            raise ValueError(f"Invalid default in {label}: {key}")
        result[key] = item
    return tuple(result.items())


def _parse(raw: object) -> MetadataPolicy:
    table = _table(raw, "metadata")
    _keys(
        table,
        {"default", "defaults", "creation", "category", "normalization"},
        "metadata",
    )
    categories = dict(DEFAULT.categories)
    seen: set[str] = set()
    for name, value in _table(table.get("category", {}), "metadata.category").items():
        key = name.casefold()
        if not name.strip() or name != name.strip() or key in seen:
            raise ValueError(f"Invalid or duplicate policy category: {name!r}")
        seen.add(key)
        categories[key] = _expectations(
            value, categories.get(key, MetadataExpectations()), name
        )
    creation = _table(table.get("creation", {}), "metadata.creation")
    _keys(creation, {"defaults", "prompt-fields"}, "metadata.creation")
    norm = _table(table.get("normalization", {}), "metadata.normalization")
    _keys(norm, {"field-order", "resource-field-order"}, "metadata.normalization")
    prompts = _names(
        creation.get("prompt-fields", DEFAULT.creation_prompts),
        "metadata.creation.prompt-fields",
    )
    if "title" not in prompts:
        raise ValueError("metadata.creation.prompt-fields must include title")
    if "image" in prompts or "image-alt" in prompts or "studio-resources" in prompts:
        raise ValueError(
            "image, image-alt and studio-resources are managed by acquisition, "
            "not metadata.creation.prompt-fields"
        )
    return MetadataPolicy(
        _expectations(table.get("default", {}), DEFAULT.default, "metadata.default"),
        tuple(categories.items()),
        _defaults(table.get("defaults", {}), DEFAULT.defaults, "metadata.defaults"),
        _defaults(
            creation.get("defaults", {}),
            DEFAULT.creation_defaults,
            "metadata.creation.defaults",
        ),
        prompts,
        _names(norm.get("field-order", DEFAULT.field_order), "field-order"),
        _names(
            norm.get("resource-field-order", DEFAULT.resource_field_order),
            "resource-field-order",
        ),
    )


def load_metadata_policy(repository_root: Path) -> MetadataPolicy:
    """Load optional local overrides without modifying files or resolving sources."""
    root = repository_root.resolve(strict=True)
    if not root.is_dir():
        raise ValueError(f"Not a repository directory: {root}")
    path = root / "studio.toml"
    try:
        with path.open("rb") as stream:
            raw = tomllib.load(stream)
        return _parse(raw.get("metadata", {}))
    except FileNotFoundError:
        if path.is_symlink():
            raise ValueError(f"Unavailable configuration: {path}") from None
        return DEFAULT
    except (OSError, ValueError) as exc:
        raise ValueError(f"{path}: {exc}") from exc


def resolve_expectations(
    policy: MetadataPolicy, categories: tuple[str, ...]
) -> MetadataExpectations:
    """Combine expectations in policy order, with required taking precedence."""
    names = {name.casefold() for name in categories}
    rules = (
        policy.default,
        *(rule for name, rule in policy.categories if name in names),
    )
    required = tuple(dict.fromkeys(field for rule in rules for field in rule.required))
    recommended = tuple(
        dict.fromkeys(
            field
            for rule in rules
            for field in rule.recommended
            if field not in required
        )
    )
    images = tuple(dict.fromkeys(name for rule in rules for name in rule.named_images))
    return MetadataExpectations(required, recommended, images)
