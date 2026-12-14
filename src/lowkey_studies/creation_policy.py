"""Minimal interactive note creation with staged resource publication."""

import csv
from collections.abc import Callable
from datetime import datetime
from pathlib import Path
from typing import cast

import click

from lowkey_studies.categories import list_categories
from lowkey_studies.config_loader import classify, load_config, resolve_source
from lowkey_studies.creation import available_note_folder, create_note, note_folder
from lowkey_studies.frontmatter import edit_frontmatter
from lowkey_studies.image_capture import image_hints
from lowkey_studies.metadata_policy import load_metadata_policy, resolve_expectations
from lowkey_studies.metadata_repair import EDITABLE_FIELDS, parse_answer
from lowkey_studies.resource_metadata import DEFAULT_COLLECTION, plan_resources
from lowkey_studies.resource_transaction import acquire_resources
from lowkey_studies.source_association import identify_source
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
    requested_source: str | None = None,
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
    confirmed_folder = destination.name
    image: Path | None = None
    final_title = ""
    if explicit_image is not None:
        config = load_config(notebook_root.parent)
        if classify(config, explicit_image) != "image":
            raise ValueError(f"Invalid image filename: {explicit_image.name}")
        hint, captured_date = image_hints(explicit_image)
        if hint and not name:
            defaults["title"] = hint
        defaults["date"] = captured_date or now.date().isoformat()
        show(f"Proposed image: {explicit_image}")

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
        nonlocal confirmed_folder
        summary: list[str] = []

        def edit(metadata: dict[str, object]) -> None:
            nonlocal image, final_title
            if explicit_image is not None and name:
                metadata["title"] = name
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
            if explicit_image is None and not metadata.get("image"):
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

            title = metadata.get("title")
            if not isinstance(title, str) or not title.strip():
                raise ValueError("Title is required")

            has_image = bool(image or explicit_image or metadata.get("image"))
            # Explicit image-first capture defaults alt text to the resolved title.
            # Ordinary capture retains its existing alt-text prompt.
            if has_image and metadata.get("image-alt") in (None, "", "prompt"):
                if explicit_image is not None and metadata.get("image-alt") != "prompt":
                    metadata["image-alt"] = title
                else:
                    if explicit_image is not None:
                        defaults["image-alt"] = title
                    metadata["image-alt"] = prompt("image-alt")
            elif not has_image and metadata.get("image-alt") == "prompt":
                metadata.pop("image-alt")
            if not has_image:
                metadata["image"] = False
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
            final_title = title
            summary.extend(
                (
                    f"Title: {title}",
                    f"Date: {metadata.get('date') or 'Not set'}",
                    f"Author: {metadata.get('author') or 'Not set'}",
                    "Categories: " + (", ".join(names) or "Not set"),
                )
            )
            selected_image = explicit_image or image
            representative = (
                selected_image.name if selected_image else metadata.get("image")
            )
            summary.append(f"Image: {representative or 'None'}")
            existing = metadata.get(DEFAULT_COLLECTION)
            count = (
                len(cast(list[object], existing)) if isinstance(existing, list) else 0
            )
            if explicit_image is not None:
                records = plan_resources(
                    metadata,
                    (explicit_image.name,),
                    load_config(notebook_root.parent),
                )
                count += len(records)
            summary.append(f"Resources: {count} in Studio collection")
            if prepare_entry is not None and explicit_image is None:
                summary.append("Additional resource acquisition pending confirmation")

        proposed = edit_frontmatter(source, edit)
        base = note_folder(final_title, now=now) if explicit_image else destination.name
        proposed_destination = available_note_folder(destination.parent, base)
        confirmed_folder = proposed_destination.name
        show("Proposed Notebook entry")
        for line in summary:
            show(line)
        show(f"Location: {proposed_destination}")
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
        if explicit_image is not None:
            document = staged / "index.qmd"
            config = load_config(notebook_root.parent)
            if prepare_entry is None:
                acquire_resources(staged, (explicit_image,), config, collection="image")

            selected_filename = explicit_image.name
            selected_image = explicit_image

            def associate(metadata: dict[str, object]) -> None:
                filename = metadata.get("image")
                if filename != selected_filename:
                    raise ValueError("Selected image was not associated")
                records = plan_resources(metadata, (selected_filename,), config)
                if records:
                    records[0]["title"] = final_title
                    # The scalar page image remains independent of this record.
                    association = identify_source(
                        config, selected_image, requested=requested_source
                    )
                    if association is not None:
                        records[0].update(association.metadata())
                    existing = metadata.get(DEFAULT_COLLECTION)
                    items = cast(list[object], existing) if existing is not None else []
                    metadata[DEFAULT_COLLECTION] = [*items, *records]

            document.write_bytes(edit_frontmatter(document.read_bytes(), associate))

    return create_note(
        notebook_root,
        name,
        now=now,
        populate=populate,
        prepare_entry=prepare,
        confirmed_folder=lambda: confirmed_folder,
    )
