"""Read-only validation of colocated image locators."""

from pathlib import Path

from lowkey_studies.resource_url import IMAGE_EXTENSIONS


def local_image(folder: Path, value: object) -> Path | None:
    if (
        not isinstance(value, str)
        or not value.strip()
        or value in {".", ".."}
        or any(c in value for c in ("/", "\\", ":", "\0"))
        or any(ord(c) < 32 for c in value)
        or Path(value).suffix.lower() not in (IMAGE_EXTENSIONS | {".svg"})
    ):
        return None
    asset = folder / value
    return asset if asset.is_file() and not asset.is_symlink() else None
