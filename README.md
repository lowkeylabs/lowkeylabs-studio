# lowkeylabs Studio

An open studio laboratory for digital fabrication, materials research, artistic practice and education in Richmond, Virginia. We materialize and memorialize inquiry through physical artifacts, native fabrication projects, narratives, procedures, observations, photographs and learning resources.

- Studio website: https://studio.lowkeylabs.com/
- Studio repository: https://github.com/lowkeylabs/lowkeylabs-studio
- Separate LLC business website: https://lowkeylabs.com/

The Studio is an initiative of lowkeylabs LLC. The LLC website serves commercial customers; the Studio serves artists, makers, collaborators, researchers and educators. Studio publication uses Quarto exclusively and does not depend on the LLC site's platform.

## Why a studio?

Fabrication raises research questions; experiments reveal new effects; those effects inform products and customer work. Education and knowledge sharing emerge from all three areas.

![Fabrication, research, and art and design overlap.](assets/studies-purpose.svg)

| Studio workflow | Purpose |
| --- | --- |
| Product development | Document reusable designs and manufacturing methods. |
| Customer fabrication | Document customized or bespoke artifacts. |
| Material characterization | Investigate a material, technology and operation. |
| Effect development | Explore configurations that achieve intended aesthetic or physical effects. |

Product and customer studies bring together XS files, photographs and narrative, complementing xTool Studio. Material investigations preserve trials, observations and photographs, including failures. Different recipes for the same material operation may intentionally produce different effects. Selected evidence-supported recipes may be shared with ATOMM Materials Lab; the Studio retains the complete investigation. These are overlapping workflows, not required document types. Publish customer or collaborator work only when authorized.

## Website direction

The existing Home, Studio Notebook and Research pages are the starting point. The planned navigation is STUDIO (home), Capabilities, Projects, Notebook, Research and About, with an explicit LLC Site link. Capabilities introduces artistic possibilities through Effects, Processes, Materials and Equipment; Projects shows representative work; Notebook is the shared knowledge collection; Research organizes investigations. Use actual studio photographs and link evidence rather than duplicate it. Distinguish installed, tested and exploratory capabilities. Collaboration does not imply public walk-in access or unsupervised equipment use.

The initial visual direction is Dark Workshop (charcoal, slate, warm brass and light text), implemented using Quarto's native theme and custom SCSS/CSS. The theme and homepage are implemented; Capabilities, Projects and About remain planned. See CHANGEPLAN's independent Studio workstream S0–S4.

## Foundational documents

- [Architecture](ARCHITECTURE.md): purpose and system design.
- [Definitions](DEFINITIONS.md): terminology and conventions.
- [Change plan](CHANGEPLAN.md): incremental implementation and acceptance criteria.
- [LLM collaboration guide](PROMPTS.md): collaboration instructions.

For a new LLM session:

> Inspect current HEAD of https://github.com/lowkeylabs/lowkeylabs-studio. Read PROMPTS.md, ARCHITECTURE.md, DEFINITIONS.md, CHANGEPLAN.md and README.md. Follow the collaboration guide, inspect relevant sources and identify the next useful step. Report assumptions, limitations and verification status.

The build does not require an LLM. Human contributors review decisions and evidence.

## Getting started

Use WSL, preferably the Linux filesystem:

```bash
mkdir -p ~/projects
cd ~/projects
git clone git@github.com:lowkeylabs/lowkeylabs-studio.git
cd lowkeylabs-studio
make pre-check
make setup
make verify
```

SSH access is assumed; HTTPS is an alternative. Initial rendering uses Quarto 1.11.9. The Python package uses Python 3.14, uv, Click, ruamel.yaml, pytest, pytest-cov, Ruff and Pyright. The distribution remains `lowkey-studies`, the Python namespace `lowkey_studies`, and the CLI `lks`. Site separation does not require package renaming.

## Repository layout

```text
_quarto.yml                     # website configuration
index.qmd                       # homepage
research.qmd                    # investigations
custom.scss                     # theme tokens
styles.css                      # existing styling
assets/                         # shared assets
local-projects/                 # optional fabrication workspace; Git-ignored
src/lowkey_studies/             # Python maintenance tools
src/lowkey_xs/                  # read-only extraction and comparison
tests/assets/                   # native regression fixtures
tests/                          # automated tests
notebook/                       # repository/publication collection
  index.qmd                     # native Quarto listing
  diode-cork-coasters/
  investigation-uv-laser/
    index.qmd
    roadmap.yml
  sample-created_by/
  sample-provenance/
docs/                           # generated website
```

Planned additions include `capabilities/index.qmd`, `capabilities/equipment.qmd`, `capabilities/materials.qmd`, `capabilities/processes.qmd`, `capabilities/effects.qmd`, `projects.qmd`, `about.qmd` and authorized images. A fresh clone does not contain the optional local workspace. The UV investigation is valid without XS. Planned maintenance supports a selected working study root outside the repository, retaining repository-relative defaults. For example, `/mnt/l/local-projects` and `/mnt/l/notebook` may be shared studio workspaces. External-root configuration is not yet implemented.

## Current commands

