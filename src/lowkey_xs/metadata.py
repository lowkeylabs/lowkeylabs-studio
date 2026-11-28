"""Project metadata and embedded preview."""

from lowkey_xs.archive import XSArchive
from lowkey_xs.models import Metadata
from lowkey_xs.records import string


def read_metadata(archive: XSArchive) -> Metadata:
    raw = archive.object("project.json")
    version = archive.read(".format").decode().strip()
    if version != "v2":
        raise ValueError(f"Unsupported XS format: {version}")
    cover = raw.get("cover")
    return Metadata(
        raw,
        version,
        archive.optional("meta/description.json"),
        archive.optional("meta/notes.json"),
        archive.optional("meta/persistence-meta.json"),
        archive.read(string(cover)) if cover is not None else None,
    )
