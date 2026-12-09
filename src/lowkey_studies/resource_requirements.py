"""Configuration of required resource acquisition properties."""

import tomllib
from dataclasses import dataclass, field
from pathlib import Path
from typing import cast


@dataclass(frozen=True)
class ResourceRequirements:
    default: tuple[str, ...] = ("title",)
    providers: dict[str, tuple[str, ...]] = field(
        default_factory=dict[str, tuple[str, ...]]
    )
    types: dict[str, tuple[str, ...]] = field(
        default_factory=dict[str, tuple[str, ...]]
    )

    def resolve(
        self,
        provider: str | None,
        resource_type: str,
    ) -> tuple[str, ...]:
        """Resolve requirements without merging precedence levels."""
        if provider is not None and provider in self.providers:
            return self.providers[provider]

        if resource_type in self.types:
            return self.types[resource_type]

        return self.default


def _table(value: object, label: str) -> dict[str, object]:
    if not isinstance(value, dict):
        raise ValueError(f"{label} must be a table")
    return cast(dict[str, object], value)


def _properties(value: object, label: str) -> tuple[str, ...]:
    if not isinstance(value, list):
        raise ValueError(f"{label} must be a list")

    result: list[str] = []

    for item in cast(list[object], value):
        if (
            not isinstance(item, str)
            or not item.strip()
            or item != item.strip()
            or "=" in item
            or item in result
        ):
            raise ValueError(f"Invalid property in {label}: {item!r}")

        result.append(item)

    return tuple(result)


def _requirements_map(
    value: object,
    label: str,
) -> dict[str, tuple[str, ...]]:
    result: dict[str, tuple[str, ...]] = {}

    for name, properties in _table(value, label).items():
        if not name.strip() or name != name.strip():
            raise ValueError(f"Invalid name in {label}: {name!r}")

        result[name] = _properties(properties, f"{label}.{name}")

    return result


def parse_requirements(
    metadata: dict[str, object],
) -> ResourceRequirements:
    """Parse acquisition requirements from TOML configuration data."""
    resource = _table(metadata.get("resource", {}), "resource")
    required = _table(
        resource.get("required", {}),
        "resource.required",
    )

    unknown = set(required) - {"default", "provider", "type"}

    if unknown:
        raise ValueError(
            "Unknown resource.required keys: " + ", ".join(sorted(unknown))
        )

    return ResourceRequirements(
        default=_properties(
            required.get("default", ["title"]),
            "resource.required.default",
        ),
        providers=_requirements_map(
            required.get("provider", {}),
            "resource.required.provider",
        ),
        types=_requirements_map(
            required.get("type", {}),
            "resource.required.type",
        ),
    )


def load_requirements(repository_root: Path) -> ResourceRequirements:
    """Load requirements from the explicitly selected repository."""
    root = repository_root.resolve(strict=True)

    if not root.is_dir():
        raise ValueError(f"Not a repository directory: {root}")

    path = root / "studio.toml"

    try:
        with path.open("rb") as stream:
            metadata = tomllib.load(stream)

    except FileNotFoundError:
        if path.is_symlink():
            raise ValueError(f"Unavailable configuration: {path}") from None

        return ResourceRequirements()

    except (OSError, ValueError) as exc:
        raise ValueError(f"{path}: {exc}") from exc

    try:
        return parse_requirements(metadata)
    except ValueError as exc:
        raise ValueError(f"{path}: {exc}") from exc
