"""Combined note creation and acquisition through the CLI."""

from pathlib import Path

import pytest
from click.testing import CliRunner

from lowkey_studies import cli as cli_module
from lowkey_studies.frontmatter import read_frontmatter


@pytest.mark.parametrize("mode", ["collection", "image", "cancel", "invalid"])
def test_new_resource(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, mode: str
) -> None:
    notes = tmp_path / "notebook" / "notes"
    notes.mkdir(parents=True)
    template = notes / "_index.qmd"
    template.write_text("---\ntitle: prompt\n---\nBody\n")
    camera = tmp_path / "camera"
    camera.mkdir()
    photo = camera / ("bad.qmd" if mode == "invalid" else "photo.jpg")
    photo.write_bytes(b"original")

    def select(directory: Path, *, multiple: bool) -> tuple[Path, ...]:
        assert directory == camera
        assert multiple == (mode != "image")
        return () if mode == "cancel" else (photo,)

    monkeypatch.setattr(cli_module, "select_files", select)
    args = ["--repository-root", str(tmp_path), "--new", "Crystal", "--source=./camera"]
    if mode == "image":
        args.append("--select=image")
    answers = "\n\n\n\n\n\n" + ("Crystal photo\n" if mode == "image" else "n\n")
    result = CliRunner().invoke(cli_module.cli, args, input=answers + "create\n")
    entry = notes / "crystal"
    if mode in {"cancel", "invalid"}:
        assert result.exit_code == (0 if mode == "cancel" else 1), result.output
        assert tuple(notes.iterdir()) == (template,)
    else:
        assert result.exit_code == 0, result.output
        assert (entry / photo.name).read_bytes() == b"original"
        metadata = read_frontmatter(entry / "index.qmd")
        assert metadata["title"] == "Crystal"
        if mode == "image":
            assert metadata["image"] == photo.name
        else:
            assert "studio-resources" in metadata
    assert photo.read_bytes() == b"original"
