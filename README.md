# lowkeylabs Studies

An open studio laboratory for material and process studies, exploring digital fabrication, artistic practice and education. We materialize and memorialize inquiry through native fabrication projects, narratives, procedures, observations, photographs and learning resources.

Website: https://lowkeylabs.com/studies/  
Repository: https://github.com/lowkeylabs/studies

## Why Studies?

Fabrication raises research questions; experiments reveal new effects; those effects inform products and customer work. Education and knowledge sharing emerge from all three areas.

![Fabrication, research, and art and design overlap in lowkeylabs Studies.](assets/studies-purpose.svg)

| Studio workflow | Purpose |
| --- | --- |
| Product development | Document reusable designs and manufacturing methods. |
| Customer fabrication | Document customized or bespoke artifacts. |
| Material characterization | Investigate a material, technology and operation. |
| Effect development | Explore configurations that achieve intended aesthetic or physical effects. |

Product and customer studies bring together XS files, photographs and narrative, complementing xTool Studio. Material investigations preserve trials, observations and photographs, including failures. Different recipes for the same material operation may intentionally produce different effects, such as light or dense frosting. Selected evidence-supported recipes may be shared with ATOMM Materials Lab; Studies retains the complete investigation.

These are overlapping workflows, not required document types. Publish customer work only when authorized.

## Foundational documents

- [Architecture](ARCHITECTURE.md): purpose and system design.
- [Definitions](DEFINITIONS.md): terminology and conventions.
- [Change plan](CHANGEPLAN.md): incremental implementation and acceptance criteria.
- [LLM collaboration guide](PROMPTS.md): authoritative collaboration instructions.

For a new LLM session:

> Inspect current HEAD of https://github.com/lowkeylabs/studies. Read PROMPTS.md, ARCHITECTURE.md, DEFINITIONS.md, CHANGEPLAN.md and README.md. Follow the collaboration guide, inspect relevant sources and identify the next useful step. Report assumptions, limitations and verification status.

The build does not require an LLM. Human contributors review decisions and evidence.

## Getting started

Use WSL, preferably the Linux filesystem:

```bash
mkdir -p ~/projects
cd ~/projects
git clone git@github.com:lowkeylabs/studies.git
cd studies
make pre-check
make setup
make verify
```

SSH access is assumed; HTTPS is an alternative. Initial rendering uses Quarto 1.11.9. The Python package uses Python 3.14, uv, Click, ruamel.yaml, pytest, pytest-cov, Ruff and Pyright. The distribution is `lowkey-studies`, the Python namespace is `lowkey_studies`, and the installed CLI is `lks`.

## Repository layout

```text
local-projects/                 # optional fabrication workspace; Git-ignored
src/lowkey_studies/             # Python maintenance tools
src/lowkey_xs/                  # Read-only extraction and comparison
tests/assets/                   # Native regression fixtures
tests/                          # automated tests
studies/                        # repository/publication collection
  diode-cork-coasters/
    Baird-calavera.xs
  investigation-uv-laser/
    index.qmd
    roadmap.yml
  sample-created_by/
    created_by.xs
  sample-provenance/
    Provenance.xs
docs/                           # generated website
```

A fresh clone does not contain the optional local workspace. The UV investigation is valid without XS. The planned maintenance tools will support a selected working study root outside the repository, retaining repository-relative defaults. For example, `/mnt/l/local-projects` and `/mnt/l/studies` may be shared studio workspaces; the repository remains the software and publication environment. External-root configuration is not yet implemented.

## Current commands

| Command | Purpose |
| --- | --- |
| `make pre-check` | Report installed tool versions |
| `make setup` | Synchronize the locked Python environment |
| `make test` | Run automated tests |
| `make verify` | Run tests, lint, format check and type checking without formatting files |
| `make check` | Run tests, lint, formatting, type checking and coverage; may modify formatting |
| `make coverage` | Run tests with coverage |
| `make lint` / `make format-check` / `make typecheck` | Individual checks |
| `make format` | Format Python source and tests |
| `make import-projects` | Explicitly import selected XS projects |
| `make init-studies` | Create missing study documents |
| `make inspect-project SOURCE=path LEVEL=summary FORMAT=text` | Read-only XS inspection; levels summary/detail/raw, formats text/json |
| `make preview` | Start local Quarto preview (Ctrl+C to stop) |
| `make render` | Render to `docs/` |

