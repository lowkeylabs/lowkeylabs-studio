# Definitions

**Image-first capture:** creation initiated by selecting a local image, with filename-derived metadata suggestions and association of the image as both representative image and supporting resource.

## Collection and authoring

**Studio:** lowkeylabs Studio, an initiative of lowkeylabs LLC, for fabrication, research, art and education. The Studio website and commercial LLC website are independent.

**Notebook:** the evolving collection of independent entries and its public Quarto catalog at `notebook/index.qmd`.

**Notebook entry:** a regular `index.qmd` at any depth below `notebook/` and its optional colocated resources. The root landing page and templates are excluded; symbolic links are not followed.

**Group:** an optional organizational folder, for example: `notes` (default capture), `equipment` (infrastructure), `examples` (external work), `fabrications` (local work), or `studies` (inquiry). Not a schema, lifecycle or evidence status.

**Capture:** creation of a minimal Notebook entry, without requiring complete editorial metadata, supporting assets or classification.

**Policy-aware capture:** interactive entry creation using a creation template, explicitly configured creation prompts, applicable metadata defaults and author input. Editorial expectations are advisory during capture and do not determine the creation questionnaire.

**Minimal capture:** initial entry creation with only the information necessary to establish a useful entry. Additional metadata and resources may be supplied later.

**Progressive enrichment:** deliberate development of an existing Notebook entry through manual editing or successive acquisition, audit, repair, normalization and curation operations. Does not imply formal lifecycle states or mandatory completion thresholds.

**Curation:** explicitly move a complete entry folder, preserving authored content and local assets. Review collisions, URLs, inbound links and inherited presentation.

**Canonical entry selection:** exact Notebook-relative entry directory, not a display ID.

**Relocation plan:** validated source and destination paths, not a content snapshot.

**Relocation impact:** advisory report of conventional URL changes, potential references and external ancestor metadata paths.

**Relocation application:** explicit revalidation and native whole-directory rename.

**Numeric entry selector:** temporary selection resolved against the last saved CLI entry listing, not persistent identity.

**Listing cache:** repository-local ordered snapshot of canonical entry paths; distinct from a native Quarto listing and from category inventory.

**Batch relocation plan:** proposed coordinated relocation of multiple entries.

**Batch application result:** record of completed, skipped and pending operations.

**Category:** authored semantic metadata independent of group location. Categories may describe content roles, technologies, materials, processes, effects or other useful characteristics.

**Category inventory:** case-insensitive counts of distinct entries.

**Category transformation:** explicit rename, merge, removal or capitalization normalization.

**Category preview:** proposed document bytes and potential reference hints, without writes.

**Creation template:** `notebook/notes/_index.qmd`, copied once by LKS. Supplies initial document structure, explicit metadata values, supported prompt markers and body content. Distinct from a presentation template and not a mandatory metadata schema.

**Prompt marker:** an explicit template value indicating that author input should be collected during creation. Supported forms include scalar `prompt` and the category-list marker `[prompt]`. Independent of editorial expectations and configured creation prompt fields.

**Literal template value:** an explicitly authored metadata value in the creation template, rather than a prompt marker. Takes precedence over applicable metadata defaults.

**Study:** deliberate inquiry; also a historical generic software term for Notebook entries. Retain existing package and CLI identifiers.

**Profile:** reference entry describing equipment, station, material, process or effect.

**Narrative document:** ordinary QMD front matter and Markdown body.

**Structured document:** YAML data optionally presented by a shared QMD include.

**Hybrid document:** structured YAML and locally authored Markdown, optionally including a template.

**Group configuration:** optional `_metadata.yml` providing inherited Quarto configuration. Not a content registry.

**Listing:** native Quarto view of selected entries. EJS can format listings; CSS/SCSS controls visual styling.

## Authored metadata

**Authored metadata:** human-maintained title, author, date, description, categories and optional structured content. May include native Quarto fields and additional author-defined fields.

**Local metadata:** metadata declared in the originating entry's own QMD front matter.

