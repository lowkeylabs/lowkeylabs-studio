"""Command-line entry points for explicit study maintenance."""

import csv
from difflib import unified_diff
from pathlib import Path

import click

from lowkey_studies.batch_move_apply import BatchMoveError, apply_batch_move
from lowkey_studies.batch_move_plan import plan_batch_move
from lowkey_studies.categories import list_categories
from lowkey_studies.category_apply import apply_categories
from lowkey_studies.category_preview import preview_categories
from lowkey_studies.cli_audit import run_audit
from lowkey_studies.cli_edit import run_edit
from lowkey_studies.cli_normalize import run_normalize
from lowkey_studies.cli_open import run_open
from lowkey_studies.cli_repair import run_repair
from lowkey_studies.cli_selection import resolve_selection
from lowkey_studies.config_loader import load_config, resolve_source
from lowkey_studies.creation_policy import create_interactive as prompt_note
from lowkey_studies.discovery import NOTEBOOK_ROOT
from lowkey_studies.importing import import_projects
from lowkey_studies.initialization import initialize_studies
from lowkey_studies.inspection import inspect_project
from lowkey_studies.listing_cache import clear_listing, load_listing, save_listing
from lowkey_studies.move_apply import apply_move
from lowkey_studies.move_impact import inspect_batch_move, inspect_move
from lowkey_studies.move_plan import plan_rename
from lowkey_studies.resource_metadata import DEFAULT_COLLECTION
from lowkey_studies.resource_requirements import load_requirements
from lowkey_studies.resource_transaction import (
    acquire_external_resource,
    acquire_resources,
)
from lowkey_studies.windows_dialog import select_files


class NotebookGroup(click.Group):
    """Translate a leading numeric selector into a root option."""

    def parse_args(self, ctx: click.Context, args: list[str]) -> list[str]:
        # Probe using the normal group parser, without invoking any callbacks.
        probe = click.Context(self, resilient_parsing=True)
        click.Command.parse_args(self, probe, list(args))
        remaining = probe.args
        if remaining and remaining[0][:1].isdigit():
            offset = len(args) - len(remaining)
            prefix = args[:offset]
            if prefix and prefix[-1] == "--":
                prefix = prefix[:-1]
            args = [*prefix, "--ids", remaining[0], *remaining[1:]]
        # Translate positional repair assignments into a repeatable root option.
        probe = click.Context(self, resilient_parsing=True)
        click.Command.parse_args(self, probe, list(args))
        if probe.params.get("repair") and probe.args:
            offset = len(args) - len(probe.args)
            tail = args[offset:]
            args = args[:offset]
            for token in tail:
                if "=" in token and not token.startswith("--"):
                    args.extend(("--repair-value", token))
                else:
                    args.append(token)
        return super().parse_args(ctx, args)


