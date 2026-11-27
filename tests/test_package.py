"""Smoke test for the installed package."""

from importlib.metadata import version

import lowkey_studies


def test_package_is_installed() -> None:
    assert lowkey_studies.__name__ == "lowkey_studies"
    assert version("lowkey-studies")
