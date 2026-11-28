"""Filesystem discovery contracts using isolated temporary directories."""

from pathlib import Path

import pytest

from lowkey_studies.discovery import (
    discover_intake_projects,
    discover_studies,
    discover_study_projects,
    discover_uninitialized_studies,
)


def test_studies_are_immediate_and_sorted(tmp_path: Path) -> None:
    root = tmp_path / "studies"
    root.mkdir()
    assert discover_studies(root) == ()
    (root / "z" / "nested").mkdir(parents=True)
    (root / "a").mkdir()
    (root / "README.md").touch()
    assert discover_studies(root) == (root / "a", root / "z")


def test_missing_studies_root_is_error(tmp_path: Path) -> None:
    with pytest.raises(FileNotFoundError):
        discover_studies(tmp_path / "studies")


def test_study_projects_are_immediate_and_case_insensitive(tmp_path: Path) -> None:
    assert discover_study_projects(tmp_path) == ()
    for name in ("z.XS", "a.xs", "a.xs:Zone.Identifier", "image.png"):
        (tmp_path / name).touch()
    (tmp_path / "folder.xs").mkdir()
    (tmp_path / "folder.xs" / "nested.xs").touch()
    assert discover_study_projects(tmp_path) == (
        tmp_path / "a.xs",
        tmp_path / "z.XS",
    )


def test_uninitialized_studies(tmp_path: Path) -> None:
    for name in ("manual", "initialized", "native"):
        (tmp_path / name).mkdir()
    (tmp_path / "initialized" / "index.qmd").touch()
    (tmp_path / "native" / "project.xs").touch()
    assert discover_uninitialized_studies(tmp_path) == (
        tmp_path / "manual",
        tmp_path / "native",
    )
    assert not (tmp_path / "manual" / "index.qmd").exists()


def test_optional_default_intake(tmp_path: Path) -> None:
    assert discover_intake_projects(tmp_path) == ()
    assert not (tmp_path / "local-projects").exists()
    intake = tmp_path / "local-projects"
    intake.mkdir()
    project = intake / "sample.xs"
    project.write_bytes(b"unchanged")
    assert discover_intake_projects(tmp_path) == (project,)
    assert project.read_bytes() == b"unchanged"


def test_explicit_intake_file_and_directory(tmp_path: Path) -> None:
    root = tmp_path / "repo"
    root.mkdir()
    external = tmp_path / "external"
    external.mkdir()
    project = external / "sample.XS"
    project.touch()
    assert discover_intake_projects(root, external) == (project,)
    assert discover_intake_projects(root, project) == (project,)


def test_invalid_explicit_source(tmp_path: Path) -> None:
    with pytest.raises(FileNotFoundError):
        discover_intake_projects(tmp_path, tmp_path / "missing")
    wrong = tmp_path / "notes.txt"
    wrong.touch()
    with pytest.raises(ValueError):
        discover_intake_projects(tmp_path, wrong)


def test_symlinks_are_not_discovered(tmp_path: Path) -> None:
    root = tmp_path / "studies"
    root.mkdir()
    outside = tmp_path / "private"
    outside.mkdir()
    secret = outside / "secret.xs"
    secret.touch()
    (root / "linked").symlink_to(outside, target_is_directory=True)
    study = root / "public"
    study.mkdir()
    (study / "linked.xs").symlink_to(secret)
    assert discover_studies(root) == (study,)
    assert discover_study_projects(study) == ()
    with pytest.raises(ValueError):
        discover_intake_projects(root, study / "linked.xs")


def test_invalid_qmd_is_not_missing(tmp_path: Path) -> None:
    study = tmp_path / "study"
    study.mkdir()
    (study / "index.qmd").mkdir()
    with pytest.raises(ValueError):
        discover_uninitialized_studies(tmp_path)


def test_file_in_place_of_directory(tmp_path: Path) -> None:
    path = tmp_path / "file"
    path.touch()
    with pytest.raises(NotADirectoryError):
        discover_studies(path)


def test_relative_source_is_relative_to_repository(tmp_path: Path) -> None:
    project = tmp_path / "sample.xs"
    project.touch()
    assert discover_intake_projects(tmp_path, Path("sample.xs")) == (project,)