@click.group(cls=NotebookGroup, invoke_without_command=True)
@click.option("--audit", is_flag=True, help="Audit selected metadata.")
@click.option("--normalize", is_flag=True, help="Normalize selected metadata.")
@click.option("--repair", is_flag=True, help="Repair selected metadata.")
@click.option("--open", "open_entries", is_flag=True, help="Open entries in VS Code.")
@click.option("--edit", "edit_entry", is_flag=True, help="Edit entry in a browser.")
@click.option("--interactive", is_flag=True, help="Prompt for repair values.")
@click.option("--repair-value", multiple=True, hidden=True)
@click.option("--ids", hidden=True)
@click.option("--repository-root", type=click.Path(path_type=Path), default=Path("."))
@click.option(
    "--filter", "expressions", multiple=True, help="Metadata selector (repeatable)."
)
@click.option(
    "--categories",
    is_flag=False,
    flag_value="",
    default=None,
    help="List categories or select names for maintenance.",
)
@click.option("--entry", type=click.Path(path_type=Path), default=None)
@click.option("--move", type=click.Path(path_type=Path), default=None)
@click.option("--rename", type=str, default=None)
@click.option("--merge", type=str, default=None)
@click.option("--remove", is_flag=True)
@click.option("--apply", is_flag=True, help="Apply proposed maintenance changes.")
@click.option(
    "--new",
    "new_name",
    is_flag=False,
    flag_value="",
    default=None,
    help="Create a note, optionally supplying a name.",
)
@click.option("--source", help="Select resources from a configured source or path.")
@click.option("--select", "collection", help="Resource collection or image property.")
@click.option("--overwrite", is_flag=True, help="Replace a populated image property.")
@click.option("--url", help="Acquire one external HTTP(S) resource.")
@click.option(
    "--property",
    "properties",
    multiple=True,
    help="Resource property key=value (repeatable).",
)
@click.pass_context
def cli(
    ctx: click.Context,
    audit: bool,
    normalize: bool,
    repair: bool,
    open_entries: bool,
    edit_entry: bool,
    interactive: bool,
    repair_value: tuple[str, ...],
    repository_root: Path,
    ids: str | None,
    expressions: tuple[str, ...],
    categories: str | None,
    entry: Path | None,
    move: Path | None,
    rename: str | None,
    merge: str | None,
    remove: bool,
    apply: bool,
    new_name: str | None,
    source: str | None,
    collection: str | None,
    overwrite: bool,
    url: str | None,
    properties: tuple[str, ...],
) -> None:
    """List Notebook entries or run explicit maintenance commands."""
    if edit_entry:
        if (
            open_entries
            or audit
            or normalize
            or repair
            or interactive
            or repair_value
            or categories is not None
            or move is not None
            or rename is not None
            or merge is not None
            or remove
            or apply
            or new_name is not None
            or source is not None
            or collection is not None
            or overwrite
            or url is not None
            or properties
            or ctx.invoked_subcommand is not None
        ):
            raise click.UsageError("--edit cannot be combined with other actions.")
        if ids is None and entry is None and not expressions:
            raise click.UsageError("--edit requires an explicit selector.")
        run_edit(repository_root, ids, entry, expressions)
        return
    if open_entries:
        if (
            audit
            or normalize
            or repair
            or interactive
            or repair_value
            or categories is not None
            or move is not None
            or rename is not None
            or merge is not None
            or remove
            or apply
            or new_name is not None
            or source is not None
            or collection is not None
            or overwrite
            or url is not None
            or properties
            or ctx.invoked_subcommand is not None
        ):
            raise click.UsageError("--open cannot be combined with other actions.")
        if ids is None and entry is None and not expressions:
            raise click.UsageError(
                "--open requires a numeric, entry or filter selector."
            )
        run_open(repository_root, ids, entry, expressions)
        return
    if not repair and (interactive or repair_value):
        raise click.UsageError("--interactive and repair values require --repair.")
    if repair:
        if interactive and repair_value:
            raise click.UsageError("Choose interactive or explicit repair.")
        if (
            audit
            or normalize
            or categories is not None
            or move is not None
            or rename is not None
            or merge is not None
            or remove
            or new_name is not None
            or source is not None
            or collection is not None
            or overwrite
            or url is not None
            or properties
            or ctx.invoked_subcommand is not None
        ):
            raise click.UsageError("--repair cannot be combined with other actions.")
        run_repair(
            repository_root,
            ids,
            entry,
            expressions,
            apply,
            interactive=interactive,
            arguments=repair_value,
        )
        return
    if normalize:
        if (
            audit
            or categories is not None
            or move is not None
            or rename is not None
            or merge is not None
            or remove
            or new_name is not None
            or source is not None
            or collection is not None
            or overwrite
            or url is not None
            or properties
            or ctx.invoked_subcommand is not None
        ):
            raise click.UsageError("--normalize cannot be combined with other actions.")
        run_normalize(repository_root, ids, entry, expressions, apply)
        return
    if audit:
        if (
            categories is not None
            or move is not None
            or rename is not None
            or merge is not None
            or remove
            or apply
            or new_name is not None
            or source is not None
            or collection is not None
            or overwrite
            or url is not None
            or properties
            or ctx.invoked_subcommand is not None
        ):
            raise click.UsageError("--audit cannot be combined with other actions.")
        run_audit(repository_root, ids, entry, expressions)
        return
    if url is not None or properties:
        if (
            url is None
            or source is not None
            or (ids is None) == (new_name is None)
            or entry is not None
            or expressions
            or categories is not None
            or move is not None
            or rename is not None
            or merge is not None
            or remove
            or apply
            or overwrite
            or collection == "image"
            or ctx.invoked_subcommand is not None
        ):
            raise click.UsageError(
                "URL acquisition requires one numeric entry or --new; "
                "--source, --overwrite and --select=image "
                "are not supported."
            )

        try:
            selected = (
                resolve_selection(repository_root, ids=ids) if ids is not None else ()
            )

            if ids is not None and len(selected) != 1:
                raise click.UsageError("Acquisition requires exactly one entry.")

            config = load_config(repository_root)
            requirements = load_requirements(config.root)
            target = DEFAULT_COLLECTION if collection is None else collection

            def prompt_property(key: str) -> str:
                return click.prompt(key, type=str)

            if new_name is not None:

                def prepare_external(staged: Path) -> None:
                    acquire_external_resource(
                        staged,
                        url,
                        properties,
                        config,
                        requirements,
                        prompt_property,
                        collection=target,
                    )

                document = prompt_note(
                    config.root / NOTEBOOK_ROOT,
                    new_name or None,
                    prepare_entry=prepare_external,
                )
                click.echo(f"created: {document}")
                return

            if len(selected) != 1:
                raise click.UsageError("Acquisition requires exactly one entry.")

            result = acquire_external_resource(
                config.root / NOTEBOOK_ROOT / selected[0].path,
                url,
                properties,
                config,
                requirements,
                prompt_property,
                collection=target,
            )

            for path in result.created:
                click.echo(f"Copied: {path.name}")

            for path in result.reused:
                click.echo(f"Reused: {path.name}")

            click.echo(f"Document changed: {result.document_changed}")

        except (EOFError, KeyboardInterrupt) as exc:
            raise click.Abort() from exc
        except (OSError, ValueError) as exc:
            raise click.ClickException(str(exc)) from exc
        return

    if source is not None or collection is not None or overwrite:
        if (
            source is None
            or (ids is None) == (new_name is None)
            or entry is not None
            or expressions
            or categories is not None
            or move is not None
            or rename is not None
            or merge is not None
            or remove
            or apply
            or ctx.invoked_subcommand is not None
            or (overwrite and collection != "image")
        ):
            raise click.UsageError(
                "Resource acquisition requires one "
                "numeric entry or --new and --source; "
                "--overwrite is supported only for image."
            )
        try:
            selected = (
                resolve_selection(repository_root, ids=ids) if ids is not None else ()
            )
            if ids is not None and len(selected) != 1:
                raise click.UsageError("Acquisition requires exactly one entry.")
            config = load_config(repository_root)
            directory = resolve_source(config, source)
            target = DEFAULT_COLLECTION if collection is None else collection
            paths = select_files(directory, multiple=target != "image")
            if not paths:
                click.echo("Resource selection cancelled.")
                return
            if new_name is not None:

                def prepare(staged: Path) -> None:
                    acquire_resources(
                        staged,
                        paths,
                        config,
                        collection=target,
                        overwrite=overwrite,
                        requested_source=source,
                    )

                document = prompt_note(
                    config.root / NOTEBOOK_ROOT,
                    new_name or None,
                    prepare_entry=prepare,
                    explicit_image=paths[0] if target == "image" else None,
                    requested_source=source,
                )
                click.echo(f"created: {document}")
                return
            if len(selected) != 1:
                raise click.UsageError("Acquisition requires exactly one entry.")
            result = acquire_resources(
                config.root / NOTEBOOK_ROOT / selected[0].path,
                paths,
                config,
                collection=target,
                overwrite=overwrite,
                requested_source=source,
            )
            for path in result.created:
                click.echo(f"Copied: {path.name}")
            for path in result.reused:
                click.echo(f"Reused: {path.name}")
            click.echo(f"Document changed: {result.document_changed}")
        except (EOFError, KeyboardInterrupt) as exc:
            raise click.Abort() from exc
        except (OSError, ValueError) as exc:
            raise click.ClickException(str(exc)) from exc
        return

    if ids is not None:
        if (
            entry is not None
            or expressions
            or categories is not None
            or new_name is not None
            or merge is not None
            or remove
            or ctx.invoked_subcommand is not None
            or (apply and move is None and rename is None)
            or (move is not None and rename is not None)
        ):
            raise click.UsageError(
                "Numeric selection cannot be combined with these options."
            )
        try:
            selected = resolve_selection(repository_root, ids=ids)
            if move is not None:
                _batch_relocate(
                    repository_root, tuple(item.path for item in selected), move, apply
                )
            elif rename is not None:
                if len(selected) != 1:
                    raise click.UsageError("Rename requires exactly one entry.")
                _relocate(repository_root, selected[0].path, rename, apply)
            else:
                listing = load_listing(repository_root)
                if listing is None:
                    raise ValueError("No saved listing; run lks again")
                for item in selected:
                    click.echo(
                        f"{listing.index(item.path) + 1:>3}  "
                        f"{item.path.as_posix()}  {item.title}"
                    )
        except (OSError, ValueError) as exc:
            raise click.ClickException(str(exc)) from exc
        return

    if entry is not None and move is None and rename is None:
        if (
            categories is not None
            or new_name is not None
            or merge is not None
            or (remove or apply or ctx.invoked_subcommand is not None)
        ):
            raise click.UsageError("Invalid options for entry selection.")
        try:
            selected = resolve_selection(
                repository_root, entry=entry, expressions=expressions
            )
            save_listing(repository_root, tuple(item.path for item in selected))
            for number, item in enumerate(selected, 1):
                click.echo(f"{number:>3}  {item.path.as_posix()}  {item.title}")
        except (OSError, ValueError) as exc:
            raise click.ClickException(str(exc)) from exc
        return
    relocation = entry is not None or move is not None
    if relocation:
        if (
            (entry is None and not expressions)
            or (move is None) == (rename is None)
            or categories is not None
            or (entry is not None and expressions)
            or (expressions and rename is not None)
            or new_name is not None
            or merge is not None
            or remove
            or ctx.invoked_subcommand is not None
        ):
            raise click.UsageError(
                "Select entries with --entry or --filter for --move; "
                "--rename requires one explicit entry."
            )
        try:
            if move is not None:
                paths = (
                    (entry,)
                    if entry is not None
                    else tuple(
                        item.path
                        for item in resolve_selection(
                            repository_root, expressions=expressions
                        )
                    )
                )
                _batch_relocate(repository_root, paths, move, apply)
            elif entry is not None:
                _relocate(repository_root, entry, rename, apply)
        except (OSError, ValueError) as exc:
            raise click.ClickException(str(exc)) from exc
        return

    actions = sum((rename is not None, merge is not None, remove))
    maintenance = actions > 0 or apply or bool(categories)
    if maintenance and (
        actions != 1 or not categories or expressions or new_name is not None
    ):
        raise click.UsageError(
            "Category maintenance requires selected categories and one action; "
            "--filter and --new are not supported."
        )
    if ctx.invoked_subcommand is not None:
        if expressions:
            raise click.UsageError("--filter is only supported for Notebook listing.")
        if categories is not None or new_name is not None or maintenance:
            raise click.UsageError("Capture options cannot be used with subcommands.")
        return
    if new_name is not None and (categories is not None or expressions):
        raise click.UsageError(
            "--new cannot be combined with --categories or --filter."
        )

    root = repository_root / NOTEBOOK_ROOT
    try:
        if new_name is not None:
            document = prompt_note(root, new_name or None)
            click.echo(f"created: {document}")
            return
        if maintenance and categories is not None:
            try:
                sources = tuple(next(csv.reader([categories], strict=True)))
            except csv.Error as exc:
                raise ValueError(f"Invalid category selection: {exc}") from exc
            if rename is not None and len(sources) != 1:
                raise ValueError("--rename requires exactly one source category")
            target = rename if rename is not None else merge
            plan = preview_categories(repository_root, sources, target)
            for change in plan.changes:
                click.echo(str(change.path))
                click.echo(
                    "\n".join(
                        unified_diff(
                            change.before.decode("utf-8").splitlines(),
                            change.after.decode("utf-8").splitlines(),
                            fromfile="before",
                            tofile="after",
                            lineterm="",
                        )
                    )
                )
            for reference in plan.references:
                click.echo(
                    f"Potential reference: {reference.path}:{reference.line}: "
                    f"{reference.text.strip()}"
                )
            click.echo(f"Documents affected: {len(plan.changes)}")
            count = apply_categories(repository_root, plan) if apply else 0
            click.echo(f"Documents modified: {count}")
            return
        if categories is not None:
            inventory = list_categories(root, *expressions)
            if not inventory:
                click.echo("No categories found.")
                return
            width = max(8, *(len(item.name) for item in inventory))
            click.echo(f"{'ID':>3}  {'CATEGORY':<{width}}  COUNT")
            for number, item in enumerate(inventory, 1):
                click.echo(f"{number:>3}  {item.name:<{width}}  {item.count:>5}")
            return
        entries = resolve_selection(repository_root, expressions=expressions)
        save_listing(repository_root, tuple(item.path for item in entries))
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
    for number, item in enumerate(entries, start=1):
        click.echo(f"{number:>3}  {item.path.as_posix():<{width}}  {item.title}")