**Inherited metadata:** configuration or metadata supplied through applicable Quarto project and directory configuration. Distinct from local authored metadata.

**Derived presentation:** information extracted or computed during rendering, without persistence in authored YAML.

**Front matter:** the YAML metadata block at the beginning of a QMD document.

**Description:** concise entry summary suitable for listings and discovery.

**Abstract:** optional extended overview or introduction, distinct from the shorter description.

**Abstract title:** optional native Quarto field specifying the heading associated with an abstract.

**Entry date:** significant initial date associated with an entry, represented by `date`. May describe creation, acquisition, observation or another relevant initial event.

**Modification date:** optional `date-modified` metadata identifying a substantive revision. Not an automatic record of every metadata edit or filesystem modification.

**Representative image:** an existing supported colocated image designated through the native Quarto `image` field, typically used in listings or other presentation. An explicit false value expresses no designated image; native Quarto inference may still occur.

**Image alternative text:** meaningful textual description associated with an image. The native Quarto `image-alt` field describes the representative image.

**Supporting image:** an image associated as a supporting resource, distinct from the representative image field.

**Custom metadata:** additional author-defined fields beyond commonly used native Quarto metadata. Not inherently invalid or software-owned.

## Metadata policy and maintenance

**Metadata policy:** configurable editorial expectations, creation interaction preferences, metadata defaults and preferred representation. Not a mandatory document schema, publication gate or evidence-quality model.

**Visual metadata editor:** temporary local browser interface (`--edit`) for explicitly saving metadata and resource property changes to one selected entry.

**Direct editing:** opening selected QMD documents in VS Code through `--open`, or editing ordinary files manually.

**Resource preview:** visual or media representation of an associated resource in the editor, not evidence of publication readiness.

**Page image selection:** designation of an existing local supporting image as the representative image, without reacquisition or duplication.

**Additional YAML:** editable mapping of author-defined properties outside the editor's recognized and protected fields.

**Explicit save:** author authorization to persist changed visual editor fields; distinct from acquisition, rendering and publication.

**Editorial expectation:** an authoring expectation concerning the presence of particular metadata or named resources. Used to guide audit and repair, independently of the creation questionnaire.

**Metadata expectation:** an applicable editorial expectation that an entry contain particular metadata or named resources.

**Required expectation:** a policy expectation whose absence warrants a required-field finding. Does not itself establish a mandatory creation prompt or prohibit capture, rendering or publication.

**Recommended expectation:** a policy expectation whose absence warrants an advisory finding. Does not itself establish a creation prompt.

**Category-specific expectation:** metadata or named resource expectation associated with an authored category rather than a group location.

**Named image expectation:** policy expectation for an image resource with a particular author-defined `id-name`, such as `before` or `after`. Does not imply automatic image acquisition.

**Creation questionnaire:** the explicitly configured set of metadata fields eligible for interactive prompting during entry creation, supplemented by supported template prompt markers. Independent of required, recommended and category-specific editorial expectations.

**Creation prompt field:** a metadata field explicitly identified in `metadata.creation.prompt-fields` for creation-time interaction. The built-in list contains only `title`. Literal template values and explicitly supplied creation values may satisfy the corresponding prompt.

**Metadata default:** configured value available to supplement absent metadata where applicable.

**General metadata default:** stable authoring value configured under `metadata.defaults`, such as author. May apply during creation and supported normalization operations.

**Creation default:** value intended for use during entry creation, configured under `metadata.creation.defaults`. May depend on creation context, such as the current local date. Takes precedence over a general metadata default for the same field during creation.

**Silent default:** an applicable metadata default inserted without requiring author interaction. Distinct from a value offered during an explicitly requested prompt.

**Default precedence:** ordering used to resolve competing metadata values. Literal template values take precedence over policy defaults; creation-specific defaults take precedence over general defaults during creation. Explicit author input determines the value of an interactively prompted field.

**Current-date default:** creation-specific `date` default represented by the configuration value `today` and resolved to the current local date during creation. Not a retrospective normalization instruction.

**Field ordering:** preferred sequence of metadata keys or resource mapping keys. A representation convention rather than a semantic requirement.

