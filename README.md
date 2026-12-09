# lowkeylabs Studio

An open studio laboratory for digital fabrication, materials research, artistic practice and education in Richmond, Virginia. Materializing and memorializing inquiry.

- Studio: https://studio.lowkeylabs.com/
- Repository: https://github.com/lowkeylabs/lowkeylabs-studio
- Separate LLC business site: https://lowkeylabs.com/

Studio is an initiative of lowkeylabs LLC. Fabrication, research, art and design reinforce one another; education draws on all three. The Studio serves artists, makers, collaborators, researchers and educators. Quarto publication is independent of the commercial site.

## Foundational documents

[Architecture](ARCHITECTURE.md) · [Definitions](DEFINITIONS.md) · [Change plan](CHANGEPLAN.md) · [LLM collaboration guide](PROMPTS.md)

For a new session, inspect current HEAD and read all five foundational documents before working. Report actual verification and limitations. The build does not require an LLM.

## Getting started

Use WSL and preferably the Linux filesystem:

```bash
mkdir -p ~/projects
cd ~/projects
git clone git@github.com:lowkeylabs/lowkeylabs-studio.git
cd lowkeylabs-studio
make pre-check
make setup
make verify
```

SSH access assumed; HTTPS is an alternative. Existing environment: Python 3.14, uv, Click, ruamel.yaml, pytest, Ruff, Pyright; initial Quarto version 1.11.9. Distribution `lowkey-studies`, namespace `lowkey_studies`, CLI `lks`; native extraction `lowkey_xs`.

## Capture first, curate later

Example layout (folders and nesting are unrestricted):

```text
notebook/
  index.qmd
  notes/<entry>/index.qmd
  equipment/<entry>/index.qmd
  examples/<entry>/index.qmd
  fabrications/<entry>/index.qmd
  studies/<entry>/index.qmd
```

Notes are the default for new content. Equipment describes infrastructure; examples document interesting external work; fabrications hold locally made work and native files; studies contain progressively elaborated inquiry. Groups are organizational locations, not document types. Keep categories independent of location.

**Migration status:** N1–N2 are present at reviewed HEAD `0a4946fd2fd6a63eb8527e2882941dc9aa1022c5`. Legacy maintenance uses grouped paths. N3.1 lists regular `index.qmd` files recursively below `notebook/`, excluding the root landing page and symbolic links.

Create a note manually, or use LKS interactive capture:

```bash
mkdir -p notebook/notes/copper-pendant
```

Create `index.qmd` in that folder:

```markdown
---
title: Copper Pendant
---

## Notes

Initial observations.
```

Add authorized photos, videos, XS, Fusion or 3MF files beside the QMD as needed. No native file or template required. Preview or render:

```bash
quarto render notebook/notes/copper-pendant/index.qmd
```

When appropriate, curate the whole folder (after checking destination and incoming links):

```bash
mkdir -p notebook/fabrications
if [ ! -e notebook/fabrications/copper-pendant ]; then
  mv notebook/notes/copper-pendant notebook/fabrications/
fi
```

Moving changes the published URL and potentially inherited configuration. Preserve local assets and authored data. Private notes belong outside the public repository; Git history is public.

## Optional structured presentation

Ordinary Markdown works everywhere. For structured entries, keep authored data in YAML and optionally include a group-local presentation fragment:

```markdown
---
title: xTool X1
capabilities:
  - Surface engraving
  - Material cutting
---

{{< include ../_template.qmd >}}
```

The template may use native Quarto shortcodes and, after a small proof of concept, Python cells that read local YAML and emit Markdown for repeated lists or tables. Add custom Markdown before or after the include, or copy the template source into the entry for custom ordering. Check relative paths and compatibility when moving entries. `_metadata.yml` controls inherited Quarto settings; EJS formats listings; CSS/SCSS styles output. No mandatory template framework. Local YAML lookup and Markdown output were verified in the N4.10.1 isolated proof with Quarto 1.11.9 and Python 3.14.6. Shared include execution context and general presentation behavior remain N5 work.

## Repository layout

```text
_quarto.yml             # website configuration
index.qmd               # home
capabilities/research.qmd # investigations
capabilities/           # curated capabilities
custom.scss
styles.css
assets/
notebook/               # authorized collection
local-projects/         # optional Git-ignored fabrication workspace
src/lowkey_studies/     # maintenance and optional presentation helpers
src/lowkey_xs/          # read-only extraction
tests/                 # automated tests and native fixtures
docs/                  # generated website
```

