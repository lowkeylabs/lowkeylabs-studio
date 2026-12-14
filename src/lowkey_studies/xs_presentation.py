"""Discover XS projects and present compact, canvas-oriented summaries."""

import html
from collections.abc import Mapping
from dataclasses import dataclass
from pathlib import Path, PureWindowsPath
from typing import cast

from lowkey_studies.presentation import resources_for
from lowkey_studies.reporting.text import OPERATIONS, TECHNOLOGIES
from lowkey_xs import Canvas, Configuration, Project, extract_project
from lowkey_xs.parameters import parameter_applicability


@dataclass(frozen=True)
class XSResult:
    filename: str
    project: Project | None
    error: str | None = None


def _names(metadata: Mapping[str, object]) -> tuple[str, ...]:
    return tuple(
        name
        for resource in resources_for(metadata, "project")
        if isinstance(name := resource.get("filename"), str)
        and name.lower().endswith(".xs")
        and Path(name).name == name
        and not any(char in name for char in ("/", "\\", "\0"))
        and not PureWindowsPath(name).drive
    )


def _available(path: Path) -> bool:
    try:
        return not path.is_symlink() and path.is_file()
    except OSError:
        return False


def xs_files(metadata: Mapping[str, object], host: Path) -> tuple[Path, ...]:
    """Return available local XS paths in authored resource order."""
    return tuple(
        path for name in _names(metadata) if _available(path := host.parent / name)
    )


def xs_projects(metadata: Mapping[str, object], host: Path) -> tuple[XSResult, ...]:
    """Extract each safe local XS candidate, isolating ordinary file failures."""
    results: list[XSResult] = []
    for name in _names(metadata):
        path = host.parent / name
        if not _available(path):
            results.append(XSResult(name, None, "Local XS file unavailable"))
            continue
        try:
            project = extract_project(path)
        except ValueError, OSError:
            results.append(XSResult(name, None, "Invalid or unreadable XS project"))
        else:
            results.append(XSResult(name, project))
    return tuple(results)


def _text(value: object) -> str | None:
    return value.strip() if isinstance(value, str) and value.strip() else None


def project_header(result: XSResult, *, show_notes: bool = True) -> str:
    """Render escaped project information, independently of canvas tables."""
    parts = [f"<h3>{html.escape(result.filename)}</h3>"]
    project = result.project
    if project is None:
        parts.append(
            f"<p>{html.escape(result.error or 'Local XS file unavailable')}</p>"
        )
        return "\n".join(parts)
    equipment = _text(project.device.get("extName"))
    if equipment is not None:
        parts.append(f"<p><strong>Equipment:</strong> {html.escape(equipment)}</p>")
    if show_notes:
        note = _text(project.metadata.notes.get("note"))
        if note is not None:
            parts.append(
                "<p><strong>Project notes:</strong></p>\n"
                f'<p style="white-space: pre-wrap">{html.escape(note)}</p>'
            )
    return "\n".join(parts)


def _material(canvas: Canvas) -> str | None:
    name = canvas.material.get("name")
    if isinstance(name, dict):
        name = cast(dict[str, object], name).get("en")
    material = _text(name)
    identifier = canvas.material.get("id")
    if material is None and (
        isinstance(identifier, str)
        or (isinstance(identifier, int) and not isinstance(identifier, bool))
    ):
        material = f"ID: {identifier}" if str(identifier).strip() else None
    return material


def canvas_header(canvas: Canvas, number: int) -> str:
    """Preserve the public canvas heading helper for existing callers."""
    title = _text(canvas.raw.get("title")) or f"Canvas {number}"
    parts = [f"<h4>{html.escape(title)}</h4>"]
    if (material := _material(canvas)) is not None:
        parts.append(f"<p><strong>Material:</strong> {html.escape(material)}</p>")
    parts.append(f"<p><strong>Mode:</strong> {html.escape(canvas.mode)}</p>")
    return "\n".join(parts)


def _operation(operation: str) -> str:
    return {
        "VECTOR_CUTTING": "Cut",
        "VECTOR_ENGRAVING": "Score",
        "FILL_VECTOR_ENGRAVING": "Engrave",
        "INK_PRINT": "Print",
    }.get(operation, OPERATIONS.get(operation, operation))


def _mode(config: Configuration) -> str:
    technology = config.technology
    if technology == "inkjet":
        return "Inkjet"
    name = TECHNOLOGIES.get(technology, technology) if technology else "Unknown"
    if config.nominal_power_w is not None:
        name += f" {config.nominal_power_w} W"
    return name


def _value(config: Configuration, key: str) -> str:
    if config.technology == "inkjet":
        return "-"
    if (
        parameter_applicability(key, config.values, config.technology, config.operation)
        == "inapplicable"
    ):
        return "-"
    value = config.values.get(key)
    if value is None:
        return "-"
    if isinstance(value, bool):
        return "Yes" if value else "No"
    return str(value)


def _configurations(canvas: Canvas, diagnostic: bool) -> tuple[Configuration, ...]:
    return canvas.configurations + tuple(
        config
        for config in canvas.inactive_configurations
        if config.state == "ignored" or diagnostic
    )


def configuration_table(canvas: Canvas, *, diagnostic: bool = False) -> str:
    """One concise process table per canvas, preserving processing state."""
    configs = _configurations(canvas, diagnostic)
    if not configs:
        return "<p>No resolved processing configurations.</p>"
    headings = ("Mode", "Process", "Power (%)", "Speed (mm/s)", "LPC", "Air assist")
    parts = [
        '<div class="studio-xs-table-wrap">',
        '<table class="studio-xs-table">',
        "<thead><tr>"
        + "".join(
            f'<th scope="col">{html.escape(heading)}</th>' for heading in headings
        )
        + "</tr></thead>",
        "<tbody>",
    ]
    for config in configs:
        state = config.state
        process = _operation(config.operation)
        if state != "enabled":
            process += f" ({state})"
        cells = (
            _mode(config),
            process,
            _value(config, "power"),
            _value(config, "speed"),
            _value(config, "density"),
            _value(config, "airPump"),
        )
        klass = ' class="studio-xs-inactive"' if state != "enabled" else ""
        parts.append(
            f"<tr{klass}>"
            + "".join(f"<td>{html.escape(cell)}</td>" for cell in cells)
            + "</tr>"
        )
    parts.extend(("</tbody></table></div>",))
    return "\n".join(parts)


def canvas_summary(canvas: Canvas, number: int, *, diagnostic: bool = False) -> str:
    """An independently framed canvas with a preview slot and compact process table.

    The current extracted Canvas has no image bytes or image path. A labeled
    placeholder avoids misrepresenting the project-level cover as canvas art.
    """
    title = _text(canvas.raw.get("title")) or f"Canvas {number}"
    material = _material(canvas)
    subtitle = (
        f"<strong>Material:</strong> {html.escape(material)}"
        if material
        else "Material: -"
    )
    return "\n".join(
        (
            '<section class="studio-xs-canvas">',
            f"<h4>{html.escape(title)}</h4>",
            f'<p class="studio-xs-material">{subtitle}</p>',
            '<div class="studio-xs-layout">',
            '<div class="studio-xs-preview" role="note" '
            'aria-label="Canvas preview unavailable">Canvas preview unavailable</div>',
            '<div class="studio-xs-processes">',
            configuration_table(canvas, diagnostic=diagnostic),
            "</div></div></section>",
        )
    )