| Command | Purpose |
| --- | --- |
| `make pre-check` | Report installed tool versions |
| `make setup` | Synchronize locked Python environment |
| `make test` | Run automated tests |
| `make verify` | Run tests, lint, format check and type checking without formatting |
| `make check` | Run tests, lint, formatting, type checking and coverage; may modify formatting |
| `make coverage` | Run tests with coverage |
| `make lint` / `make format-check` / `make typecheck` | Individual checks |
| `make format` | Format Python source and tests |
| `make import-projects` | Explicitly import selected XS projects |
| `make init-studies` | Create missing study documents |
| `make inspect-project SOURCE=path LEVEL=summary FORMAT=text` | Read-only XS inspection; levels summary/detail/raw, formats text/json |
| `make preview` | Start local Quarto preview (Ctrl+C to stop) |
| `make render` | Render to `docs/` |

Committed HTML, listing, search, sitemap and RSS reflect the Notebook migration; interactive and live Pages checks remain open. Intended publication is `main:/docs`; verify actual settings. The baseline HEAD is `4b8600d8904513e2497b1c30a0bdf117fde29e2e` (site: moved studies to notebook and cleaned links). Confirm the CNAME location and preservation during rendering, canonical site URL, sitemap, feed and links before publication. Do not edit the LLC site as part of Studio work.

## Everyday workflows

**Migration caution:** At the reviewed HEAD, import and initialization still target the former `studies` directory. Do not use these commands against the migrated repository until S2.0.4 is complete. Manual authoring and Quarto rendering can proceed.

### Create a Notebook entry manually

Create `notebook/equipment-xtool-m2/index.qmd` (or another descriptive immediate child folder). Use ordinary Quarto title, description, date and categories; add `image: overview.webp` only when an authorized local image exists. A profile needs no XS file. Keep specifications and configuration in the profile, experiments in separate entries, and link them. Preview with `make preview`. Start with machine or station profiles, then build thematic Capabilities views from actual content.

### A. Fabricate independently and document selected projects

Maintain general fabrication projects in XTS without requiring study documentation. When warranted, create a study and copy or move relevant XS files into it, or reference external files without relocating them. Colocated XS files are authoritative for the study; external references may change independently.

Place authorized XS files in optional `local-projects/`, then explicitly run:

```bash
make import-projects
```

Alternatively select a directory or file:

```bash
make import-projects SOURCE=/path/to/projects
make import-projects SOURCE="/path/to/Project Name.xs"
uv run --locked lks import-projects --source /path/to/projects
uv run --locked lks --help
```

Import recognizes exact byte matches anywhere in immediate study folders, creates folders for genuinely new sources and reports changed versions, ambiguous identities and collisions without overwriting. It preserves native filenames and does not create QMD. Absent default intake is a successful no-op; invalid explicit source is an error. CLI exits nonzero for unresolved conflicts or operational errors; eligible files may already have been imported. See DEFINITIONS.md.

Manually copying selected files is also valid. Initialize missing documents explicitly:

```bash
make init-studies
# Equivalent: uv run --locked lks init-studies
```

Initialization creates missing QMD only, with editable title and no inferred experimental metadata. Existing documents remain unchanged. Planned `make sync-metadata` derives YAML from all study-owned XS files. Future `make sync` combines initialization and synchronization only; ingestion remains explicit.

### B. Elaborate existing studies

Edit `index.qmd` directly. Add processes, procedures, observations, photographs, measurements, references or native projects as appropriate. Run planned `make sync-metadata` after source changes once implemented. No prescribed sections or lifecycle. Keep evidence tied to the configuration that produced it.

### C. Begin investigations or capture notes and ideas

```bash
mkdir -p notebook/note-crystal_focusing
# Create index.qmd manually, or use make init-studies after the path fix.
```

Edit the initialized QMD. No XS required. Create experimental XS directly in the study when appropriate. Folder names are independent of content; use descriptive names and relative links. Renaming may require incoming link repair.

### D. Update studio pages

Edit QMD and theme sources, not generated HTML. Use curated introductions and listings of authoritative Notebook profiles, actual authorized images and links to evidence. Prefer native listings or curated links; avoid duplicating experimental narratives. Preview with `make preview` and review mobile and desktop presentation.

### E. Publish

Explicitly select authorized studies and resources. If working collection is external, manually transfer approved resources to repository `notebook/`; do not automatically copy external references. Ensure published content does not depend on private paths.

```bash
make render
git status --short
git diff
```

Planned `make sync-metadata` and `make validate` will precede rendering when implemented. Review generated changes, CNAME and public assets before committing. Rendering stays separate from source modification. Deployment requires authorization.

## Authoring and safety

Keep authored metadata and narrative separate from proposed software-owned `fabrication` YAML. Do not duplicate settings unnecessarily. Native XS records saved configuration, not proof of manufacture. Preserve failures and uncertainty; distinguish external references from local evidence. Optional simplified roadmaps express intentions; preserve detailed UV roadmap pending migration.

Check material compatibility, extraction, optical safeguards, fire precautions and supervision. Educational activities need institutional approval. Do not commit private customer or collaborator information, embedded notes, proprietary designs, student information or unauthorized assets. Public repository contents are public even if excluded from the website. Private projects remain outside the public repository, e.g. shared storage, My Space or OneDrive. Optional local workspace is Git-ignored; publication exclusion must also be verified. Native download policy remains open.

## Licensing

Licensing for software, educational resources and creative work remains undecided; public access does not grant reuse permission.
