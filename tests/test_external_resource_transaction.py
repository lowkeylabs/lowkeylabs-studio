from pathlib import Path

import pytest

from lowkey_studies import resource_transaction
from lowkey_studies.config_loader import load_config
from lowkey_studies.resource_requirements import (
    ResourceRequirements,
    load_requirements,
)
from lowkey_studies.resource_transaction import (
    acquire_external_resource,
)

VIDEO_URL = "https://www.youtube.com/watch?v=oAnziJrQTBA"
IMAGE_URL = "https://example.com/plate.png?size=large"
IMAGE_BYTES = b"\x89PNG\r\n\x1a\nexample"
JPEG_BYTES = b"\xff\xd8\xffexample\xff\xd9"


@pytest.fixture
def entry(tmp_path: Path) -> Path:
    directory = tmp_path / "notebook" / "notes" / "example"
    directory.mkdir(parents=True)

    (directory / "index.qmd").write_bytes(b"---\ntitle: Example\n---\nOriginal body.\n")

    return directory


def unexpected_prompt(key: str) -> str:
    pytest.fail(f"Unexpected prompt: {key}")


def test_acquire_video(tmp_path: Path, entry: Path) -> None:
    result = acquire_external_resource(
        entry,
        VIDEO_URL,
        ("title=Plate preparation",),
        load_config(tmp_path),
        ResourceRequirements(),
        unexpected_prompt,
    )
    document = (entry / "index.qmd").read_bytes()
    assert result.document_changed
    assert result.created == ()
    assert VIDEO_URL.encode() in document
    assert b"provider: youtube" in document
    assert document.endswith(b"Original body.\n")


def test_duplicate_before_prompt(tmp_path: Path, entry: Path) -> None:
    config = load_config(tmp_path)
    requirements = ResourceRequirements()
    acquire_external_resource(
        entry,
        VIDEO_URL,
        ("title=Plate preparation",),
        config,
        requirements,
        unexpected_prompt,
    )
    original = (entry / "index.qmd").read_bytes()
    result = acquire_external_resource(
        entry,
        "https://youtu.be/oAnziJrQTBA",
        (),
        config,
        requirements,
        unexpected_prompt,
    )
    assert not result.document_changed
    assert (entry / "index.qmd").read_bytes() == original


def test_cancel_before_mutation(tmp_path: Path, entry: Path) -> None:
    original = (entry / "index.qmd").read_bytes()

    def cancel(key: str) -> str:
        raise KeyboardInterrupt

    with pytest.raises(KeyboardInterrupt):
        acquire_external_resource(
            entry,
            VIDEO_URL,
            (),
            load_config(tmp_path),
            ResourceRequirements(),
            cancel,
        )
    assert (entry / "index.qmd").read_bytes() == original
    assert list(entry.iterdir()) == [entry / "index.qmd"]


@pytest.mark.parametrize("suffix,data", [(".png", IMAGE_BYTES), (".jpg", JPEG_BYTES)])
def test_acquire_image(
    tmp_path: Path,
    entry: Path,
    monkeypatch: pytest.MonkeyPatch,
    suffix: str,
    data: bytes,
) -> None:
    (tmp_path / "studio.toml").write_text(
        """
[resource.required.type]
image = ["url", "title", "note"]
""",
        encoding="utf-8",
    )

    def download(url: str, destination: Path) -> Path:
        assert url == IMAGE_URL
        destination = destination.with_suffix(suffix)
        destination.write_bytes(data)
        return destination

    monkeypatch.setattr(resource_transaction, "download_image", download)
    result = acquire_external_resource(
        entry,
        IMAGE_URL,
        ("title=Copper plate", "note=Reference image"),
        load_config(tmp_path),
        load_requirements(tmp_path),
        unexpected_prompt,
    )
    filename = f"plate{suffix}"
    assert result.document_changed
    assert result.created == (entry / filename,)
    assert (entry / filename).read_bytes() == data
    document = (entry / "index.qmd").read_bytes()
    assert IMAGE_URL.encode() in document
    assert f"filename: {filename}".encode() in document
    assert b"type: image" in document
    assert document.endswith(b"Original body.\n")


def test_failed_download(
    tmp_path: Path,
    entry: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    original = (entry / "index.qmd").read_bytes()

    def download(url: str, destination: Path) -> Path:
        raise OSError("Download failed")

    monkeypatch.setattr(resource_transaction, "download_image", download)
    with pytest.raises(OSError, match="Download failed"):
        acquire_external_resource(
            entry,
            IMAGE_URL,
            ("title=Plate",),
            load_config(tmp_path),
            ResourceRequirements(),
            unexpected_prompt,
        )
    assert (entry / "index.qmd").read_bytes() == original
    assert not (entry / "plate.png").exists()


@pytest.mark.parametrize("suffix,data", [(".png", IMAGE_BYTES), (".jpg", JPEG_BYTES)])
def test_image_collision(
    tmp_path: Path,
    entry: Path,
    monkeypatch: pytest.MonkeyPatch,
    suffix: str,
    data: bytes,
) -> None:
    original = (entry / "index.qmd").read_bytes()
    existing = entry / f"plate{suffix}"
    existing.write_bytes(b"Existing content")

    def download(url: str, destination: Path) -> Path:
        destination = destination.with_suffix(suffix)
        destination.write_bytes(data)
        return destination

    monkeypatch.setattr(resource_transaction, "download_image", download)
    with pytest.raises((OSError, ValueError)):
        acquire_external_resource(
            entry,
            IMAGE_URL,
            ("title=Plate",),
            load_config(tmp_path),
            ResourceRequirements(),
            unexpected_prompt,
        )
    assert existing.read_bytes() == b"Existing content"
    assert (entry / "index.qmd").read_bytes() == original


def test_reuse_identical_image(
    tmp_path: Path,
    entry: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    existing = entry / "plate.png"
    existing.write_bytes(IMAGE_BYTES)

    def download(url: str, destination: Path) -> Path:
        destination.write_bytes(IMAGE_BYTES)
        return destination

    monkeypatch.setattr(resource_transaction, "download_image", download)
    result = acquire_external_resource(
        entry,
        IMAGE_URL,
        ("title=Plate",),
        load_config(tmp_path),
        ResourceRequirements(),
        unexpected_prompt,
    )
    assert result.created == ()
    assert result.reused == (existing,)
    assert result.document_changed
