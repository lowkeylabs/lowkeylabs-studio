"""Conservative classification of existing extraction diagnostics."""

from typing import Literal

Severity = Literal["info", "warning"]


def diagnostic_severity(message: str) -> Severity:
    """Only known routine inactive bindings are informational."""
    return "info" if message.startswith("Inactive binding:") else "warning"
