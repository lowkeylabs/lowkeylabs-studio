from pathlib import Path

import pytest

from lowkey_studies import resource_transaction as transaction
from lowkey_studies.config_loader import load_config
from lowkey_studies.resource_acquisition import AcquisitionPlan, AcquisitionResult
from lowkey_studies.resource_transaction import acquire_resources


@pytest.fixture
def workspace(tmp_path: Path) -> tuple[Path, Path, Path]:
    entry = tmp_path / "entry"
    entry.mkdir()
    document = entry / "index.qmd"
    document.write_bytes(b"---\ntitle: Note\n---\nBody\n")
    source = tmp_path / "photo.jpg"
    source.write_bytes(b"photo")
    return entry, document, source


def test_success_and_repeat(workspace: tuple[Path, Path, Path]) -> None:
    entry, document, source = workspace
    config = load_config(entry.parent)
    result = acquire_resources(entry, (source,), config)
    assert result.created == (entry / source.name,)
    assert result.document_changed
    before = document.read_bytes()
    assert b"filename: photo.jpg" in before
    assert before.endswith(b"Body\n")
    result = acquire_resources(entry, (source,), config)
    assert not result.document_changed
    assert result.reused == (entry / source.name,)
    assert document.read_bytes() == before
    assert source.read_bytes() == b"photo"


def test_invalid_metadata(workspace: tuple[Path, Path, Path]) -> None:
    entry, document, source = workspace
    document.write_bytes(b"---\nstudio-resources: invalid\n---\n")
    with pytest.raises(ValueError):
        acquire_resources(entry, (source,), load_config(entry.parent))
    assert not (entry / source.name).exists()


def test_cancel(workspace: tuple[Path, Path, Path]) -> None:
    entry, document, _ = workspace
    before = document.read_bytes()
    assert not acquire_resources(entry, (), load_config(entry.parent)).document_changed
    assert document.read_bytes() == before


def test_replace_failure(
    workspace: tuple[Path, Path, Path], monkeypatch: pytest.MonkeyPatch
) -> None:
    entry, document, source = workspace
    before = document.read_bytes()

    def fail(path: Path, original: bytes, proposed: bytes) -> None:
        raise OSError("injected")

    monkeypatch.setattr(transaction, "_replace_document", fail)
    with pytest.raises(transaction.ResourceTransactionError) as error:
        acquire_resources(entry, (source,), load_config(entry.parent))
    assert not error.value.remaining
    assert not (entry / source.name).exists()
    assert document.read_bytes() == before


def test_intervening_edit(
    workspace: tuple[Path, Path, Path], monkeypatch: pytest.MonkeyPatch
) -> None:
    entry, document, source = workspace
    original = transaction.apply_acquisition

    def edit(plan: AcquisitionPlan) -> AcquisitionResult:
        result = original(plan)
        document.write_bytes(b"changed")
        return result

    monkeypatch.setattr(transaction, "apply_acquisition", edit)
    with pytest.raises(transaction.ResourceTransactionError):
        acquire_resources(entry, (source,), load_config(entry.parent))
    assert document.read_bytes() == b"changed"
    assert not (entry / source.name).exists()


def test_changed_copy_retained(
    workspace: tuple[Path, Path, Path], monkeypatch: pytest.MonkeyPatch
) -> None:
    entry, document, source = workspace
    before = document.read_bytes()
    destination = entry / source.name

    def fail(path: Path, original: bytes, proposed: bytes) -> None:
        destination.write_bytes(b"changed resource")
        raise OSError("injected")

    monkeypatch.setattr(transaction, "_replace_document", fail)
    with pytest.raises(transaction.ResourceTransactionError) as error:
        acquire_resources(entry, (source,), load_config(entry.parent))
    assert error.value.remaining == (destination,)
    assert destination.read_bytes() == b"changed resource"
    assert document.read_bytes() == before