Local rendering and committed HTML were verified previously; interactive and live Pages checks remain open. Review generated changes before committing. Intended publication is `main:/docs`; verify actual settings before deployment.

## Everyday workflows

### A. Fabricate independently and document selected projects

Maintain general fabrication projects in XTS without requiring study documentation. When a project warrants documentation, create a study and copy or move relevant XS files into it, or reference external files without relocating them. Colocated XS files are authoritative for the study; external references may change independently.

For the current repository-based import convenience, place XS files authorized for public access into the optional `local-projects/` workspace, then explicitly run:

```bash
make import-projects
```

Alternatively, select a directory or individual XS file:

```bash
make import-projects SOURCE=/path/to/projects
make import-projects SOURCE="/path/to/Project Name.xs"
uv run --locked lks import-projects --source /path/to/projects
uv run --locked lks --help
```

Import recognizes exact byte matches anywhere in immediate study folders, creates folders for genuinely new sources, and reports changed versions, ambiguous identities and collisions without overwriting. It preserves original native filenames and does not create QMD. An absent default intake is a successful no-op; an invalid explicit source is an error. The CLI exits nonzero for unresolved conflicts or operational errors; eligible files may already have been imported when a conflict is reported. See DEFINITIONS.md for matching and naming rules.

You may also manually copy selected files into study folders. Initialize missing study documents explicitly:

```bash
make init-studies
# Equivalent: uv run --locked lks init-studies
```

Initialization creates missing QMD only, with an editable title and no inferred experimental metadata. Existing documents remain unchanged. The planned `make sync-metadata` derives YAML metadata from all XS files in each study. A future `make sync` combines initialization and metadata synchronization only; ingestion remains explicit.

### B. Elaborate existing studies

Edit `index.qmd` directly. Add processes, procedures, observations, images of drafts/final artifacts, measurements, references or additional native projects as appropriate. Run the planned `make sync-metadata` after source changes once implemented. No prescribed sections or lifecycle. Keep evidence tied to the configuration that produced it.

### C. Begin investigations or capture notes and ideas

```bash
mkdir studies/note-crystal_focusing
make init-studies
```

Edit the newly initialized `index.qmd`. No XS required. Create experimental XS files directly in the study when appropriate. Folder names are independent of content; use descriptive names and relative links. Renaming may require updating incoming links.

### D. Publish

Review and explicitly select studies and resources for public access. If the working collection is external, manually transfer approved resources to repository `studies/`; do not automatically copy referenced external projects. Ensure the published study does not depend on private paths.

```bash
make render
```

The planned `make sync-metadata` and `make validate` will precede rendering when implemented. Review drift and Git diffs before publishing. Rendering stays separate from source modification. Detailed generated summaries and thematic views will follow native Quarto listings.

## Authoring and safety

Keep authored metadata and narrative separate from the proposed software-owned `fabrication` YAML section. Do not duplicate settings unnecessarily. Native XS records saved configuration, not proof of manufacture. Preserve failures and uncertainty, and distinguish external references from local evidence. Optional simplified roadmaps express research intentions; the existing detailed UV roadmap remains preserved pending migration.

Check material compatibility, extraction, optical safeguards, fire precautions and supervision before fabrication. Educational activities need appropriate institutional approval. Do not commit private customer information, embedded notes, proprietary designs, student information or unauthorized third-party assets. A public repository is public even if a file is excluded from the website. Private projects and studies remain outside the public repository, for example on shared storage or in My Space or OneDrive. The optional local workspace is ignored by Git; publication exclusion must also be verified. Native-file download policy remains open.

## Licensing

Licensing for software, educational resources and creative work remains undecided; public access does not grant reuse permission.