## Current commands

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
| `make import-projects SOURCE=path` | Legacy explicit import |
| `make init-studies` | Legacy missing-QMD initialization |

`uv run --locked lks --help` shows actual available commands. Run `uv run --locked lks` from the repository root to list entries by relative directory path and title. Numeric IDs select entries from the most recent full or filtered entry listing. Filtering uses the shared [selector grammar](SELECTORS.md). Interactive creation, category inventory and whole-folder relocation are available. Optional external working roots and sync/validate commands are also planned. Manual copying of selected native files remains valid; do not overwrite originals. External references are independent; colocated XS establishes saved configuration, not proof of fabrication. Preserve actual observations and failures.

## Publication

Use native Quarto listings for discovery and link evidence rather than duplicate it. Distinguish installed equipment, tested processes and exploratory possibilities. Studio uses the Dark Workshop theme and explicit LLC link. Review mobile/desktop accessibility, CNAME, canonical URLs, RSS, search and assets. Intended Pages source is `main:/docs`; verify settings before deployment changes.

```bash
make render
git status --short
git diff
```

Review authorized resources and generated output before committing. No implicit publication or private workspace scans. Verify material compatibility, extraction, optical safeguards, fire precautions and appropriate supervision. Do not publish private customer/collaborator material, student information, credentials or unauthorized assets. Licensing remains undecided; public access does not grant reuse permission.

## Notebook queries

```bash
lks --filter categories=UV,Copper
lks --filter 'title contains (air,brush)' --filter group=equipment
```

Python: `query_entries(Path("notebook"), "categories=UV", "group=examples")` from `lowkey_studies.notebook`. Multiple expressions combine with AND. The derived `group` is the first relative directory component and overrides authored group only for evaluation. Queries use local metadata, not inherited Quarto metadata.

## Interactive capture and categories

```bash
uv run --locked lks --new
uv run --locked lks --new "UV copper deep engrave"
uv run --locked lks --categories
uv run --locked lks --filter group=examples --categories
```

New notes use `notebook/notes/_index.qmd`. An optional name determines
the slug and default title; otherwise a timestamp folder is used. Prompts
resolve before creation. Select categories by comma-separated IDs or names;
new names are accepted. Ctrl+C or EOF aborts without creating an entry.
Creation cannot be combined with filters or category inventory. Category IDs
are temporary display identifiers. Category maintenance is implemented.

## Category maintenance

```bash
lks --categories UV --rename "UV Laser"
lks --categories 'UV,"UV Laser"' --merge "UV Laser"
lks --categories Obsolete --remove
lks --categories UV --rename "UV Laser" --apply
```

Preview is default. Append `--apply` to write; each invocation replans. Use names, not IDs. Filters and creation cannot accompany maintenance. Review reference hints manually, review Git diffs and render separately. Replacement is atomic per document; batches may partially succeed. See [CATEGORIES.md](CATEGORIES.md).

## Entry curation

```bash
lks
lks 2,4-7
lks 2,4-7 --move products
lks 2,4-7 --move products --apply
lks --filter categories=UV --move products/ornaments
lks --filter categories=UV --move products/ornaments --apply
lks --entry notes/copper-pendant --move fabrications
lks --entry fabrications/copper-pendant --rename mopa-copper-pendant --apply
```

Use numeric IDs from the last entry listing, one exact Notebook-relative path, or metadata filters for moves. Rename requires one explicit path or one numeric entry. Missing destination parents are created only on apply; `--move .` targets the Notebook root. Preview reports potential URL, link and inheritance changes. Apply replans; filters may match different entries if metadata changes. Nonempty application invalidates the listing cache before writes. Refresh with `lks` before selecting IDs again. Avoid concurrent sessions and filesystem changes. Batches stop on failure without rollback. Review links and render separately. See [CURATION.md](CURATION.md).

## Resource acquisition (N4.10)

The following commands are implemented. Run from the repository root using an installed `lks` or prefix with `uv run --locked`.

```bash
lks --new "Copper pendant" --source=camera
lks --new "Crystal" --source=camera --select=image
lks 3 --source=camera
lks 3 --source=camera --select=photographs
lks 3 --source=projects
lks 3 --source=downloads
lks 3 --source=camera --select=image
lks 3 --source=camera --select=image --overwrite
```

