# lowkeylabs Studio

An open studio laboratory for digital fabrication, materials research, artistic practice and education in Richmond, Virginia. Materializing and memorializing inquiry.

- Studio: https://studio.lowkeylabs.com/
- Repository: https://github.com/lowkeylabs/lowkeylabs-studio
- Separate LLC business site: https://lowkeylabs.com/

Studio is an initiative of lowkeylabs LLC. Fabrication, research, art and design reinforce one another; education draws on all three. The Studio serves artists, makers, collaborators, researchers and educators.

## Foundational documents

| Document | Purpose |
| --- | --- |
| [ARCHITECTURE](ARCHITECTURE.md) | Intended system design and behavioral contracts |
| [DEFINITIONS](DEFINITIONS.md) | Shared vocabulary |
| [PROMPTS](PROMPTS.md) | LLM collaboration, development and verification practices |
| [CHANGEPLAN](CHANGEPLAN.md) | Development roadmap, progress and acceptance |
| README | Project orientation and practical usage |

Read all five at current HEAD before repository development. Source and tests establish actual implementation; the architecture describes the intended system. No LLM is needed to build the site.

## Getting started

Use WSL, preferably on the Linux filesystem. SSH access is assumed; HTTPS is an alternative.

```bash
mkdir -p ~/projects
cd ~/projects
git clone git@github.com:lowkeylabs/lowkeylabs-studio.git
cd lowkeylabs-studio
make pre-check
make setup
make verify
```

The project uses Python 3.14, uv, Click, ruamel.yaml, pytest, Ruff, Pyright and Quarto. Consult project configuration for requirements and `make pre-check` for installed versions.

## Repository layout

```text
_quarto.yml              # website configuration
index.qmd                # home
capabilities/            # curated capabilities and research
assets/                  # shared website assets
custom.scss
styles.css
notebook/                # authorized collection
  index.qmd              # catalog
  notes/<entry>/index.qmd
  equipment/<entry>/index.qmd
  examples/<entry>/index.qmd
  fabrications/<entry>/index.qmd
  studies/<entry>/index.qmd
local-projects/          # optional Git-ignored workspace
src/lowkey_studies/      # maintenance and presentation helpers
src/lowkey_xs/           # read-only native extraction
tests/                   # automated tests and fixtures
proofs/                  # focused integration proofs
docs/                    # generated website
```

## Capture first, curate later

Create a note manually or use interactive capture. Groups are optional; notes are the default. A title and narrative are enough. For example, create `notebook/notes/copper-pendant/index.qmd`:

```markdown
---
title: Copper Pendant
---

## Notes

Initial observations.
```

Add authorized photos, videos, native files or models beside the QMD. No native file or template is required. Render an entry with `quarto render notebook/notes/copper-pendant/index.qmd`. When appropriate, move the entire folder, reviewing links and inherited configuration.

For optional structured authoring, use YAML and a native include such as `{{< include ../_template.qmd >}}` where the group provides one. Ordinary Markdown remains valid; see ARCHITECTURE for presentation design.

## LKS everyday commands

Run from repository root. Use `uv run --locked lks` in place of `lks` if it is not installed on your shell path. Consult `uv run --locked lks --help` for actual available commands; examples below illustrate common workflows, not a complete CLI specification.

### List, query and capture

```bash
lks
lks --filter categories=UV,Copper
lks --filter 'title contains (air,brush)' --filter group=equipment
lks --new
lks --new "UV copper deep engrave"
lks --categories
lks --filter group=examples --categories
```

