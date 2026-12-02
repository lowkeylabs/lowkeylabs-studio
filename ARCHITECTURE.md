# Architecture

## Purpose

lowkeylabs Studies is an open studio laboratory for material and process studies, digital fabrication, artistic practice and education. It materializes and memorializes inquiry: turning questions into physical artifacts and preserving processes, observations, evidence and discoveries. It serves makers, artists, researchers, students and educators, including supervised secondary and university learning.

Fabrication (products and customer realizations), research (material operations and recipes), and art and design (intentional effects) reinforce one another. Education and knowledge sharing draw on all three. See the purpose figure and workflows in README.md.

## Principles

- Inquiry first: software supports studio work rather than prescribing it.
- Progressive elaboration: capture a brief note or import a project now; elaborate it when useful.
- Study independence: directory names do not constrain content, titles or native filenames.
- Single authoritative source for each fact: study-owned native files establish saved fabrication configurations for the study; authored narrative owns observations and interpretation. Synchronized metadata is a derived copy. External projects remain independently managed and may change outside the study.
- Preserve evidence, including failures, uncertainty and changed hypotheses.
- Human-directed collaboration: PROMPTS.md governs LLM assistance; decisions and publication remain human responsibilities.
- Multiple perspectives: material, technology, operation, context and educational purpose are views, not storage hierarchies.
- Open formats, deterministic processing, incremental automation and extensibility. No runtime database, service or LLM is required.

## Governance

ARCHITECTURE.md governs design; DEFINITIONS.md governs terminology and conventions; CHANGEPLAN.md governs implementation and acceptance; PROMPTS.md governs collaboration; README.md governs practical use. Read all five at the current revision before repository work. Earlier conversations are not authoritative substitutes. LLM proposals are not evidence.

## Repository architecture

```mermaid
flowchart TD
    A[xTool Studio] --> B[Independent fabrication workspace]
    B --> C[Explicit import or manual copy/move]
    C --> D[Working studies: independent folders]
    D -. Optional references .-> B
    A --> D
    E[Manual authoring] --> D
    D --> F[Initialize missing QMD]
    F --> G[Synchronize derived YAML]
    G --> D
    D --> H[Read-only validation and generation]
    H --> P[Explicitly selected publication collection]
    P --> I[Quarto render]
    I --> J[docs: static website]
    J --> K[GitHub Pages]
```

`local-projects/` is a conventional optional fabrication workspace, not a mandatory intake queue. It may reside within the repository (Git-ignored), elsewhere on a local filesystem, or on shared network storage. Intake is an explicit selection of projects for import. The working study collection may likewise reside outside the repository; maintenance selects one study root, defaulting to repository-relative `studies/`. For example, both workspaces may reside on shared storage accessible to XTS and WSL. Working studies may be private. The repository `studies/` collection contains only resources authorized for public access and may coincide with the working collection. Transfer to a separate publication collection is explicit and initially manual. `docs/` is reproducible publication output. A fresh clone does not require external storage. Public Git history is public regardless of Quarto exclusions.

### Study folders

A study is an independently named directory immediately under `studies/`, with `index.qmd` and zero or more supporting resources. A newly created folder may temporarily lack its QMD until initialization. Resources can include XS, SVG, PNG, 3MF, photographs, videos, CSV measurements, references and optional roadmaps. Use local relative links. No mandatory sections, document types, asset subdirectories or lifecycle states are imposed. A study may document a customer project, method, artistic work, investigation, tutorial or informal idea. Multiple projects may coexist in one study. Colocated XS files establish the authoritative saved fabrication configurations; documentation should align with them while preserving historical observations. External XS references are optional context, not authoritative study sources. They may change independently and do not contribute automatically to derived fabrication metadata. Copy or move a project into a study when its configuration should become study-owned; no mandatory lifecycle stage is imposed. Folder names can change without rewriting intrinsic content; incoming links and published URLs may need repair.

