"""Construct and render read-only XS inspection reports."""

import json
from pathlib import Path

from lowkey_studies.reporting import render_text
from lowkey_xs import Configuration, Project, extract_project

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
)

NOTICE = "Saved fabrication configuration, not evidence of execution."


def _configuration(
    config: Configuration,
    level: str,
) -> dict[str, object]:
    """Select processing information appropriate to the inspection level."""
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


def _diagnostics(
    diagnostics: tuple[str, ...],
    level: str,
) -> tuple[str, ...]:
    """Aggregate routine diagnostics without suppressing other warnings."""
    if level != "summary":
        return diagnostics

    inactive = sum(message.startswith("Inactive binding:") for message in diagnostics)

    remaining = tuple(
        message
        for message in diagnostics
        if not message.startswith("Inactive binding:")
    )

    if inactive:
        noun = "binding" if inactive == 1 else "bindings"
        return (f"{inactive} inactive {noun}", *remaining)

    return remaining


def report(
    project: Project,
    level: str = "summary",
) -> dict[str, object]:
    """Select extracted facts without inventing settings or units."""
    if level not in ("summary", "detail", "raw"):
        raise ValueError(f"Unknown inspection level: {level}")

    metadata = project.metadata

    technologies = sorted(
        {
            config.technology
            for canvas in project.canvases
            for config in canvas.configurations
            if config.technology is not None
        }
    )

    result: dict[str, object] = {
        "name": metadata.raw.get("projectName"),
        "equipment": project.device.get("extName"),
        "canvas_count": len(project.canvases),
        "artwork_count": sum(len(canvas.artwork) for canvas in project.canvases),
        "technologies": technologies,
    }

    canvases: list[dict[str, object]] = []

    for canvas in project.canvases:
        item: dict[str, object] = {
            "title": canvas.raw.get("title"),
            "material": canvas.material,
            "mode": canvas.mode,
            "artwork_count": len(canvas.artwork),
            "excluded_count": len(canvas.excluded_ids),
            "configurations": [
                _configuration(config, level) for config in canvas.configurations
            ],
            "diagnostics": _diagnostics(
                canvas.diagnostics,
                level,
            ),
        }

        if level != "summary":
            item.update(
                id=canvas.id,
                excluded_ids=canvas.excluded_ids,
                mode_data=canvas.mode_data,
                layers=canvas.raw.get("layerData"),
                groups=canvas.raw.get("groupData"),
                artwork=[
                    {
                        "id": artwork.id,
                        "parents": artwork.parents,
                        "visible": artwork.visible,
                    }
                    for artwork in canvas.artwork
                ],
            )

        if level == "raw":
            item.update(
                native_canvas=canvas.raw,
                native_artwork=[artwork.raw for artwork in canvas.artwork],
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
        result.update(
            native_project=metadata.raw,
            native_device=project.device,
        )

    result["notice"] = NOTICE

    return result


def inspect_project(
    path: Path,
    level: str,
    output_format: str,
) -> str:
    """Inspect an explicitly selected source without writing files."""
    if output_format not in ("text", "json"):
        raise ValueError(f"Unknown inspection format: {output_format}")

    data = report(extract_project(path), level)

    if output_format == "json":
        return json.dumps(
            data,
            ensure_ascii=True,
            sort_keys=True,
            indent=2,
        )

    return render_text(data)
