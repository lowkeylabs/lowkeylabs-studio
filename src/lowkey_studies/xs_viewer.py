"""Compose the independent Notebook XS viewer section."""

from collections.abc import Mapping
from pathlib import Path

from lowkey_studies.presentation import (
    positive_int,
    section_heading,
    section_options,
    section_visible,
)
from lowkey_studies.xs_presentation import (
    canvas_header,
    configuration_table,
    project_header,
    xs_projects,
)


def xs_viewer(
    metadata: Mapping[str, object], host: Path, settings: Mapping[str, object]
) -> str:
    """Render available projects, with failure details in diagnostic mode."""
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
    parts = [section_heading("XS viewer", mode, enabled, True, available, width)]
    for result in results:
        project = result.project
        if project is None and mode != "diagnostic":
            continue
        blocks = [project_header(result, show_notes=show_notes)]
        if project is not None:
            for number, canvas in enumerate(project.canvases, 1):
                blocks.extend(
                    (
                        canvas_header(canvas, number),
                        configuration_table(canvas, diagnostic=mode == "diagnostic"),
                    )
                )
        parts.append("<div>\n" + "\n".join(blocks) + "\n</div>")
    return "\n\n".join(parts) + "\n"
