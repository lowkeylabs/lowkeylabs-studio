"""Plan an interactive image repair without writing to the entry."""

from pathlib import Path

import click

from lowkey_studies.config_loader import StudioConfig, classify, resolve_source
from lowkey_studies.resource_acquisition import AcquisitionPlan, plan_acquisition
from lowkey_studies.windows_dialog import select_files


def choose_image(folder: Path, config: StudioConfig) -> AcquisitionPlan | None:
    """Select one supported image, retrying invalid selections."""
    directory = resolve_source(config, "camera")
    while True:
        paths = select_files(directory, multiple=False)
        if not paths:
            click.echo("  Image selection cancelled.")
            return None
        try:
            if len(paths) != 1 or classify(config, paths[0]) != "image":
                raise ValueError("Select exactly one supported image")
            plan = plan_acquisition(folder, paths)
        except (OSError, ValueError) as exc:
            click.echo(f"  Invalid image: {exc}")
            continue
        for item in plan.copies:
            action = "Reuse" if item.reuse else "Copy"
            click.echo(f"  Proposed {action}: {item.source} -> {item.destination}")
        return plan
