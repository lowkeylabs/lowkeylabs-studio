"""Validate understood native resource references without reconstructing artwork."""

from collections.abc import Callable

from lowkey_xs.archive import XSArchive
from lowkey_xs.models import Artwork
from lowkey_xs.records import record, string


def validate_resources(archive: XSArchive) -> Callable[[tuple[Artwork, ...]], None]:
    """Return a canvas validator with a lazily loaded SVG bucket inventory."""
    hashes: set[str] | None = None

    def validate(artwork: tuple[Artwork, ...]) -> None:
        nonlocal hashes
        for item in artwork:
            path = item.raw.get("resourcePath")
            if isinstance(path, str) and path.startswith("resources/"):
                if path not in archive.names:
                    raise ValueError(f"Missing artwork resource: {path}")
            ref = item.raw.get("vectorRef")
            if ref is None:
                continue
            vector = record(ref)
            if vector.get("bucketType") != "svg":
                raise ValueError("Unsupported vector bucket")
            if hashes is None:
                hashes = set()
                for name in archive.names:
                    if name.startswith("vectors/svg/data-") and name.endswith(".json"):
                        hashes.update(record(archive.object(name).get("entries")))
            key = string(vector.get("vectorHash"))
            if key not in hashes:
                raise ValueError(f"Missing vector resource: {key}")

    return validate
