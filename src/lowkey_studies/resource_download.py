"""Bounded acquisition of explicitly selected remote raster images."""

from http.client import HTTPMessage
from pathlib import Path
from typing import IO
from urllib.request import (
    HTTPRedirectHandler,
    Request,
    build_opener,
)

from lowkey_studies.resource_metadata import validate_url

MAX_IMAGE_BYTES = 25 * 1024 * 1024
DOWNLOAD_TIMEOUT = 20

IMAGE_MIME_TYPES = {
    ".png": "image/png",
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".gif": "image/gif",
    ".webp": "image/webp",
    ".tif": "image/tiff",
    ".tiff": "image/tiff",
    ".bmp": "image/bmp",
}


class ValidatedRedirectHandler(HTTPRedirectHandler):
    """Permit only validated HTTP(S) redirect targets."""

    def redirect_request(
        self,
        req: Request,
        fp: IO[bytes],
        code: int,
        msg: str,
        headers: HTTPMessage,
        newurl: str,
    ) -> Request | None:
        validate_url(newurl)

        return super().redirect_request(
            req,
            fp,
            code,
            msg,
            headers,
            newurl,
        )


def validate_image(
    data: bytes,
    filename: str,
    content_type: str,
) -> None:
    """Check supported image signatures and expected MIME type."""
    suffix = Path(filename).suffix.lower()
    expected = IMAGE_MIME_TYPES.get(suffix)

    if expected is None:
        raise ValueError(f"Unsupported image extension: {suffix}")

    if content_type != expected:
        raise ValueError(f"Unexpected image content type: {content_type}")

    if not data or len(data) > MAX_IMAGE_BYTES:
        raise ValueError("Invalid image size")

    valid = False

    if suffix == ".png":
        valid = data.startswith(b"\x89PNG\r\n\x1a\n")

    elif suffix in {".jpg", ".jpeg"}:
        valid = data.startswith(b"\xff\xd8\xff") and data.endswith(b"\xff\xd9")

    elif suffix == ".gif":
        valid = data.startswith((b"GIF87a", b"GIF89a"))

    elif suffix == ".webp":
        valid = data.startswith(b"RIFF") and data[8:12] == b"WEBP"

    elif suffix in {".tif", ".tiff"}:
        valid = data.startswith((b"II\x2a\x00", b"MM\x00\x2a"))

    elif suffix == ".bmp":
        valid = data.startswith(b"BM")

    if not valid:
        raise ValueError(f"Invalid image signature: {filename}")


def download_image(url: str, destination: Path) -> Path:
    """Download original bytes, returning the path with the actual format suffix."""
    validate_url(url)

    request = Request(
        url,
        headers={
            "User-Agent": "lowkeylabs-studio/1.0",
            "Accept": "image/*",
            "Accept-Encoding": "identity",
        },
    )

    opener = build_opener(ValidatedRedirectHandler())

    with opener.open(
        request,
        timeout=DOWNLOAD_TIMEOUT,
    ) as response:
        validate_url(response.geturl())

        content_type = response.headers.get_content_type()
        content_length = response.headers.get("Content-Length")

        if content_length is not None:
            if int(content_length) > MAX_IMAGE_BYTES:
                raise ValueError("Image exceeds download limit")

        data: bytes = response.read(MAX_IMAGE_BYTES + 1)

    suffix = destination.suffix.lower()
    if suffix not in IMAGE_MIME_TYPES:
        raise ValueError(f"Unsupported image extension: {suffix}")
    if IMAGE_MIME_TYPES[suffix] != content_type:
        actual_suffix = next(
            (ext for ext, mime in IMAGE_MIME_TYPES.items() if mime == content_type),
            None,
        )
        if actual_suffix is None:
            raise ValueError(f"Unexpected image content type: {content_type}")
        destination = destination.with_suffix(actual_suffix)

    validate_image(data, destination.name, content_type)

    with destination.open("xb") as stream:
        stream.write(data)
    return destination
