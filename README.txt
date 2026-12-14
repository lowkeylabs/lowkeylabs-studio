SA.2d — whole-file replacements
Based on GitHub HEAD be9d1620d43ac203df339f2039dc49a1fc8b9b73.

From repository root, after extracting this ZIP into a temporary directory:
  cp /path/to/extracted/src/lowkey_studies/cli_edit.py src/lowkey_studies/
  cp /path/to/extracted/tests/test_source_association_editor.py tests/
  cp /path/to/extracted/CHANGEPLAN.md .

Review changes with git diff before committing. Run:
  uv run --locked pytest tests/test_source_association_editor.py tests/test_cli_edit.py -v
  uv run --locked pytest -m 'not slow'
  uv run --locked pytest -m slow
  uv run --locked pyright
  uv run --locked ruff check .

SA.2d adds source and source-path fields, a Boolean refresh checkbox, and metadata validation before saving. It does not execute refresh.
