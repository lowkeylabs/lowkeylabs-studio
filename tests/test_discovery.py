"""Filesystem discovery contracts for the grouped Notebook."""

from pathlib import Path

import pytest

from lowkey_studies.discovery import (
    NOTEBOOK_GROUPS,
    discover_intake_projects,
    discover_studies,
    discover_study_projects,
    discover_uninitialized_studies,
)


def test_studies_are_immediate_and_sorted(tmp_path: Path) -> None:
    root = tmp_path / "notebook"
    root.mkdir()
    assert discover_studies(root) == ()
    (root / "notes/z/nested").mkdir(parents=True)
    (root / "equipment/a").mkdir(parents=True)
    (root / "notes/index.qmd").touch()
    (root / "legacy").mkdir()
    (root / "unknown/entry").mkdir(parents=True)
    assert discover_studies(root) == (root / "equipment/a", root / "notes/z")


def test_all_groups(tmp_path: Path) -> None:
    assert set(NOTEBOOK_GROUPS) == {
        "notes",
        "equipment",
        "examples",
        "fabrications",
        "studies",
    }
    for group in NOTEBOOK_GROUPS:
        (tmp_path / group / "entry").mkdir(parents=True)
    assert discover_studies(tmp_path) == tuple(
        sorted(tmp_path / group / "entry" for group in NOTEBOOK_GROUPS)
    )


def test_missing_studies_root_is_error(tmp_path: Path) -> None:
    with pytest.raises(FileNotFoundError):
        discover_studies(tmp_path / "notebook")


def test_study_projects_are_immediate_and_case_insensitive(tmp_path: Path) -> None:
    assert discover_study_projects(tmp_path) == ()
    for name in ("z.XS", "a.xs", "a.xs:Zone.Identifier", "image.png"):
        (tmp_path / name).touch()
    (tmp_path / "folder.xs").mkdir()
    (tmp_path / "folder.xs/nested.xs").touch()
    assert discover_study_projects(tmp_path) == (tmp_path / "a.xs", tmp_path / "z.XS")


def test_uninitialized_studies(tmp_path: Path) -> None:
    for name in ("manual", "initialized", "native"):
        (tmp_path / "notes" / name).mkdir(parents=True)
    (tmp_path / "notes/initialized/index.qmd").touch()
    (tmp_path / "notes/native/project.xs").touch()
    assert discover_uninitialized_studies(tmp_path) == (
        tmp_path / "notes/manual",
        tmp_path / "notes/native",
    )
    assert not (tmp_path / "notes/manual/index.qmd").exists()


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
    root = tmp_path / "notebook"
    group = root / "notes"
    group.mkdir(parents=True)
    outside = tmp_path / "private"
    outside.mkdir()
    secret = outside / "secret.xs"
    secret.touch()
    (group / "linked").symlink_to(outside, target_is_directory=True)
    study = group / "public"
    study.mkdir()
    (study / "linked.xs").symlink_to(secret)
    assert discover_studies(root) == (study,)
    assert discover_study_projects(study) == ()
    with pytest.raises(ValueError):
        discover_intake_projects(root, study / "linked.xs")
    (root / "equipment").symlink_to(outside, target_is_directory=True)
    with pytest.raises(ValueError):
        discover_studies(root)


def test_invalid_qmd_is_not_missing(tmp_path: Path) -> None:
    study = tmp_path / "notes/study"
    study.mkdir(parents=True)
    (study / "index.qmd").mkdir()
    with pytest.raises(ValueError):
        discover_uninitialized_studies(tmp_path)


def test_file_in_place_of_directory(tmp_path: Path) -> None:
    path = tmp_path / "file"
    path.touch()
    with pytest.raises(NotADirectoryError):
        discover_studies(path)
    (tmp_path / "notes").touch()
    with pytest.raises(NotADirectoryError):
        discover_studies(tmp_path)


def test_relative_source_is_relative_to_repository(tmp_path: Path) -> None:
    project = tmp_path / "sample.xs"
    project.touch()
    assert discover_intake_projects(tmp_path, Path("sample.xs")) == (project,)
