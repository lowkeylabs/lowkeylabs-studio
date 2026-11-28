"""Byte fingerprint contracts."""

from pathlib import Path

import pytest

from lowkey_studies.fingerprints import file_fingerprint


def test_known_digest(tmp_path: Path) -> None:
    path = tmp_path / "sample.xs"
    path.write_bytes(b"abc")
    assert file_fingerprint(path) == (
        "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"
    )


def test_content_not_name(tmp_path: Path) -> None:
    first = tmp_path / "first.xs"
    second = tmp_path / "second.xs"
    first.write_bytes(b"same")
    second.write_bytes(b"same")
    assert file_fingerprint(first) == file_fingerprint(second)
    second.write_bytes(b"different")
    assert file_fingerprint(first) != file_fingerprint(second)


def test_empty_file(tmp_path: Path) -> None:
    path = tmp_path / "empty.xs"
    path.touch()
    assert file_fingerprint(path) == (
        "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
    )


def test_missing_file(tmp_path: Path) -> None:
    with pytest.raises(FileNotFoundError):
        file_fingerprint(tmp_path / "missing.xs")
