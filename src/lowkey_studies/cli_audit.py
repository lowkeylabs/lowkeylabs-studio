"""CLI reporting for the read-only Notebook audit."""

from pathlib import Path

import click

from lowkey_studies.cli_selection import resolve_selection
from lowkey_studies.config_loader import load_config
from lowkey_studies.discovery import NOTEBOOK_ROOT
from lowkey_studies.metadata_audit import audit_entry
from lowkey_studies.metadata_policy import load_metadata_policy


def run_audit(
    repository_root: Path,
    ids: str | None,
    entry: Path | None,
    expressions: tuple[str, ...],
) -> None:
    try:
        policy = load_metadata_policy(repository_root)
        config = load_config(repository_root)
        selected = resolve_selection(
            repository_root, ids=ids, entry=entry, expressions=expressions
        )
        attention = 0
        count = 0
        for item in selected:
            findings = audit_entry(
                item, repository_root / NOTEBOOK_ROOT / item.path, policy, config
            )
            click.echo(item.path.as_posix())
            if not findings:
                click.echo("  Complete")
            else:
                attention += 1
            for finding in findings:
                click.echo(f"  {finding.severity}: {finding.field}: {finding.message}")
                count += 1
        click.echo(f"Entries audited: {len(selected)}")
        click.echo(f"Complete: {len(selected) - attention}")
        click.echo(f"Need attention: {attention}")
        click.echo(f"Findings: {count}")
    except (OSError, ValueError) as exc:
        raise click.ClickException(str(exc)) from exc
