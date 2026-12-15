from http.client import HTTPMessage
from io import BytesIO
from pathlib import Path
from unittest.mock import MagicMock, Mock

import pytest

from lowkey_studies import resource_download
from lowkey_studies.resource_download import validate_image


@pytest.mark.parametrize(
    "filename,mime,data",
    [
        ("plate.png", "image/png", b"\x89PNG\r\n\x1a\nexample"),
        ("plate.jpg", "image/jpeg", b"\xff\xd8\xffexample\xff\xd9"),
        ("plate.jpeg", "image/jpeg", b"\xff\xd8\xffexample\xff\xd9"),
        ("plate.gif", "image/gif", b"GIF89aexample"),
        ("plate.webp", "image/webp", b"RIFF\x00\x00\x00\x00WEBPexample"),
        ("plate.tif", "image/tiff", b"II\x2a\x00example"),
        ("plate.tiff", "image/tiff", b"MM\x00\x2aexample"),
        ("plate.bmp", "image/bmp", b"BMexample"),
    ],
)
def test_supported_signatures(filename: str, mime: str, data: bytes) -> None:
    validate_image(data, filename, mime)


@pytest.mark.parametrize(
    "filename,mime,data",
    [
        ("plate.png", "image/png", b""),
        ("plate.png", "image/png", b"<html>error</html>"),
        ("plate.png", "text/html", b"\x89PNG\r\n\x1a\nexample"),
        ("plate.jpg", "image/jpeg", b"\xff\xd8\xfftruncated"),
        ("plate.svg", "image/svg+xml", b"<svg/>"),
    ],
)
def test_invalid_images(filename: str, mime: str, data: bytes) -> None:
    with pytest.raises(ValueError):
        validate_image(data, filename, mime)


@pytest.mark.parametrize(
    "mime,data,expected",
    [
        ("image/jpeg", b"\xff\xd8\xffexample\xff\xd9", "plate.jpg"),
        ("image/png", b"\x89PNG\r\n\x1a\nexample", "plate.png"),
        ("image/webp", b"RIFF\x00\x00\x00\x00WEBPexample", "plate.webp"),
        ("image/jpeg", b"\x89PNG\r\n\x1a\nexample", None),
        ("text/html", b"<html>error</html>", None),
    ],
)
def test_download_response_format(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    mime: str,
    data: bytes,
    expected: str | None,
) -> None:
    url = "https://example.com/plate.png"
    headers = HTTPMessage()
    headers["Content-Type"] = mime
    response = Mock()
    response.headers = headers
    response.geturl.return_value = url
    response.read.side_effect = BytesIO(data).read
    opener = MagicMock()
    opener.open.return_value.__enter__.return_value = response

    def mock_build_opener(*args: object) -> MagicMock:
        return opener

    monkeypatch.setattr(
        resource_download,
        "build_opener",
        mock_build_opener,
    )

    destination = tmp_path / "plate.png"
    if expected is None:
        with pytest.raises(ValueError):
            resource_download.download_image(url, destination)
        assert not list(tmp_path.iterdir())
    else:
        result = resource_download.download_image(url, destination)
        assert result == tmp_path / expected
        assert result.read_bytes() == data
        assert list(tmp_path.iterdir()) == [result]
