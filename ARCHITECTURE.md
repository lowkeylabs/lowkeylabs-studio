# Architecture

## Purpose and site boundary

lowkeylabs Studio is an open studio laboratory for digital fabrication, materials research, artistic practice and education in Richmond, Virginia. It materializes and memorializes inquiry: turning questions into physical artifacts and preserving processes, observations, evidence and discoveries. It serves artists, makers, collaborators, researchers, students and educators, including supervised secondary and university learning.

The Studio website is https://studio.lowkeylabs.com/ and its repository is https://github.com/lowkeylabs/lowkeylabs-studio. The separate LLC website at https://lowkeylabs.com/ serves commercial audiences, products, services and transactions. The Studio is an initiative of lowkeylabs LLC, not a separate legal entity. Neither website depends on the other's build or publishing platform. Use explicit cross-domain links identifying the destination; do not integrate commerce into the Studio.

Fabrication (products and customer realizations), research (material operations and recipes), and art and design (intentional effects) reinforce one another. Education and knowledge sharing draw on all three. The public Studio must explain what can be done, show what is being done, and document what is being learned.

## Principles

- Inquiry first: software supports studio work rather than prescribing it.
- Progressive elaboration: capture a brief note or import a project now; elaborate it when useful.
- Study independence: directory names do not constrain content, titles or native filenames.
- Single authoritative source for each fact: study-owned native files establish saved configurations; authored narrative owns observations and interpretation. Synchronized metadata is a derived copy. External projects remain independently managed.
- Preserve evidence, including failures, uncertainty and changed hypotheses.
- Human-directed collaboration: decisions and publication remain human responsibilities.
- Multiple perspectives: material, technology, operation, context and educational purpose are views, not storage hierarchies.
- Open formats, deterministic processing, incremental automation and extensibility. No runtime database, service or LLM is required.

## Governance

ARCHITECTURE.md governs design; DEFINITIONS.md governs terminology and conventions; CHANGEPLAN.md governs implementation and acceptance; PROMPTS.md governs collaboration; README.md governs practical use. Read all five at current HEAD before repository work. Earlier conversations are not authoritative substitutes. LLM proposals are not evidence.

## Website architecture and identity

Quarto is the sole website presentation and rendering system. Use native QMD, YAML, navigation, listings, search, RSS and Bootstrap themes with custom SCSS/CSS. Python may prepare data at build time but remains independent of Quarto. Avoid a second CMS, frontend framework, runtime API or database. Render locally to `docs/`; intended GitHub Pages source is `main:/docs`, subject to verification. Preserve the custom domain CNAME through rendering; verify its source and generated location before changing deployment. Correct canonical URLs, sitemap, feeds and repository references. Review legacy Studio `/studies/`, `/notebook.html` and `/notebook.xml` URLs and redirects separately; older LLC-hosted URLs require coordination with the LLC site owner.

