"""Coordinate resource copying and atomic document association."""

import hashlib
from dataclasses import dataclass
from pathlib import Path
from stat import S_IMODE
from tempfile import NamedTemporaryFile, TemporaryDirectory

from lowkey_studies.config_loader import StudioConfig
from lowkey_studies.frontmatter import read_frontmatter
from lowkey_studies.resource_acquisition import (
    AcquisitionError,
    AcquisitionPlan,
    AcquisitionResult,
    apply_acquisition,
    plan_acquisition,
)
from lowkey_studies.resource_association import associate_resources
from lowkey_studies.resource_download import download_image
from lowkey_studies.resource_external import (
    associate_external_resource,
    is_duplicate,
)
from lowkey_studies.resource_metadata import DEFAULT_COLLECTION
from lowkey_studies.resource_preparation import (
    Prompt,
    parse_properties,
    prepare_url_resource,
)
from lowkey_studies.resource_requirements import ResourceRequirements
from lowkey_studies.resource_url import classify_url
from lowkey_studies.source_association import SourceAssociation, identify_source


@dataclass(frozen=True)
class ResourceTransactionResult:
    created: tuple[Path, ...]
    reused: tuple[Path, ...]
    document_changed: bool


class ResourceTransactionError(OSError):
    def __init__(self, message: str, remaining: tuple[Path, ...]) -> None:
        self.remaining = remaining
        if remaining:
            message += "; recovery incomplete: " + ", ".join(map(str, remaining))
        super().__init__(message)


def _check_document(path: Path, original: bytes) -> None:
    if (
        path.parent.resolve(strict=True) != path.parent
        or path.is_symlink()
        or not path.is_file()
        or path.read_bytes() != original
    ):
        raise ValueError(f"Document changed: {path}")


def _replace_document(path: Path, original: bytes, proposed: bytes) -> None:
    _check_document(path, original)
    mode = S_IMODE(path.stat().st_mode)
    temporary: Path | None = None
    try:
        with NamedTemporaryFile(dir=path.parent, prefix=".lks-", delete=False) as file:
            temporary = Path(file.name)
            file.write(proposed)
        temporary.chmod(mode)
        _check_document(path, original)
        temporary.replace(path)
        temporary = None
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)


def _recover(plan: AcquisitionPlan, created: tuple[Path, ...]) -> tuple[Path, ...]:
    expected = {item.destination: item.digest for item in plan.copies if not item.reuse}
    remaining: list[Path] = []
    for path in reversed(created):
        try:
            if path.parent.resolve(strict=True) != plan.entry or path.is_symlink():
                remaining.append(path)
                continue
            if not path.exists():
                continue
            if path not in expected or not path.is_file():
                remaining.append(path)
                continue
            with path.open("rb") as file:
                digest = hashlib.file_digest(file, "sha256").hexdigest()
            if digest != expected[path]:
                remaining.append(path)
                continue
            path.unlink()
        except OSError:
            remaining.append(path)
    return tuple(reversed(remaining))


def acquire_resources(
    entry: Path,
    selections: tuple[Path, ...],
    config: StudioConfig,
    *,
    collection: str = DEFAULT_COLLECTION,
    overwrite: bool = False,
    requested_source: str | None = None,
) -> ResourceTransactionResult:
    """Apply a validated selection, assuming exclusive workspace access.

    Named source roots are inferred from the actual paths after file selection.
    Initial dialog directories and explicit arbitrary paths confer no identity.
    """
    if not selections:
        return ResourceTransactionResult((), (), False)
    plan = plan_acquisition(entry, selections)
    document = plan.entry / "index.qmd"
    if document.is_symlink() or not document.is_file():
        raise ValueError(f"Invalid Notebook document: {document}")
    original = document.read_bytes()
    associations: dict[str, SourceAssociation] = {}
    if collection != "image":
        for item in plan.copies:
            if item.source == item.destination:
                continue
            association = identify_source(
                config, item.source, requested=requested_source
            )
            if association is not None:
                associations[item.destination.name] = association
    proposed = associate_resources(
        original,
        tuple(item.destination.name for item in plan.copies),
        config,
        collection=collection,
        overwrite=overwrite,
        associations=associations or None,
    )
    _check_document(document, original)
    result: AcquisitionResult = AcquisitionResult((), ())
    try:
        result = apply_acquisition(plan)
        _check_document(document, original)
        if proposed != original:
            _replace_document(document, original, proposed)
    except (OSError, ValueError) as exc:
        created = exc.created if isinstance(exc, AcquisitionError) else result.created
        remaining = _recover(plan, created)
        raise ResourceTransactionError(str(exc), remaining) from exc
    return ResourceTransactionResult(
        result.created, result.reused, proposed != original
    )


def acquire_external_resource(
    entry: Path,
    url: str,
    arguments: tuple[str, ...],
    config: StudioConfig,
    requirements: ResourceRequirements,
    prompt: Prompt,
    *,
    collection: str = DEFAULT_COLLECTION,
) -> ResourceTransactionResult:
    """Prepare and acquire one external resource transactionally."""
    if collection == "image":
        raise ValueError("URL acquisition does not support scalar image selection")

    entry = entry.absolute()

    if entry.resolve(strict=True) != entry or not entry.is_dir():
        raise ValueError(f"Invalid Notebook entry: {entry}")

    document = entry / "index.qmd"

    if document.is_symlink() or not document.is_file():
        raise ValueError(f"Invalid Notebook document: {document}")

    original = document.read_bytes()
    metadata = read_frontmatter(document)

    locator = classify_url(url)

    # Validate explicit arguments before checking for a duplicate.
    candidate: dict[str, object] = dict(locator.properties())
    candidate.update(parse_properties(arguments))

    if is_duplicate(
        metadata,
        candidate,
        config,
        collection=collection,
    ):
        return ResourceTransactionResult((), (), False)

    prepared = prepare_url_resource(
        url,
        arguments,
        requirements,
        prompt,
    )

    candidate = dict(prepared.properties)

    _check_document(document, original)

    if locator.image_filename is None:
        proposed = associate_external_resource(
            original,
            candidate,
            config,
            collection=collection,
        )

        if proposed != original:
            _replace_document(document, original, proposed)

        return ResourceTransactionResult(
            (),
            (),
            proposed != original,
        )

    candidate["filename"] = locator.image_filename

    # Validate all proposed metadata before accessing the network.
    proposed = associate_external_resource(
        original,
        candidate,
        config,
        collection=collection,
    )

    if proposed == original:
        return ResourceTransactionResult((), (), False)

    with TemporaryDirectory(prefix="lks-image-") as directory:
        downloaded = Path(directory) / locator.image_filename

        downloaded = download_image(url, downloaded)
        candidate["filename"] = downloaded.name
        proposed = associate_external_resource(
            original,
            candidate,
            config,
            collection=collection,
        )
        if proposed == original:
            return ResourceTransactionResult((), (), False)

        plan = plan_acquisition(entry, (downloaded,))

        _check_document(document, original)

        result = AcquisitionResult((), ())

        try:
            result = apply_acquisition(plan)
            _check_document(document, original)
            _replace_document(document, original, proposed)

        except (OSError, ValueError) as exc:
            created = (
                exc.created if isinstance(exc, AcquisitionError) else result.created
            )

            remaining = _recover(plan, created)

            raise ResourceTransactionError(
                str(exc),
                remaining,
            ) from exc

    return ResourceTransactionResult(
        result.created,
        result.reused,
        True,
    )
