"""Policy-aware interactive creation with staged publication."""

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
    """Collect and confirm metadata before publishing a staged entry."""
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
            offered: set[str] = set()
            for field in ("title", "categories"):
                if metadata.get(field) in (None, "prompt", ["prompt"]):
                    metadata[field] = (
                        categories() if field == "categories" else prompt(field)
                    )
                    offered.add(field)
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
            fields = tuple(
                dict.fromkeys(
                    (
                        *metadata,
                        *defaults,
                        *expectations.required,
                        *expectations.recommended,
                    )
                )
            )
            for field in fields:
                if field in offered or field in {"image", "image-alt", "date-modified"}:
                    continue
                value = metadata.get(field)
                if value == ["prompt"]:
                    metadata[field] = categories()
                elif value == "prompt" or (value is None and field in EDITABLE_FIELDS):
                    metadata[field] = prompt(field)
                elif value is None and field in defaults:
                    metadata[field] = defaults[field]
            if explicit_image is not None:
                show(f"Proposed image: {explicit_image}")
            elif not metadata.get("image") or metadata.get("image") == "prompt":
                if metadata.get("image") == "prompt":
                    metadata.pop("image")
                if ask("Select representative image? [y/N]: ").strip().lower() == "y":
                    config = load_config(notebook_root.parent)
                    directory = resolve_source(config, "camera")
                    while True:
                        paths = select_files(directory, multiple=False)
                        if not paths:
                            break
                        if len(paths) == 1 and classify(config, paths[0]) == "image":
                            image = paths[0]
                            show(f"Proposed image: {image}")
                            break
                        show("Select exactly one supported image")
            has_image = bool(image or explicit_image or metadata.get("image"))
            if has_image and metadata.get("image-alt") in (None, "", "prompt"):
                metadata["image-alt"] = prompt("image-alt")
            for field in expectations.required:
                if not metadata.get(field) and not (field == "image" and has_image):
                    show(f"Missing required metadata: {field}")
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
