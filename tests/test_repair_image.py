"""Interactive image acquisition uses a read-only preview and final confirmation."""

from pathlib import Path

import pytest
from click.testing import CliRunner

from lowkey_studies.cli import cli
from lowkey_studies.config_loader import StudioConfig
from lowkey_studies.frontmatter import read_frontmatter


@pytest.mark.parametrize("decision", ["apply", "cancel"])
def test_image_repair(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, decision: str
) -> None:
    folder = tmp_path / "notebook/notes/a"
    folder.mkdir(parents=True)
    document = folder / "index.qmd"
    before = (
        b"---\ntitle: Example\ndescription: Example\nauthor: lowkeylabs\n"
        b"date: 2026-12-11\ncategories: [Study]\nabstract: Overview\n---\nBody\n"
    )
    document.write_bytes(before)
    camera = tmp_path / "camera"
    camera.mkdir()
    source = camera / "photo.jpg"
    source.write_bytes(b"image")

    def resolve_source(config: StudioConfig, source: str) -> Path:
        return camera

    monkeypatch.setattr("lowkey_studies.repair_image.resolve_source", resolve_source)

    def select(directory: Path, *, multiple: bool) -> tuple[Path, ...]:
        assert directory == camera
        assert not multiple
        assert document.read_bytes() == before
        assert not (folder / source.name).exists()
        return (source,)

    monkeypatch.setattr("lowkey_studies.repair_image.select_files", select)

    def classify(config: StudioConfig, path: Path) -> str:
        return "image"

    monkeypatch.setattr("lowkey_studies.repair_image.classify", classify)
    result = CliRunner().invoke(
        cli,
        ["--repository-root", str(tmp_path), "--repair", "--interactive"],
        input=f"Crystal engraving\n{decision}\n",
    )
    assert result.exit_code == 0, result.output
    assert source.read_bytes() == b"image"
    if decision == "apply":
        assert (folder / source.name).read_bytes() == b"image"
        assert read_frontmatter(document)["image"] == source.name
        assert read_frontmatter(document)["image-alt"] == "Crystal engraving"
        assert document.read_bytes().endswith(b"---\nBody\n")
    else:
        assert not (folder / source.name).exists()
        assert document.read_bytes() == before
