"""CLI preview and explicit application of metadata normalization."""

from difflib import unified_diff
from pathlib import Path

import click

from lowkey_studies.cli_selection import resolve_selection
from lowkey_studies.discovery import NOTEBOOK_ROOT
from lowkey_studies.metadata_policy import load_metadata_policy
from lowkey_studies.normalization_apply import apply_normalization, plan_normalization


def run_normalize(
    repository_root: Path,
    ids: str | None,
    entry: Path | None,
    expressions: tuple[str, ...],
    apply: bool,
) -> None:
    try:
        policy = load_metadata_policy(repository_root)
        selected = resolve_selection(
            repository_root, ids=ids, entry=entry, expressions=expressions
        )
        paths = tuple(
            repository_root / NOTEBOOK_ROOT / item.path / "index.qmd"
            for item in selected
        )
        changes = plan_normalization(paths, policy)
        for change in changes:
            click.echo(
                "\n".join(
                    unified_diff(
                        change.before.decode("utf-8").splitlines(),
                        change.after.decode("utf-8").splitlines(),
                        fromfile=str(change.path),
                        tofile=str(change.path),
                        lineterm="",
                    )
                )
            )
        click.echo(f"Entries selected: {len(selected)}")
        click.echo(f"Documents affected: {len(changes)}")
        count = apply_normalization(changes) if apply else 0
        click.echo(f"Documents modified: {count}")
    except (OSError, ValueError) as exc:
        raise click.ClickException(str(exc)) from exc
