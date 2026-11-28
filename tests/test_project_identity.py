"""Minimal XS identity reading contracts."""

import json
from pathlib import Path
from zipfile import ZipFile

import pytest

from lowkey_studies.project_identity import read_project_id


def test_reads_embedded_id(tmp_path: Path) -> None:
    path = tmp_path / "renamed.xs"
    with ZipFile(path, "w") as archive:
        archive.writestr("project.json", json.dumps({"projectId": "abc"}))
    before = path.read_bytes()
    assert read_project_id(path) == "abc"
    assert path.read_bytes() == before


@pytest.mark.parametrize("metadata", [{}, {"projectId": None}])
def test_missing_identity(tmp_path: Path, metadata: dict[str, object]) -> None:
    path = tmp_path / "sample.xs"
    with ZipFile(path, "w") as archive:
        archive.writestr("project.json", json.dumps(metadata))
    assert read_project_id(path) is None


@pytest.mark.parametrize(
    "payload",
    [
        "{",
        "[]",
        '{"projectId": 1}',
        '{"projectId": ""}',
        '{"projectId": "a", "projectId": "b"}',
    ],
)
def test_invalid_metadata(tmp_path: Path, payload: str) -> None:
    path = tmp_path / "sample.xs"
    with ZipFile(path, "w") as archive:
        archive.writestr("project.json", payload)
    with pytest.raises(ValueError):
        read_project_id(path)


def test_invalid_archive(tmp_path: Path) -> None:
    path = tmp_path / "sample.xs"
    path.write_bytes(b"not a zip")
    with pytest.raises(ValueError):
        read_project_id(path)


def test_missing_project_record(tmp_path: Path) -> None:
    path = tmp_path / "sample.xs"
    with ZipFile(path, "w") as archive:
        archive.writestr("other.json", "{}")
    with pytest.raises(ValueError):
        read_project_id(path)
