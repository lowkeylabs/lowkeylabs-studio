"""One-time migration of existing HEAD regression fixtures to grouped paths.

Run from repository root after extracting the N2 ZIP. No production files
are modified. Existing test cases and assertions are retained.
"""
from pathlib import Path

FILES = (
    "test_cli.py", "test_importing.py", "test_init_cli.py",
    "test_initialization.py", "test_matching.py", "test_project_classification.py",
)


def main() -> None:
    changes: dict[Path, str] = {}
    for name in FILES:
        path = Path("tests") / name
        original = path.read_text(encoding="utf-8")
        if '"notebook/notes' in original or '"notebook" / "notes"' in original:
            raise SystemExit(f"Already migrated or locally modified: {path}")
        updated = original.replace('"studies/', '"notebook/notes/')
        updated = updated.replace('"studies"', '"notebook/notes"')
        # Missing collection errors identify the Notebook root, not its group.
        updated = updated.replace('"notebook/notes" in result.output', '"notebook" in result.output')
        # All former flat-root mkdir calls now need the parent Notebook root.
        updated = updated.replace('(tmp_path / "notebook/notes").mkdir()', '(tmp_path / "notebook/notes").mkdir(parents=True)')
        updated = updated.replace('    studies.mkdir()', '    studies.mkdir(parents=True)')
        # A missing collection must not be created, even as an empty root.
        updated = updated.replace('assert not (tmp_path / "notebook/notes").exists()', 'assert not (tmp_path / "notebook").exists()')
        if updated == original:
            raise SystemExit(f"Expected legacy paths not found: {path}")
        compile(updated, str(path), "exec")
        changes[path] = updated
    for path, updated in changes.items():
        path.write_text(updated, encoding="utf-8")
        print(f"Migrated {path}")


if __name__ == "__main__":
    main()
