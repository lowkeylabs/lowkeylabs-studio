"""Compose the independent Notebook XS viewer section."""

import html
from collections.abc import Mapping
from pathlib import Path
from typing import cast

from lowkey_studies.presentation import (
    gallery,
    image_card,
    locator,
    positive_int,
    resources_for,
    section_heading,
    section_options,
    section_visible,
)
from lowkey_studies.xs_presentation import canvas_summary, project_header, xs_projects

_XS_STYLE = """<style>
.studio-xs-canvas { border: 1px solid var(--studio-border, #ccc);
  border-top: 3px solid var(--studio-accent, #777); border-radius: .5rem;
  padding: 1rem; margin: .75rem 0; }
.studio-xs-canvas h4 { margin: 0 0 .35rem; }
.studio-xs-material { margin: 0 0 .35rem; color: var(--studio-muted, inherit); }
.studio-xs-processes { min-width: 0; }
.studio-xs-table-wrap { overflow-x: auto; }
.studio-xs-table { width: 100%; font-size: .85rem; }
.studio-xs-table th, .studio-xs-table td { padding: .4rem .5rem; }
.studio-xs-inactive { opacity: .65; }
.studio-xs-notes { white-space: pre-wrap; margin: 0 0 .5rem; }
.studio-xs-associated { margin-top: .5rem; }
.studio-xs-associated > p { margin: 0 0 .35rem; }
</style>"""


def _canvas_title(canvas: object, number: int) -> str:
    """Use the same visible title and fallback as canvas_summary."""
    from lowkey_xs import Canvas

    if not isinstance(canvas, Canvas):
        raise TypeError("Expected XS canvas")
    title = canvas.raw.get("title")
    return (
        title.strip()
        if isinstance(title, str) and title.strip()
        else f"Canvas {number}"
    )


def _associations(resource: Mapping[str, object]) -> list[dict[str, object]]:
    raw = resource.get("canvases", [])
    if not isinstance(raw, list):
        return []
    return [
        cast(dict[str, object], item)
        for item in cast(list[object], raw)
        if isinstance(item, dict)
    ]


def _image_index(metadata: Mapping[str, object]) -> dict[int, dict[str, object]]:
    images: dict[int, dict[str, object]] = {}
    for resource in resources_for(metadata, "image"):
        identifier = resource.get("id")
        if isinstance(identifier, int) and not isinstance(identifier, bool):
            images[identifier] = resource
    return images


def _resolved_associations(
    metadata: Mapping[str, object], host: Path
) -> list[tuple[Mapping[str, object], Mapping[str, object]]]:
    """Only associations to unique, existing canvas names are active."""
    projects = resources_for(metadata, "project")
    resolved: list[tuple[Mapping[str, object], Mapping[str, object]]] = []
    for result in xs_projects(metadata, host):
        if result.project is None:
            continue
        resource = next(
            (r for r in projects if r.get("filename") == result.filename), None
        )
        if resource is None:
            continue
        associations = _associations(resource)
        titles = [_canvas_title(c, n) for n, c in enumerate(result.project.canvases, 1)]
        for title in titles:
            matches = [a for a in associations if a.get("name") == title]
            if titles.count(title) == 1 and len(matches) == 1:
                resolved.append((resource, matches[0]))
    return resolved


def associated_image_ids(metadata: Mapping[str, object], host: Path) -> set[int]:
    """Image IDs rendered in XS canvases, for supporting-gallery exclusion."""
    images = _image_index(metadata)
    used: set[int] = set()
    for _, association in _resolved_associations(metadata, host):
        raw = association.get("images", [])
        if isinstance(raw, list):
            for identifier in cast(list[object], raw):
                if isinstance(identifier, int) and not isinstance(identifier, bool):
                    resource = images.get(identifier)
                    if resource is not None and locator(resource, host) is not None:
                        used.add(identifier)
    return used


