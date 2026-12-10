"""Read-only Notebook presentation configuration and section rendering."""

import html
from collections.abc import Mapping
from dataclasses import dataclass
from pathlib import Path
from typing import cast
from urllib.parse import quote, urlsplit

from ruamel.yaml import YAML

from lowkey_studies.frontmatter import read_frontmatter


def mapping(value: object) -> dict[str, object]:
    if not isinstance(value, dict):
        raise ValueError("Expected a metadata mapping")
    return cast(dict[str, object], value)


def merge(
    base: dict[str, object],
    override: Mapping[str, object],
) -> None:
    for key, value in override.items():
        if isinstance(value, dict):
            nested = mapping(base.get(key, {})).copy()
            merge(nested, cast(dict[str, object], value))
            base[key] = nested
        else:
            base[key] = value


def settings_for(
    host: Path,
    metadata: Mapping[str, object],
) -> dict[str, object]:
    root = next(
        (p for p in host.parents if (p / "_quarto.yml").is_file()),
        None,
    )

    if root is None:
        raise ValueError("No Quarto project found")

    settings: dict[str, object] = {}

    paths = [
        root / "_quarto.yml",
        *(
            p / "_metadata.yml"
            for p in reversed(host.parents)
            if p == root or root in p.parents
        ),
    ]

    for path in paths:
        if path.is_file():
            yaml = YAML(typ="safe")
            raw: object = yaml.load(  # pyright: ignore[reportUnknownMemberType]
                path.read_text(encoding="utf-8")
            )

            if raw is not None:
                merge(
                    settings,
                    mapping(mapping(raw).get("studio-presentation", {})),
                )

    merge(
        settings,
        mapping(metadata.get("studio-presentation", {})),
    )

    return settings


@dataclass(frozen=True)
class Section:
    id: str
    title: str
    kind: str
    categories: tuple[str, ...] = ()
    width: int = 600


def resources_for(
    metadata: Mapping[str, object],
    kind: str,
) -> list[dict[str, object]]:
    raw = metadata.get("studio-resources")

    if raw is None:
        return []

    if not isinstance(raw, list):
        raise ValueError("studio-resources must be a sequence")

    return [
        resource
        for item in cast(list[object], raw)
        if (resource := mapping(item)).get("type") == kind
    ]


def locator(
    resource: Mapping[str, object],
    host: Path,
) -> str | None:
    filename = resource.get("filename")

    if (
        isinstance(filename, str)
        and filename
        and Path(filename).name == filename
        and filename not in {".", ".."}
    ):
        path = host.parent / filename

        if path.is_file() and not path.is_symlink():
            return quote(filename)

    url = resource.get("url")

    if isinstance(url, str):
        parsed = urlsplit(url)

        if (
            parsed.scheme in {"http", "https"}
            and parsed.hostname
            and not parsed.username
            and not parsed.password
        ):
            return url

    return None


def render_document(
    host: Path,
    sections: list[Section],
) -> str:
    metadata = read_frontmatter(host)
    settings = settings_for(host, metadata)

    mode = settings.get("mode", "normal")

    if mode not in ("normal", "all", "diagnostic"):
        raise ValueError("Invalid presentation mode")

    raw_categories = metadata.get("categories", [])

    categories: list[object]

    if isinstance(raw_categories, str):
        categories = [raw_categories]
    elif isinstance(raw_categories, list):
        categories = cast(list[object], raw_categories)
    else:
        categories = []

    names = {
        category.casefold() for category in categories if isinstance(category, str)
    }

    overrides = mapping(settings.get("sections", {}))
    output: list[str] = []

    for section in sections:
        options = mapping(overrides.get(section.id, {}))

        enabled = options.get("enabled", True)

        if not isinstance(enabled, bool):
            raise ValueError(f"Invalid enabled setting: {section.id}")

        eligible = not section.categories or any(
            category.casefold() in names for category in section.categories
        )

        width = options.get("width", section.width)

        if not isinstance(width, int) or isinstance(width, bool) or width <= 0:
            raise ValueError(f"Invalid width: {section.id}")

        lines: list[str] = []

        for resource in resources_for(metadata, section.kind):
            target = locator(resource, host)

            if target is None:
                continue

            label = html.escape(
                str(resource.get("title") or resource.get("filename") or target)
            )

            href = html.escape(target, quote=True)
            link = f'<a href="{href}">{label}</a>'

            if section.kind == "image":
                lines.append(
                    f'<img src="{href}" '
                    f'alt="{label}" '
                    f'width="{width}" '
                    f'style="max-width:100%" /> {link}'
                )

            elif (
                section.kind == "video"
                and resource.get("filename")
                and not target.startswith(("http://", "https://"))
            ):
                lines.append(
                    '<video controls preload="metadata" '
                    f'width="{width}" '
                    f'style="max-width:100%" '
                    f'src="{href}"></video> {link}'
                )

            else:
                lines.append(link)

        visible = enabled and bool(lines) and (eligible or mode == "all")

        if mode == "diagnostic" or visible:
            output.append(f"## {section.title}\n")

            if mode == "diagnostic":
                output.append(
                    f"Enabled: {enabled}; "
                    f"category eligible: {eligible}; "
                    f"available: {len(lines)}; "
                    f"width: {width}.\n"
                )

            output.extend(f"- {line}" for line in lines)
            output.append("")

    return "\n".join(output)
