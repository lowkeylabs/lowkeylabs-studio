"""Native Windows file selection from WSL; no acquisition writes."""

import base64
import json
import subprocess
from pathlib import Path
from typing import cast


def _convert(flag: str, value: str) -> str:
    return subprocess.run(
        ["wslpath", flag, value],
        check=True,
        capture_output=True,
        text=True,
        encoding="utf-8",
    ).stdout.rstrip("\r\n")


def _select(directory: Path, multiple: bool) -> tuple[str, ...]:
    windows = _convert("-w", str(directory))
    encoded = base64.b64encode(windows.encode("utf-8")).decode("ascii")
    script = r"""
$ErrorActionPreference = 'Stop'
try {
    Add-Type -AssemblyName System.Windows.Forms
    $dir = [Text.Encoding]::UTF8.GetString([Convert]::FromBase64String('__DIR__'))
    if (-not [IO.Directory]::Exists($dir)) {
        throw "Windows cannot access initial directory: $dir"
    }
    $dialog = New-Object System.Windows.Forms.OpenFileDialog
    try {
        $dialog.InitialDirectory = $dir
        $dialog.Title = 'Studio resource selection'
        $dialog.Multiselect = __MULTI__
        $dialog.CheckFileExists = $true
        $dialog.CheckPathExists = $true
        $dialog.RestoreDirectory = $true
        $dialog.Filter = 'All files (*.*)|*.*'
        $files = @()
        if ($dialog.ShowDialog() -eq [System.Windows.Forms.DialogResult]::OK) {
            $files = @($dialog.FileNames)
        }
        $json = ConvertTo-Json -InputObject $files -Compress
        [Console]::WriteLine([Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes($json)))
    } finally { $dialog.Dispose() }
} catch {
    [Console]::Error.WriteLine($_.Exception.Message)
    exit 1
}
""".replace("__DIR__", encoded).replace("__MULTI__", "$true" if multiple else "$false")
    command = base64.b64encode(script.encode("utf-16-le")).decode("ascii")
    result = subprocess.run(
        [
            "pwsh.exe",
            "-NoProfile",
            "-NonInteractive",
            "-STA",
            "-EncodedCommand",
            command,
        ],
        check=True,
        capture_output=True,
    )
    payload: object = json.loads(
        base64.b64decode(result.stdout.strip(), validate=True).decode("utf-8")
    )
    if not isinstance(payload, list):
        raise ValueError("Invalid dialog response")
    items = cast(list[object], payload)
    if not all(isinstance(p, str) and p for p in items):
        raise ValueError("Invalid dialog response")
    if not multiple and len(items) > 1:
        raise ValueError("Single selection returned multiple files")
    return tuple(cast(list[str], items))


def select_files(directory: Path, *, multiple: bool) -> tuple[Path, ...]:
    """Return accessible selected WSL paths, or an empty tuple on cancellation."""
    directory = directory.resolve(strict=True)
    if not directory.is_dir():
        raise ValueError(f"Initial path must be a directory: {directory}")
    try:
        selected = _select(directory, multiple)
        paths = tuple(Path(_convert("-u", name)) for name in selected)
    except subprocess.CalledProcessError as exc:
        raise ValueError(f"Windows file selection failed: {exc.stderr!r}") from exc
    for path in paths:
        if not path.is_absolute() or not path.is_file():
            raise ValueError(f"Selected path is not an accessible WSL file: {path}")
    return paths
