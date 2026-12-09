from pathlib import Path

import pytest

from lowkey_studies.config_loader import classify, load_config, resolve_source


def test_defaults(tmp_path: Path) -> None:
    config = load_config(tmp_path)
    assert classify(config, Path("A.JPG")) == "image"
    assert classify(config, Path("unknown.xyz")) == "file"
    assert resolve_source(config, ".") == tmp_path


def test_alias(tmp_path: Path) -> None:
    (tmp_path / "my files").mkdir()
    (tmp_path / "studio.toml").write_text(
        '[sources.camera]\npath = "my files"\n', encoding="utf-8"
    )
    assert resolve_source(load_config(tmp_path), "camera") == tmp_path / "my files"


def test_missing_source(tmp_path: Path) -> None:
    (tmp_path / "studio.toml").write_text(
        '[sources.camera]\npath = "missing"\n', encoding="utf-8"
    )
    config = load_config(tmp_path)
    with pytest.raises(ValueError, match="Unavailable"):
        resolve_source(config, "camera")


def test_invalid_toml(tmp_path: Path) -> None:
    (tmp_path / "studio.toml").write_text("[broken", encoding="utf-8")
    with pytest.raises(ValueError, match="studio.toml"):
        load_config(tmp_path)


def test_xdg(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("HOME", str(tmp_path))
    monkeypatch.setenv("XDG_CONFIG_HOME", str(tmp_path))
    (tmp_path / "Downloads").mkdir()
    (tmp_path / "user-dirs.dirs").write_text(
        'XDG_DOWNLOAD_DIR="$HOME/Downloads"\n', encoding="utf-8"
    )
    assert resolve_source(load_config(tmp_path), "downloads") == tmp_path / "Downloads"


def test_classification_override(tmp_path: Path) -> None:
    (tmp_path / "studio.toml").write_text(
        '[resource.types]\nmodel = [".3mf"]\n', encoding="utf-8"
    )
    assert classify(load_config(tmp_path), Path("a.3MF")) == "model"


def test_alias_precedence(tmp_path: Path) -> None:
    (tmp_path / "studio.toml").write_text(
        '[sources.downloads]\npath = "."\n', encoding="utf-8"
    )
    assert resolve_source(load_config(tmp_path), "downloads") == tmp_path


def test_unknown_alias(tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="Unknown source"):
        resolve_source(load_config(tmp_path), "unknown")


@pytest.mark.parametrize(
    "body",
    [
        '[sources.camera]\npath = "."\nxdg = "DOWNLOAD"',
        '[sources.camera]\nxdg = "UNKNOWN"',
        '[resource.types]\nimage = ["jpg"]',
        '[resource.types]\na = [".jpg"]\nb = [".JPG"]',
    ],
)
def test_invalid_config(tmp_path: Path, body: str) -> None:
    (tmp_path / "studio.toml").write_text(body, encoding="utf-8")
    with pytest.raises(ValueError, match="studio.toml"):
        load_config(tmp_path)


def test_reload(tmp_path: Path) -> None:
    assert load_config(tmp_path).loaded_from is None
    file = tmp_path / "studio.toml"
    file.write_text('[sources.local]\npath = "."', encoding="utf-8")
    assert load_config(tmp_path).loaded_from == file


def test_xdg_missing(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("XDG_CONFIG_HOME", str(tmp_path))
    with pytest.raises(ValueError, match="not configured"):
        resolve_source(load_config(tmp_path), "downloads")
    assert not list(tmp_path.iterdir())
