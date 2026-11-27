# lowkeylabs Studies

An open studio laboratory for material and process studies, exploring digital fabrication, artistic practice and education.

The project preserves research intentions, laboratory observations, experimental evidence, creative work and learning resources in an extensible collection. Its initial research program investigates UV laser processing using the xTool X1.

Website: https://lowkeylabs.com/studies/

Repository: https://github.com/lowkeylabs/studies

## Project documents

- [Architecture](ARCHITECTURE.md): purpose, principles and system design.
- [Definitions](DEFINITIONS.md): vocabulary and initial authoring conventions.
- [Change plan](CHANGEPLAN.md): incremental implementation and acceptance criteria.
- [LLM collaboration guide](PROMPTS.md): authoritative collaboration instructions and reusable prompts for development, research, documentation, artistic inquiry and education.

## Working with LLMs

Human–LLM collaboration is integral to the project. The five foundational documents preserve shared context across sessions, models and contributors.

Read PROMPTS.md together with the other foundational documents before beginning LLM-assisted work. Use the current repository revision rather than relying on conversation history.

A starting prompt for a new session:

> Inspect the current HEAD of https://github.com/lowkeylabs/studies. Read PROMPTS.md, ARCHITECTURE.md, DEFINITIONS.md, CHANGEPLAN.md and README.md. Follow the collaboration guide, inspect relevant sources, and identify the next useful step for the requested task. Report access limitations, assumptions and verification status.

Review proposed changes and research interpretations before accepting them. Preserve actual evidence and distinguish it from LLM suggestions.

The build and publication workflow does not require an LLM.

## Getting started

Development takes place in a WSL shell, preferably in the Linux filesystem. Clone the repository if not already cloned:

```bash
mkdir -p ~/projects
cd ~/projects
git clone git@github.com:lowkeylabs/studies.git
cd studies
```

Check the development environment:

```bash
git status
python3 --version
uv --version
quarto --version
```

The initial Quarto target is 1.11.9. Record actual tool versions when establishing the build. SSH access to GitHub is assumed; HTTPS cloning is an alternative.

## Current implementation stage

Phase 1 is complete. The Phase 2 scaffold and local rendering are verified; live and interactive checks remain open. Phase 3 introduces the UV research roadmap. The Python package and generated roadmap views remain subsequent work.

## Local website workflow

```bash
make check
make preview
make render
```

`make check` reports tool versions. `make preview` starts a local preview; stop it with Ctrl+C. `make render` renders into `docs/` and creates `docs/.nojekyll`. Review generated changes before committing. The maintainer reported a successful local build; committed HTML confirms Quarto 1.11.9.

The intended publication workflow is GitHub Pages from `main:/docs`, followed later by automated deployment. Verify Pages settings and rendering before publishing. Do not push generated output until publication is intended.

## Authoring direction

The `studies/` collection contains one directory per coherent knowledge document, with `index.qmd` and optional supporting assets. Larger investigations may include `roadmap.yml`. Metadata associates documents with technologies, materials, techniques and roadmap items. Quarto listings and future Python-generated views organize the same source collection.

Record actual results, including failures and uncertainty. External references are not evidence of local reproducibility. Do not commit private customer information, sensitive records or third-party content without authorization. Public repository drafts are public source files.

## Licensing

Licensing for software, educational resources and creative work has not yet been established. Public access does not by itself grant reuse permission. Resolve licensing before inviting external contributions or distributing reusable resources under an open license.
