"""Command-line entry points for explicit study maintenance."""

from pathlib import Path

import click

from lowkey_studies.categories import list_categories
from lowkey_studies.discovery import NOTEBOOK_ROOT
from lowkey_studies.importing import import_projects
from lowkey_studies.initialization import initialize_studies
from lowkey_studies.inspection import inspect_project
from lowkey_studies.notebook import query_entries
from lowkey_studies.prompting import prompt_note


@click.group(invoke_without_command=True)
@click.option("--repository-root", type=click.Path(path_type=Path), default=Path("."))
@click.option(
    "--filter", "expressions", multiple=True, help="Metadata selector (repeatable)."
)
@click.option("--categories", is_flag=True, help="List categories and usage counts.")
@click.option(
    "--new",
    "new_name",
    is_flag=False,
    flag_value="",
    default=None,
    help="Create a note, optionally supplying a name.",
)
@click.pass_context
def cli(
    ctx: click.Context,
    repository_root: Path,
    expressions: tuple[str, ...],
    categories: bool,
    new_name: str | None,
) -> None:
    """List Notebook entries or run explicit maintenance commands."""
    if ctx.invoked_subcommand is not None:
        if expressions:
            raise click.UsageError("--filter is only supported for Notebook listing.")
        if categories or new_name is not None:
            raise click.UsageError("Capture options cannot be used with subcommands.")
        return
    if new_name is not None and (categories or expressions):
        raise click.UsageError(
            "--new cannot be combined with --categories or --filter."
        )
    root = repository_root / NOTEBOOK_ROOT
    try:
        if new_name is not None:
            document = prompt_note(root, new_name or None)
            click.echo(f"created: {document}")
            return
        if categories:
            inventory = list_categories(root, *expressions)
            if not inventory:
                click.echo("No categories found.")
                return
            width = max(8, *(len(item.name) for item in inventory))
            click.echo(f"{'ID':>3}  {'CATEGORY':<{width}}  COUNT")
            for number, item in enumerate(inventory, 1):
                click.echo(f"{number:>3}  {item.name:<{width}}  {item.count:>5}")
            return
        entries = query_entries(root, *expressions)
    except (EOFError, KeyboardInterrupt) as exc:
        raise click.Abort() from exc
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
