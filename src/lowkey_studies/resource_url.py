"""Offline classification of external resource URLs."""

import re
from dataclasses import dataclass
from pathlib import PurePosixPath
from urllib.parse import parse_qs, unquote, urlsplit

from lowkey_studies.resource_metadata import validate_url

IMAGE_EXTENSIONS = frozenset(
    {
        ".png",
        ".jpg",
        ".jpeg",
        ".gif",
        ".webp",
        ".tif",
        ".tiff",
        ".bmp",
    }
)

YOUTUBE_HOSTS = frozenset(
    {
        "youtube.com",
        "www.youtube.com",
        "m.youtube.com",
        "youtube-nocookie.com",
        "www.youtube-nocookie.com",
    }
)

INSTAGRAM_HOSTS = frozenset(
    {
        "instagram.com",
        "www.instagram.com",
        "m.instagram.com",
    }
)

FACEBOOK_HOSTS = frozenset(
    {
        "facebook.com",
        "www.facebook.com",
        "m.facebook.com",
        "web.facebook.com",
    }
)


@dataclass(frozen=True)
class URLResource:
    url: str
    resource_type: str = "webpage"
    provider: str | None = None
    provider_id: str | None = None
    image_filename: str | None = None

    def properties(self) -> dict[str, str]:
        """Return derived metadata without an allocated resource ID."""
        result = {
            "url": self.url,
            "type": self.resource_type,
        }

        if self.provider is not None:
            result["provider"] = self.provider

        if self.provider_id is not None:
            result["provider-id"] = self.provider_id

        return result


def _youtube_id(value: str) -> str | None:
    if re.fullmatch(r"[A-Za-z0-9_-]{11}", value):
        return value

    return None


def _instagram_id(value: str) -> str | None:
    if re.fullmatch(r"[A-Za-z0-9_-]+", value):
        return value

    return None


def _facebook_id(value: str) -> str | None:
    if re.fullmatch(r"[A-Za-z0-9_-]+", value):
        return value

    return None


def _single_query_value(
    query: dict[str, list[str]],
    key: str,
) -> str:
    values = query.get(key, [])

    if len(values) == 1:
        return values[0]

    return ""


def _image_filename(path: str) -> str | None:
    filename = unquote(path.rsplit("/", 1)[-1])

    if (
        not filename
        or filename.startswith(".")
        or filename != filename.strip()
        or any(char in filename for char in ("/", "\\", "\0", ":"))
        or any(ord(char) < 32 for char in filename)
    ):
        return None

    if PurePosixPath(filename).suffix.lower() in IMAGE_EXTENSIONS:
        return filename

    return None


def classify_url(url: str) -> URLResource:
    """Classify a URL without network access."""
    validate_url(url)

    parts = urlsplit(url)
    host = parts.hostname or ""
    segments = [segment for segment in parts.path.split("/") if segment]
    query = parse_qs(parts.query)

    image_filename = _image_filename(parts.path)

    if image_filename is not None:
        return URLResource(
            url=url,
            resource_type="image",
            image_filename=image_filename,
        )

    if host == "youtu.be":
        if len(segments) == 1:
            identifier = _youtube_id(segments[0])

            if identifier is not None:
                return URLResource(
                    url,
                    "video",
                    "youtube",
                    identifier,
                )

    if host in YOUTUBE_HOSTS:
        identifier: str | None = None

        if segments == ["watch"]:
            identifier = _youtube_id(_single_query_value(query, "v"))

        elif len(segments) == 2 and segments[0] in {"embed", "shorts", "live"}:
            identifier = _youtube_id(segments[1])

        if identifier is not None:
            return URLResource(
                url,
                "video",
                "youtube",
                identifier,
            )

    if host in INSTAGRAM_HOSTS:
        if len(segments) == 2:
            identifier = _instagram_id(segments[1])

            if identifier is not None:
                if segments[0] == "reel":
                    return URLResource(
                        url,
                        "reel",
                        "instagram",
                        identifier,
                    )

                if segments[0] == "p":
                    return URLResource(
                        url,
                        "post",
                        "instagram",
                        identifier,
                    )

    if host in FACEBOOK_HOSTS:
        if len(segments) == 2 and segments[0] == "reel":
            identifier = _facebook_id(segments[1])

            if identifier is not None:
                return URLResource(
                    url,
                    "reel",
                    "facebook",
                    identifier,
                )

        if segments == ["watch"]:
            identifier = _facebook_id(_single_query_value(query, "v"))

            if identifier is not None:
                return URLResource(
                    url,
                    "video",
                    "facebook",
                    identifier,
                )

        if len(segments) == 3 and segments[1] in {"videos", "posts"}:
            identifier = _facebook_id(segments[2])

            if identifier is not None:
                kind = "video" if segments[1] == "videos" else "post"

                return URLResource(
                    url,
                    kind,
                    "facebook",
                    identifier,
                )

    return URLResource(url)
