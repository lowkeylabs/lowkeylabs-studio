"""Command-line entry points for explicit study maintenance."""

from pathlib import Path

import click

from lowkey_studies.discovery import NOTEBOOK_ROOT
from lowkey_studies.importing import import_projects
from lowkey_studies.initialization import initialize_studies
from lowkey_studies.inspection import inspect_project
from lowkey_studies.notebook import query_entries


@click.group(invoke_without_command=True)
@click.option("--repository-root", type=click.Path(path_type=Path), default=Path("."))
@click.option(
    "--filter", "expressions", multiple=True, help="Metadata selector (repeatable)."
)
@click.pass_context
def cli(
    ctx: click.Context, repository_root: Path, expressions: tuple[str, ...]
) -> None:
    """List Notebook entries or run explicit maintenance commands."""
    if ctx.invoked_subcommand is not None:
        if expressions:
            raise click.UsageError("--filter is only supported for Notebook listing.")
        return
    try:
        entries = query_entries(repository_root / NOTEBOOK_ROOT, *expressions)
    except (OSError, ValueError) as exc:
        raise click.ClickException(str(exc)) from exc
    if not entries:
        click.echo(
            "No Notebook entries match."
            if expressions
            else "No Notebook entries found."
        )
        return
    width = max(4, *(len(entry.path.as_posix()) for entry in entries))
    click.echo(f"{'ID':>3}  {'PATH':<{width}}  TITLE")
    for number, entry in enumerate(entries, start=1):
        click.echo(f"{number:>3}  {entry.path.as_posix():<{width}}  {entry.title}")


@cli.command("import-projects")
@click.option("--repository-root", type=click.Path(path_type=Path), default=Path("."))
@click.option("--source", type=click.Path(path_type=Path), default=None)
def import_command(repository_root: Path, source: Path | None) -> None:
    """Import selected XS projects without overwriting curated files."""
    try:
        results = import_projects(repository_root, source)
    except (OSError, ValueError) as exc:
        raise click.ClickException(str(exc)) from exc
    if not results:
        click.echo("No intake projects found.")
        return
    conflicts = 0
    for project, result in results.items():
        click.echo(f"{result.status}: {project}")
        if result.destination is not None:
            click.echo(f"  Destination: {result.destination}")
        for match in result.matches:
            click.echo(f"  Match: {match}")
        if result.status not in ("imported", "identical"):
            conflicts += 1
    if conflicts:
        raise click.ClickException(f"{conflicts} unresolved import conflict(s).")


@cli.command("init-studies")
@click.option("--repository-root", type=click.Path(path_type=Path), default=Path("."))
def init_command(repository_root: Path) -> None:
    """Create missing study documents without overwriting existing ones."""
    try:
        created = initialize_studies(repository_root)
    except (OSError, ValueError) as exc:
        raise click.ClickException(str(exc)) from exc
    if not created:
        click.echo("No study documents need initialization.")
        return
    for document in created:
        click.echo(f"created: {document}")


@cli.command("inspect-project")
@click.argument("source", type=click.Path(exists=True, dir_okay=False, path_type=Path))
@click.option(
    "--level", type=click.Choice(["summary", "detail", "raw"]), default="summary"
)
@click.option(
    "--format", "output_format", type=click.Choice(["text", "json"]), default="text"
)
def inspect_command(source: Path, level: str, output_format: str) -> None:
    """Inspect a selected XS file without importing or modifying it."""
    try:
        output = inspect_project(source, level, output_format)
    except (OSError, ValueError) as exc:
        raise click.ClickException(str(exc)) from exc
    click.echo(output)
