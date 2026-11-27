# Architecture

## Purpose

lowkeylabs Studies is an open studio laboratory exploring digital fabrication, materials, artistic practice and education. It materializes and memorializes laboratory inquiry: turning questions into physical experiments and preserving the observations, methods, artifacts and discoveries that result.

The framework supports defining larger studies, documenting progress, identifying gaps and deciding next steps. It serves makers, artists, researchers, students and educators, including supervised secondary and university learning.

## Principles

- **Human–LLM collaboration:** preserve project context and collaboration practices in version-controlled foundational documents, with `PROMPTS.md` as the authoritative collaboration guide. Human contributors retain responsibility for decisions, evidence and publication.
- **Inquiry first:** documentation and software support laboratory work, not the reverse.
- **Progressive elaboration:** capture informal notes quickly; develop them into investigations, experiments, recipes and learning resources when useful.
- **Single source of truth:** authored documents, roadmaps and supporting assets are authoritative; generated views are disposable.
- **Preserve evidence:** retain unsuccessful and inconclusive results, changed hypotheses, limitations and provenance. A planned process is not a demonstrated capability.
- **Multiple perspectives:** technology, material, technique, artistic concept, author and educational purpose are classification dimensions, not storage hierarchies.
- **Open formats:** preserve knowledge independently of the presentation system.
- **Incremental automation:** prefer native Quarto features; introduce Python when it provides demonstrable value.
- **Extensibility:** adding technologies, materials or contributors must not require reorganizing existing documents.

## Project governance and LLM collaboration

The foundational documents establish durable project context for human and LLM contributors:

- [ARCHITECTURE.md](ARCHITECTURE.md) governs system design.
- [DEFINITIONS.md](DEFINITIONS.md) governs terminology and conventions.
- [CHANGEPLAN.md](CHANGEPLAN.md) governs implementation sequencing.
- [PROMPTS.md](PROMPTS.md) governs LLM collaboration.
- [README.md](README.md) governs practical repository use.

Human–LLM collaboration is integral to the project, supporting software development, research planning, laboratory documentation, experimental analysis, artistic inquiry and education.

LLM-assisted work begins by reading the foundational documents at the current repository revision and inspecting relevant sources. Collaboration must not depend on a particular model, provider or conversation history.

LLM suggestions are proposals until reviewed. Generated interpretations are not experimental evidence. Conflicts with established decisions must be surfaced and resolved explicitly.

PROMPTS.md is the authoritative source of project-specific LLM collaboration instructions. Other foundational documents reference it rather than duplicate its instructions.

LLMs are collaborators in the development and use of the framework, not required runtime components. Validation, generation and publication remain reproducible without LLM access.

## Architecture

```mermaid
flowchart TD
    A[Authored studies and assets] --> C[Python knowledge processing]
    B[YAML roadmaps] --> C
    A --> D[Quarto native listings]
    C --> E[Generated thematic pages and reports]
    D --> F[Quarto website]
    E --> F
    A --> F
    F --> G[GitHub Pages]
```

### Knowledge preservation

One logical collection, initially a flat `studies/` directory, contains independently authored documents. Each document occupies a stable, descriptive directory with `index.qmd` and optional local assets. A document represents a coherent unit of knowledge, not necessarily the smallest possible observation. Related notes or experiments may remain sections until independent publication is useful.

Roadmaps are optional YAML artifacts belonging to larger investigations or modules. They express research intentions, objectives, planned topics, dependencies and priorities. They may reference other roadmaps without imposing a physical hierarchy. Documents link to roadmap items through metadata. Multiple documents can address one item and vice versa.

Shared assets are reserved for genuinely reusable resources. Photographs, test patterns, models and measurements specific to a document belong with that document. Large originals may remain in a separate archive; published derivatives should be optimized and traceable to originals.

### Knowledge processing

Python will discover documents, parse metadata and roadmaps, validate relationships, construct indexes and generate thematic pages. Later capabilities may include experimental analysis, coverage reports and authoring assistance. The internal knowledge model should not depend on Quarto.

Generated content must not overwrite authored documents. Generated files contain no independently maintained research information and must be reproducible from source and configuration. Scientific interpretation remains authored; automated coverage is not proof of success or completion.

### Presentation and publication

Quarto provides rendering, search, navigation, native listings, filtering and RSS where appropriate. The Huffmyer open laboratory notebook is a design precedent, not a dependency or source of copied content.

Initial views: Home, Studio Notebook and Research. Later views: Materials, Technologies, Learning, References and Gallery. The notebook is chronological; thematic views organize the same collection by subject. Python-generated pages complement rather than replace native listings.

The public site is static, at https://lowkeylabs.com/studies/, with source at https://github.com/lowkeylabs/studies. Initial deployment uses local rendering into `docs/` and GitHub Pages from `main:/docs`, subject to verification. Automated deployment may replace this later. No runtime server or database is required.

## Research workflow

Define a study and roadmap; capture references and observations; investigate; record methods, parameters and outcomes; reflect; consolidate reliable knowledge; communicate through tutorials and creative works; refine the roadmap. These activities are iterative, not mandatory sequential gates.

External resources (xTool Academy, Materials Lab, YouTube, Instagram, publications and artist portfolios) are integral to research. Manufacturer settings and demonstrations are starting points, not independently validated local recipes. Record source, context, relevance and limitations; link to original material rather than copying it without permission.

Distinguish material composition from form, technology from machine configuration, and experimental outcome from workflow status. Document material identity, equipment, preparation, focus, settings, safety, evaluation and uncertainty as relevant. Processing envelopes and repeatability are more useful than isolated settings alone. Distinguish repeatability, reproducibility and transferability as defined in DEFINITIONS.md.

## Education, safety and collaboration

Learning resources should distinguish general principles, technology-specific principles and machine-specific procedures. Activities require appropriate material identification, equipment safeguards, extraction and supervision. Exploratory procedures are not automatically suitable for students. Provide accessible text alternatives and avoid relying on color alone.

Support multiple authors through metadata and Git collaboration. Intellectual authorship is distinct from commit authorship. Public repositories are not private notebooks: drafts, customer information, proprietary designs and identifiable student information must not be committed without appropriate authorization. Licensing and contribution policies require explicit decisions before broad reuse or outside contributions.

## Formats and tooling

| Format/tool | Responsibility |
|---|---|
| QMD | Authored knowledge and narrative |
| YAML | Metadata, roadmaps and knowledge relationships |
| TOML | Python and development-tool configuration |
| CSV | Tabular experimental measurements |
| SVG, PNG, WebP, 3MF | Artwork, images and fabrication assets |
| Git | History and provenance |
| Python | Validation, synthesis and generation |
| Quarto | Presentation and publication |

Development uses WSL, Quarto 1.11.9 initially, Python and uv. Introduce pytest, Ruff and Pyright with the Python package. Record actual versions and pin build dependencies when needed.

## Initial research program

The UV laser investigation is the reference implementation. It spans fourteen modules and 162 proposed topics, from calibration and material studies through subsurface engraving, relief, tooling and micromachining. These are exploratory intentions, not claims of machine support. Begin with actual xTool X1 UV observations and expand to CO2, diode, MOPA and cross-technology studies later.

## Deferred decisions

Formal schemas, controlled vocabularies, author and sample registries, evidence grading, advanced search, automated reference ingestion, licensing and CI deployment will be introduced or resolved when justified. No fixed research schedule is imposed.
