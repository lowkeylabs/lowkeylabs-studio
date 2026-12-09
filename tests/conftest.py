"""Prevent automated tests from launching native dialog subprocesses."""

from unittest.mock import Mock

import pytest

from lowkey_studies import windows_dialog


@pytest.fixture(autouse=True)
def block_native_dialog(monkeypatch: pytest.MonkeyPatch) -> None:
    """Protocol tests must explicitly replace the subprocess boundary."""
    blocked = Mock(wraps=windows_dialog.subprocess)
    blocked.run.side_effect = AssertionError(
        "Native dialog subprocess invoked during automated testing"
    )
    monkeypatch.setattr(windows_dialog, "subprocess", blocked)
