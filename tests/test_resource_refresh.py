"""RF.1: safe, explicitly authorized resource refresh transactions."""

from pathlib import Path

import pytest

from lowkey_studies import resource_refresh
from lowkey_studies.config_loader import StudioConfig, load_config
from lowkey_studies.resource_refresh import refresh_resource


@pytest.fixture
def workspace(tmp_path: Path) -> tuple[Path, Path, Path, StudioConfig]:
    entry = tmp_path / "notebook" / "example"
    entry.mkdir(parents=True)
    (entry / "index.qmd").write_bytes(b"---\ntitle: Example\n---\nAuthored body\n")
    original = tmp_path / "originals" / "nested" / "sample.xs"
    original.parent.mkdir(parents=True)
    original.write_bytes(b"original version")
    local = entry / "sample.xs"
    local.write_bytes(b"captured version")
    (tmp_path / "studio.toml").write_text(
        '[sources.projects]\npath = "originals"\n', encoding="utf-8"
    )
    return entry, original, local, load_config(tmp_path)


def record(**updates: object) -> dict[str, object]:
    result: dict[str, object] = {
        "filename": "sample.xs",
        "source": "projects",
        "source-path": "nested/sample.xs",
        "refresh": True,
    }
    result.update(updates)
    return result


def test_refresh_changed_file_preserves_authored_document(
    workspace: tuple[Path, Path, Path, StudioConfig],
) -> None:
    entry, original, local, config = workspace
    before = (entry / "index.qmd").read_bytes()
    result = refresh_resource(entry, record(), config)
    assert result.status == "updated"
    assert local.read_bytes() == original.read_bytes()
    assert original.read_bytes() == b"original version"
    assert (entry / "index.qmd").read_bytes() == before


def test_disabled_does_not_access_source(
    workspace: tuple[Path, Path, Path, StudioConfig], monkeypatch: pytest.MonkeyPatch
) -> None:
    entry, _, local, config = workspace
    before = local.read_bytes()

    def unexpected(*args: object, **kwargs: object) -> Path:
        raise AssertionError("Disabled refresh accessed external source")

    monkeypatch.setattr(resource_refresh, "resolve_source", unexpected)
    assert refresh_resource(entry, record(refresh=False), config).status == "disabled"
    assert (
        refresh_resource(entry, {"filename": "sample.xs"}, config).status == "disabled"
    )
    assert local.read_bytes() == before


def test_unchanged_does_not_replace(
    workspace: tuple[Path, Path, Path, StudioConfig], monkeypatch: pytest.MonkeyPatch
) -> None:
    entry, original, local, config = workspace
    local.write_bytes(original.read_bytes())

    def unexpected(*args: object, **kwargs: object) -> None:
        raise AssertionError("Unchanged content was replaced")

    monkeypatch.setattr(resource_refresh, "_atomic_copy", unexpected)
    assert refresh_resource(entry, record(), config).status == "unchanged"


def test_missing_configuration_and_source_preserve_copy(
    workspace: tuple[Path, Path, Path, StudioConfig],
) -> None:
    entry, original, local, config = workspace
    before = local.read_bytes()
    assert refresh_resource(entry, record(), None).status == "unavailable"
    original.unlink()
    assert refresh_resource(entry, record(), config).status == "unavailable"
    assert local.read_bytes() == before


def test_unknown_source_preserves_copy(
    workspace: tuple[Path, Path, Path, StudioConfig],
) -> None:
    entry, _, local, config = workspace
    assert (
        refresh_resource(entry, record(source="unknown"), config).status
        == "unavailable"
    )
    assert local.read_bytes() == b"captured version"


@pytest.mark.parametrize(
    "source_path", ["../sample.xs", "/tmp/file", "nested/../../file", "C:/file"]
)
def test_invalid_source_path_preserves_copy(
    workspace: tuple[Path, Path, Path, StudioConfig], source_path: str
) -> None:
    entry, _, local, config = workspace
    assert (
        refresh_resource(entry, record(**{"source-path": source_path}), config).status
        == "error"
    )
    assert local.read_bytes() == b"captured version"


