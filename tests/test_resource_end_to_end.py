"""Exercise acquisition across successive real CLI invocations."""

from pathlib import Path

import pytest
from click.testing import CliRunner

from lowkey_studies import cli as cli_module
from lowkey_studies.frontmatter import read_frontmatter


@pytest.mark.parametrize("failure", ["collision", "invalid-image", "cancel"])
def test_existing_entry_lifecycle(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, failure: str
) -> None:
    notes = tmp_path / "notebook" / "notes"
    entry = notes / "a"
    entry.mkdir(parents=True)
    document = entry / "index.qmd"
    body = b"\n## Observations\n\nAuthored text.\n"
    document.write_bytes(b"---\ntitle: Note\ncustom: retained\n---\n" + body)
    camera = tmp_path / "camera"
    camera.mkdir()
    photo = camera / "photo.jpg"
    photo.write_bytes(b"photo")
    video = camera / "video.mp4"
    video.write_bytes(b"video")
    other = camera / "other.png"
    other.write_bytes(b"other")
    chosen = (photo, video)

    def select(directory: Path, *, multiple: bool) -> tuple[Path, ...]:
        assert directory == camera
        assert multiple or len(chosen) <= 1
        return chosen

    monkeypatch.setattr(cli_module, "select_files", select)
    runner = CliRunner()
    args = ["--repository-root", str(tmp_path)]
    result = runner.invoke(cli_module.cli, args)
    assert result.exit_code == 0, result.output
    cache = tmp_path / ".lks-listing.json"
    saved = cache.read_bytes()
    command = [*args, "1", "--source=./camera"]
    result = runner.invoke(cli_module.cli, command)
    assert result.exit_code == 0, result.output
    chosen = (photo,)
    result = runner.invoke(cli_module.cli, [*command, "--select=photographs"])
    assert result.exit_code == 0, result.output
    result = runner.invoke(cli_module.cli, [*command, "--select=image"])
    assert result.exit_code == 0, result.output
    chosen = (other,)
    result = runner.invoke(cli_module.cli, [*command, "--select=image"])
    assert result.exit_code == 1, result.output
    assert not (entry / other.name).exists()
    result = runner.invoke(cli_module.cli, [*command, "--select=image", "--overwrite"])
    assert result.exit_code == 0, result.output
    metadata = read_frontmatter(document)
    assert metadata["image"] == other.name
    assert metadata["custom"] == "retained"
    assert metadata["studio-resources"] == [
        {"id": 1, "filename": photo.name, "title": "photo", "type": "image"},
        {"id": 2, "filename": video.name, "title": "video", "type": "video"},
    ]
    assert metadata["photographs"] == [
        {"id": 3, "filename": photo.name, "title": "photo", "type": "image"}
    ]
    assert document.read_bytes().endswith(body)
    assert (entry / photo.name).read_bytes() == b"photo"
    before = {p.name: p.read_bytes() for p in entry.iterdir()}
    if failure == "collision":
        photo.write_bytes(b"changed source")
        chosen = (photo,)
        options: list[str] = []
    elif failure == "invalid-image":
        chosen = (video,)
        options = ["--select=image", "--overwrite"]
    else:
        chosen = ()
        options = []
    result = runner.invoke(cli_module.cli, [*command, *options])
    assert result.exit_code == (0 if failure == "cancel" else 1), result.output
    assert {p.name: p.read_bytes() for p in entry.iterdir()} == before
    assert cache.read_bytes() == saved
