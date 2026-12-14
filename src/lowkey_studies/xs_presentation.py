"""Discover and extract colocated XS projects without modifying resources."""

import html
from collections.abc import Mapping
from dataclasses import dataclass
from pathlib import Path, PureWindowsPath
from typing import cast

from lowkey_studies.presentation import resources_for
from lowkey_studies.reporting.text import OPERATIONS, TECHNOLOGIES
from lowkey_xs import Canvas, Configuration, Project, extract_project
from lowkey_xs.parameters import (
    parameter_applicability,
    parameter_definition,
)
from lowkey_xs.presentation_parameters import LABELS, parameter_keys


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
            # Native exceptions can include private absolute paths.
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
        error = result.error or "Local XS file unavailable"
        parts.append(f"<p>{html.escape(error)}</p>")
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


def canvas_header(canvas: Canvas, number: int) -> str:
    """Render saved canvas identity, material and mode without inference."""
    title = _text(canvas.raw.get("title")) or f"Canvas {number}"
    parts = [f"<h4>{html.escape(title)}</h4>"]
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
    if material is not None:
        parts.append(f"<p><strong>Material:</strong> {html.escape(material)}</p>")
    parts.append(f"<p><strong>Mode:</strong> {html.escape(canvas.mode)}</p>")
    return "\n".join(parts)


def _parameter_heading(key: str) -> str:
    if key in LABELS:
        return LABELS[key]
    definition = parameter_definition(key)
    if definition is None:
        return key
    if key in {"bitmapMode", "bitmapEngraveMode", "compensationStrength"}:
        return definition.label
    return f"{definition.label} ({definition.unit or 'unit unverified'})"


def _parameter_cell(config: Configuration, key: str) -> str:
    state = parameter_applicability(
        key, config.values, config.technology, config.operation
    )
    if state == "inapplicable":
        return "—"
    if key not in config.values:
        return "Missing"
    value = config.values[key]
    if value is None:
        return "Unknown"
    text = ("Yes" if value else "No") if isinstance(value, bool) else str(value)
    return text + (" (?)" if state == "undetermined" else "")


def configuration_table(canvas: Canvas, *, diagnostic: bool = False) -> str:
    """Group saved settings by module and operation, not native layer."""
    configs = canvas.configurations + tuple(
        config
        for config in canvas.inactive_configurations
        if config.state == "ignored" or diagnostic
    )
    if not configs:
        return "<p>No resolved processing configurations.</p>"
    groups: dict[
        tuple[str | None, int | None, str | None, str], list[Configuration]
    ] = {}
    for config in configs:
        key = (
            config.technology,
            config.nominal_power_w,
            config.laser_id,
            config.operation,
        )
        groups.setdefault(key, []).append(config)
    parts: list[str] = []
    for (technology, watts, _, operation), rows in groups.items():
        module = TECHNOLOGIES.get(technology, technology) if technology else "Unknown"
        if technology == "inkjet":
            module = "Printer"
        if watts is not None:
            module += f" · {watts} W"
        label = {
            "VECTOR_CUTTING": "Cut",
            "VECTOR_ENGRAVING": "Score",
            "FILL_VECTOR_ENGRAVING": "Engrave",
        }.get(operation, OPERATIONS.get(operation, operation))
        columns = tuple(
            dict.fromkeys(key for config in rows for key in parameter_keys(config))
        )
        headings = ["State", "Objects", *map(_parameter_heading, columns)]
        parts.extend(
            [
                f"<p><strong>{html.escape(module)} — {html.escape(label)}</strong></p>",
                '<div style="overflow-x: auto">',
                "<table>",
                "<thead><tr>"
                + "".join(f'<th scope="col">{html.escape(h)}</th>' for h in headings)
                + "</tr></thead>",
                "<tbody>",
            ]
        )
        for config in rows:
            cells = [
                config.state.capitalize(),
                str(len(config.display_ids)),
                *(_parameter_cell(config, key) for key in columns),
            ]
            parts.append(
                "<tr>"
                + "".join(f"<td>{html.escape(cell)}</td>" for cell in cells)
                + "</tr>"
            )
        parts.append("</tbody></table></div>")
    parts.append(
        "<p>— = inapplicable; Missing = absent; Unknown = null; "
        "(?) = applicability undetermined. Saved fabrication configuration, "
        "not evidence of execution.</p>"
    )
    return "\n".join(parts)