@pytest.mark.parametrize(
    "filename", ["../sample.xs", "nested/file.xs", "/tmp/sample.xs", "..\\sample.xs"]
)
def test_invalid_destination_preserves_copy(
    workspace: tuple[Path, Path, Path, StudioConfig], filename: str
) -> None:
    entry, _, local, config = workspace
    assert refresh_resource(entry, record(filename=filename), config).status == "error"
    assert local.read_bytes() == b"captured version"


def test_symlinked_source_is_rejected(
    workspace: tuple[Path, Path, Path, StudioConfig],
) -> None:
    entry, original, local, config = workspace
    other = original.parent / "other.xs"
    other.write_bytes(b"different")
    original.unlink()
    original.symlink_to(other)
    assert refresh_resource(entry, record(), config).status == "error"
    assert local.read_bytes() == b"captured version"


def test_symlinked_destination_is_rejected(
    workspace: tuple[Path, Path, Path, StudioConfig],
) -> None:
    entry, _, local, config = workspace
    outside = entry.parent / "outside.xs"
    outside.write_bytes(b"outside")
    local.unlink()
    local.symlink_to(outside)
    assert refresh_resource(entry, record(), config).status == "error"
    assert outside.read_bytes() == b"outside"


def test_same_file_is_rejected(
    workspace: tuple[Path, Path, Path, StudioConfig],
) -> None:
    entry, _, local, _ = workspace
    (entry.parent.parent / "studio.toml").write_text(
        '[sources.projects]\npath = "notebook/example"\n', encoding="utf-8"
    )
    config = load_config(entry.parent.parent)
    result = refresh_resource(entry, record(**{"source-path": "sample.xs"}), config)
    assert result.status == "error"
    assert local.read_bytes() == b"captured version"


def test_missing_local_copy_can_be_created(
    workspace: tuple[Path, Path, Path, StudioConfig],
) -> None:
    entry, original, local, config = workspace
    local.unlink()
    assert refresh_resource(entry, record(), config).status == "updated"
    assert local.read_bytes() == original.read_bytes()


def test_collision_with_directory_preserves_directory(
    workspace: tuple[Path, Path, Path, StudioConfig],
) -> None:
    entry, _, local, config = workspace
    local.unlink()
    local.mkdir()
    assert refresh_resource(entry, record(), config).status == "error"
    assert local.is_dir()


def test_atomic_failure_preserves_local_copy(
    workspace: tuple[Path, Path, Path, StudioConfig], monkeypatch: pytest.MonkeyPatch
) -> None:
    entry, original, local, config = workspace
    before = local.read_bytes()

    def fail(source: Path, destination: Path, expected: str) -> None:
        assert source == original
        assert destination == local
        raise OSError("injected failure")

    monkeypatch.setattr(resource_refresh, "_atomic_copy", fail)
    assert refresh_resource(entry, record(), config).status == "error"
    assert local.read_bytes() == before
    assert original.read_bytes() == b"original version"


def test_staging_failure_cleans_temporary_file(
    workspace: tuple[Path, Path, Path, StudioConfig], monkeypatch: pytest.MonkeyPatch
) -> None:
    entry, _, local, config = workspace
    before = local.read_bytes()

    def fail(*args: object, **kwargs: object) -> None:
        raise OSError("injected replace failure")

    monkeypatch.setattr(resource_refresh.os, "replace", fail)
    assert refresh_resource(entry, record(), config).status == "error"
    assert local.read_bytes() == before
    assert list(entry.glob(".lks-refresh-*")) == []


def test_invalid_refresh_authorization_is_rejected(
    workspace: tuple[Path, Path, Path, StudioConfig],
) -> None:
    entry, _, local, config = workspace
    assert refresh_resource(entry, record(refresh="true"), config).status == "error"
    assert local.read_bytes() == b"captured version"
