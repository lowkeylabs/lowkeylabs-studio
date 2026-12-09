import pytest

from lowkey_studies.resource_url import classify_url


@pytest.mark.parametrize(
    "url",
    [
        "https://www.youtube.com/watch?v=oAnziJrQTBA",
        "https://youtu.be/oAnziJrQTBA",
        "https://www.youtube.com/embed/oAnziJrQTBA",
        "https://www.youtube.com/shorts/oAnziJrQTBA",
        "https://m.youtube.com/watch?v=oAnziJrQTBA",
        "https://www.youtube-nocookie.com/embed/oAnziJrQTBA",
        "https://youtu.be/oAnziJrQTBA?si=example",
    ],
)
def test_youtube(url: str) -> None:
    resource = classify_url(url)

    assert resource.url == url
    assert resource.resource_type == "video"
    assert resource.provider == "youtube"
    assert resource.provider_id == "oAnziJrQTBA"
    assert resource.image_filename is None


@pytest.mark.parametrize(
    "path,kind",
    [
        ("p/Example123/", "post"),
        ("reel/Example123/", "reel"),
    ],
)
def test_instagram(path: str, kind: str) -> None:
    resource = classify_url(f"https://www.instagram.com/{path}")

    assert resource.resource_type == kind
    assert resource.provider == "instagram"
    assert resource.provider_id == "Example123"


@pytest.mark.parametrize(
    "path,kind",
    [
        ("reel/123456", "reel"),
        ("watch/?v=123456", "video"),
        ("example/videos/123456", "video"),
        ("example/posts/123456", "post"),
    ],
)
def test_facebook(path: str, kind: str) -> None:
    resource = classify_url(f"https://www.facebook.com/{path}")

    assert resource.resource_type == kind
    assert resource.provider == "facebook"
    assert resource.provider_id == "123456"


@pytest.mark.parametrize(
    "url",
    [
        "https://example.com/article",
        "https://youtube.com.example.org/watch?v=oAnziJrQTBA",
        "https://www.youtube.com/watch?v=invalid",
        "https://www.facebook.com/share/example/",
        "https://example.com/?image=photo.png",
        "https://example.com/artwork.svg",
        "https://youtu.be/oAnziJrQTBA/extra",
    ],
)
def test_generic_url(url: str) -> None:
    resource = classify_url(url)

    assert resource.url == url
    assert resource.resource_type == "webpage"
    assert resource.provider is None
    assert resource.provider_id is None
    assert resource.image_filename is None


@pytest.mark.parametrize(
    "filename",
    [
        "photo.png",
        "photo.jpg",
        "photo.jpeg",
        "photo.JPG",
        "photo.webp",
        "photo.gif",
        "photo.tif",
        "photo.tiff",
        "photo.bmp",
    ],
)
def test_image_extensions(filename: str) -> None:
    url = f"https://example.com/images/{filename}?size=large"

    resource = classify_url(url)

    assert resource.url == url
    assert resource.resource_type == "image"
    assert resource.image_filename == filename

    # A filename is not persisted until acquisition succeeds.
    assert "filename" not in resource.properties()


def test_encoded_image_filename() -> None:
    resource = classify_url("https://example.com/images/copper%20plate.png")

    assert resource.resource_type == "image"
    assert resource.image_filename == "copper plate.png"


@pytest.mark.parametrize(
    "filename",
    [
        "%2Fphoto.png",
        "%5Cphoto.png",
        "%00photo.png",
        ".hidden.png",
        "drive%3Aphoto.png",
    ],
)
def test_unsafe_image_filename(filename: str) -> None:
    resource = classify_url(f"https://example.com/images/{filename}")

    assert resource.image_filename is None


@pytest.mark.parametrize(
    "url",
    [
        "",
        "example.com",
        "file:///tmp/image.png",
        "ftp://example.com/image.png",
        "https://",
        "https://user:password@example.com/",
        "https://example.com:invalid/",
        "https://example.com/a b",
    ],
)
def test_invalid_url(url: str) -> None:
    with pytest.raises(ValueError):
        classify_url(url)