Numeric entry IDs refer to the last full or filtered listing. Refresh before selecting if another session may have changed it. New notes use `notebook/notes/_index.qmd`; follow prompts and select existing or new categories. Ctrl+C or EOF cancels creation. See [selector grammar](ARCHITECTURE.md#metadata-selector-grammar) for full query semantics.

### Category maintenance

```bash
lks --categories UV --rename "UV Laser"
lks --categories 'UV,"UV Laser"' --merge "UV Laser"
lks --categories Obsolete --remove
lks --categories UV --rename "UV Laser" --apply
```

Preview first, then append `--apply` to write. Use category names rather than IDs. Review reference hints and Git diffs; render separately.

### Entry curation

```bash
lks
lks 2,4-7
lks 2,4-7 --move products
lks 2,4-7 --move products --apply
lks --filter categories=UV --move products/ornaments
lks --entry notes/copper-pendant --move fabrications
lks --entry fabrications/copper-pendant --rename mopa-copper-pendant --apply
```

Preview before apply; each invocation replans. Refresh listing after relocation. Review links and inherited templates. If a batch fails, inspect completed and pending moves, refresh listing and replan remaining work; do not assume rollback. Manual whole-folder moves are also valid.

### Local resource acquisition

Copy `studio.toml.example` to local `studio.toml` and customize source paths. Keep this configuration private. Example:

```toml
[sources.camera]
path = "/mnt/c/Users/example/Pictures"

[sources.projects]
path = "/mnt/l/local-projects"

[sources.downloads]
xdg = "DOWNLOAD"
```

Native Windows selection from WSL requires PowerShell 7 (`pwsh.exe`). Right-click the file pane to configure sorting. Select files to acquire; cancellation makes no changes. Use exactly one numeric entry or new-entry creation.

```bash
lks 3 --source=camera
lks 3 --source=camera --select=photographs
lks 3 --source=projects
lks 3 --source=downloads
lks --new "Copper pendant" --source=camera
lks --new "Crystal" --source=camera --select=image
lks 3 --source=camera --select=image --overwrite
```

Collection acquisition is additive; no `--apply` is needed. Scalar `image` replacement requires overwrite authorization if populated. Refresh the listing to see newly created notes. Use only authorized resources.

### URL acquisition

```bash
lks 3 --url="https://www.youtube.com/watch?v=oAnziJrQTBA"
lks 3 --url="https://www.youtube.com/watch?v=oAnziJrQTBA" --select=references
lks 3 --url="https://www.youtube.com/watch?v=oAnziJrQTBA" --property title="Plate preparation" --property note="Investigate laser alternatives"
lks --new "Intaglio Plate Preparation" --url="https://www.youtube.com/watch?v=oAnziJrQTBA"
```

Optional acquisition requirements in local studio.toml (illustrative, not mandatory defaults):

```toml
[resource.required]
default = ["title"]
[resource.required.provider]
youtube = ["url", "title", "note"]
instagram = ["url", "title"]
facebook = ["url", "title"]
[resource.required.type]
webpage = ["url", "title"]
image = ["url", "title", "note"]
```

Supply author properties explicitly or respond to prompts. Direct supported raster image URLs acquire original image bytes into the entry; ordinary URL acquisition stores references without downloading. For example, substitute an authorized actual image URL for `https://example.com/plate.png`:

```bash
lks 3 --url="https://example.com/plate.png" --property title="Plate"
```

Resource metadata can mix local, external and inline records:

```yaml
studio-resources:
  - id: 1
    filename: portrait.jpg
    title: Original portrait
    type: image
  - id: 2
    type: video
    url: https://www.youtube.com/watch?v=oAnziJrQTBA
    provider: youtube
    provider-id: oAnziJrQTBA
    title: Plate preparation
  - id: 3
    type: observation
    note: Investigate laser alternatives
```

Use direct Markdown references to local files and external links as needed. Metadata association alone does not render or publish content. See ARCHITECTURE for resource contracts and CHANGEPLAN for presentation progress and known limitations.

## Development and verification

| Command | Purpose |
| --- | --- |
| `make pre-check` | Tool versions |
| `make setup` | Locked Python environment |
| `make test` | Tests |
| `make verify` | Tests, lint, format check and type checking |
| `make check` | Checks including formatting and coverage; may modify formatting |
| `make coverage` | Coverage |
| `make lint` / `make format-check` / `make typecheck` | Individual checks |
| `make format` | Format sources |
| `make preview` | Local Quarto preview |
| `make render` | Render to docs/ |
| `make inspect-project SOURCE=path LEVEL=summary FORMAT=text` | Read-only XS inspection (summary/detail/raw, text/json) |
| `make import-projects SOURCE=path` | Explicit legacy import |
| `make init-studies` | Legacy missing-QMD initialization |

Consult typed source and tests for Python APIs. Keep native import and inspection separate from capture. Colocated native files establish saved configuration, not proof of fabrication.

## Publication

```bash
make render
git status --short
git diff
```

Review authorized assets, links, accessibility, generated output and evidence before committing and publishing. Public Git history is public even when content is excluded from the site. Keep private customer and collaborator materials, credentials and student data outside the public repository. Verify Pages settings before deployment changes. Studio and LLC builds remain independent. Licensing requires explicit approval.
