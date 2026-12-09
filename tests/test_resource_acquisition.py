from pathlib import Path

import pytest

from lowkey_studies.resource_acquisition import apply_acquisition, plan_acquisition


@pytest.fixture
def entry(tmp_path: Path) -> Path:
    result = tmp_path / "entry"
    result.mkdir()
    (result / "index.qmd").write_text("---\ntitle: Test\n---\n")
    return result


def test_copy(entry: Path, tmp_path: Path) -> None:
    source = tmp_path / "photo.jpg"
    source.write_bytes(b"\x00\xffphoto")
    plan = plan_acquisition(entry, (source,))
    assert not (entry / source.name).exists()
    result = apply_acquisition(plan)
    assert result.created == (entry / source.name,)
    assert result.reused == ()
    assert result.created[0].read_bytes() == source.read_bytes()


def test_reuse(entry: Path, tmp_path: Path) -> None:
    source = tmp_path / "photo.jpg"
    source.write_bytes(b"photo")
    dest = entry / source.name
    dest.write_bytes(b"photo")
    before = dest.stat().st_mtime_ns
    result = apply_acquisition(plan_acquisition(entry, (source, source, dest)))
    assert result.created == ()
    assert result.reused == (dest,)
    assert dest.stat().st_mtime_ns == before


def test_collision_before_copy(entry: Path, tmp_path: Path) -> None:
    first = tmp_path / "first.jpg"
    first.write_bytes(b"first")
    second = tmp_path / "second.jpg"
    second.write_bytes(b"second")
    (entry / second.name).write_bytes(b"existing")
    with pytest.raises(ValueError, match="collision"):
        plan_acquisition(entry, (first, second))
    assert not (entry / first.name).exists()


@pytest.mark.parametrize(
    "name", ["index.qmd", "_metadata.yml", "studio.toml", ".gitignore"]
)
def test_reserved(entry: Path, tmp_path: Path, name: str) -> None:
    source = tmp_path / name
    source.write_bytes(b"data")
    with pytest.raises(ValueError, match="Reserved"):
        plan_acquisition(entry, (source,))


def test_duplicate_names(entry: Path, tmp_path: Path) -> None:
    first = tmp_path / "photo.jpg"
    first.write_bytes(b"first")
    folder = tmp_path / "other"
    folder.mkdir()
    second = folder / first.name
    second.write_bytes(b"second")
    with pytest.raises(ValueError, match="collision"):
        plan_acquisition(entry, (first, second))
    second.write_bytes(b"first")
    assert len(apply_acquisition(plan_acquisition(entry, (first, second))).created) == 1


def test_symlink(entry: Path, tmp_path: Path) -> None:
    source = tmp_path / "photo.jpg"
    source.write_bytes(b"photo")
    (entry / source.name).symlink_to(source)
    with pytest.raises(ValueError, match="Symbolic"):
        plan_acquisition(entry, (source,))


def test_changed_source(entry: Path, tmp_path: Path) -> None:
    source = tmp_path / "photo.jpg"
    source.write_bytes(b"photo")
    plan = plan_acquisition(entry, (source,))
    source.write_bytes(b"changed")
    with pytest.raises(ValueError, match="changed"):
        apply_acquisition(plan)
    assert not (entry / source.name).exists()


def test_new_destination(entry: Path, tmp_path: Path) -> None:
    source = tmp_path / "photo.jpg"
    source.write_bytes(b"photo")
    plan = plan_acquisition(entry, (source,))
    dest = entry / source.name
    dest.write_bytes(b"other")
    with pytest.raises(ValueError, match="collision"):
        apply_acquisition(plan)
    assert dest.read_bytes() == b"other"


def test_empty(entry: Path) -> None:
    assert apply_acquisition(plan_acquisition(entry, ())).created == ()


def test_source_symlink(entry: Path, tmp_path: Path) -> None:
    source = tmp_path / "photo.jpg"
    source.write_bytes(b"photo")
    alias = tmp_path / "alias.jpg"
    alias.symlink_to(source)
    with pytest.raises(ValueError, match="Symbolic"):
        plan_acquisition(entry, (alias,))


def test_directory_source(entry: Path, tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="regular file"):
        plan_acquisition(entry, (tmp_path,))


def test_partial_failure(
    entry: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    from lowkey_studies.resource_acquisition import AcquisitionError

    first = tmp_path / "first.jpg"
    second = tmp_path / "second.jpg"
    first.write_bytes(b"first")
    second.write_bytes(b"second")
    plan = plan_acquisition(entry, (first, second))
    original = Path.hardlink_to

    def fail_second(self: Path, target: Path) -> None:
        if self.name == second.name:
            raise OSError("injected failure")
        original(self, target)

    monkeypatch.setattr(Path, "hardlink_to", fail_second)
    with pytest.raises(AcquisitionError) as caught:
        apply_acquisition(plan)
    assert caught.value.created == (entry / first.name,)
    assert set(p.name for p in entry.iterdir()) == {"index.qmd", first.name}
