"""Read-only Notebook presentation helpers."""

import html
from collections.abc import Mapping
from pathlib import Path
from typing import cast
from urllib.parse import quote, urlsplit

from ruamel.yaml import YAML

from lowkey_studies.local_image import local_image
from lowkey_studies.resource_metadata import validate_url


def mapping(value: object) -> dict[str, object]:
    if not isinstance(value, dict):
        raise ValueError("Expected a metadata mapping")
    return cast(dict[str, object], value)


def merge(base: dict[str, object], override: Mapping[str, object]) -> None:
    for key, value in override.items():
        if isinstance(value, dict):
            nested = mapping(base.get(key, {})).copy()
            merge(nested, cast(dict[str, object], value))
            base[key] = nested
        else:
            base[key] = value


def settings_for(host: Path, metadata: Mapping[str, object]) -> dict[str, object]:
    root = next((p for p in host.parents if (p / "_quarto.yml").is_file()), None)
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
                merge(settings, mapping(mapping(raw).get("studio-presentation", {})))
    merge(settings, mapping(metadata.get("studio-presentation", {})))
    return settings


def resources_for(metadata: Mapping[str, object], kind: str) -> list[dict[str, object]]:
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


def locator(resource: Mapping[str, object], host: Path) -> str | None:
    filename = resource.get("filename")
    if resource.get("type") == "image":
        asset = local_image(host.parent, filename)
        return quote(asset.name) if asset is not None else None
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


def source_page(resource: Mapping[str, object]) -> str | None:
    """Return a safe contextual URL, without implying ownership or rights."""
    value = resource.get("url-parent")
    if not isinstance(value, str) or any(c.isspace() or ord(c) < 32 for c in value):
        return None
    try:
        parts = urlsplit(value)
        hostname = parts.hostname
    except ValueError:
        return None
    if (
        parts.scheme not in {"http", "https"}
        or not hostname
        or parts.username is not None
        or parts.password is not None
    ):
        return None
    return value


def image_card(
    target: str, label: str, width: int, resource: Mapping[str, object]
) -> str:
    """Generate native Quarto lightbox Markdown inside a styled card."""
    # Native Markdown is important: Quarto must see the image to lightbox it
    # and to include its local asset in the rendered website.
    alt = html.escape(" ".join(label.split()), quote=True)
    image_target = target.replace("<", "%3C").replace(">", "%3E")
    image = (
        f"![](<{image_target}>)"
        f'{{.lightbox group="studio-resources" width="{width}" fig-alt="{alt}"}}'
    )
    caption = html.escape(label)
    parent = source_page(resource)
    if parent is None:
        try:
            parent = validate_url(resource.get("url"))
        except ValueError:
            pass
    if parent is not None:
        caption = resource_link(parent, label)
    note = resource.get("notes", resource.get("note"))
    note_markup = (
        f'<p class="studio-resource-notes">{html.escape(note.strip())}</p>'
        if isinstance(note, str) and note.strip()
        else ""
    )
    return (
        "::: {.studio-resource-card}\n\n"
        f'<div class="studio-resource-title">{caption}</div>\n\n'
        f"{image}\n\n" + (f"{note_markup}\n\n" if note_markup else "") + ":::"
    )


def gallery(cards: list[str], columns: int) -> str:
    return (
        f':::: {{.studio-resource-grid style="--studio-columns:{columns}"}}\n\n'
        + "\n\n".join(cards)
        + "\n\n::::"
    )


def positive_int(value: object, name: str) -> int:
    if not isinstance(value, int) or isinstance(value, bool) or value <= 0:
        raise ValueError(f"Invalid {name}")
    return value


def transformation(
    images: list[dict[str, object]], host: Path, width: int
) -> tuple[list[str], set[str]]:
    cards: list[str] = []
    targets: set[str] = set()
    for name in ("before", "after"):
        matches = [r for r in images if r.get("id-name") == name]
        if len(matches) > 1:
            raise ValueError(f"Duplicate image id-name: {name}")
        if not matches:
            return [], set()
        target = locator(matches[0], host)
        if target is None:
            return [], set()
        title = matches[0].get("title")
        label = title if isinstance(title, str) and title.strip() else name.capitalize()
        cards.append(image_card(target, label, width, matches[0]))
        targets.add(target)
    return cards, targets


def category_names(metadata: Mapping[str, object]) -> set[str]:
    raw = metadata.get("categories", [])
    if isinstance(raw, str):
        return {raw.casefold()}
    if isinstance(raw, list):
        return {v.casefold() for v in cast(list[object], raw) if isinstance(v, str)}
    return set()


def section_options(
    settings: Mapping[str, object], section_id: str
) -> dict[str, object]:
    return mapping(mapping(settings.get("sections", {})).get(section_id, {}))


def section_visible(
    mode: object, enabled: object, eligible: bool, available: int
) -> bool:
    if mode not in ("normal", "all", "diagnostic"):
        raise ValueError("Invalid presentation mode")
    if not isinstance(enabled, bool):
        raise ValueError("Invalid enabled setting")
    return mode == "diagnostic" or (
        enabled and available > 0 and (eligible or mode == "all")
    )


def section_heading(
    title: str,
    mode: object,
    enabled: object,
    eligible: bool,
    available: int,
    width: int,
) -> str:
    heading = f"## {title}\n"
    if mode == "diagnostic":
        heading += (
            f"\nEnabled: {enabled}; category eligible: {eligible}; "
            f"available: {available}; width: {width}.\n"
        )
    return heading


def resource_title(resource: Mapping[str, object], target: str) -> str:
    return str(resource.get("title") or resource.get("filename") or target)


def resource_link(target: str, title: str) -> str:
    return f'<a href="{html.escape(target, quote=True)}">{html.escape(title)}</a>'


def video_markup(target: str, title: str, width: int) -> str:
    link = resource_link(target, title)
    if target.startswith(("http://", "https://")):
        return link
    href = html.escape(target, quote=True)
    return (
        '<video controls preload="metadata" '
        f'width="{width}" style="max-width:100%" '
        f'src="{href}"></video> {link}'
    )
