"""Isolated N5 proof: native metadata cascade and shared Python include."""
from pathlib import Path
import os
import subprocess
import sys
import tempfile

TEMPLATE = '''Native mode: {{< meta studio-presentation.mode >}}

Native width: {{< meta studio-presentation.sections.video-resources.width >}}

```{python}
#| echo: false
#| output: asis
from pathlib import Path
from lowkey_studies.frontmatter import read_frontmatter
from ruamel.yaml import YAML

host = Path.cwd() / "index.qmd"
metadata = read_frontmatter(host)
assert metadata["title"].startswith("Cascade probe")
# Experiment only: resolve the Studio mapping, not general Quarto metadata.
def merge(base, override):
    for key, value in override.items():
        if isinstance(value, dict) and isinstance(base.get(key), dict):
            merge(base[key], value)
        else:
            base[key] = value
    return base

root = next(p for p in host.parents if (p / "_quarto.yml").is_file())
settings = {}
for path in [root / "_quarto.yml", *[p / "_metadata.yml" for p in reversed(host.parents) if p == root or root in p.parents]]:
    if path.is_file():
        merge(settings, YAML(typ="safe").load(path.read_text()).get("studio-presentation", {}))
merge(settings, metadata.get("studio-presentation", {}))
mode = settings["mode"]
assert mode in {"normal", "all", "diagnostic"}
print(f"Python mode: {mode}\\n")
layout = [
    ("fabrication-parameters", "Fabrication parameters", {"Creation"}, "project"),
    ("video-resources", "Video resources", None, "video"),
]
for key, title, categories, kind in layout:
    options = settings.get("sections", {}).get(key, {})
    resources = [r for r in metadata.get("studio-resources", []) if r["type"] == kind]
    eligible = categories is None or bool(categories.intersection(metadata.get("categories", [])))
    enabled = options.get("enabled", True)
    visible = enabled and bool(resources) and (mode == "all" or eligible)
    if mode == "diagnostic" or visible:
        print(f"## {title}\\n")
        if mode == "diagnostic":
            print(f"Enabled: {enabled}; eligible: {eligible}; resources: {len(resources)}.\\n")
        if key == "video-resources":
            print(f"Python width: {options['width']}\\n")
            for r in resources:
                print(f"- [{r['title']}]({r['url']})")
            print()
```
'''

def main() -> None:
    with tempfile.TemporaryDirectory(prefix="studio-n5-") as tmp:
        root = Path(tmp)
        def write(name: str, content: str) -> None:
            path = root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")
        write("_quarto.yml", "project:\n  type: website\n  render: ['notebook/**/index.qmd']\nformat: html\nexecute:\n  echo: false\n")
        write("notebook/_metadata.yml", "studio-presentation:\n  mode: normal\n  sections:\n    video-resources:\n      width: 600\n")
        write("notebook/_template.qmd", TEMPLATE)
        write("notebook/examples/_metadata.yml", "studio-presentation:\n  sections:\n    video-resources:\n      width: 450\n")
        (root / "notebook/examples/_template.qmd").symlink_to("../_template.qmd")
        cases = [("normal", "", "normal", 450), ("diagnostic", "studio-presentation:\n  mode: diagnostic\n  sections:\n    video-resources:\n      width: 800\n", "diagnostic", 800), ("all", "studio-presentation:\n  mode: all\n", "all", 450)]
        for name, override, _, _ in cases:
            write(f"notebook/examples/{name}/index.qmd", f"---\ntitle: Cascade probe {name}\njupyter: python3\ncategories: [Example]\n{override}studio-resources:\n  - id: 1\n    type: video\n    title: Sample video\n    url: https://www.youtube.com/watch?v=DclfJUV8-I8\n  - id: 2\n    type: project\n    filename: sample.xs\n---\n\n{{{{< include ../_template.qmd >}}}}\n")
        before = {p: p.read_bytes() for p in root.rglob('*') if p.is_file()}
        subprocess.run(["quarto", "render"], cwd=root, env={**os.environ, "QUARTO_PYTHON": sys.executable}, check=True)
        for name, _, mode, width in cases:
            html = (root / f"_site/notebook/examples/{name}/index.html").read_text()
            for expected in [f"Native mode: {mode}", f"Native width: {width}", f"Python mode: {mode}", f"Python width: {width}", "Sample video"]:
                assert expected in html, (name, expected)
            assert ('id="fabrication-parameters"' in html) == (mode != "normal"), name
        assert all(p.read_bytes() == data for p, data in before.items())
        print("N5 cascade proof passed")

if __name__ == "__main__":
    main()
