"""Read-only WSL/Windows dialog integration proof; no acquisition writes."""

import argparse
import base64
import json
import subprocess
from pathlib import Path


def convert(flag: str, value: str) -> str:
    return subprocess.run(
        ["wslpath", flag, value], check=True, capture_output=True,
        text=True, encoding="utf-8",
    ).stdout.rstrip("\r\n")


def select(directory: Path, multiple: bool) -> list[str]:
    windows = convert("-w", str(directory))
    encoded = base64.b64encode(windows.encode("utf-8")).decode("ascii")
    script = r'''
$ErrorActionPreference = 'Stop'
try {
    Add-Type -AssemblyName System.Windows.Forms
    $dir = [Text.Encoding]::UTF8.GetString([Convert]::FromBase64String('__DIR__'))
    if (-not [IO.Directory]::Exists($dir)) { throw "Windows cannot access initial directory: $dir" }
    $dialog = New-Object System.Windows.Forms.OpenFileDialog
    try {
        $dialog.InitialDirectory = $dir
        $dialog.Title = 'Studio resource selection proof'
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
'''.replace("__DIR__", encoded).replace("__MULTI__", "$true" if multiple else "$false")
    command = base64.b64encode(script.encode("utf-16-le")).decode("ascii")
    result = subprocess.run(
        ["pwsh.exe", "-NoProfile", "-NonInteractive", "-STA", "-EncodedCommand", command],
        check=True, capture_output=True,
    )
    payload = json.loads(base64.b64decode(result.stdout.strip(), validate=True).decode("utf-8"))
    if not isinstance(payload, list) or not all(isinstance(p, str) and p for p in payload):
        raise ValueError("Invalid dialog response")
    if not multiple and len(payload) > 1:
        raise ValueError("Single selection returned multiple files")
    return payload


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--single", action="store_true")
    args = parser.parse_args()
    try:
        directory = args.directory.resolve(strict=True)
        if not directory.is_dir():
            raise ValueError("Initial path must be a directory")
        print(f"Initial WSL directory: {directory}", flush=True)
        print(f"Initial Windows directory: {convert('-w', str(directory))}", flush=True)
        selected = select(directory, not args.single)
        for name in selected:
            local = Path(convert("-u", name))
            if not local.is_absolute() or not local.is_file():
                raise ValueError(f"Selected path is not an accessible WSL file: {local}")
            print(json.dumps({"windows": name, "wsl": str(local)}, ensure_ascii=False))
        print(f"PASS: {len(selected)} selected" if selected else "PASS: cancelled (0 selected)")
    except subprocess.CalledProcessError as exc:
        parser.exit(1, f"FAIL: {exc}; stderr={exc.stderr!r}\n")
    except (OSError, ValueError) as exc:
        parser.exit(1, f"FAIL: {exc}\n")


if __name__ == "__main__":
    main()
