# lowkeylabs Studies

An open studio laboratory for material and process studies, exploring digital fabrication, artistic practice and education. We materialize and memorialize inquiry through native fabrication projects, narratives, procedures, observations, photographs and learning resources.

Website: https://lowkeylabs.com/studies/  
Repository: https://github.com/lowkeylabs/studies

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
git status
make check
```

SSH access is assumed; HTTPS is an alternative. Initial rendering uses Quarto 1.11.9. Python and uv are available per maintainer; package/test infrastructure is planned.

## Repository layout

```text
local-projects/                 # optional local workspace; Git-ignored
studies/                        # curated collection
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

This is the curated layout at `833cd735f48b61d293f21e7d2fedaca9e2f32c84`, with the optional local workspace shown for context. A fresh clone does not contain that workspace. Three study folders still need QMD initialization. The UV investigation is valid without XS.

## Current commands

```bash
make check
make preview
make render
```

`check` reports tool versions; `preview` starts local Quarto preview (Ctrl+C to stop); `render` renders to `docs/` and creates `docs/.nojekyll`. Local rendering and committed HTML were verified previously; interactive and live Pages checks remain open. Review generated changes before committing. Intended publication is `main:/docs`; verify actual settings before deployment.

## Planned everyday workflows

The following targets are proposed, **not implemented at the baseline**.

### A. Add fabrication projects

Place XS files authorized for public access into the optional `local-projects/` workspace, then explicitly run:

```bash
make import-projects
make init-studies
make sync-metadata
```

Alternatively, use the proposed `make import-projects SOURCE=/path/to/projects` interface or manually copy selected files into study folders. A future `make sync` combines initialization and metadata synchronization only; ingestion remains explicit. Import recognizes existing copies even in renamed folders, creates folders for new sources and reports conflicts rather than overwriting. Initialization creates missing QMD only. Sync derives YAML metadata from all XS files in each study.

### B. Elaborate existing studies

Edit `index.qmd` directly. Add processes, procedures, observations, images of drafts/final artifacts, measurements, references or additional native projects as appropriate. Run `make sync-metadata` after source changes. No prescribed sections or lifecycle. Keep evidence tied to the configuration that produced it.

### C. Capture notes and ideas

```bash
mkdir studies/note-crystal_focusing
make init-studies
```

Edit the new QMD. No XS required. Folder names are independent of content; use descriptive names and relative links. Renaming may require updating incoming links.

### D. Publish

```bash
make sync-metadata
make validate
make render
```

The first two targets are planned. Review drift and Git diffs before publishing. Rendering stays separate from source modification. A future `make test` runs automated tests. Detailed generated summaries and thematic views will follow native Quarto listings.

## Authoring and safety

Keep authored metadata and narrative separate from the proposed software-owned `fabrication` YAML section. Do not duplicate settings unnecessarily. Native XS records saved configuration, not proof of manufacture. Preserve failures and uncertainty, and distinguish external references from local evidence. Optional simplified roadmaps express research intentions; the existing detailed UV roadmap remains preserved pending migration.

Check material compatibility, extraction, optical safeguards, fire precautions and supervision before fabrication. Educational activities need appropriate institutional approval. Do not commit private customer information, embedded notes, proprietary designs, student information or unauthorized third-party assets. A public repository is public even if a file is excluded from the website. Private projects remain outside the curated collection, for example in My Space or OneDrive. The optional local workspace is ignored by Git; publication exclusion must also be verified. Native-file download policy remains open.

## Current stage and licensing

Completed Phases 1–4 have been removed from the active CHANGEPLAN by the maintainer; historical records remain in Git. Phase 5 begins with the Python development foundation. Python maintenance scripts are future work. Licensing for software, educational resources and creative work remains undecided; public access does not grant reuse permission.
