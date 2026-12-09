# N4.10.2 — Native Windows file selection proof

Run from the repository root in WSL with Windows PowerShell and WSL interoperability enabled. No dependencies beyond Python's standard library. This is a standalone proof, not an LKS command. It returns paths and checks accessibility; it does not read file contents, copy files or edit QMD. OneDrive may hydrate files through Windows independently of the script.

```bash
uv run --locked python proofs/windows-dialog/probe.py /mnt/l/local-projects
uv run --locked python proofs/windows-dialog/probe.py /mnt/l/local-projects --single
```

Repeat with the actual OneDrive camera directory (quote paths containing spaces). Verify the dialog starts in the requested directory. Select multiple files, then repeat in single mode. Test Cancel and Escape separately: both should report zero selected with exit status 0. Test a missing directory: nonzero exit, no dialog. Select filenames containing spaces and Unicode; compare printed Windows and WSL paths with the originals. If needed, create disposable synthetic files in a Windows-accessible temporary directory outside the repository, and remove them after the test. Test a Linux-native directory as well if it is a desired source. No fallback to another directory is intentional.

The dialog uses STA Windows PowerShell, WinForms and a base64-encoded UTF-8 JSON array on stdout to avoid console code-page ambiguity. The initial directory is passed as encoded data, not interpolated executable text. `wslpath` converts paths in both directions. Errors are distinct from cancellation. A successful path check does not prove cloud content can be read later; acquisition will validate actual bytes separately. Report actual dialog behavior and output (redact private paths if desired). Windows execution is installation-specific and remains pending until tested.

Accepted on PowerShell 7.6.11: network and OneDrive paths, single and multiple
selection, cancellation, invalid source rejection. Right-click the file pane
for sort field and order. Preferences survived WSL shutdown. Unicode filenames
and full Windows restart remain unverified.
