RF.2 Notebook refresh integration — whole-file replacements
Base: f4a18f3c0b326d941fb356988d252e347d4f3900

Copy the src/, tests/, and notebook/ directories over your repository root.
No production RF.1 transaction code is modified.

Verification:
 uv run --locked pytest tests/test_resource_refresh_integration.py -v
 uv run --locked pytest -m 'not slow'
 uv run --locked pytest -m slow
 uv run --locked pyright
 uv run --locked ruff check .
 quarto render notebook/<representative-entry>/index.qmd

The test helper executes actual template Python cells. This ZIP does NOT
claim to have verified Quarto cache/freeze or published asset inclusion;
those require local Quarto/website inspection. Refresh only runs when
Quarto executes the initialization cell. Review live assets before publication.

CHANGEPLAN.md is intentionally not replaced: mark RF.1 accepted (979 tests)
and RF.2 pending final Quarto/publication acceptance after local checks.