**Policy resolution:** determination of applicable editorial expectations, creation prompt fields, defaults and representation preferences from configured policy and relevant entry metadata.

**Audit:** read-only examination of selected entries against applicable metadata expectations and supported validity checks.

**Audit finding:** reported metadata condition identifying a field, severity and explanatory message.

**Normalization:** consistent representation preserving authored meaning, unknown fields and resource relationships. May include preferred field ordering, supported date and category representation, and applicable stable defaults.

**Normalization preview:** proposed representation changes without writing documents.

**Repair:** deliberate correction or modification of authored metadata using explicitly supplied or approved values.

**Explicit repair:** repair using field assignments supplied through the CLI rather than interactive prompts.

**Interactive repair:** policy-guided collection of proposed corrections, followed by preview and final confirmation.

**Repair preview:** proposed metadata changes and applicable resource associations before execution authorization.

**Interactive image repair:** representative image repair that may include native file selection, safe acquisition, metadata association and alternative text.

**Metadata repair transaction:** coordinated application of proposed metadata changes and associated resource acquisition for an individual entry, with validation and ordinary failure recovery.

**Round-trip metadata editing:** editing YAML while preserving unrelated authored fields, narrative bytes and existing representation where practical.

**Idempotence:** unchanged inputs produce no further changes.

## CLI interaction

**LKS:** file-oriented Notebook discovery, authoring and maintenance CLI. Retains the `lks` command and existing package identifiers.

**Selection:** identification of entries to inspect or process without itself modifying those entries.

**Action:** requested operation on selected entries or the Notebook, such as audit, repair, normalization, curation or acquisition.

**Action parameter:** value or option specifying how a requested action operates.

**Interaction mode:** method of collecting action parameters and author input, such as explicit assignments or interactive prompts.

**Execution authorization:** explicit approval to perform proposed mutations.

**Preview:** presentation of proposed changes without applying them.

**Application:** explicitly authorized writes after checking applicable paths, original bytes and operation constraints.

**Explicit application:** authorization through an option such as `--apply` for supported noninteractive maintenance actions.

**Interactive confirmation:** final author decision after reviewing proposed creation or repair changes. Acceptance is the default; explicit cancellation remains available.

**Creation confirmation:** final interactive authorization to create a proposed Notebook entry. Distinct from authorization to open an image-selection dialog and from successful completion of staged resource acquisition.

**Cancellation:** decision not to execute a proposed operation. Distinct from skipping an individual prompt or resource selection.

**No-op:** operation that produces no changes because the requested state is already established or no applicable changes are proposed.

**Partial failure:** operation in which some authorized changes complete before a subsequent failure. Does not imply automatic rollback of completed work.

## Resources and acquisition

**Supporting resource:** information or an asset supporting a Notebook entry.

**Resource:** independently addressable author-owned unit of supporting information in YAML.

**Resource collection:** named sequence of resource mappings.

**Resource locator:** local filename or external URL identifying associated content.

**Local resource:** resource associated with a local file.

**External resource:** resource associated with an external URL.

**Inline resource:** authored data held directly in the resource mapping.

**Combined-locator resource:** resource with both local and external locators.

**Resource ID:** entry-local numeric identifier, not a list position or entry selector.

**Resource ID-name:** optional author-defined word identifier.

**Resource type:** descriptive classification, not proof of content or renderability.

**Resource acquisition:** explicit association with a host QMD, optionally copying or downloading original bytes.

**Resource source:** configured directory, XDG directory or explicit path used for acquisition.

**Named source root:** filesystem directory resolved from a named source under `[sources]` in private local configuration.

**Source association:** verified relationship between a local resource and an original file, represented by `source` and `source-path`.

**Source-relative path:** original file path relative to its named root, validated for filesystem containment.

**Resource refresh:** explicitly authorized one-way, byte-preserving update of a local resource from its associated original file during rendering.

**Independent resource:** local resource without a source association.

**Live resource:** source-associated local resource with `refresh: true`.