Run `lks` first to obtain numeric entry IDs. Acquisition preserves the saved listing; refresh it to see newly created notes. Use exactly one numeric entry or `--new`, not both. New notes are staged after selection and prompting, and published only after successful acquisition.

Copy `studio.toml.example` to `studio.toml` and customize it. The local file is Git-ignored. Relative paths resolve against the repository root; use `./` for explicit relative CLI paths. Configured aliases override built-in XDG aliases. XDG directories must be configured in Linux `user-dirs.dirs`; no directories are created. Extension overrides are additive and case-insensitive. Missing optional configuration uses defaults; malformed configuration fails explicitly. Sources are checked only when selected. For example:

```toml
[sources.camera]
path = "/mnt/c/Users/example/Pictures"

[sources.projects]
path = "/mnt/l/local-projects"

[sources.downloads]
xdg = "DOWNLOAD"
```

The native Windows Open File dialog uses `pwsh.exe` (PowerShell 7). Right-click the file pane to set sorting; preferences survived WSL shutdown in the proof. The dialog selects files; cancellation changes nothing. Successful selection copies original files beside index.qmd and appends resource objects. No --append or --apply is needed. Only scalar replacement requires --overwrite; physical files are never silently overwritten. The verified YAML collection name is `studio-resources`:

```yaml
studio-resources:
  - id: 1
    id-name: portrait
    filename: portrait.jpg
    title: Original portrait
    type: image
  - id: 2
    filename: engraving.xs
    title: Engraving
    type: project
```

LKS assigns numeric IDs and default titles/types; authors may add id-name, descriptions and arbitrary additional metadata manually. IDs are not list positions. Direct Markdown references remain valid; optional Python blocks can read and query local YAML as demonstrated in N4.10.1. No custom shortcode is required. Deletion and metadata curation remain manual or future separate operations. Only authorized resources belong in the public repository. Custom collections use the same record format and entry-wide ID allocation. A repeated association is a no-op; identical files may be reused across collections. Image selection is single-file and image-classified; replacing the scalar retains the old physical file.

Acquisition assumes exclusive workspace access and destination hard-link support for temporary-file publication (not links to source files). Failures attempt cleanup of newly copied files and report incomplete recovery; there is no crash recovery or filesystem locking. Unicode filename handling remains manually unverified. No implicit render, commit or publication. See ARCHITECTURE.md and CHANGEPLAN.md for the implemented contract and limitations.

## Planned URL acquisition (N4.11; not implemented)

The next workstream generalizes resources to require only id and type, permitting inline notes and measurements as well as local filenames and external URLs. Existing local commands remain unchanged. Target commands:

```bash
lks 3 --url="https://www.youtube.com/watch?v=oAnziJrQTBA"
lks 3 --url="https://www.youtube.com/watch?v=oAnziJrQTBA" --select=references
lks 3 --url="https://www.youtube.com/watch?v=oAnziJrQTBA" --property title="Plate preparation" --property note="Investigate laser alternatives"
lks --new "Intaglio Plate Preparation" --url="https://www.youtube.com/watch?v=oAnziJrQTBA"
```

Planned configuration in local studio.toml:

```toml
[resource.required]
default = ["title"]
[resource.required.provider]
youtube = ["url", "title", "note"]
instagram = ["url", "title"]
[resource.required.type]
webpage = ["url", "title"]
```

Provider requirements take precedence over type and default. Missing required author properties prompt in order; explicit values suppress corresponding prompts. Original URLs are retained, provider identity is derived offline where possible, and duplicate acquisition preserves existing metadata. No network retrieval or embedding during acquisition. N5 will implement optional consumption and presentation; see ARCHITECTURE.md for the proposed contract. These examples are not available commands yet.

## Software acceptance

Run `make verify` for automated unit, integration and CLI workflow tests, Ruff and Pyright. Tests use isolated temporary repositories and mock native dialog interaction; an autouse safeguard blocks real dialog subprocesses; manual checks remain appropriate for rendering, physical fabrication and external integrations.

Accepted implementation HEAD: `a99e5c0195e96ec6792ef7e5cc24e62113970297`. User verified 579 tests, Pyright and Ruff. N4.10.9 also passed manual Windows acquisition and complete site rendering with HTML review. N4.10.11 documentation committed at HEAD `321af20ccc66f49e2921075eac14da8e806cc6a0`. N4 remains open for N4.11; N5 is deferred.
