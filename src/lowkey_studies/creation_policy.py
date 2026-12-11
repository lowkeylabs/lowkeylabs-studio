"""Minimal interactive note creation with staged resource publication."""

import csv
from collections.abc import Callable
from datetime import datetime
from pathlib import Path
from typing import cast

import click

from lowkey_studies.categories import list_categories
from lowkey_studies.config_loader import classify, load_config, resolve_source
from lowkey_studies.creation import create_note, note_folder
from lowkey_studies.frontmatter import edit_frontmatter
from lowkey_studies.metadata_policy import load_metadata_policy, resolve_expectations
from lowkey_studies.metadata_repair import EDITABLE_FIELDS, parse_answer
from lowkey_studies.resource_transaction import acquire_resources
from lowkey_studies.windows_dialog import select_files


def create_interactive(
    notebook_root: Path,
    name: str | None = None,
    *,
    now: datetime | None = None,
    ask: Callable[[str], str] = input,
    show: Callable[[str], None] = print,
    prepare_entry: Callable[[Path], None] | None = None,
    explicit_image: Path | None = None,
) -> Path:
    """Prompt only for explicitly chosen fields and optionally acquire an image.

    General metadata expectations are advisory: they must not expand the capture
    questionnaire. Authors can complete these later with lks --repair.
    """
    now = now or datetime.now()
    policy = load_metadata_policy(notebook_root.parent)
    defaults = dict(policy.defaults) | dict(policy.creation_defaults)
    if defaults.get("date") == "today":
        defaults["date"] = now.date().isoformat()
    if name:
        defaults["title"] = name
    destination = notebook_root / "notes" / note_folder(name, now=now)
    image: Path | None = None

    def categories() -> list[str]:
        inventory = list_categories(notebook_root)
        known = {item.name.casefold(): item.name for item in inventory}
        for number, item in enumerate(inventory, 1):
            show(f"{number:3}  {item.name} ({item.count})")
        while True:
            try:
                answer = ask("Categories (comma-separated names or IDs): ")
                selected: dict[str, str] = {}
                items = next(csv.reader([answer], skipinitialspace=True, strict=True))
                for item in items:
                    item = item.strip()
                    if not item:
                        continue
                    if item.isdecimal():
                        number = int(item)
                        if not 1 <= number <= len(inventory):
                            raise ValueError(f"Unknown category ID: {item}")
                        item = inventory[number - 1].name
                    selected.setdefault(
                        item.casefold(), known.get(item.casefold(), item)
                    )
                return list(selected.values())
            except (ValueError, csv.Error) as exc:
                show(str(exc))

    def prompt(field: str) -> object:
        if field == "categories":
            return categories()
        default = defaults.get(field, "")
        suffix = f" [{default}]" if default else ""
        while True:
            answer = ask(f"{field.capitalize()}{suffix}: ").strip() or default
            if not answer:
                if field == "title":
                    show("Title is required")
                    continue
                return None
            try:
                if field in EDITABLE_FIELDS and field != "image":
                    return parse_answer(field, answer, destination)
                return answer
            except ValueError as exc:
                show(str(exc))

    def populate(source: bytes) -> bytes:
        def edit(metadata: dict[str, object]) -> None:
            nonlocal image
            handled: set[str] = set()
            # Prompt markers are explicit directions from the authored template.
            # A named --new supplies the title without another question.
            for field, value in tuple(metadata.items()):
                if value != "prompt" and value != ["prompt"]:
                    continue
                if field in {"image", "image-alt"}:
                    # These are resolved only if an image is actually selected.
                    continue
                if field == "title" and name:
                    metadata[field] = name
                elif value == ["prompt"] and field != "categories":
                    raise ValueError(
                        f"Unsupported list prompt marker for {field}; "
                        "use a scalar prompt or edit the entry after creation"
                    )
                else:
                    metadata[field] = prompt(field)
                handled.add(field)

            # Only configured capture fields can create extra prompts. A
            # template's literal metadata remains authoritative.
            for field in policy.creation_prompts:
                if field in handled:
                    continue
                if metadata.get(field) not in (None, ""):
                    continue
                if field == "title" and name:
                    metadata[field] = name
                else:
                    metadata[field] = prompt(field)

            # Defaults are applied silently, never turned into prompts.
            for field, value in defaults.items():
                if metadata.get(field) in (None, ""):
                    metadata[field] = value

            if metadata.get("image") == "prompt":
                metadata.pop("image")
            if explicit_image is not None:
                show(f"Proposed image: {explicit_image}")
            elif not metadata.get("image"):
                answer = ask("Get image? [Y/n]: ").strip().casefold()
                if answer not in {"n", "no"}:
                    config = load_config(notebook_root.parent)
                    try:
                        directory = resolve_source(config, "camera")
                    except ValueError as exc:
                        show(f"Image selection unavailable: {exc}")
                    else:
                        while True:
                            paths = select_files(directory, multiple=False)
                            if not paths:
                                break
                            if (
                                len(paths) == 1
                                and classify(config, paths[0]) == "image"
                            ):
                                image = paths[0]
                                show(f"Proposed image: {image}")
                                break
                            show("Select exactly one supported image")

            has_image = bool(image or explicit_image or metadata.get("image"))
            # Do not ask for alt text if no image was obtained. An image always
            # needs author-supplied alt text; it is not generated from a file name.
            if has_image and metadata.get("image-alt") in (None, "", "prompt"):
                metadata["image-alt"] = prompt("image-alt")
            elif not has_image and metadata.get("image-alt") == "prompt":
                metadata.pop("image-alt")
            raw = metadata.get("categories")
            names = (
                (raw,)
                if isinstance(raw, str)
                else tuple(
                    item for item in cast(list[object], raw) if isinstance(item, str)
                )
                if isinstance(raw, list)
                else ()
            )
            expectations = resolve_expectations(policy, names)
            missing = tuple(
                field
                for field in expectations.required
                if not metadata.get(field) and not (field == "image" and has_image)
            )
            if missing:
                show("Metadata for later curation: " + ", ".join(missing))
            for resource in expectations.named_images:
                show(f"Named image expectation (manual follow-up): {resource}")
            title = metadata.get("title")
            if not isinstance(title, str) or not title.strip():
                raise ValueError("Title is required")

        proposed = edit_frontmatter(source, edit)
        show(f"Proposed entry: {destination}")
        show(proposed.decode("utf-8-sig"))
        decision = ask("Create or cancel [create]: ").strip().lower()
        if decision not in {"", "create"}:
            show("Creation cancelled.")
            raise click.Abort()
        return proposed

    def prepare(staged: Path) -> None:
        if image is not None:
            acquire_resources(
                staged, (image,), load_config(notebook_root.parent), collection="image"
            )
        if prepare_entry is not None:
            prepare_entry(staged)

    return create_note(
        notebook_root, name, now=now, populate=populate, prepare_entry=prepare
    )
