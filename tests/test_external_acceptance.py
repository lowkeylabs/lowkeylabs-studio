"""End-to-end external acquisition with isolated repositories and HTTP."""

from email.message import Message
from io import BytesIO
from pathlib import Path
from urllib.request import Request

import pytest
from click.testing import CliRunner

from lowkey_studies import resource_download
from lowkey_studies.cli import cli
from lowkey_studies.frontmatter import read_frontmatter

VIDEO = "https://www.youtube.com/watch?v=oAnziJrQTBA"
IMAGE = "https://example.com/plate.png?size=large"
PNG = b"\x89PNG\r\n\x1a\nexample"


class Response(BytesIO):
    def __init__(self, data: bytes, mime: str) -> None:
        super().__init__(data)
        self.headers = Message()
        self.headers["Content-Type"] = mime
        self.headers["Content-Length"] = str(len(data))

    def geturl(self) -> str:
        return IMAGE


class Transport:
    def __init__(self) -> None:
        self.calls: list[str] = []
        self.data = PNG
        self.mime = "image/png"

    def open(self, request: Request, *, timeout: int) -> Response:
        assert timeout > 0
        self.calls.append(request.full_url)
        return Response(self.data, self.mime)


@pytest.fixture
def transport(monkeypatch: pytest.MonkeyPatch) -> Transport:
    fake = Transport()

    def build_opener(*_: object) -> Transport:
        return fake

    monkeypatch.setattr(resource_download, "build_opener", build_opener)
    return fake


@pytest.fixture
def repository(tmp_path: Path) -> Path:
    notes = tmp_path / "notebook" / "notes"
    entry = notes / "example"
    entry.mkdir(parents=True)
    (notes / "_index.qmd").write_text("---\ntitle: prompt\n---\nBody\n")
    (entry / "index.qmd").write_text("---\ntitle: Example\n---\nBody\n")
    (tmp_path / "studio.toml").write_text(
        '[resource.required.provider]\nyoutube = ["url", "title", "note"]\n'
        '[resource.required.type]\nimage = ["url", "title"]\n'
    )
    return tmp_path


def test_mixed_acquisition(repository: Path, transport: Transport) -> None:
    runner = CliRunner()
    prefix = ["--repository-root", str(repository)]
    assert runner.invoke(cli, prefix).exit_code == 0
    entry = repository / "notebook" / "notes" / "example"
    document = entry / "index.qmd"
    cache = repository / ".lks-listing.json"
    original_cache = cache.read_bytes()
    for url, properties in (
        (VIDEO, ["--property", "title=Video", "--property", "note=Reference"]),
        (IMAGE, ["--property", "title=Image"]),
    ):
        result = runner.invoke(cli, [*prefix, "1", "--url", url, *properties])
        assert result.exit_code == 0, result.output
    assert transport.calls == [IMAGE]
    assert (entry / "plate.png").read_bytes() == PNG
    metadata = read_frontmatter(document)
    assert metadata["studio-resources"] == [
        {
            "id": 1,
            "url": VIDEO,
            "type": "video",
            "provider": "youtube",
            "provider-id": "oAnziJrQTBA",
            "title": "Video",
            "note": "Reference",
        },
        {
            "id": 2,
            "url": IMAGE,
            "type": "image",
            "title": "Image",
            "filename": "plate.png",
        },
    ]
    original = document.read_bytes()
    for url in ("https://youtu.be/oAnziJrQTBA", IMAGE):
        result = runner.invoke(cli, [*prefix, "1", "--url", url])
        assert result.exit_code == 0, result.output
        assert "Document changed: False" in result.output
    assert document.read_bytes() == original
    assert original.endswith(b"Body\n")
    assert cache.read_bytes() == original_cache
    assert transport.calls == [IMAGE]


@pytest.mark.parametrize("mode", ["success", "cancel", "invalid"])
def test_new_image(repository: Path, transport: Transport, mode: str) -> None:
    notes = repository / "notebook" / "notes"
    before = set(notes.iterdir())
    if mode == "invalid":
        transport.mime = "text/html"
    args = ["--repository-root", str(repository), "--new", "Crystal", "--url", IMAGE]
    if mode != "cancel":
        args.extend(["--property", "title=Plate"])
    answers = "\n\n\n\n\n\nn\n" + ("cancel\n" if mode == "cancel" else "create\n")
    result = CliRunner().invoke(cli, args, input=answers)
    if mode == "success":
        assert result.exit_code == 0, result.output
        entry = notes / "crystal"
        assert (entry / "plate.png").read_bytes() == PNG
        assert read_frontmatter(entry / "index.qmd")["title"] == "Crystal"
    else:
        assert result.exit_code != 0, result.output
        assert set(notes.iterdir()) == before
    assert transport.calls == ([] if mode == "cancel" else [IMAGE])


@pytest.mark.parametrize("mode", ["mime", "signature", "collision", "reuse"])
def test_existing_image_outcomes(
    repository: Path, transport: Transport, mode: str
) -> None:
    runner = CliRunner()
    prefix = ["--repository-root", str(repository)]
    assert runner.invoke(cli, prefix).exit_code == 0
    entry = repository / "notebook" / "notes" / "example"
    document = entry / "index.qmd"
    original = document.read_bytes()
    photo = entry / "plate.png"
    if mode == "mime":
        transport.mime = "text/html"
    elif mode == "signature":
        transport.data = b"not an image"
    elif mode == "collision":
        photo.write_bytes(b"existing")
    else:
        photo.write_bytes(PNG)
    result = runner.invoke(
        cli, [*prefix, "1", "--url", IMAGE, "--property", "title=Plate"]
    )
    assert transport.calls == [IMAGE]
    if mode == "reuse":
        assert result.exit_code == 0, result.output
        assert "Reused: plate.png" in result.output
        assert photo.read_bytes() == PNG
    else:
        assert result.exit_code != 0, result.output
        assert document.read_bytes() == original
        if mode == "collision":
            assert photo.read_bytes() == b"existing"
        else:
            assert not photo.exists()
