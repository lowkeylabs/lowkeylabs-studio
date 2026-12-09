# Definitions

## Collection and authoring

**Studio:** lowkeylabs Studio, an initiative of lowkeylabs LLC, for fabrication, research, art and education. The Studio website and commercial LLC website are independent.

**Notebook:** the evolving collection of independent entries and its public Quarto catalog at `notebook/index.qmd`.

**Notebook entry:** A regular `index.qmd` at any depth below `notebook/` and its optional colocated resources. The root landing page and templates are excluded; symbolic links are not followed.

**Group:** an optional organizational folder, for example: `notes` (default capture), `equipment` (infrastructure), `examples` (external work), `fabrications` (local work), or `studies` (inquiry). Not a schema, lifecycle or evidence status.

**Capture:** create a minimal entry in notes, without requiring assets or classification.

**Curation:** explicitly move a complete entry folder, preserving authored content and local assets. Review collisions, URLs, inbound links and inherited presentation.

**Canonical entry selection:** exact Notebook-relative entry directory, not a display ID. **Relocation plan:** validated source and destination paths, not a content snapshot. **Relocation impact:** advisory report of conventional URL changes, potential references and external ancestor metadata paths. **Relocation application:** explicit revalidation and native whole-directory rename.

**Numeric entry selector:** one-based ID, comma-separated list or inclusive range resolved against the last saved CLI entry listing. Not persistent identity.

**Listing cache:** repository-local ordered snapshot of canonical entry paths; distinct from a native Quarto listing and from category inventory.

**Batch relocation plan:** validated common destination parent, ordered moves, skipped entries and required new directories. **Batch application result:** completed moves, skipped entries and created directories; failures also identify pending moves. No transactional rollback.

**Category:** authored semantic metadata independent of group location.

**Category inventory:** case-insensitive counts of distinct entries. **Category transformation:** explicit rename, merge, removal or capitalization normalization. **Category preview:** proposed document bytes and potential reference hints, without writes. **Application:** explicitly authorized writes after checking paths and original bytes.

**Creation template:** `notebook/notes/_index.qmd`, copied once by LKS; top-level `prompt` and `[prompt]` markers resolve before writing. Distinct from a presentation template.

**Study:** deliberate inquiry; also a historical generic software term for Notebook entries. Retain existing package and CLI identifiers.

**Profile:** reference entry describing equipment, station, material, process or effect.

**Narrative document:** ordinary QMD front matter and Markdown body.

**Structured document:** YAML data optionally presented by a shared QMD include.

**Hybrid document:** structured YAML and locally authored Markdown, optionally including a template.

**Presentation template:** optional group-local `_template.qmd` included during Quarto rendering; may contain Markdown, native shortcodes and tested Python cells emitting Markdown. May be expanded into an entry for customization.

**Group configuration:** optional `_metadata.yml` providing inherited Quarto configuration. Not a content registry.

**Listing:** native Quarto view of selected entries. EJS can format listings; CSS/SCSS controls visual styling.

**Supporting resource:** local native project, artwork, model, image, video, measurement, roadmap or reference. No mandatory asset hierarchy.

**Resource acquisition:** explicit additive association with one host QMD. N4.10 implements graphical selection and safe local copying; N4.11 plans offline URL parsing and configurable author prompting. Distinct from legacy native import and resource curation.

**Resource collection:** author-owned YAML sequence of resource mappings, defaulting to `studio-resources`; explicitly selected custom collections are supported. Native Quarto `resources` is reserved. N4.10 local acquisition supplies `id`, `filename`, `title` and `type`. N4.11 generalizes the model as described below; existing implementation remains unchanged until accepted.

**Resource (N4.11 target):** independently addressable author-owned YAML mapping requiring only `id` and `type`; optional `filename`, `url`, `title`, `id-name` and arbitrary inline data. Local and external locators may coexist. **Acquisition requirements:** ordered configured properties collected during explicit URL acquisition, not universal validation rules. **Provider identity:** offline-derived provider and provider-specific identifier, with subtype where needed; used for duplicate detection, not a replacement for the original URL.

**Resource ID:** positive sequential entry-local integer unique across recognized resource collections, not a list position or numeric entry selector. Surviving IDs are never renumbered; maximum-plus-one allocation may reuse a deleted highest ID. **Resource ID-name:** optional unique nonnumeric word reference within the entry.

**Resource source:** named configured directory, XDG user directory or explicit filesystem path. **Studio configuration:** project-root local `studio.toml`, distinct from Quarto metadata. **Resource type:** descriptive classification inferred from extension, not proof of content or browser display capability.

**Scalar association:** a single filename in a supported scalar property (initially Quarto `image`); replacing a populated value requires explicit overwrite authorization. **Resource curation:** deliberate author editing of associations and metadata, distinct from acquisition and physical file deletion.

