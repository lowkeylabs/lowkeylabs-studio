"""Open selected Notebook documents using the VS Code command-line launcher."""

import subprocess
from pathlib import Path

import click

from lowkey_studies.cli_selection import resolve_selection
from lowkey_studies.discovery import NOTEBOOK_ROOT


def run_open(
    repository_root: Path,
    ids: str | None,
    entry: Path | None,
    expressions: tuple[str, ...],
) -> None:
    try:
        selected = resolve_selection(
            repository_root, ids=ids, entry=entry, expressions=expressions
        )
        if not selected:
            click.echo("No Notebook entries match.")
            return
        paths = [
            str((repository_root / NOTEBOOK_ROOT / item.path / "index.qmd").resolve())
            for item in selected
        ]
        subprocess.run(["code", "--reuse-window", *paths], check=True)
        click.echo(f"Documents opened: {len(paths)}")
    except FileNotFoundError as exc:
        raise click.ClickException(
            f"File or VS Code launcher not found: {exc}"
        ) from exc
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        raise click.ClickException(str(exc)) from exc
