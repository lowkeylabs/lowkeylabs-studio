"""Read-only, bounded access to native archive records."""

import json
from pathlib import Path
from typing import Self
from zipfile import ZipFile

from lowkey_xs.records import Record, record, unique_object


class XSArchive:
    def __init__(
        self,
        path: Path,
        *,
        max_entry: int = 128 * 1024**2,
        max_total: int = 512 * 1024**2,
    ) -> None:
        self.path = path
        self.max_entry = max_entry
        self.max_total = max_total
        self._zip: ZipFile
        self.names: tuple[str, ...] = ()

    def __enter__(self) -> Self:
        self._zip = ZipFile(self.path)
        try:
            entries = self._zip.infolist()
            names = [entry.filename for entry in entries]
            if len(set(names)) != len(names):
                raise ValueError("Duplicate archive member")
            if (
                any(entry.file_size > self.max_entry for entry in entries)
                or sum(entry.file_size for entry in entries) > self.max_total
            ):
                raise ValueError("Archive exceeds resource limits")
            self.names = tuple(sorted(names))
            return self
        except BaseException:
            self._zip.close()
            raise

    def __exit__(self, *args: object) -> None:
        self._zip.close()

    def read(self, name: str) -> bytes:
        if name not in self.names:
            raise ValueError(f"Missing archive member: {name}")
        return self._zip.read(name)

    def json(self, name: str) -> object:
        value: object = json.loads(self.read(name), object_pairs_hook=unique_object)
        return value

    def object(self, name: str) -> Record:
        return record(self.json(name))

    def optional(self, name: str) -> Record:
        return self.object(name) if name in self.names else {}