def _annotations(
    association: Mapping[str, object],
    images: Mapping[int, dict[str, object]],
    host: Path,
    width: int,
    diagnostic: bool,
) -> tuple[str, str]:
    parts: list[str] = []
    notes = association.get("notes")
    if isinstance(notes, str) and notes.strip():
        parts.append(
            '<p class="studio-xs-notes"><strong>Studio notes:</strong> '
            + html.escape(notes.strip())
            + "</p>"
        )
    raw_ids = association.get("images", [])
    cards: list[str] = []
    if isinstance(raw_ids, list):
        for identifier in cast(list[object], raw_ids):
            if not isinstance(identifier, int) or isinstance(identifier, bool):
                if diagnostic:
                    parts.append("<p>Invalid canvas image reference.</p>")
                continue
            resource = images.get(identifier)
            if resource is None:
                if diagnostic:
                    parts.append(f"<p>Canvas image {identifier} unavailable.</p>")
                continue
            target = locator(resource, host)
            if target is None:
                if diagnostic:
                    parts.append(f"<p>Canvas image {identifier} unavailable.</p>")
                continue
            label = resource.get("title") or resource.get("filename") or "Image"
            cards.append(image_card(target, str(label), width, resource))
    elif diagnostic:
        parts.append("<p>Invalid canvas images list.</p>")
    associated = (
        "::: {.studio-xs-associated}\n\n"
        "**Associated images**\n\n" + gallery(cards, 2) + "\n\n:::"
        if cards
        else ""
    )
    return "\n\n".join(parts), associated


def xs_viewer(
    metadata: Mapping[str, object], host: Path, settings: Mapping[str, object]
) -> str:
    """Render XS projects with optional canvas notes and image associations."""
    mode = settings.get("mode", "normal")
    options = section_options(settings, "xs-viewer")
    enabled = options.get("enabled", True)
    width = positive_int(options.get("width", 600), "width")
    show_notes = options.get("show-notes", True)
    if not isinstance(show_notes, bool):
        raise ValueError("Invalid show-notes setting")
    if not section_visible(mode, enabled, True, 1):
        return ""
    results = xs_projects(metadata, host)
    available = sum(result.project is not None for result in results)
    if not section_visible(mode, enabled, True, available):
        return ""
    diagnostic = mode == "diagnostic"
    projects = resources_for(metadata, "project")
    images = _image_index(metadata)
    parts = [
        section_heading(
            "Xtool XS Project Files", mode, enabled, True, available, width
        ),
        _XS_STYLE,
    ]
    for result in results:
        project = result.project
        if project is None and not diagnostic:
            continue
        blocks = [project_header(result, show_notes=show_notes)]
        if project is not None:
            resource = next(
                (r for r in projects if r.get("filename") == result.filename), None
            )
            associations = _associations(resource) if resource is not None else []
            titles = [_canvas_title(c, n) for n, c in enumerate(project.canvases, 1)]
            for number, canvas in enumerate(project.canvases, 1):
                title = titles[number - 1]
                matches = [a for a in associations if a.get("name") == title]
                annotation = ""
                associated = ""
                if titles.count(title) != 1 or len(matches) != 1:
                    if diagnostic and matches:
                        blocks.append(
                            f"<p>Ambiguous canvas association: {html.escape(title)}</p>"
                        )
                else:
                    annotation, associated = _annotations(
                        matches[0], images, host, width, diagnostic
                    )
                blocks.append(
                    canvas_summary(
                        canvas, number, diagnostic=diagnostic, annotations=annotation
                    )
                )
                if associated:
                    blocks.append(associated)
            if diagnostic:
                for association in associations:
                    name = association.get("name")
                    if not isinstance(name, str) or name not in titles:
                        blocks.append(
                            "<p>Unresolved canvas association: "
                            + html.escape(str(name))
                            + "</p>"
                        )
        parts.append(
            '<div class="studio-xs-project">\n' + "\n".join(blocks) + "\n</div>"
        )
    return "\n\n".join(parts) + "\n"
