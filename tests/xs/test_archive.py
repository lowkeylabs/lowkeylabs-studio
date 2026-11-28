from pathlib import Path
from zipfile import ZipFile

import pytest

from lowkey_xs.archive import XSArchive


def test_duplicate_json(tmp_path: Path) -> None:
    path = tmp_path / "bad.xs"
    with ZipFile(path, "w") as z:
        z.writestr("project.json", '{"a":1,"a":2}')
    with XSArchive(path) as archive, pytest.raises(ValueError, match="Duplicate JSON"):
        archive.object("project.json")


def test_resource_limit(xs_path: Path) -> None:
    path = xs_path
    with (
        pytest.raises(ValueError, match="resource limits"),
        XSArchive(path, max_entry=1),
    ):
        pass