**Acquisition transaction:** validated copying and atomic QMD association, with best-effort cleanup of reported newly created files on failure under exclusive workspace access. Not a crash-recoverable transaction. **Staged note creation:** prepare the QMD and selected resources in a temporary entry before publishing the complete folder by rename.

**Working collection:** selected Notebook root, possibly external. **Publication collection:** explicitly authorized public entries and resources. A public repository is not private storage.

**Fabrication workspace:** independently managed native projects, conventionally `local-projects/`, possibly external.

**Intake:** explicitly selected source for import; not a mandatory queue.

**Artifact ID:** current folder identifier, optionally shared with Artifact Builder; not immutable identity. **Context:** optional descriptive folder-name prefix, not a required registry.

## Fabrication and evidence

**Native fabrication project:** saved machine-oriented design/configuration such as XS; authoritative for saved configuration, not execution.

**Study-owned project:** colocated native file. **External project:** independently managed native file outside entry. **External reference:** authored association, not automatically derived metadata.

**Project identity:** embedded identifier when available; matching clue, not guaranteed persistent. **File fingerprint:** SHA-256 of source bytes.

**Station:** organized workspace. **Machine:** integrated fabrication or measurement system. **Tool:** functional component. **Equipment:** supporting machines, stations, tools and configurations.

**Technology:** process family (UV, CO2, diode, MOPA, inkjet). **Operation:** processing action (cutting, printing, engraving). **Process:** method of transforming matter or preparing inputs. **Technique:** specific method such as selective ablation. **Fabrication workflow:** related operations producing an artifact.

**Canvas:** native manufacturing layout. **Layer:** native artwork organization, potentially mixed technology. **Group (native artwork):** association of artwork objects, possibly with manufacturing semantics. **Artwork object:** current raster, vector or text geometry record.

**Effective processing configuration:** resolved device, mode, technology, operation and settings for current artwork, accounting for active profiles, overrides and exclusions. **Resolved settings:** applicable values after overrides; unknown, missing and null remain distinct.

**Material:** substance or composition processed, including form, coating and preparation. **Material operation:** actual association of material, technology and operation. **Effect:** intended or observed aesthetic/physical characteristic. **Material recipe:** evidence-linked recommended configuration for specified material, equipment, operation and outcome.

**Product development:** reusable design and manufacturing method. **Customer fabrication:** customized or bespoke realization; publication requires permission.

**Installed capability:** verified available equipment/configuration. **Tested process:** documented local trial, with limitations. **Exploratory possibility:** proposed application not yet established.

**Experimental provenance:** material, equipment, preparation, conditions, method, source and evaluation needed to interpret a result. **Outcome:** observed result, including failure or uncertainty. **Repeatability:** comparable results under substantially identical conditions. **Reproducibility:** comparable results under documented changed conditions. **Transferability:** applicability elsewhere, requiring evaluation. **Processing envelope:** characterized settings range for specified acceptable outcomes.

**Roadmap:** optional research intention, not proof of completion. **Documented coverage:** actual relevant evidence, distinguishing references, attempts and outcomes. **Research gap:** unanswered question, not incompatibility.

## Maintenance

**Import:** explicit copying of selected unrepresented native sources unchanged; does not initialize QMD. **Initialization:** create missing QMD only. **Extraction:** read native files without modifying them. **Normalization:** consistent representation preserving unknowns and relationships.

**Authored metadata:** human-maintained title, author, date, description, categories and optional structured content. **Derived metadata:** reproducible facts in an explicitly software-owned namespace. Proposed `fabrication` is not a mandatory schema.

**Synchronization:** reconcile derived metadata with colocated sources; preserve authored content. **Validation:** read-only checks. **Idempotence:** unchanged inputs produce no further changes.

**Project drift:** differences in explicitly compared external and colocated files. **Metadata drift:** native source versus derived YAML. **Evidence drift:** changed configuration may affect applicability of observations. **Reviewed baseline:** explicitly acknowledged evidence configuration; never silently advanced. **Semantic fingerprint:** deferred normalized configuration hash.

Current import distinguishes imported, identical, changed, ambiguous and collision results; exact byte matches take precedence. Batch import is not an all-or-nothing transaction. Do not assume native IDs persist across saves.

## Conventions

Use ordinary Quarto fields and optional structured data. Missing values are unknown or not applicable, not automatically errors. Reject duplicate YAML keys; preserve unknown fields. Never invent experimental dates or infer material from filenames. Prefer descriptive folder names, local asset links and authorized images. Use `roadmap.yaml` for new lightweight roadmaps if needed; preserve existing `roadmap.yml` until explicit migration.

**Selector:** compiled metadata expression using the grammar in [SELECTORS.md](SELECTORS.md). **Notebook query:** read-only discovery and selection using local metadata and a derived group (first relative directory component).
