"""Test the native dialog protocol without opening a Windows window."""

import base64
import json
import subprocess
from pathlib import Path

import pytest

from lowkey_studies import windows_dialog


@pytest.mark.parametrize("names", [[], ["photo.jpg"], ["photo.jpg", "café.jpg"]])
def test_dialog_protocol(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, names: list[str]
) -> None:
    for name in names:
        (tmp_path / name).write_bytes(b"photo")

    def run(
        args: list[str], **kwargs: object
    ) -> subprocess.CompletedProcess[bytes] | subprocess.CompletedProcess[str]:
        assert kwargs["check"] is True
        if args[0] == "wslpath":
            value = "C:\\Pictures" if args[1] == "-w" else str(tmp_path / args[2])
            return subprocess.CompletedProcess(args, 0, value + "\n", "")
        assert args[:5] == [
            "pwsh.exe",
            "-NoProfile",
            "-NonInteractive",
            "-STA",
            "-EncodedCommand",
        ]
        script = base64.b64decode(args[5]).decode("utf-16-le")
        assert "$dialog.Multiselect = $true" in script
        payload = base64.b64encode(json.dumps(names).encode())
        return subprocess.CompletedProcess(args, 0, payload, b"")

    monkeypatch.setattr(windows_dialog.subprocess, "run", run)
    assert windows_dialog.select_files(tmp_path, multiple=True) == tuple(
        tmp_path / name for name in names
    )
