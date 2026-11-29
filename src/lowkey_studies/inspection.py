"""Construct and render read-only XS inspection reports."""

import json
from pathlib import Path
from typing import cast

from lowkey_studies.compact import compact_text, comparison_report
from lowkey_studies.reporting import render_text
from lowkey_xs import Configuration, Project, extract_project
from lowkey_xs.records import Record

SUMMARY_PARAMETERS = (
    "power",
    "speed",
    "density",
    "repeat",
    "airPump",
    "frequency",
    "pulseWidth",
    "dpi",
    "dpiX",
    "dpiY",
    "bitmapMode",
    "defocus_distance",
    "dotDuration",
    "layer_h",
    "bitmapEngraveMode",
    "depthCompensation",
)
NOTICE = "Saved fabrication configuration, not evidence of execution."


def _configuration(config: Configuration, level: str) -> dict[str, object]:
    entry: dict[str, object] = {
        "operation": config.operation,
        "technology": config.technology,
        "nominal_power_w": config.nominal_power_w,
        "object_count": len(config.display_ids),
    }
    if level == "summary":
        entry["applicable"] = {
            key: config.applicable[key]
            for key in SUMMARY_PARAMETERS
            if key in config.applicable
        }
    else:
        entry.update(
            laser_id=config.laser_id,
            applicable=config.applicable,
            display_ids=config.display_ids,
            resolved=config.values,
        )
    return entry


def _diagnostics(diagnostics: tuple[str, ...], level: str) -> tuple[str, ...]:
    if level != "summary":
        return diagnostics
    inactive = sum(m.startswith("Inactive binding:") for m in diagnostics)
    remaining = tuple(m for m in diagnostics if not m.startswith("Inactive binding:"))
    if inactive:
        noun = "binding" if inactive == 1 else "bindings"
        return (f"{inactive} inactive {noun}", *remaining)
    return remaining


def _material(material: dict[str, object]) -> dict[str, object]:
    result = material.copy()
    name = result.get("name")

    if isinstance(name, dict):
        # Retain the native translation map in detail and raw reports.
        result["name"] = cast(Record, name).get("en")

    return result


def report(project: Project, level: str = "summary") -> dict[str, object]:
    if level not in ("summary", "detail", "raw"):
        raise ValueError(f"Unknown inspection level: {level}")
    metadata = project.metadata
    result: dict[str, object] = {
        "name": metadata.raw.get("projectName"),
        "equipment": project.device.get("extName"),
        "canvas_count": len(project.canvases),
        "artwork_count": sum(len(c.artwork) for c in project.canvases),
        "technologies": sorted(
            {
                k.technology
                for c in project.canvases
                for k in c.configurations
                if k.technology is not None
            }
        ),
    }
    canvases: list[dict[str, object]] = []
    for canvas in project.canvases:
        item: dict[str, object] = {
            "title": canvas.raw.get("title"),
            "material": (
                _material(canvas.material) if level == "summary" else canvas.material
            ),
            "mode": canvas.mode,
            "artwork_count": len(canvas.artwork),
            "excluded_count": len(canvas.excluded_ids),
            "configurations": [_configuration(k, level) for k in canvas.configurations],
            "diagnostics": _diagnostics(canvas.diagnostics, level),
        }
        if level == "summary" and len(canvas.configurations) > 1:
            item["comparisons"] = comparison_report(canvas)
        if level != "summary":
            item.update(
                id=canvas.id,
                excluded_ids=canvas.excluded_ids,
                mode_data=canvas.mode_data,
                layers=canvas.raw.get("layerData"),
                groups=canvas.raw.get("groupData"),
                artwork=[
                    {"id": a.id, "parents": a.parents, "visible": a.visible}
                    for a in canvas.artwork
                ],
            )
        if level == "raw":
            item.update(
                native_canvas=canvas.raw, native_artwork=[a.raw for a in canvas.artwork]
            )
        canvases.append(item)
    result["canvases"] = canvases
    if level != "summary":
        result.update(
            project_id=metadata.raw.get("projectId"),
            format_version=metadata.format_version,
            version=metadata.raw.get("version"),
            version_info=metadata.raw.get("versionInfo"),
            description=metadata.description,
            notes=metadata.notes,
            persistence=metadata.persistence,
            cover_present=metadata.cover is not None,
            resources=sorted(project.resources),
        )
    if level == "raw":
        result.update(native_project=metadata.raw, native_device=project.device)
    result["notice"] = NOTICE
    return result


def inspect_project(path: Path, level: str, output_format: str) -> str:
    if output_format not in ("text", "json"):
        raise ValueError(f"Unknown inspection format: {output_format}")
    project = extract_project(path)
    data = report(project, level)
    if output_format == "json":
        return json.dumps(data, ensure_ascii=True, sort_keys=True, indent=2)
    if level == "summary":
        return compact_text(project, data)
    return render_text(data)