A descriptive context-subject naming convention is useful but not a constraint. Existing names remain valid. A known-context registry may support generated views without duplicating context in QMD. Artifact Builder identifiers may be shared where useful; the systems remain independent.

## Maintenance workflows

### Import projects

On explicit import, discover XS files in `local-projects/` by default or an explicitly supplied source file or directory, ignoring unrelated files and Windows download metadata. Report an absent default source without creating it; report an invalid explicit source clearly. Never implicitly scan private workspaces. Determine whether each source is already represented anywhere in the study collection, independent of folder names. Identical content is evidence of an existing copy. Embedded project IDs and filenames are matching clues only; native IDs may change on ordinary saves. Absence of a matching ID does not establish unrelatedness. Ambiguous matches must be reported. Existing matching behavior is subject to review in Phase 9. For a genuinely new source, create a folder using its filename stem (with safe normalization if needed), and copy the original file unchanged. Never silently overwrite, delete or relocate a curated file. Report collisions and changed sources for reconciliation. Import does not create QMD. One folder per new source is an initialization convention, not a permanent cardinality rule.

### Initialize studies

Discover study folders and create a minimal `index.qmd` only where absent, including folders with no native files. Supply a reasonable editable title and ordinary Quarto metadata; do not invent observations or experimental dates. Existing QMD files are untouched.

### Synchronize metadata

Discover zero, one or more study-owned XS files within each study of the selected root. Do not follow external references for synchronization. Extract and normalize relevant metadata using shared extraction code. Reconcile a clearly designated software-owned YAML section, provisionally `fabrication`, containing per-file information and appropriate study-level aggregates. Preserve authored fields, comments where feasible, and narrative bytes. Remove stale derived entries when sources are removed; do not erase metadata on extraction failure. Report errors and avoid partial misleading updates. Deterministic ordering and serialization make repeated runs against unchanged inputs no-ops. Sync reports changes before replacing derived values; a check mode reports without writing. No native source is modified.

### Validate, generate and render

Validation is read-only. It checks source references, metadata consistency, collisions, extraction errors and drift. Generation creates reproducible summaries, cover derivatives, catalogs and reports without overwriting authored resources. Quarto renders the current curated collection using native listings, search, filtering and RSS where useful. Rendering does not implicitly import or rewrite QMD. A composite maintenance command may run initialization and synchronization in order; ingestion remains a separate explicit action. Routine validation and rendering must not require or scan the fabrication workspace. Explicit external-reference checks may report unavailable resources without treating their absence as a failure of study-owned metadata. Publication must not depend on private external paths. Verify that publication excludes private workspace resources. Review publication changes before committing.

## Native fabrication extraction

`lowkey_xs` owns read-only extraction, parameter semantics and within-canvas comparison. `lowkey_studies` owns presentation and maintenance. Unknown values remain unknown; extraction failures must not erase synchronized metadata.

XS is a portable fabrication document, not proof of execution. Characterize actual archive versions and optional fields before formalizing a schema. Preserve project identity, name, description, notes, reminder flags, cover, equipment, canvases, layers, groups, artwork relationships and effective processing settings where supported. My Space tags may not be portable; do not depend on them without evidence.

Layers organize artwork, not necessarily technology. Groups may express manufacturing relationships such as sticker source artwork and derived cutting geometry. Resolve active device/mode, current artwork IDs, visibility/exclusions, profile bindings and overrides before reporting effective operations. Ignore obsolete bindings when computing current configurations; preserve diagnostic information. Distinguish technology (diode, UV, CO2, MOPA, inkjet), operation (print, cut, engrave) and workflow (print-and-cut). One material per XS is a useful studio convention, not a format guarantee. Unknown material codes, units and settings remain unknown. Never infer a Cartesian product of materials and technologies. Extract comprehensively, present selectively. Native regression fixtures cover M2, X1 and mixed-technology configurations within the supported XS extraction scope.

