"""SA.2c CLI and image-first source association integration."""

from pathlib import Path
from typing import cast

import pytest
from click.testing import CliRunner

from lowkey_studies import cli as cli_module
from lowkey_studies.frontmatter import read_frontmatter


def resource_records(metadata: dict[str, object]) -> list[dict[str, object]]:
    raw = metadata.get("studio-resources")
    assert isinstance(raw, list)
    assert all(type(item) is dict for item in cast(list[object], raw))
    return cast(list[dict[str, object]], raw)


@pytest.fixture
def workspace(tmp_path: Path) -> tuple[Path, Path]:
    notes = tmp_path / "notebook" / "notes"
    notes.mkdir(parents=True)
    (notes / "_index.qmd").write_text("---\n{}\n---\nBody\n")
    entry = notes / "existing"
    entry.mkdir()
    (entry / "index.qmd").write_text("---\ntitle: Existing\n---\nBody\n")
    camera = tmp_path / "camera"
    camera.mkdir()
    (camera / "photo.jpg").write_bytes(b"photo")
    (tmp_path / "studio.toml").write_text(
        '[sources.alpha]\npath = "camera"\n[sources.beta]\npath = "camera"\n'
    )
    return tmp_path, camera


def initialize_listing(root: Path) -> None:
    result = CliRunner().invoke(
        cli_module.cli,
        ["--repository-root", str(root)],
    )
    assert result.exit_code == 0, result.output


@pytest.mark.parametrize("new,image", [(False, False), (True, False), (True, True)])
def test_requested_alias(
    workspace: tuple[Path, Path],
    monkeypatch: pytest.MonkeyPatch,
    new: bool,
    image: bool,
) -> None:
    root, camera = workspace
    if not new:
        initialize_listing(root)

    def select(directory: Path, *, multiple: bool) -> tuple[Path, ...]:
        assert directory == camera
        assert multiple is not image
        return (camera / "photo.jpg",)

    monkeypatch.setattr(cli_module, "select_files", select)
    args = ["--repository-root", str(root)]
    args += ["--new", "Crystal"] if new else ["1"]
    args += ["--source=beta"]
    if image:
        args += ["--select=image"]
    result = CliRunner().invoke(
        cli_module.cli, args, input="create\n" if image else "n\ncreate\n"
    )
    assert result.exit_code == 0, result.output
    document = (
        root / "notebook" / "notes" / ("crystal" if new else "existing") / "index.qmd"
    )
    metadata = read_frontmatter(document)
    records = resource_records(metadata)
    assert len(records) == 1
    assert records[0]["source"] == "beta"
    assert records[0]["source-path"] == "photo.jpg"
    assert records[0]["refresh"] is False
    if image:
        assert metadata["image"] == "photo.jpg"
        assert records[0]["title"] == "Crystal"


def test_dialog_changed_directory_is_independent(
    workspace: tuple[Path, Path],
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    root, camera = workspace
    initialize_listing(root)
    outside = root / "outside.jpg"
    outside.write_bytes(b"outside")

    def select(directory: Path, *, multiple: bool) -> tuple[Path, ...]:
        assert directory == camera
        return (outside,)

    monkeypatch.setattr(cli_module, "select_files", select)
    result = CliRunner().invoke(
        cli_module.cli, ["--repository-root", str(root), "1", "--source=beta"]
    )
    assert result.exit_code == 0, result.output
    records = resource_records(
        read_frontmatter(root / "notebook/notes/existing/index.qmd")
    )
    assert "source" not in records[0]
    assert "source-path" not in records[0]
