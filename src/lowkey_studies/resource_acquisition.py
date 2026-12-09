"""Plan and copy selected local resources without replacing existing files."""

import hashlib
from dataclasses import dataclass
from pathlib import Path
from tempfile import NamedTemporaryFile


@dataclass(frozen=True)
class ResourceCopy:
    source: Path
    destination: Path
    digest: str
    reuse: bool


@dataclass(frozen=True)
class AcquisitionPlan:
    entry: Path
    selections: tuple[Path, ...]
    copies: tuple[ResourceCopy, ...]


@dataclass(frozen=True)
class AcquisitionResult:
    created: tuple[Path, ...]
    reused: tuple[Path, ...]


class AcquisitionError(OSError):
    def __init__(self, message: str, created: tuple[Path, ...]) -> None:
        super().__init__(message)
        self.created = created


def _checked(path: Path) -> Path:
    absolute = path.absolute()
    for part in (*reversed(absolute.parents), absolute):
        if part.is_symlink():
            raise ValueError(f"Symbolic link is not supported: {part}")
    return absolute.resolve(strict=True)


def _digest(path: Path) -> str:
    if not _checked(path).is_file():
        raise ValueError(f"Expected regular file: {path}")
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def _validate_name(name: str) -> None:
    if (
        not name.strip()
        or name.startswith(".")
        or "\\" in name
        or name.casefold().endswith(".qmd")
        or name.casefold()
        in {
            "_metadata.yml",
            "_metadata.yaml",
            "_quarto.yml",
            "_quarto.yaml",
            "studio.toml",
            "studio.toml.example",
        }
    ):
        raise ValueError(f"Reserved or unsafe resource filename: {name}")


def plan_acquisition(entry: Path, selections: tuple[Path, ...]) -> AcquisitionPlan:
    """Validate all selections and record content fingerprints without writing."""
    root = _checked(entry)
    if not root.is_dir():
        raise NotADirectoryError(root)
    copies: dict[str, ResourceCopy] = {}
    sources: list[Path] = []
    for selected in selections:
        source = _checked(selected)
        _validate_name(source.name)
        digest = _digest(source)
        sources.append(source)
        previous = copies.get(source.name)
        if previous is not None:
            if previous.digest != digest:
                raise ValueError(f"Selected filename collision: {source.name}")
            continue
        destination = root / source.name
        if destination.is_symlink():
            raise ValueError(f"Symbolic link is not supported: {destination}")
        reuse = destination.exists()
        if reuse and (not destination.is_file() or _digest(destination) != digest):
            raise ValueError(f"Destination collision: {destination}")
        copies[source.name] = ResourceCopy(source, destination, digest, reuse)
    return AcquisitionPlan(root, tuple(sources), tuple(copies.values()))


def _copy(item: ResourceCopy) -> None:
    # Stage in the destination directory, then publish without replacement.
    temporary: Path | None = None
    try:
        with NamedTemporaryFile(dir=item.destination.parent, delete=False) as stream:
            temporary = Path(stream.name)
            digest = hashlib.sha256()
            with _checked(item.source).open("rb") as source:
                while chunk := source.read(1024 * 1024):
                    stream.write(chunk)
                    digest.update(chunk)
            if digest.hexdigest() != item.digest:
                raise ValueError(f"Source changed: {item.source}")
        item.destination.hardlink_to(temporary)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)


def apply_acquisition(plan: AcquisitionPlan) -> AcquisitionResult:
    """Revalidate before copying; report completed files if application fails."""
    if plan_acquisition(plan.entry, plan.selections) != plan:
        raise ValueError("Acquisition plan changed; select files again")
    created: list[Path] = []
    reused: list[Path] = []
    try:
        for item in plan.copies:
            if item.reuse:
                reused.append(item.destination)
            else:
                _copy(item)
                created.append(item.destination)
    except (OSError, ValueError) as exc:
        raise AcquisitionError(str(exc), tuple(created)) from exc
    return AcquisitionResult(tuple(created), tuple(reused))
