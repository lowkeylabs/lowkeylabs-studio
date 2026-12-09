"""Run isolated Quarto resource metadata experiments; no repository writes."""

import hashlib
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from lowkey_studies.frontmatter import read_frontmatter

HERE = Path(__file__).resolve().parent


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    quarto = shutil.which("quarto")
    if quarto is None:
        print("Quarto is required", file=sys.stderr)
        return 1
    subprocess.run([quarto, "--version"], check=True)
    print(f"Python: {sys.executable} ({sys.version})", flush=True)
    results: dict[str, bool] = {}
    with tempfile.TemporaryDirectory(prefix="studio-resource-proof-") as temp:
        for key in ("resources", "studio-resources"):
            root = Path(temp) / key
            entry = root / "notebook" / "notes" / "probe"
            entry.mkdir(parents=True)
            (root / "_quarto.yml").write_text(
                'project:\n  type: website\n  output-dir: docs\n'
                '  render: ["notebook/**/index.qmd"]\n'
                'format: html\n', encoding="utf-8"
            )
            qmd = entry / "index.qmd"
            qmd.write_text(
                (HERE / "probe.qmd.in").read_text(encoding="utf-8")
                .replace("RESOURCE_KEY", key), encoding="utf-8"
            )
            for name in ("sample.png", "sample.mp4", "sample.xs"):
                shutil.copyfile(HERE / name, entry / name)
            sources = [qmd, root / "_quarto.yml", *entry.glob("sample.*")]
            before = {p: digest(p) for p in sources}
            assert key in read_frontmatter(qmd)
            env = dict(os.environ, QUARTO_PYTHON=sys.executable)
            print(f"\n=== {key} ===", flush=True)
            run = subprocess.run([quarto, "render"], cwd=root, env=env)
            unchanged = all(p.is_file() and digest(p) == h for p, h in before.items())
            output = root / "docs" / "notebook" / "notes" / "probe"
            html = output / "index.html"
            content = html.read_text(encoding="utf-8") if html.is_file() else ""
            markers = all(s in content for s in (
                'RESOURCE_LOOKUP_OK', 'src="sample.png"',
                'href="sample.xs"', 'sample.mp4', '<video',
            ))
            assets = all((output / p.name).is_file() and
                         digest(output / p.name) == before[p]
                         for p in sources if p.name.startswith("sample."))
            results[key] = run.returncode == 0 and unchanged and markers and assets
            print(f"render={run.returncode} unchanged={unchanged} "
                  f"html={markers} assets={assets} PASS={results[key]}", flush=True)
    print(f"Results: {results}")
    return 0 if any(results.values()) else 1


if __name__ == "__main__":
    raise SystemExit(main())
