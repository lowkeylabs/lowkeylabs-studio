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
    canvas_summary,
    project_header,
    xs_projects,
)

_XS_STYLE = """<style>
.studio-xs-canvas { border: 1px solid var(--studio-border, #ccc);
  border-top: 3px solid var(--studio-accent, #777); border-radius: .5rem;
  padding: 1rem; margin: 1.5rem 0; }
.studio-xs-canvas h4 { margin: 0 0 .35rem; }
.studio-xs-material { margin: 0 0 1rem; color: var(--studio-muted, inherit); }
.studio-xs-layout { display: grid; grid-template-columns: minmax(120px, 1fr)
  minmax(0, 3fr); gap: 1rem; align-items: start; }
.studio-xs-preview { min-height: 140px; display: flex; align-items: center;
  justify-content: center; text-align: center; padding: 1rem;
  border: 1px dashed var(--studio-border, #ccc); border-radius: .35rem;
  background: var(--studio-surface, transparent);
  color: var(--studio-muted, inherit); font-size: .85rem; }
.studio-xs-processes { min-width: 0; }
.studio-xs-table-wrap { overflow-x: auto; }
.studio-xs-table { width: 100%; font-size: .85rem; }
.studio-xs-table th, .studio-xs-table td { padding: .4rem .5rem; }
.studio-xs-inactive { opacity: .65; }
@media (max-width: 767px) { .studio-xs-layout { grid-template-columns: 1fr; }
  .studio-xs-preview { min-height: 100px; } }
</style>"""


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
    parts = [
        section_heading("XS viewer", mode, enabled, True, available, width),
        _XS_STYLE,
    ]
    for result in results:
        project = result.project
        if project is None and mode != "diagnostic":
            continue
        blocks = [project_header(result, show_notes=show_notes)]
        if project is not None:
            for number, canvas in enumerate(project.canvases, 1):
                blocks.append(
                    canvas_summary(canvas, number, diagnostic=mode == "diagnostic")
                )
        parts.append(
            '<div class="studio-xs-project">\n' + "\n".join(blocks) + "\n</div>"
        )
    return "\n\n".join(parts) + "\n"
