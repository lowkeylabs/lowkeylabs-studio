from pathlib import Path

import pytest

from lowkey_studies import resource_transaction as transaction
from lowkey_studies.config_loader import load_config
from lowkey_studies.resource_transaction import acquire_resources


@pytest.fixture
def workspace(tmp_path: Path) -> tuple[Path, Path, Path]:
    entry = tmp_path / "entry"
    entry.mkdir()
    (entry / "index.qmd").write_bytes(b"---\ntitle: Note\n---\nBody\n")
    root = tmp_path / "originals"
    root.mkdir()
    nested = root / "nested"
    nested.mkdir()
    source = nested / "photo.jpg"
    source.write_bytes(b"photo")
    (tmp_path / "studio.toml").write_text(
        '[sources.outer]\npath = "originals"\n'
        '[sources.alpha]\npath = "originals/nested"\n'
        '[sources.beta]\npath = "originals/nested"\n',
        encoding="utf-8",
    )
    return entry, entry / "index.qmd", source


@pytest.mark.parametrize(
    "requested,expected", [(None, "alpha"), ("outer", "alpha"), ("beta", "beta")]
)
def test_actual_source(
    workspace: tuple[Path, Path, Path], requested: str | None, expected: str
) -> None:
    entry, document, source = workspace
    config = load_config(entry.parent)
    result = acquire_resources(entry, (source,), config, requested_source=requested)
    assert result.created == (entry / source.name,)
    data = document.read_bytes()
    assert f"source: {expected}".encode() in data
    assert b"source-path: photo.jpg" in data
    assert b"refresh: false" in data
    assert str(source.parent).encode() not in data
    assert source.read_bytes() == b"photo"
    repeated = acquire_resources(entry, (source,), config, requested_source="beta")
    assert not repeated.document_changed
    assert document.read_bytes() == data


def test_outside_root(workspace: tuple[Path, Path, Path]) -> None:
    entry, document, _ = workspace
    source = entry.parent / "outside.jpg"
    source.write_bytes(b"outside")
    acquire_resources(
        entry, (source,), load_config(entry.parent), requested_source="alpha"
    )
    assert b"source-path:" not in document.read_bytes()


def test_scalar_image(workspace: tuple[Path, Path, Path]) -> None:
    entry, document, source = workspace
    acquire_resources(entry, (source,), load_config(entry.parent), collection="image")
    assert b"source-path:" not in document.read_bytes()
    assert b"image:" in document.read_bytes()


def test_recovery(
    workspace: tuple[Path, Path, Path], monkeypatch: pytest.MonkeyPatch
) -> None:
    entry, document, source = workspace
    before = document.read_bytes()

    def fail(path: Path, original: bytes, proposed: bytes) -> None:
        assert b"refresh: false" in proposed
        raise OSError("injected")

    monkeypatch.setattr(transaction, "_replace_document", fail)
    with pytest.raises(transaction.ResourceTransactionError):
        acquire_resources(entry, (source,), load_config(entry.parent))
    assert document.read_bytes() == before
    assert not (entry / source.name).exists()
    assert source.read_bytes() == b"photo"
