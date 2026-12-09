import pytest

from lowkey_studies.resource_download import validate_image


@pytest.mark.parametrize(
    "filename,mime,data",
    [
        (
            "plate.png",
            "image/png",
            b"\x89PNG\r\n\x1a\nexample",
        ),
        (
            "plate.jpg",
            "image/jpeg",
            b"\xff\xd8\xffexample\xff\xd9",
        ),
        (
            "plate.jpeg",
            "image/jpeg",
            b"\xff\xd8\xffexample\xff\xd9",
        ),
        (
            "plate.gif",
            "image/gif",
            b"GIF89aexample",
        ),
        (
            "plate.webp",
            "image/webp",
            b"RIFF\x00\x00\x00\x00WEBPexample",
        ),
        (
            "plate.tif",
            "image/tiff",
            b"II\x2a\x00example",
        ),
        (
            "plate.tiff",
            "image/tiff",
            b"MM\x00\x2aexample",
        ),
        (
            "plate.bmp",
            "image/bmp",
            b"BMexample",
        ),
    ],
)
def test_supported_signatures(
    filename: str,
    mime: str,
    data: bytes,
) -> None:
    validate_image(data, filename, mime)


@pytest.mark.parametrize(
    "filename,mime,data",
    [
        ("plate.png", "image/png", b""),
        ("plate.png", "image/png", b"<html>error</html>"),
        (
            "plate.png",
            "text/html",
            b"\x89PNG\r\n\x1a\nexample",
        ),
        (
            "plate.jpg",
            "image/jpeg",
            b"\xff\xd8\xfftruncated",
        ),
        (
            "plate.svg",
            "image/svg+xml",
            b"<svg/>",
        ),
    ],
)
def test_invalid_images(
    filename: str,
    mime: str,
    data: bytes,
) -> None:
    with pytest.raises(ValueError):
        validate_image(data, filename, mime)
