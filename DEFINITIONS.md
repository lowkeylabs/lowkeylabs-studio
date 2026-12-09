# Definitions

## Collection and authoring

**Studio:** lowkeylabs Studio, an initiative of lowkeylabs LLC, for fabrication, research, art and education. The Studio website and commercial LLC website are independent.

**Notebook:** the evolving collection of independent entries and its public Quarto catalog at `notebook/index.qmd`.

**Notebook entry:** A regular `index.qmd` at any depth below `notebook/` and its optional colocated resources. The root landing page and templates are excluded; symbolic links are not followed.

**Group:** an optional organizational folder, for example: `notes` (default capture), `equipment` (infrastructure), `examples` (external work), `fabrications` (local work), or `studies` (inquiry). Not a schema, lifecycle or evidence status.

**Capture:** create a minimal entry in notes, without requiring assets or classification.

**Curation:** explicitly move a complete entry folder, preserving authored content and local assets. Review collisions, URLs, inbound links and inherited presentation.

**Canonical entry selection:** exact Notebook-relative entry directory, not a display ID. **Relocation plan:** validated source and destination paths, not a content snapshot. **Relocation impact:** advisory report of conventional URL changes, potential references and external ancestor metadata paths. **Relocation application:** explicit revalidation and native whole-directory rename.

**Numeric entry selector:** temporary selection resolved against the last saved CLI entry listing, not persistent identity.

**Listing cache:** repository-local ordered snapshot of canonical entry paths; distinct from a native Quarto listing and from category inventory.

**Batch relocation plan:** proposed coordinated relocation of multiple entries. **Batch application result:** record of completed, skipped and pending operations.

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

## Resources and acquisition

**Supporting resource:** information or an asset supporting a Notebook entry.

**Resource:** independently addressable author-owned unit of supporting information in YAML. **Resource collection:** named sequence of resource mappings. **Resource locator:** local filename or external URL identifying associated content.

**Local resource:** resource associated with a local file. **External resource:** resource associated with an external URL. **Inline resource:** authored data held directly in the resource mapping. **Combined-locator resource:** resource with both local and external locators.

**Resource ID:** entry-local numeric identifier, not a list position or entry selector. **Resource ID-name:** optional author-defined word identifier. **Resource type:** descriptive classification, not proof of content or renderability.

**Resource acquisition:** explicit association with a host QMD, optionally copying or downloading original bytes. **Resource source:** configured directory, XDG directory or explicit path. **Studio configuration:** local project-root studio.toml, distinct from Quarto metadata.

**Acquisition requirements:** configured author properties collected during acquisition, distinct from general resource validity. **Provider identity:** offline-derived service and provider-specific identifier, with subtype where needed. **Original URL:** supplied external locator, retained independently of provider identity or redirects.

**Scalar association:** association with a single-valued metadata field. **Resource curation:** deliberate editing of resource associations and metadata. **Acquisition transaction:** coordinated validation, file acquisition and metadata persistence with ordinary failure recovery. **Staged note creation:** prepare a complete entry before final folder rename.

**Resource presentation:** consumption of stored resource information in document output. **Provider embedding:** presentation through a provider-supported mechanism. **Remote metadata enrichment:** retrieval of additional information from external services.

## Working collections and publication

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

## Queries

**Selector:** compiled metadata expression using the grammar in [ARCHITECTURE.md](ARCHITECTURE.md#metadata-selector-grammar). **Notebook query:** read-only discovery and selection using local metadata and a derived group.