def _relocate(
    repository_root: Path,
    entry: Path,
    rename: str | None,
    apply: bool,
) -> None:
    root = repository_root / NOTEBOOK_ROOT
    if rename is not None:
        plan = plan_rename(root, entry, rename)
    else:
        raise ValueError("Missing relocation action")
    impact = inspect_move(repository_root, plan)
    click.echo(f"Source: {plan.source}")
    click.echo(f"Destination: {plan.destination}")
    for change in impact.urls:
        click.echo(f"URL: {change.before} -> {change.after}")
    for reference in impact.references:
        click.echo(
            f"Potential {reference.kind} reference: "
            f"{reference.path}:{reference.line}: {reference.target}"
        )
    click.echo("Inherited metadata before:")
    for metadata in impact.metadata_before:
        click.echo(f"  {metadata}")
    click.echo("Inherited metadata after:")
    for metadata in impact.metadata_after:
        click.echo(f"  {metadata}")
    click.echo("Review reference hints and inherited presentation manually.")
    if apply:
        clear_listing(repository_root)
        apply_move(root, plan)
    click.echo(f"Folders moved: {int(apply)}")


def _batch_relocate(
    repository_root: Path, paths: tuple[Path, ...], parent: Path, apply: bool
) -> None:
    root = repository_root / NOTEBOOK_ROOT
    plan = plan_batch_move(root, paths, parent)
    impact = inspect_batch_move(repository_root, plan)
    for directory in impact.directories:
        click.echo(f"Create directory: {directory}")
    for move in plan.moves:
        click.echo(f"Source: {move.source}")
        click.echo(f"Destination: {move.destination}")
    for path in plan.skipped:
        click.echo(f"Already at destination: {path}")
    for change in impact.urls:
        click.echo(f"URL: {change.before} -> {change.after}")
    for reference in impact.references:
        click.echo(
            f"Potential {reference.kind} reference: "
            f"{reference.path}:{reference.line}: {reference.target}"
        )
    for metadata in impact.metadata:
        click.echo(f"Inherited metadata before: {metadata.move.source}")
        for path in metadata.before:
            click.echo(f"  {path}")
        click.echo(f"Inherited metadata after: {metadata.move.destination}")
        for path in metadata.after:
            click.echo(f"  {path}")
    click.echo("Review reference hints and inherited presentation manually.")
    click.echo(f"Folders planned: {len(plan.moves)}")
    if not apply or not plan.moves:
        click.echo("Folders moved: 0")
        return
    clear_listing(repository_root)
    try:
        result = apply_batch_move(root, plan)
    except BatchMoveError as exc:
        for directory in exc.result.directories:
            click.echo(f"Created directory: {directory}")
        for move in exc.result.completed:
            click.echo(f"Completed: {move.source} -> {move.destination}")
        for move in exc.pending:
            click.echo(f"Pending: {move.source} -> {move.destination}")
        click.echo(f"Folders moved: {len(exc.result.completed)}")
        raise
    click.echo(f"Folders moved: {len(result.completed)}")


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
