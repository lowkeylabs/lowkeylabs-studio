"""Interactive, explicitly applied repairs of selected Notebook metadata."""

from difflib import unified_diff
from pathlib import Path

import click

from lowkey_studies.cli_selection import resolve_selection
from lowkey_studies.config_loader import load_config
from lowkey_studies.discovery import NOTEBOOK_ROOT
from lowkey_studies.metadata_audit import audit_entry
from lowkey_studies.metadata_policy import load_metadata_policy
from lowkey_studies.metadata_repair import (
    EDITABLE_FIELDS,
    parse_answer,
    repair_document,
)
from lowkey_studies.normalization_apply import NormalizationChange, apply_normalization
from lowkey_studies.repair_arguments import assignments
from lowkey_studies.repair_image import choose_image
from lowkey_studies.repair_transaction import apply_image_repair
from lowkey_studies.resource_acquisition import AcquisitionPlan


def _ask(field: str, severity: str, folder: Path) -> object | None:
    while True:
        answer = click.prompt(
            f"{severity}: {field} (Enter to skip)",
            default="",
            show_default=False,
            type=str,
        )
        if not answer.strip():
            return None
        try:
            return parse_answer(field, answer, folder)
        except ValueError as exc:
            click.echo(f"  Invalid answer: {exc}")


def run_repair(
    repository_root: Path,
    ids: str | None,
    entry: Path | None,
    expressions: tuple[str, ...],
    apply: bool,
    *,
    interactive: bool = False,
    arguments: tuple[str, ...] = (),
) -> None:
    """Prompt, preview, then optionally apply selected metadata corrections."""
    try:
        policy = load_metadata_policy(repository_root)
        config = load_config(repository_root)
        selected = resolve_selection(
            repository_root, ids=ids, entry=entry, expressions=expressions
        )
        if not interactive and not arguments:
            for item in selected:
                click.echo(item.path.as_posix())
            click.echo("Use --repair --interactive or --repair key=value.")
            click.echo("Interactive repair asks for confirmation after preview.")
            click.echo("For explicit assignments, add --apply to write changes.")
            return
        changes: list[NormalizationChange] = []
        images: dict[Path, AcquisitionPlan] = {}
        deferred = 0
        for item in selected:
            folder = repository_root / NOTEBOOK_ROOT / item.path
            document = folder / "index.qmd"
            if document.is_symlink() or not document.is_file():
                raise ValueError(f"Not a regular document: {document}")
            before = document.read_bytes()
            click.echo(f"\n{item.path.as_posix()}")
            findings = audit_entry(item, folder, policy, config) if interactive else ()
            updates = assignments(arguments, folder)
            offered: set[str] = set()
            for finding in findings:
                field = finding.field
                if field not in EDITABLE_FIELDS or finding.severity == "resource":
                    click.echo(
                        f"  Manual follow-up: {finding.severity}: "
                        f"{field}: {finding.message}"
                    )
                    deferred += 1
                    continue
                if field in offered:
                    continue
                offered.add(field)
                click.echo(f"  {finding.message}")
                if field == "image":
                    plan = choose_image(folder, config)
                    if plan is not None:
                        images[document] = plan
                        updates[field] = plan.copies[0].destination.name
                    continue
                answer = _ask(field, finding.severity, folder)
                if answer is not None:
                    updates[field] = answer
            if document in images and "image-alt" not in offered:
                alt = item.metadata.get("image-alt")
                if not isinstance(alt, str) or not alt.strip():
                    answer = _ask("image-alt", "recommended", folder)
                    if answer is not None:
                        updates["image-alt"] = answer
            after = (
                repair_document(before, updates, explicit=not interactive)
                if updates
                else before
            )
            if after != before or document in images:
                changes.append(NormalizationChange(document, before, after))
                click.echo(
                    "\n".join(
                        unified_diff(
                            before.decode("utf-8-sig").splitlines(),
                            after.decode("utf-8-sig").splitlines(),
                            fromfile=str(document),
                            tofile=str(document),
                            lineterm="",
                        )
                    )
                )
        click.echo(f"Entries selected: {len(selected)}")
        click.echo(f"Documents affected: {len(changes)}")
        click.echo(f"Manual findings: {deferred}")
        if interactive:
            click.echo(f"Images planned: {len(images)}")
            apply = (
                bool(changes)
                and click.prompt(
                    "Apply or cancel",
                    type=click.Choice(["apply", "cancel"], case_sensitive=False),
                    default="cancel",
                )
                == "apply"
            )
            if changes and not apply:
                click.echo("Repair cancelled.")
        modified = 0
        if apply:
            if not images:
                modified = apply_normalization(tuple(changes))
            else:
                for change in changes:
                    try:
                        plan = images.get(change.path)
                        if plan is None:
                            modified += apply_normalization((change,))
                        else:
                            result = apply_image_repair(change, plan)
                            for path in result.created:
                                click.echo(f"Copied: {path.name}")
                            for path in result.reused:
                                click.echo(f"Reused: {path.name}")
                            modified += int(change.before != change.after)
                    except (OSError, ValueError) as exc:
                        raise ValueError(
                            f"Repair stopped after {modified} document(s): {exc}"
                        ) from exc
        click.echo(f"Documents modified: {modified}")
    except (OSError, ValueError, EOFError) as exc:
        raise click.ClickException(str(exc)) from exc