Material operations preserve actual material–technology–operation associations, not inferred combinations of independent lists. Distinguish configured material from actual physical material, intended effect from observed effect, and saved settings from evidence-supported recipes. Product and customer studies combine native projects, photographs and narrative; links to reusable products are optional. Material and effect investigations may span projects. ATOMM Materials Lab is a potential sharing destination for selected recipes, not the authoritative experimental record. No submission integration or mandatory new schema is implied.

## Metadata ownership and drift

Authored title, description, date, categories, material assertions, narrative and observations remain human-owned. Extractable project metadata belongs to native files; synchronized YAML is a cache, not a second authority. Validate explicit authored assertions when comparable; unknown is not a contradiction. Preserve authored metadata for notes without XS.

Distinguish optional explicitly requested external-to-study comparisons, study-to-YAML metadata drift, and changes that may affect the relationship between evidence and a fabrication configuration. Independently managed external projects need not remain synchronized with study-owned copies. File SHA-256 detects byte changes; normalized semantic comparisons can identify meaningful changes independently of ZIP timestamps or obsolete bindings. Exact normalization and reviewed baseline representation are deferred. Synchronization must not imply experimental review or silently advance a reviewed baseline. Git preserves history but does not replace semantic comparison. Retain evidence-linked configurations or references to their revisions.

## Research and presentation

Roadmaps are optional statements of intended inquiry, not completion records. Prefer a lightweight `roadmap.yaml` with title and desired technologies/materials, expanding only when useful. Existing detailed UV `roadmap.yml` is historical planning to preserve and migrate explicitly. Studies populate the knowledge space independently; derive coverage from actual associations and distinguish references, attempts, outcomes and repeatability. Missing documentation is not incompatibility. Do not infer all technology/material combinations from independent lists.

Initial views are Home, Studio Notebook and Research; later material, technology, operation, context, learning, reference and gallery views reuse the same collection. The Huffmyer open laboratory notebook is a design precedent, not a dependency. Python handles discovery, extraction, normalization, validation and generation at build time; Quarto handles presentation. Keep Python independent of Quarto. Static publication remains https://lowkeylabs.com/studies/ from https://github.com/lowkeylabs/studies, with local rendering to `docs/` and intended Pages source `main:/docs` subject to verification.

## Research, art, education and safety

Research is iterative: questions, references, experiments, observations, interpretation, consolidation and communication. External resources (xTool Academy, Materials Lab, publications, videos, artist portfolios) are starting hypotheses or inspiration, not locally validated recipes. Link and attribute sources. Record actual material composition, form, preparation, equipment, focus, settings, evaluation, uncertainty and outcomes as appropriate. Characterize processing envelopes and repeatability rather than assuming isolated settings transfer.

Artistic inquiry includes line, tone, color, texture, form, light, typography, pattern, composition, scale and permanence. Educational resources distinguish general principles, technology-specific concepts and machine-specific procedures; adapt to audience and prerequisites. Provide accessible captions and alternatives. Require material compatibility, optical safeguards, extraction, fire precautions and appropriate supervision/institutional approval. Exploratory settings are not automatically safe student procedures.

Support multiple authors; distinguish intellectual authorship from Git commits. Do not expose customer designs, embedded notes, private photos, credentials or student information without authorization. Licensing remains undecided.

## Formats and tooling

QMD for narrative and front matter; YAML for roadmaps and structured knowledge; TOML for tooling; CSV for measurements; XS and other native files for fabrication; SVG, PNG, WebP and 3MF for assets; Git for provenance. WSL, Python/uv, pytest, Ruff and Pyright support incremental development. Quarto 1.11.9 is the initial verified rendering version. Pin versions when needed.

## Deferred decisions

Exact study-root configuration and external-reference syntax, YAML schema, context/material registries, identity matching beyond initial cases, semantic fingerprint and review mechanism, recursive asset discovery, publication of downloadable native files, redirects, evidence grading, CI, licensing and advanced views remain open until justified by actual use.
