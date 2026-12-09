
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

## Resources and acquisition

**Supporting resource:** local native project, artwork, model, image, video, measurement, roadmap, external reference or inline authored information supporting a Notebook entry. No mandatory asset hierarchy.

**Resource:** independently addressable, author-owned YAML mapping requiring only a positive entry-local integer `id` and a nonempty string `type`. Optional properties include `filename`, `url`, `title`, `id-name`, `provider`, `provider-id` and arbitrary additional authored data. A resource need not have a locator. Local and external locators may coexist.

**Local resource:** resource associated with a filename relative to its host entry. Local acquisition copies original file bytes into the entry directory.

**External resource:** resource associated with an original external URL. May include locally derived provider information and author-supplied metadata. An external resource need not have a corresponding local file.

**Inline resource:** resource containing authored information directly in its YAML mapping, such as a note, observation, measurement or structured record. Neither a local filename nor an external URL is required. Inline resources may be authored manually; no dedicated inline acquisition command is required.

**Combined-locator resource:** resource containing both a local filename and an external URL. Direct remote image acquisition produces this form, preserving the original URL alongside the acquired local filename.

These resource forms are descriptive conventions, not mutually exclusive document classes or mandatory schemas.

**Resource collection:** author-owned YAML sequence of resource mappings, defaulting to `studio-resources`. Explicitly selected custom collections are supported. Native Quarto `resources` is reserved for its own file-path semantics.

**Recognized resource collection:** the default collection, an explicitly selected collection, or a nonreserved top-level YAML sequence containing resource-shaped mappings with `id` and `type`. Legacy recognition of mappings containing `id` and `filename` is retained. Validate the complete recognized collection. Unrelated sequences without these structural markers are not automatically resource collections. No separate collection registry is required.

**Resource ID:** positive entry-local integer unique across recognized resource collections, not a list position or numeric entry selector. Acquisition allocates IDs sequentially above the current maximum. Surviving IDs are never renumbered; maximum-plus-one allocation may reuse a deleted highest ID.

**Resource ID-name:** optional author-defined unique nonnumeric word identifier within the entry, providing an alternative to numeric resource lookup.

**Resource locator:** information identifying the location of associated content, such as a document-relative filename or an external URL. Locators are optional resource properties, not resource identities in every context.

**Resource type:** nonempty descriptive string classifying a resource. Local acquisition infers a default from the filename extension using configurable classifications. URL acquisition derives a default from offline URL classification and permits an explicit type override. A type is not proof of content, material compatibility, successful decoding or browser display capability.

**Resource identity:** the basis for recognizing an existing association within a selected resource collection. Local resource identity uses filename; external resource identity uses exact URL or supported provider identity. Inline resources have no automatic content-based deduplication. Resource identity for acquisition is distinct from the entry-wide numeric resource ID.

**Resource acquisition:** explicit additive association with one host QMD. N4.10 implements graphical selection and safe local copying. N4.11 implements configurable URL acquisition, offline provider classification and direct remote raster image acquisition. Distinct from legacy native import, resource curation and resource presentation.

**Local acquisition:** explicit selection of local files, validation of their destinations, copying of original bytes where necessary and additive metadata association. Successful acquisition requires no separate apply operation. Local acquisition supplies `id`, `filename`, `title` and `type` for new collection records.

**URL acquisition:** explicit association of one supplied HTTP(S) URL with an existing or newly created Notebook entry. Derive supported classification and provider properties offline, collect configured author properties and persist the resulting resource. Direct raster image acquisition is the explicit network-access exception.

**URL classification:** offline interpretation of a supplied URL to determine a default resource type, supported provider identity or direct raster image candidate. Classification does not retrieve remote metadata, resolve sharing links over the network or establish actual content availability.

**Original URL:** the URL supplied by the author during acquisition, retained in the resource's `url` property. Preserve it independently of derived provider identity, redirects and any acquired local filename.

**Provider:** recognized external service, such as YouTube, Instagram or Facebook, identified from supported URL forms.

**Provider ID:** provider-specific identifier derived from a supported URL form and stored in `provider-id`. Do not invent an identifier for unresolved or unsupported URLs.

**Provider identity:** offline-derived provider and provider-specific identifier, including resource subtype where needed to distinguish identities. Used for duplicate detection within the selected collection, not as a replacement for the original URL.

**Acquisition requirements:** ordered configured properties required during explicit URL acquisition, not universal resource validation rules. Requirements may be satisfied by derived values, explicit author properties or interactive author prompting. Configuration changes do not retroactively invalidate existing resources.

**Requirement precedence:** provider-specific requirements take precedence over effective resource-type requirements, which take precedence over default requirements. Use the first applicable list without merging. An explicitly empty list means no additional requirements. Missing requirements configuration defaults to requiring title.

**Acquisition property:** string-valued metadata supplied explicitly through a repeatable `--property key=value` argument or collected through configured author prompting. Property arguments split at the first equals sign. Values are not implicitly interpreted as arbitrary YAML or JSON.

**Protected property:** acquisition-controlled property that cannot be overridden through `--property`: `id`, `filename`, `url`, `provider` or `provider-id`. Reject requirements for unavailable protected properties rather than prompting for invented values. Resource type may be explicitly overridden with a nonempty value.

**Prepared resource:** validated URL acquisition candidate containing the classified locator and collected properties before entry association and persistent mutation. Preparation itself does not perform network access or allocate a persistent resource ID.

**Resource source:** named configured directory, XDG user directory or explicit filesystem path used for local acquisition.