**Archived resource:** source-associated local resource with refresh disabled; retains the last captured bytes and source association, without implying immutable storage.

**Studio configuration:** local project-root `studio.toml`, distinct from Quarto metadata. May configure resource sources, extension classification, acquisition requirements, editorial expectations, creation prompts, metadata defaults and normalization preferences.

**Camera source:** configured acquisition source used for selecting photographs or representative images. A directory alias, not a required physical camera connection.

**Representative image acquisition:** selection and safe association of a supported image with the native Quarto `image` field. Distinct from acquisition into a supporting resource collection.

**Optional image acquisition:** creation-time offer to acquire a representative image when one has not otherwise been supplied. The `Get image? [Y/n]:` decision precedes native file selection. Declining or cancelling image selection does not itself cancel entry creation.

**Acquisition requirements:** configured author properties collected during acquisition, distinct from general resource validity, editorial expectations and creation prompt fields.

**Provider identity:** offline-derived service and provider-specific identifier, with subtype where needed.

**Original URL:** supplied external locator (`url`), retained independently of provider identity or redirects. For downloaded images it identifies the source, not the displayed asset.

**Local filename:** `filename` identifies the colocated resource copy independently of original source paths and external URLs.

**Source webpage:** contextual external page identified by `url-parent`, distinct from the direct resource URL.

**Reference resource:** explicitly classified `reference` resource supporting attribution or further inquiry through a local or external locator.

**Scalar association:** association with a single-valued metadata field.

**Resource curation:** deliberate editing of resource associations and metadata.

**Acquisition plan:** proposed file acquisition identifying source, destination, content fingerprint and applicable reuse conditions.

**Acquisition transaction:** coordinated validation, file acquisition and metadata persistence with ordinary failure recovery.

**Staged note creation:** preparation of a complete entry, including applicable resource acquisition and metadata associations, before final folder rename.

**Identical-file reuse:** association with an existing destination file whose bytes match the intended source, without replacing that file.

**Resource collision:** incompatible destination or association identity that prevents safe acquisition.

## Notebook presentation

**Resource presentation:** consumption of stored resource information in document output.

**Presentation template:** optional group-local `_template.qmd` included during Quarto rendering; may contain Markdown, native shortcodes, HTML and tested Python cells emitting Markdown. May be expanded into an entry for customization.

**Shared presentation template:** the common `notebook/_template.qmd` used through appropriate group-local template paths.

**Presentation initialization:** establishment of originating document identity, local metadata, applicable presentation settings and shared values; authorized resource refresh precedes resource-specific presentation.

**Presentation cell:** independent template cell responsible for emitting a particular presentation section.

**Presentation section:** a portion of rendered document output, such as material transformation, supporting images, project files or video resources.

**Presentation settings:** configuration controlling section visibility, resource presentation and layout. Distinct from metadata policy and acquisition requirements.

**Presentation configuration cascade:** resolution of applicable presentation settings from project configuration, ancestor metadata and local entry metadata.

**Presentation mode:** selected behavior for optional structured presentation, configured through `studio-presentation`.

**Normal mode:** ordinary presentation using applicable category, availability and section settings.

**All mode:** presentation of applicable available sections without ordinary category restrictions.

**Diagnostic mode:** presentation intended to inspect sections, resource availability and missing content.

**Material transformation:** presentation of an authored relationship between before and after states, using appropriately named image resources.

**Before image:** supporting image explicitly assigned the `before` resource ID-name to represent the initial state of a material or artifact.

**After image:** supporting image explicitly assigned the `after` resource ID-name to represent a subsequent state of a material or artifact.

**Supporting image gallery:** presentation of available supporting images, avoiding duplication of images already participating in a displayed material transformation.

**Project file presentation:** links or download references to available associated local project files.

**XS viewer:** independent render-time presentation of local XS project notes, equipment, canvases, materials and resolved processing configurations.

**Processing configuration table:** per-canvas table grouped by saved module and operation, with one row per resolved configuration and columns for state, object count and contextually relevant saved parameters.

**Video resource presentation:** local video controls or external video references derived from stored resource metadata.