The visual identity must clearly distinguish Studio from LLC: lowercase lowkeylabs with the terse STUDIO navbar brand linking home (no duplicate Home item), explicit LLC Site link, distinct background, navigation, typography and accents. Initial design direction is Dark Workshop: charcoal (#151d24), slate surfaces (#24313a), warm brass (#d6a76b), light text (#edf0eb), muted blue-gray (#91a7a6). These are proposed starting tokens, not immutable brand standards. Validate contrast, keyboard focus, mobile navigation, search, code blocks, tables, listings and long-form reading. Use actual studio photographs with descriptive alternatives; do not present stock images as studio evidence. Prefer a coherent theme; light reading surfaces or alternate modes may be evaluated later.

### Public information architecture

- Home: studio purpose, representative work, routes to capabilities and notebook.
- Capabilities: intention- and effect-first introduction at `capabilities/index.qmd`, with Effects, Processes, Materials and Equipment supporting pages. Use native section navigation and thematic listings.
- Projects: curated visual examples of creative and fabrication work, linked to underlying studies when available.
- Notebook: shared knowledge collection at `notebook/`, with chronological, searchable/filterable landing page `notebook/index.qmd`, including profiles, references and unsuccessful results.
- Research: sustained investigations and roadmaps linked to independent studies.
- About: philosophy, location, collaboration expectations and explicit link to LLC. Do not imply public walk-in access, equipment rental or unsupervised use.

Learning and reference views may emerge from actual content. Notebook profiles own stable equipment, material, process and effect descriptions; separate entries own experimental evidence. Capabilities pages own curated contextual guidance and discovery, not duplicate profiles. Projects and research views link to studies rather than duplicate their narrative. Native listings are preferred; curated links are acceptable until metadata supports reliable filtering. No mandatory new study types or registries. Exclude technical fixtures from visitor-facing curated views without deleting regression evidence; exclusion from rendering is not privacy.

Distinguish installed equipment, tested processes and exploratory possibilities. Initial equipment scope includes xTool X1 (55 W CO2, 20 W diode, 60 W MOPA, 5 W UV), M2 (20 W diode, 3 W IR, inkjet print head), Prusa XL five-toolhead printer, airbrush station, photobooth, imaging, filtration and computational design. Verify inventory and specifications before publication. Material descriptions must not imply universal compatibility. Collaboration is human-directed and subject to material, safety, scheduling, intellectual property and publication agreements.

## Repository architecture

```mermaid
flowchart TD
 A[xTool Studio] --> B[Independent fabrication workspace]
 B --> C[Explicit import or manual copy/move]
 C --> D[Working studies: independent folders]
 B -. Optional references .-> D
 E[Manual authoring] --> D
 D --> F[Initialize missing QMD]
 F --> G[Synchronize derived YAML]
 G --> D
 D --> H[Read-only validation and generation]
 H --> P[Explicitly selected publication collection]
 P --> I[Quarto render]
 J[Authored studio pages and theme] --> I
 I --> K[docs: static website]
 K --> L[GitHub Pages]
```

`local-projects/` is a conventional optional fabrication workspace, not a mandatory intake queue. It may reside within the repository (Git-ignored), elsewhere locally or on shared storage. Intake is explicitly selected. Maintenance selects one study root, defaulting to `notebook/`; external roots are planned. Working studies may be private. Repository `notebook/` contains only resources authorized for public access and may coincide with the working collection. Transfer to publication is explicit and initially manual. A fresh clone must not require external storage. Public Git history is public regardless of Quarto exclusions.

### Notebook entry folders

A Notebook entry is an independently named directory immediately under the selected collection root, with `index.qmd` and zero or more supporting resources. An uninitialized folder may temporarily lack QMD. Resources may include XS, SVG, PNG, 3MF, photographs, videos, CSV measurements, references and optional roadmaps. Use local relative links. No mandatory sections, types, asset hierarchy or lifecycle. An entry may document an equipment or station profile, material, effect, process, customer project, method, artistic work, investigation, tutorial or informal idea. Multiple projects may coexist. Colocated XS files establish authoritative saved configurations; preserve historical observations. External XS references are optional context, independently managed, and do not contribute automatically to derived metadata. Copy or move a project into a study when its configuration should become study-owned. Renames may require incoming link and URL repair. Descriptive context-subject names are useful but not required. Artifact Builder identifiers may be shared; systems remain independent.

Start with one profile per meaningful machine or station; describe component tools within it. Separate tool investigations only when warranted. Use local photographs and native categories; no mandatory taxonomy. The Notebook landing page is not an entry.

The repository root migration is implemented in Quarto at the reviewed HEAD; Python import and initialization still hardcode the former root. Correct those paths and regression tests before using maintenance commands. Retain package and CLI names.

## Maintenance workflows

### Import projects

On explicit import, discover XS files in `local-projects/` or an explicitly supplied file or directory, ignoring unrelated files and Windows download metadata. Report absent default intake without creating it; report invalid explicit source. Never implicitly scan private workspaces. Determine whether sources are represented anywhere in the collection, independent of folder names. Identical content establishes an existing copy; embedded IDs and filenames are clues only. IDs may change on ordinary saves; absence of matching ID does not establish unrelatedness. Report ambiguity. Current matching is subject to Phase 9 review. For genuinely new sources create safely normalized stem folders and copy original files unchanged. Never silently overwrite, delete or relocate curated files. Report collisions and changed sources. Import does not initialize QMD; one folder per new source is an initialization convention only.

### Initialize studies

Create minimal `index.qmd` only where absent, including zero-native-file folders. Supply editable title and ordinary Quarto metadata; do not invent observations or experimental dates. Existing documents remain unchanged.

### Synchronize metadata

Discover zero or more study-owned XS files per study. Do not follow external references. Extract and normalize using shared code. Reconcile designated software-owned YAML, provisionally `fabrication`, with per-file facts and appropriate aggregates. Preserve authored fields, comments where feasible and narrative bytes. Remove stale entries only after successful discovery/extraction; never erase valid metadata on failure. Report errors and avoid misleading partial updates. Deterministic ordering and serialization make unchanged reruns no-ops. Report changes before replacement; provide read-only check mode. Never modify native sources.

### Validate, generate and render

Validation is read-only: source references, metadata consistency, collisions, extraction errors and drift. Generation creates reproducible summaries, cover derivatives and catalogs without overwriting authored resources. Quarto renders the curated collection; rendering does not import or rewrite QMD. Composite maintenance may initialize and synchronize; ingestion remains explicit. Routine validation and rendering must not scan or require private fabrication workspaces. Optional external-reference checks may report unavailable resources without treating them as study-owned failures. Verify publication exclusions, links and assets; review diffs before committing.

## Native fabrication extraction

`lowkey_xs` owns read-only extraction, parameter semantics and within-canvas comparison. `lowkey_studies` owns presentation support and maintenance. Unknowns remain unknown. XS is a portable saved configuration, not proof of execution. Characterize actual archive versions and optional fields before formalizing schemas. Preserve project identity, name, description, notes, reminder flags, cover, equipment, canvases, layers, groups, artwork relationships and effective processing settings where supported. My Space tags may not be portable.

Resolve active device/mode, current artwork IDs, visibility/exclusions, profile bindings and overrides before reporting effective operations. Ignore obsolete bindings for current configurations; preserve diagnostics. Layers may contain multiple technologies; groups may express manufacturing relationships such as sticker source and cutting geometry. Distinguish technology, operation and workflow. One material per XS is a convention, not a guarantee. Unknown codes, units and settings remain unknown. Never infer Cartesian material/technology combinations. Extract comprehensively, present selectively. Preserve M2, X1 and mixed-technology regression fixtures.

Material operations preserve actual material–technology–operation associations. Distinguish configured from physical material, intended from observed effect, and saved settings from evidence-supported recipes. Product and customer studies combine native files, photographs and narrative; reusable product links optional. Material/effect investigations may span projects. ATOMM Materials Lab is an optional destination for selected recipes, not authoritative evidence; no submission integration implied.

## Metadata ownership and drift

Authored title, description, date, categories, material assertions, narrative and observations remain human-owned. Extractable facts belong to native files; synchronized YAML is a cache. Validate comparable assertions; unknown is not contradiction. Preserve authored metadata for zero-file notes. Distinguish optional external-to-study comparisons, study-to-YAML drift and changes affecting evidence applicability. Independently managed external projects need not remain synchronized. SHA-256 detects byte changes; normalized semantic comparisons may identify meaningful changes independent of ZIP timestamps or obsolete bindings. Exact normalization and reviewed baseline representation deferred. Synchronization must not silently acknowledge evidence review. Retain evidence-linked configurations or revision references.

## Research, art, education and safety

Roadmaps express intentions, not completion. Prefer lightweight `roadmap.yaml` with title and desired technologies/materials; preserve detailed UV `roadmap.yml` until explicit migration. Derive coverage from actual associations; distinguish references, attempts, outcomes and repeatability. Missing documentation is not incompatibility. No placeholder per topic.

Research is iterative: questions, references, experiments, observations, interpretation, consolidation and communication. External resources are hypotheses or inspiration, not locally validated recipes. Link and attribute sources. Record physical composition, form, preparation, equipment, focus, settings, evaluation and uncertainty. Characterize processing envelopes and repeatability.

Artistic inquiry includes line, tone, color, texture, form, light, typography, pattern, composition, scale and permanence. Educational resources distinguish general principles, technology-specific concepts and machine-specific procedures; adapt to audience and prerequisites. Require material compatibility, optical safeguards, extraction, fire precautions and appropriate supervision/institutional approval. Exploratory settings are not validated procedures. Support multiple authors; distinguish intellectual authorship from Git commits. Do not expose customer or collaborator designs, embedded notes, private photos, credentials or student information without authorization. Licensing remains undecided.

## Formats and deferred decisions

QMD for narrative/front matter; YAML for roadmaps and structured knowledge; TOML for tooling; CSV for measurements; XS and other native files for fabrication; SVG, PNG, WebP and 3MF for assets; Git for provenance. WSL, Python/uv, pytest, Ruff and Pyright support development. Quarto 1.11.9 is the initial verified rendering version. Pin versions as needed.

Exact external-root configuration, external-reference syntax, YAML schema, registries, identity matching, semantic fingerprints, reviewed baselines, recursive asset discovery, downloadable native files, redirects, evidence grading, CI, licensing and advanced views remain open until justified. The Huffmyer open laboratory notebook remains a design precedent, not a dependency.
