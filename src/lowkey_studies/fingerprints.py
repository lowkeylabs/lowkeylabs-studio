"""Read-only fingerprints of native file contents."""

from hashlib import file_digest
from pathlib import Path


def file_fingerprint(path: Path) -> str:
    """Return the SHA-256 hexadecimal digest of a file's bytes."""
    with path.open("rb") as stream:
        return file_digest(stream, "sha256").hexdigest()