**Provider embedding:** presentation through a provider-supported mechanism.

**Remote metadata enrichment:** retrieval of additional information from external services.

**Presentation integrity:** preservation of authored documents, external originals and configuration during rendering; only explicitly authorized local resource refresh may change resource bytes.

## Working collections and publication

**Working collection:** selected Notebook root, possibly external.

**Publication collection:** explicitly authorized public entries and resources. A public repository is not private storage.

**Fabrication workspace:** independently managed native projects, conventionally `local-projects/`, possibly external.

**Intake:** explicitly selected source for import; not a mandatory queue.

**Artifact ID:** current folder identifier, optionally shared with Artifact Builder; not immutable identity.

**Context:** optional descriptive folder-name prefix, not a required registry.

## Fabrication and evidence

**Native fabrication project:** saved machine-oriented design/configuration such as XS; authoritative for saved configuration, not execution.

**Study-owned project:** colocated native file.

**External project:** independently managed native file outside entry.

**External reference:** authored association with external content, distinct from a local source association.

**Project identity:** embedded identifier when available; matching clue, not guaranteed persistent.

**File fingerprint:** SHA-256 of source bytes.

**Station:** organized workspace.

**Machine:** integrated fabrication or measurement system.

**Tool:** functional component.

**Equipment:** supporting machines, stations, tools and configurations.

**Technology:** process family (UV, CO2, diode, MOPA, inkjet).

**Operation:** processing action (cutting, printing, engraving).

**Process:** method of transforming matter or preparing inputs.

**Technique:** specific method such as selective ablation.

**Fabrication workflow:** related operations producing an artifact.

**Canvas:** native manufacturing layout.

**Layer:** native artwork organization, potentially mixed technology.

**Group (native artwork):** association of artwork objects, possibly with manufacturing semantics.

**Artwork object:** current raster, vector or text geometry record.

**Effective processing configuration:** resolved device, mode, technology, operation and settings for current artwork, accounting for active profiles, overrides and exclusions.

**Processing state:** enabled, ignored or hidden status of current artwork and its resolved configuration. Ignored artwork is explicitly excluded by the saved mode, including inherited exclusions; hidden artwork is not visible. Ignored takes precedence over hidden. Enabled artwork is neither ignored nor hidden. None of these states establishes execution.

**Resolved settings:** applicable values after overrides; unknown, missing and null remain distinct.

**Material:** substance or composition processed, including form, coating and preparation.

**Material operation:** actual association of material, technology and operation.

**Effect:** intended or observed aesthetic/physical characteristic.

**Material recipe:** evidence-linked recommended configuration for specified material, equipment, operation and outcome.

**Product development:** reusable design and manufacturing method.

**Customer fabrication:** customized or bespoke realization; publication requires permission.

**Installed capability:** verified available equipment/configuration.

**Tested process:** documented local trial, with limitations.

**Exploratory possibility:** proposed application not yet established.

**Experimental provenance:** material, equipment, preparation, conditions, method, source and evaluation needed to interpret a result.

**Outcome:** observed result, including failure or uncertainty.

**Repeatability:** comparable results under substantially identical conditions.

**Reproducibility:** comparable results under documented changed conditions.

**Transferability:** applicability elsewhere, requiring evaluation.

**Processing envelope:** characterized settings range for specified acceptable outcomes.

**Roadmap:** optional research intention, not proof of completion.

**Documented coverage:** actual relevant evidence, distinguishing references, attempts and outcomes.

**Research gap:** unanswered question, not incompatibility.

## Native extraction and inspection

**Extraction:** read and interpret native files without modifying them or persisting derived YAML.

**Validation:** read-only checks.

**Project comparison:** explicit comparison of native files or resolved configurations.

**Evidence applicability:** relationship between saved configuration and documented observations; changed settings may limit applicability.

## Queries

**Selector:** compiled metadata expression using the grammar in [ARCHITECTURE.md](ARCHITECTURE.md#metadata-selector-grammar).

**Notebook query:** read-only discovery and selection using local metadata and a derived group.