**Studio configuration:** project-root local `studio.toml`, distinct from Quarto metadata. Contains workstation-specific source locations, extension classifications and optional URL acquisition requirements. The local configuration is Git-ignored; a tracked example documents supported configuration.

**Direct raster image candidate:** URL whose path identifies a supported raster image extension independently of query parameters and fragments. Supported formats are PNG, JPEG, GIF, WebP, TIFF and BMP. Candidate recognition is offline and does not establish that the response contains a valid image.

**Direct remote image acquisition:** explicit URL acquisition that downloads original raster image bytes, validates the response, associates the local filename and preserves the original URL. This is the implemented exception to otherwise offline URL acquisition. Ordinary webpages and social media posts are not scraped for images. SVG and video downloading are not included.

**Image response validation:** checks on the downloaded response, including supported MIME type, image signature and permitted byte size. Validation does not constitute complete image decoding or guarantee that every image is renderable.

**Download limit:** maximum permitted downloaded image size, currently 25 MiB. Oversized responses are rejected.

**Download timeout:** socket-operation timeout, currently 20 seconds. Not a guaranteed total elapsed-time deadline for the entire acquisition.

**Redirect validation:** validation of redirect destination URLs during explicit remote image downloading. The original supplied URL remains the authored resource locator.

**Identical-file reuse:** reuse of an existing destination file when its bytes match the acquired source bytes. No unnecessary replacement or additional copy is required.

**Filename collision:** destination filename already associated with different file content, or another incompatible destination condition. Acquisition rejects the collision rather than silently overwriting the destination.

**Duplicate acquisition:** attempted association of an already recognized resource within the selected collection. A valid duplicate association is a no-op preserving the existing resource ID, authored metadata, document bytes and listing cache. External duplicate detection occurs before author prompting and image downloading.

**Scalar association:** a single filename in a supported scalar property, currently Quarto `image`. Local acquisition supports this mode; replacing a populated value requires explicit overwrite authorization. Scalar replacement retains the old physical file. URL acquisition does not support scalar image selection.

**Resource curation:** deliberate author editing of associations and metadata, distinct from acquisition and physical file deletion. Manual QMD editing remains valid.

**Acquisition transaction:** coordinated validation, optional original-byte copying or downloading, additive resource association and atomic QMD replacement. Includes intervening-document checks and best-effort cleanup of newly created files on failure under exclusive workspace access. Not a crash-recoverable transaction or comprehensive concurrent-access mechanism.

**Staged note creation:** prepare the QMD and acquired resources in a temporary entry before publishing the complete folder by rename. Cancellation or acquisition failure prevents publication of the incomplete entry.

**Resource presentation:** consumption of stored resource metadata to produce links, images, video, downloads, tables or other document content. Independent of acquisition. Ordinary Markdown and direct file references remain valid; optional reusable Quarto/Python presentation is deferred to N5.

**Provider embedding:** presentation of external provider content using a provider-supported embed mechanism. Distinct from URL classification and acquisition. Actual provider compatibility must be verified separately. Acquisition does not generate embed HTML or redundant embed URLs.

**Fallback link:** ordinary link to an original external URL when embedded presentation is unavailable, unsupported or unnecessary.

**Remote metadata enrichment:** retrieval of additional information from an external service, such as titles, descriptions, thumbnails or provider metadata. Not part of the implemented N4.11 acquisition workflow.

**Acquisition authorization:** explicit user action permitting association of a resource and, where applicable, copying or downloading its bytes. Does not establish copyright permission or authorization to publish the resource.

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

Current import distinguishes imported, identical, changed, ambiguous and collision results; exact byte matches take precedence. Batch import is not an all-or-nothing transaction. Do not assume native IDs persist across saves.

## Verification and acceptance

**Unit test:** automated verification of focused behavior under controlled inputs and conditions.

**Integration test:** automated verification of cooperating production components, including metadata association, file operations and transaction behavior.

**CLI acceptance test:** automated exercise of actual CLI commands using Click's `CliRunner`, isolated temporary repositories and controlled external boundaries.

**External boundary:** interaction with a system outside the production application, such as a native Windows file dialog or HTTP transport. Automated tests may substitute these boundaries while retaining actual production acquisition and validation behavior.

**Test isolation:** independence of automated tests from authored Notebook content, generated website output, private workspaces, live workstation configuration and internet resources. Persistent authorized fixtures reside under `tests/assets/`; mutable test data and simulated repositories use temporary directories.

**Software verification:** execution of the repository's automated tests, lint, formatting and type-checking requirements through the established development workflow.

**Software acceptance:** verified implementation behavior and explicit acceptance where required by the change plan. Automated software acceptance does not establish physical fabrication success, live provider compatibility or correct visual presentation.

**Accepted implementation baseline:** identified repository revision and recorded verification results accepted by the user. Historical baselines remain evidence of earlier verification, not proof that a later revision has been tested.

**Documentation reconciliation:** update foundational documents to reflect accepted implementation behavior, actual commands, verification evidence, known limitations and deferred work without silently expanding implementation scope.

## Conventions

Use ordinary Quarto fields and optional structured data. Missing values are unknown or not applicable, not automatically errors. Reject duplicate YAML keys; preserve unknown fields. Never invent experimental dates or infer material from filenames. Prefer descriptive folder names, local asset links and authorized images. Use `roadmap.yaml` for new lightweight roadmaps if needed; preserve existing `roadmap.yml` until explicit migration.

**Selector:** compiled metadata expression using the grammar in [SELECTORS.md](SELECTORS.md). **Notebook query:** read-only discovery and selection using local metadata and a derived group (first relative directory component).

