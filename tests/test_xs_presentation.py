"""Local XS discovery contracts; no native archive parsing or external access."""

from pathlib import Path

import pytest

from lowkey_studies.xs_presentation import xs_files


def test_selects_local_projects_in_metadata_order(tmp_path: Path) -> None:
    host = tmp_path / "index.qmd"
    host.write_bytes(b"---\ntitle: Test\n---\n")
    for name in ("second.XS", "first file.xs", "other.svg", "image.xs"):
        (tmp_path / name).write_bytes(b"opaque native bytes")
    metadata = {
        "studio-resources": [
            {"id": 1, "type": "project", "filename": "second.XS"},
            {"id": 2, "type": "project", "filename": "other.svg"},
            {"id": 3, "type": "image", "filename": "image.xs"},
            {"id": 4, "type": "project", "filename": "first file.xs"},
        ]
    }
    assert xs_files(metadata, host) == (
        tmp_path / "second.XS",
        tmp_path / "first file.xs",
    )
    assert host.read_bytes() == b"---\ntitle: Test\n---\n"
    assert (tmp_path / "second.XS").read_bytes() == b"opaque native bytes"


@pytest.mark.parametrize(
    "filename",
    [
        None,
        42,
        "",
        "missing.xs",
        "../outside.xs",
        "sub/file.xs",
        "sub\\file.xs",
        "bad\x00.xs",
    ],
)
def test_ignores_unavailable_or_unsafe_names(tmp_path: Path, filename: object) -> None:
    metadata = {
        "studio-resources": [
            {
                "id": 1,
                "type": "project",
                "filename": filename,
                "url": "https://example.com/file.xs",
            },
        ]
    }
    assert xs_files(metadata, tmp_path / "index.qmd") == ()


def test_rejects_absolute_paths_directories_and_symlinks(tmp_path: Path) -> None:
    original = tmp_path / "original.xs"
    original.write_bytes(b"original")
    (tmp_path / "alias.xs").symlink_to(original)
    (tmp_path / "directory.xs").mkdir()
    metadata = {
        "studio-resources": [
            {"id": i, "type": "project", "filename": name}
            for i, name in enumerate((str(original), "alias.xs", "directory.xs"), 1)
        ]
    }
    assert xs_files(metadata, tmp_path / "index.qmd") == ()


def test_no_resources(tmp_path: Path) -> None:
    assert xs_files({}, tmp_path / "index.qmd") == ()


def test_extracts_native_projects_independently(tmp_path: Path) -> None:
    from shutil import copyfile
    from zipfile import ZipFile

    from lowkey_studies.xs_presentation import xs_projects
    from lowkey_xs import extract_project

    fixture = Path(__file__).parent / "assets" / "test-x1-multi.xs"
    first = tmp_path / "first.xs"
    second = tmp_path / "second.XS"
    copyfile(fixture, first)
    copyfile(fixture, second)
    broken = tmp_path / "broken.xs"
    broken.write_bytes(b"not a zip")
    unsupported = tmp_path / "unsupported.xs"
    with ZipFile(unsupported, "w") as archive:
        archive.writestr("unrelated.json", "{}")
    host = tmp_path / "index.qmd"
    host.write_bytes(b"---\ntitle: Test\n---\n")
    metadata = {
        "studio-resources": [
            {"id": i, "type": "project", "filename": name}
            for i, name in enumerate(
                (first.name, broken.name, unsupported.name, "missing.xs", second.name),
                1,
            )
        ]
    }
    from copy import deepcopy

    original = deepcopy(metadata)
    before = {p: p.read_bytes() for p in tmp_path.iterdir()}
    results = xs_projects(metadata, host)
    assert tuple(item.filename for item in results) == (
        first.name,
        broken.name,
        unsupported.name,
        "missing.xs",
        second.name,
    )
    assert results[0].project == extract_project(first)
    assert results[4].project == extract_project(second)
    for item in (results[0], results[4]):
        assert item.error is None
    for item in results[1:4]:
        assert item.project is None
        assert item.error is not None
        assert str(tmp_path) not in item.error
    assert metadata == original
    assert {p: p.read_bytes() for p in tmp_path.iterdir()} == before


def test_no_projects(tmp_path: Path) -> None:
    from lowkey_studies.xs_presentation import xs_projects

    assert xs_projects({}, tmp_path / "index.qmd") == ()
