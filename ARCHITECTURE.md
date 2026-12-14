# Architecture

## Purpose and principles

lowkeylabs Studio integrates digital fabrication, materials research, artistic practice and education. Its Notebook preserves inquiry and evidence; its website communicates capabilities and discoveries. Studio and the commercial LLC site have independent builds and explicit cross-domain links.

- Capture first, curate later. Ordinary files and a brief note are sufficient.
- Prefer native Quarto and small reusable Python functions to a CMS, registry, database or generalized engine.
- Preserve human authorship, original evidence, uncertainty and failures. Publication and evidence review are explicit human decisions.
- Separate capture, curation, metadata maintenance, resource acquisition, resource refresh, native extraction, presentation and publication. Automate demonstrated needs, not speculative workflows.
- Preserve native resource files as authoritative sources of saved configuration. Extract and present native information during rendering rather than maintaining redundant derived metadata.
- Keep architectural contracts in this document, terminology in DEFINITIONS, collaboration practices in PROMPTS, practical orientation and command examples in README and development status in CHANGEPLAN. Build and publication do not require an LLM.

## Notebook information architecture

An entry consists of a regular `index.qmd` and optional colocated resources. Discover entries recursively below `notebook/`, excluding the root landing page and symbolic links. Optional groups include notes (default capture), equipment, examples, fabrications and studies. Groups are locations, not schemas, lifecycle states or taxonomies. Categories describe content independently. Group landing pages and asset hierarchies are optional.

Ordinary QMD is canonical. Narrative, structured and hybrid authoring coexist without formal document classes. Structured YAML may be presented through a group-local `_template.qmd` include; `_metadata.yml` supplies native inherited configuration. Authors may expand includes or add narrative, preserving relative paths and nested include meaning.

Prefer native shortcodes, includes, listings and conditional content. Optional Python cells may read originating local YAML using ruamel.yaml and emit Markdown (`output: asis`, `echo: false`). Establish document identity and execution context explicitly; local metadata is not inherited Quarto metadata. Narrative documents need no Python execution.

Rendering must not rewrite authored QMD, YAML metadata or external source files. Rendering may refresh explicitly authorized local resource copies under the resource refresh contracts below. Optional Python cells may read local resources and emit format-specific presentation content. Do not persist extracted information in front matter or intermediate fabrication records. No mandatory Jinja2, Lua, JavaScript framework or preprocessing pipeline.

### Authored metadata

Prefer native Quarto metadata fields wherever their semantics are appropriate.

| Field | Purpose |
| --- | --- |
| `title` | Human-readable entry title |
| `subtitle` | Optional qualification or secondary title |
| `description` | Concise summary suitable for listings |
| `author` | Authorship or responsible contributor |
| `date` | Significant initial entry date |
| `date-modified` | Optional date of substantive revision |
| `categories` | Authored semantic classifications |
| `image` | Representative image |
| `image-alt` | Accessible description of representative image |
| `abstract-title` | Optional heading for the abstract |
| `abstract` | Extended overview or introduction |
| `studio-resources` | Default structured supporting resource collection |

Descriptions and abstracts serve different purposes. A description is normally concise enough for a listing. An abstract may provide a more substantial overview. Authors may use `abstract-title: Overview` where appropriate.

The initial date represents the significant date associated with the entry, not necessarily the date of its latest filesystem modification. Creation may default to the current local date. Authors may specify historical dates, including equipment acquisition dates. Preserve existing dates during normalization.

Do not automatically update `date-modified` during routine metadata maintenance. Authors explicitly identify substantive revisions.

Categories may express content roles, technologies, materials, processes and effects. For example, `Study`, `Creation`, `Equipment`, `Laser: UV` and `Mat: Copper` are useful authored classifications. No fixed taxonomy, mandatory prefix convention or Cartesian combination of categories is imposed.

Unknown authored fields remain valid. Preserve them during maintenance. Do not introduce redundant Studio-specific fields where native Quarto metadata is sufficient.

## Discovery, queries and selection

LKS is a file-oriented convenience, not a CMS. Retain distribution `lowkey-studies`, namespaces `lowkey_studies` and `lowkey_xs`, and CLI `lks`. Prefer object-first, action-last interaction. Manual authoring and relocation remain valid.

### Metadata selector grammar

One independent, read-only selector engine serves CLI, Notebook queries and optional presentation. It compiles expressions before evaluation and does not mutate metadata.

| Predicate | Meaning |
| --- | --- |
| `tools=UV,MOPA` | All values present |
| `tools!=UV,MOPA` | Neither value present |
| `tools in (UV,MOPA)` | Any value present |
| `tools notin (UV,MOPA)` | No value present |
| `tools allin (UV,MOPA)` | All values present |
| `title contains (air,brush)` | Any substring present |
| `title containsall (air,brush)` | All substrings present |
| `title notcontains (air,brush)` | No substring present |
| `tools` | Key exists, even if null |
| `!tools` | Key absent |

Field names, keywords and values use Unicode casefolding. Equality and membership are exact; ambiguous case-equivalent requested keys raise an error. Strings, booleans, integers, floats and dates use textual representations; null and nested collections are not matching scalar values. Lists match supported scalar members. Missing keys match exclusion but not inclusion.

Whitespace is required around set keywords and prohibited around symbolic operators, commas and inside set parentheses except within quoted values. Single or double quotes delimit literals; escape the matching quote or backslash with a backslash. Empty quoted strings are allowed except for substring operators. Reject leading/trailing whitespace; syntax errors identify column and caret.

Substring operators compare casefolded strings and string-valued list members only. Each substring may match a different member. Numbers, booleans, dates, null and nested collections are ignored. Missing or nontext fields match `notcontains` but not `contains` or `containsall`. Empty substrings are errors even in skipped branches.

Boolean precedence is `not`, `and`, `or`; parentheses override precedence. Keywords are case-insensitive and require whitespace between operands; `not` requires following whitespace. Whitespace inside Boolean grouping parentheses is optional. `and`, `or`, `not` are reserved field names but valid predicate values. Evaluate left to right with short-circuiting; ambiguous keys in unevaluated branches do not raise errors. Parse the entire expression before evaluation.

Notebook queries compile all expressions before discovery, return catalog order and combine multiple expressions with AND. No expressions selects the full catalog. The derived `group` is the first relative directory component and replaces case-equivalent authored group keys only in an evaluation copy. Other metadata is local. Native Quarto listings remain independent.

### Entry selection and cache

Canonical selection uses an exact Notebook-relative directory. Numeric selectors are positive decimal IDs, comma-separated lists and inclusive ascending ranges, without whitespace or leading zeros; deduplicate repeated IDs. They refer to the last saved entry listing, not permanent identity.

Save ordered canonical paths in Git-ignored `.lks-listing.json`; even empty listings replace it. Standalone canonical selection displays the selected entry and saves a one-entry listing. Numeric inspection, category inventory, capture, acquisition and relocation preview preserve the listing cache. Nonempty relocation application invalidates it before writes; empty, skipped or rejected plans preserve it.

Missing cache, invalid IDs and stale selected paths are errors. Unselected stale paths need not be checked. The cache is shared across terminals; replacement at the same path cannot be detected. Use canonical paths when identity matters and avoid concurrent sessions.

Canonical selection is not a persistent working-directory or session-scope mechanism. A later unqualified command does not implicitly operate on the previously selected entry. Numeric selection explicitly reuses the saved listing.

### CLI composition

Separate four concerns:

1. Entry selection.
2. Requested action.
3. Action parameters and interaction mode.
4. Execution authorization.

Selection identifies objects without changing them. Supported selectors include numeric IDs, canonical entry paths and metadata filters. Reject incompatible combinations of selection mechanisms.

Actions include inspection, category maintenance, curation, acquisition, audit, normalization, repair, creation and editing. Each action defines its supported selectors and parameters. Do not assume every selector is supported by every action.

Interactive mode determines how author input is collected. It is distinct from authorization to write.

Noninteractive maintenance that changes existing authored content previews by default and requires explicit `--apply`. Interactive repair collects proposed changes, presents a preview and obtains final confirmation. Interactive creation similarly confirms proposed entry creation. Pressing Enter at final interactive confirmation accepts the proposed changes; explicit cancellation remains available.

Resource acquisition retains its established explicit-selection authorization semantics. Selecting resources for an existing entry does not require a separate `--apply`.

Reject incompatible actions and unsupported parameters rather than silently ignoring them.

## Notebook management
#### Image-first capture

Explicit image-first capture (`lks --new --source=camera --select=image`) selects an image before the creation questionnaire. Offer filename-derived title and valid date suggestions where available, otherwise use ordinary creation defaults. Use the confirmed title to derive the folder name. Associate the selected local image both as the representative image and as a supporting resource without duplicating its bytes. When no representative image is supplied, creation may explicitly record `image: false`.


### Capture

Create notes in `notebook/notes/` from `_index.qmd`, a creation template distinct from a render-time include. An optional name supplies the folder slug and default title; otherwise use a timestamp-based folder name.

Capture is deliberately lightweight. Authors may return to an entry through successive LKS invocations to acquire resources, enrich metadata, repair deficiencies, normalize representation and curate the entry. Do not require complete editorial metadata during initial creation.

#### Creation template

The creation template owns initial document structure, explicit authored metadata values and body content. It may contain empty front matter and an optional presentation include.

Preserve literal template values and authored body content. Resolve supported top-level prompt markers as explicit authoring instructions. A scalar `prompt` marker requests author input; `[prompt]` supports category selection. Reject unsupported list-valued prompt markers rather than silently interpreting them.

The creation template is not a metadata schema. Metadata policy supplements the template rather than replacing it.

#### Creation prompts

Configure the creation questionnaire independently of editorial expectations through `[metadata.creation].prompt-fields`.

The default questionnaire contains only `title`. A name supplied during creation satisfies the title prompt unless the template already supplies a literal title. Unnamed creation requires a nonempty title.

Additional metadata questions arise only from explicitly configured creation prompt fields or supported template prompt markers. Do not derive creation questions from required, recommended or category-specific editorial expectations.

When categories are requested, accept existing category IDs or names and new category names. Preserve existing category spelling where appropriate and deduplicate selected categories case-insensitively.

Image acquisition, image alternative text and structured resource acquisition are managed separately from the general creation questionnaire.

#### Creation defaults

Apply general and creation-specific metadata defaults silently to otherwise absent or empty fields. Creation-specific defaults take precedence over general defaults.

Literal template values take precedence over configured defaults. Explicit author input takes precedence over suggested defaults.

When an explicitly prompted field has a configured default, offer that default where appropriate. Evaluate the special current-date default once per creation operation.

The built-in policy supplies `lowkeylabs` as the default author and the current local date as the creation date. Authors may override these through configuration, template values or subsequent metadata repair.

Defaults do not authorize the invention of descriptions, classifications, observations, research outcomes or evidence.

#### Representative image acquisition

When a representative image has not otherwise been supplied, offer optional acquisition using:

`Get image? [Y/n]:`

An affirmative response, including the default response, authorizes opening the native file-selection dialog using the configured camera source. A negative response skips image acquisition without opening the dialog.

An explicitly supplied representative image or literal template image suppresses the optional image-selection question.

If the camera source is unavailable, report the limitation and permit creation without an image. Cancelling image selection does not cancel entry creation.

Accept exactly one supported image for the representative image association. Request meaningful alternative text when an image is supplied and alternative text is absent or explicitly marked for prompting. Do not request image alternative text when no representative image is available.

Representative image acquisition remains subject to resource validation, collision protection and staged publication.

#### Editorial expectations

Evaluate applicable editorial expectations using the proposed metadata, including any supplied categories.

Report unmet required metadata expectations as opportunities for subsequent enrichment. Report applicable named image expectations without automatically acquiring those images.

A nonempty title is required for interactive creation. Other editorial expectations remain advisory during capture.

Missing descriptions, categories, abstracts, representative images or supporting resources do not prevent creation of a useful initial note.

#### Creation authorization and integrity

Present the proposed entry destination and metadata before final creation confirmation:

`Create or cancel [create]:`

The default confirmation is acceptance. Explicit cancellation leaves no new entry.

Preserve template body content and unrelated metadata. Choose the first available numeric suffix when the proposed creation folder already exists. Show the actual destination before confirmation and reject intervening collisions. Stage the new entry with acquired resources before final directory rename.

Resource-specific acquisition requirements may be collected during staged preparation. Distinguish final creation authorization from successful completion of subsequent acquisition and validation.

Do not require native projects, representative images, complete research metadata or presentation templates for capture.

#### Progressive enrichment

An entry remains an ordinary editable QMD document throughout its development.

Authors may enrich entries through manual editing or successive LKS operations:
### Direct and visual editing

Use `--open` with explicit entry selection to open selected QMD documents in VS Code. Direct authoring remains appropriate for narrative, custom structures and unrestricted YAML editing.

Use `--edit` with exactly one explicitly selected entry to launch a temporary loopback HTTP server and browser-based metadata editor. Display common entry fields and default `studio-resources` records, including resource IDs, read-only filenames, editable descriptive properties and additional YAML mappings. Preserve protected resource identity fields. Additional YAML must not replace recognized or protected fields.

Show supported local image and video previews, supported YouTube embeds and external video links. Missing local images are reported. Selecting Use as page image assigns an existing supported colocated filename and suggests alternative text from resource alternative text, resource title, entry title or filename. Preserve existing alternative text when the selected image is unchanged. Selection changes the form, not the document, until Save changes is invoked.

Explicit saving applies changed fields through round-trip YAML editing, preserves narrative bytes and checks for intervening document changes before atomic replacement. Changed representative image values must identify an existing supported local image, be false or be cleared. The editor does not acquire, rename or delete assets, normalize metadata, render, commit or publish. It is not a CMS or comprehensive metadata validator. Use exclusive editing sessions; stop the server and close the browser tab manually.


- Acquire representative images and supporting resources.
- Audit metadata against applicable editorial expectations.
- Repair metadata through explicit assignments or interactive author input.
- Normalize metadata representation.
- Curate complete entry folders into appropriate Notebook groups.

Each operation retains its own selection, validation and authorization semantics.

Creation does not establish a persistent editing session or implicit selection scope. Subsequent operations identify their target entries through supported selection mechanisms.

Progressive enrichment does not introduce document lifecycle states, mandatory completion thresholds, formal document classes or a separate content registry.

Capture, enrichment, presentation and publication remain independent activities.

### Category management

Categories are authored metadata, independent of groups. Inventory counts distinct entries, not occurrences; optional filters use shared queries. Compare field names and values by Unicode casefolding; retain the first spelling in sorted entry-path and authored-list order and sort results by casefolded name. Scalar strings count as one category; missing, null, non-string and blank values are ignored. Preserve whitespace in nonblank values; ambiguous case-equivalent category keys are errors.

Rename, merge and removal operate Notebook-wide without filters. Select source names using CSV, not temporary inventory IDs; rename requires one source. Match case-insensitively, deduplicate affected categories at their first applicable position and preserve unrelated duplicates and non-string values. Removing the last category leaves an empty list; missing matches are no-ops. Preview by default; explicit apply replans. Provide advisory reference hints, not automatic rewrites. Preserve body bytes and unknown fields through round-trip YAML editing. Check original bytes and paths before writes and again before each atomic replacement. Batches may partially succeed; report failures. YAML formatting and removed-item comments may change.

### Entry curation

Move entire entry folders, including nested entries and assets, without rewriting titles, categories, links or evidence. Select exactly one mechanism: numeric IDs, one canonical path or filters for moves; rename requires one numeric entry or canonical path. Moves retain folder names, allow nested/missing parents and permit `.` as Notebook root; rename changes one name within its parent. Reject incompatible actions.

Preview reports planned directories, moves, skips and advisory impacts. Apply explicitly and replan; filters may match different entries at application time. Plans identify paths, not persistent identities or content snapshots. Validate regular source QMD, reject absolute paths, traversal, symlink components, existing destinations including dangling links, descendants, duplicate targets and overlapping selections. Reject invalid rename names. Single-entry planning requires existing parents and rejects no-op moves; batch planning may create missing parents and skip entries already at destination. Empty selections create nothing.

Impact analysis reports conventional published URL changes (including nested entries), potential incoming/outgoing references and ancestor metadata paths. Evaluate links against the complete relocation mapping to avoid warnings for unchanged relative relationships. Reference hints are advisory, not exhaustive dependency analysis or effective inherited configuration. Review templates, assets and published links manually.

Revalidate full plan and each move; use native directory rename, not copy/delete fallback. Internal symlinks move without dereferencing. Create only planned directories, not templates or landing pages. Stop on failure, report completed and pending moves, retain completed work and created directories; no automatic rollback. Assume exclusive workspace access; no filesystem locking or atomic no-overwrite guarantee under races. No automatic redirects, reference repair, render, commit or publication.

## Metadata maintenance

Metadata maintenance supports existing entries without imposing a formal document schema. Keep policy, audit, normalization and repair separate from discovery, resource acquisition and presentation.

Use shared entry selection and round-trip front matter editing. Preserve authored narrative bytes, unrelated metadata and unknown fields. Reject malformed or ambiguous YAML rather than silently repairing it.

### Metadata policy

Metadata policy expresses editorial expectations, creation interaction preferences, defaults and preferred representation. It is not a mandatory document schema, publication gate or evidence-quality model.

Maintain built-in defaults and optional project-root `studio.toml` configuration. Keep metadata policy independent of resource acquisition requirements and Quarto presentation configuration.

#### Policy configuration

| Configuration section | Responsibility |
| --- | --- |
| `metadata.default` | General editorial expectations |
| `metadata.category` | Category-specific editorial expectations |
| `metadata.defaults` | General metadata defaults |
| `metadata.creation` | Explicit creation questionnaire |
| `metadata.creation.defaults` | Creation-specific metadata defaults |
| `metadata.normalization` | Preferred metadata and resource field ordering |

These configuration concerns remain independent. In particular, editorial expectations do not determine the creation questionnaire.

#### Editorial expectations

Policy may specify:

- Default required and recommended metadata fields.
- Category-specific required and recommended metadata fields.
- Category-specific named image expectations.

Resolve category-specific expectations using case-insensitive category matching. Combine applicable expectations without duplication. Required expectations take precedence over recommended expectations for the same field.

The built-in policy expects title, description, author, date and categories. Representative image and abstract are generally recommended.

Equipment entries have recommended image and abstract expectations. Study entries have a recommended abstract expectation. Creation entries have named before and after image expectations.

Required and recommended expectations distinguish the severity of metadata findings. They do not establish mandatory creation questions.

These expectations describe useful authoring practices. They do not invalidate ordinary narrative documents or prevent rendering or publication solely because an expectation is unmet.

Audit evaluates applicable expectations. Interactive repair uses audit findings to guide subsequent author input.

#### Creation questionnaire

The creation questionnaire is explicitly configured through `metadata.creation.prompt-fields`.

The built-in questionnaire contains only `title`. Configured questionnaires must include `title`.

The fields `image`, `image-alt` and `studio-resources` are excluded from the general questionnaire because their acquisition and association have separate interaction semantics.

The creation questionnaire does not alter editorial expectations. Adding a field to the questionnaire does not make that field a required editorial expectation. Removing an optional field from the questionnaire does not remove its applicable editorial expectations.

Explicit template prompt markers remain independent authoring instructions.

See Notebook management — Capture for creation interaction, precedence and authorization contracts.

#### Metadata defaults

General defaults supply stable authoring values, such as author. They may be applied during creation and supported normalization operations.

Creation-specific defaults supply values applicable only during entry creation, including context-dependent values such as the current local date.

Creation-specific defaults override general defaults during creation. They are not retrospective normalization instructions.

Apply defaults without requiring author interaction unless the corresponding field is explicitly prompted.

Preserve existing authored values. Do not infer historical dates, descriptions, classifications, research results or evidence.

#### Preferred representation

Normalization policy specifies preferred top-level metadata field ordering and preferred resource mapping field ordering.

Field ordering is a representation convention rather than a semantic requirement. Authored YAML remains canonical regardless of its existing field order.

Normalization must not use editorial expectations or creation questionnaires as instructions to invent missing content.

#### Policy boundaries

Metadata policy supports three distinct authoring activities:

- Capture uses explicitly selected creation prompts and applicable defaults.
- Audit evaluates editorial expectations and supported metadata validity.
- Repair collects explicitly supplied or approved semantic changes.

Normalization remains a separate representation-maintenance activity.

Resource acquisition requirements govern properties collected when associating resources. Presentation settings govern rendered output. Neither is a substitute for metadata policy.

Do not introduce a generalized schema engine, mandatory metadata completion workflow or automatic publication gate.

### Audit

Audit is a read-only operation over selected Notebook entries.

Evaluate applicable metadata expectations and supported field validity. Report findings with entry identity, field, severity and explanation. Distinguish required-field deficiencies from recommendations.

Inspect representative image references, image alternative text, recognized resource structures and applicable named image expectations. Local resource checks establish supported path and file conditions, not visual quality, actual image content or publication permission.

Report findings without writing metadata, copying resources, normalizing representation or creating missing files.

Audit is not exhaustive schema validation, native project validation, publication review or evidence evaluation.

### Normalization

Normalization establishes consistent metadata representation without making semantic authoring decisions.

Supported normalization includes preferred field ordering, supported category representation, date representation, configured stable defaults for absent fields and preferred ordering within recognized resource mappings.

Preserve unknown fields and their relative ordering where practical. Preserve resource IDs, resource relationships, existing values and authored narrative. Do not renumber resources or invent missing evidence.

Do not automatically assign historical dates or update `date-modified`. Creation-specific defaults are not retrospective normalization instructions.

Preview proposed changes before application. Require explicit `--apply` to write. Check paths and original document bytes before replacement. Use atomic per-document replacement and report partial failures. An unchanged normalization rerun should be a no-op.

### Repair

Repair makes deliberate changes to authored metadata. It is distinct from normalization because the author supplies or approves changed semantic values.

Support two independent interaction modes:

- Explicit field assignments.
- Interactive policy-guided repair.

Explicit assignments may address ordinary authored metadata, including custom fields. Parse supported YAML-compatible values while applying appropriate validation to known fields. Protect structured resource collections and their identity rules from unrestricted replacement through general metadata repair.

Preview explicit assignments by default. Require `--apply` to write. Do not combine explicit assignments with interactive repair.

Interactive repair uses audit findings to identify fields requiring attention. Offer relevant prompts, allow the author to skip fields and validate supported answers. Preserve fields that are not changed.

After collecting proposed changes, present a preview and request final confirmation. The default is Apply. Explicit cancellation makes no changes. A separate `--apply` is not required to enter interactive repair and does not bypass its final confirmation.

Avoid unnecessary confirmation when no changes are proposed.

### Interactive image repair

Representative image repair may acquire a new local image through the configured camera source and native file-selection dialog.

Select exactly one supported image. Validate the selected path, classify the file and plan safe acquisition. Report the proposed file association before application. A cancelled selection does not require an image replacement.

Collect alternative text when appropriate. Preserve valid existing metadata unless the author changes it.

Coordinate image acquisition and metadata replacement so that an ordinary failure does not leave an unintended association or orphaned newly acquired file. Revalidate the acquisition plan and original document before applying changes.

Reuse identical destination files and reject different-content collisions. Do not delete an existing image file merely because the representative image association changes.

Interactive repair applies per-entry transactions. Batch confirmation does not imply an all-or-nothing transaction across entries.

## Resource architecture

### Model and identity

A resource is an author-owned YAML mapping requiring only positive integer `id` and nonempty string `type`. Optional `filename`, `url`, `title`, `id-name`, `provider`, `provider-id` and arbitrary authored data are allowed. Inline data needs no locator; local and external locators may coexist. Validate known fields when present. Default collection `studio-resources` is a YAML sequence of mappings; native Quarto `resources` is reserved. Recognize default and selected collections and other nonreserved top-level sequences containing mappings with id/type or legacy id/filename markers. Validate entire recognized collections; unrelated sequences without markers are ignored. Avoid ambiguous structures; no registry or migration.

IDs are unique across recognized collections in one entry; allocate maximum plus one, never renumber survivors. Deleted highest IDs may be reused. Optional id-name is unique within the entry, uses letters, digits, underscore or hyphen and is not purely numeric. Names and filenames are case-sensitive. IDs are neither list positions nor CLI entry IDs. Local association identity is filename within collection; external identity is exact URL or supported provider identity within collection. Inline resources have no automatic content deduplication. Preserve existing objects and unknown fields.

### Local acquisition

Keep original files beside the host QMD. Use project-root Git-ignored `studio.toml` with tracked example; named sources resolve explicit directories or Linux XDG directories, configured aliases before built-in aliases. Explicit paths are supported; relative paths resolve against repository root. Do not create or change XDG directories. Source determines initial directory, not type; extension classification is configurable, additive and case-insensitive with generic fallback. Validate malformed configuration and selected sources.

Use native Windows OpenFileDialog from WSL via PowerShell 7 (`pwsh.exe`, STA); Python validates paths and owns copying and association. Multiple selection for collections, single image-classified file for scalar Quarto `image`.

Explicit acquisition selects one numeric entry or new entry, optionally choosing a collection. Successful selection for an existing entry authorizes acquisition without apply; cancellation or empty selection changes nothing. New-entry acquisition remains subject to creation confirmation.

Append records with ID, filename, filename-stem title and type; create missing/null collections. Scalar image replacement requires explicit overwrite authorization or confirmed interactive repair and retains the old file.

Policy-aware creation and interactive repair may use the configured camera source to acquire a representative image without a separate explicit acquisition command. Creation offers the optional image decision before opening the native dialog, as specified under Capture.

No unrestricted scalar acquisition editor or collection replacement.

### External acquisition

Accept one HTTP(S) URL per invocation for an existing numeric or new entry, optionally select collection. Reject malformed URLs, credentials and unsupported schemes. Preserve original URL. Classify offline using host boundaries and validated identifiers: common YouTube watch/share/embed/shorts/live, Instagram post/reel and recognizable Facebook post/video/reel forms. Unresolved URLs remain generic webpage references. Provider identity uses provider and identifier, plus effective type where needed (not for YouTube). Ordinary URL acquisition makes no HTTP requests or remote metadata retrieval.

Repeatable string `--property key=value` splits at first equals; reject blank or malformed keys and duplicates. Protect id, filename, url, provider and provider-id; allow nonempty type override and validate id-name. No implicit YAML/JSON conversion. Requirements in `[resource.required]` use provider-specific list, otherwise effective type list, otherwise default; no merging. Absent configuration defaults to title; explicit empty list is valid. Derived and explicit nonblank values satisfy requirements; prompt for missing author values in order and reject blank responses. Unavailable protected requirements are errors (including filename before download and unallocated id). Requirements are acquisition-only, not retroactive validity rules. Keep local behavior independent.

Validate entry and collection and detect duplicates before acquisition-specific prompts. Preserve duplicate metadata, document bytes and cache. Reject combinations with local source, overwrite, scalar image selection and unrelated maintenance actions. Collect acquisition prompts before committing the resource association. No generated embed HTML or redundant embed URLs.

### Direct remote raster images

Explicit image acquisition is the network exception. Recognize safe decoded basenames with PNG, JPEG, GIF, WebP, TIFF or BMP extensions in URL path independent of query/fragment. Stage original response bytes; validate HTTP(S) redirect destinations, MIME, format signature and size. Bound response to 25 MiB and use a 20-second socket timeout, not a total deadline. Signature validation is not full decoding. Preserve original URL across redirects and associate local filename only on success. No webpage/social scraping, SVG or video downloading, remote metadata enrichment or conversion.

### Acquisition integrity

Validate all selected destinations before mutation; reject unsafe paths, reserved destinations, symlink escapes and different-content collisions. Reuse identical destination bytes; never modify sources or silently replace physical files. Repeated associations are no-ops. Stage independent bytes and publish without overwriting existing files. Use round-trip YAML editing, detect intervening QMD changes and replace atomically. Recover only newly created files whose identity can be verified; report incomplete recovery. Exclusive access and ordinary failure cleanup, not crash recovery or locking, are the contract. Preserve narrative bytes; unchanged documents remain byte-identical. New-entry acquisition stages the complete folder before rename. Preserve listing cache. No implicit deletion, render, commit or publication.

### Configured sources

Reuse named filesystem roots under `[sources]` in private local `studio.toml`, including `projects`, `camera` and `downloads`. The requested source determines the initial directory of the native file-selection dialog, not the actual source association.

After selection, normalize the returned Windows path into the runtime filesystem representation, resolve the selected file and configured roots, and establish actual filesystem containment. Use path components rather than string-prefix matching. Prefer the most specific containing root; resolve equal-root aliases deterministically, preferring the requested source if it matches, otherwise lexical source-name order. Permit selection outside configured roots; acquire such files as independent local snapshots without automatic refresh. Do not persist absolute external paths.

### Source association

Extend local resource records with optional `source` (configured source name), `source-path` (portable source-relative path) and `refresh` (Boolean authorization). The existing `filename` identifies the colocated copy and may differ from the original basename.

```yaml
studio-resources:
  - id: 1
    type: project
    filename: ornament.xs
    source: projects
    source-path: ornaments/2026/ornament.xs
    refresh: true
```

Record verified source associations during acquisition. Expose source association and refresh controls through existing authoring and visual editing workflows. Validate edited associations before saving. Source association alone does not authorize refresh; only explicit Boolean true does. Missing refresh defaults to false. Existing records without source association remain valid. A source association identifies a location, not stable external file identity.

### Resource lifecycle

Independent resources have no source association. Live resources have an association and refresh enabled. Archived resources retain their association with refresh disabled. These are derived states, not additional metadata fields. Disabling refresh preserves the last captured local bytes; it does not perform a final copy. Re-enabling refresh authorizes replacement with current external contents on a subsequent executing render. Archival does not imply immutable storage, version history or evidence validation. Use Git and ordinary file management for historical preservation.

### Resource refresh

Refresh is format-independent, explicitly authorized, one-way maintenance of a colocated resource. Evaluate authorized refresh in shared template initialization before resource-specific presentation. Keep refresh independent of viewer visibility. Do not require a new CLI command or a mandatory preprocessing pipeline.

For each authorized resource, resolve the named root and validate the relative source path and local destination. Reject absolute or traversing source paths, escapes through symbolic links, invalid local filenames, nonregular sources and source/destination identity. Preserve existing destination containment and collision protections. Compare contents rather than relying exclusively on timestamps. Stage copying and atomically replace only when contents differ; create missing local copies when the source is available. Preserve exact source bytes. Never write back to the original, modify authored metadata or delete a local copy because its source is unavailable.

If refresh fails, preserve the previous local copy and issue a diagnostic without exposing private absolute paths in published output. If no local copy exists, omit unavailable resource-specific content and report the limitation. Continue processing unrelated resources. Builds without external roots or private configuration must remain renderable from committed local copies. A disabled refresh must not access the external source.

Review Quarto execution caching, freeze behavior and asset inclusion so that an executing refresh precedes presentation and published downloads correspond to the same local bytes. Do not promise refresh when execution is skipped. Publication remains separately authorized; live resources must be reviewed before committing or publishing, including native embedded notes and source-relative path information.

## Notebook presentation

### Native template architecture

Presentation is optional and independent of acquisition and metadata maintenance. Direct Markdown and native Quarto references remain valid.

Maintain a shared native presentation template at `notebook/_template.qmd`. Groups may expose it through group-local `_template.qmd` paths. Entries explicitly include the appropriate template.

Use ordinary QMD, Markdown, native HTML and small Python helpers. Keep presentation logic close to its visible document structure.

The template contains an initialization cell followed by independent presentation cells. Initialization establishes the originating document, reads local metadata, resolves presentation settings, performs authorized resource refresh and prepares shared values needed by subsequent sections.

Presentation cells consume that shared context and emit their own output. Their physical order in the template determines document presentation order.

Do not introduce a generalized document renderer, section registry, document layout engine or mandatory context framework. Add reusable helpers where repetition or independent testing warrants them.

Authors may omit the template, combine it with narrative or expand it for local customization.

### Presentation configuration

Keep presentation settings distinct from metadata policy and resource acquisition configuration.

Native Quarto configuration continues to control document rendering, navigation, title blocks, listings and inherited metadata.

Studio-specific presentation settings may be resolved from project configuration, ancestor `_metadata.yml` files and local entry metadata. More specific settings override applicable inherited settings.

Use the `studio-presentation` namespace for optional Studio presentation controls.

Support three presentation modes:

| Mode | Purpose |
| --- | --- |
| `normal` | Ordinary presentation using applicable category, availability and section settings |
| `all` | Display applicable available sections without ordinary category restrictions |
| `diagnostic` | Inspect presentation sections and resource availability, including missing content |

Presentation modes affect output, not authored metadata or resource validity.

Do not treat inherited Quarto metadata as equivalent to local authored resource metadata.

### Material transformation

Material transformation presents a relationship between before and after states using named supporting images.

Use resource `id-name` values `before` and `after` to identify the intended images. These names express authored roles, not list positions or filenames.

Normal presentation may enable this section for Creation entries. Resolve the named images from actual stored resource metadata and available locators.

Do not infer a transformation from unrelated images, timestamps or filename order. Report ambiguous named resources rather than silently choosing one.

When a transformation is presented, exclude its participating images from the supporting image gallery to avoid redundant presentation.

Determine transformation participation independently of the physical order of the transformation and gallery cells.

### Supporting images

Present available supporting image resources from `studio-resources`.

Use existing supported colocated files for image presentation. Never substitute an external image URL for a missing local image. Report unavailable local images through audit and applicable presentation diagnostics. Preserve authored titles and descriptive metadata; retain external URLs as source references. The `filename` field identifies the local asset, `url` identifies the original external resource and `url-parent` identifies its contextual webpage.

Arrange images using configurable native Quarto lightbox cards, with titles above images, contextual source links and optional notes. Gallery presentation does not require a separate generated asset collection.

Avoid duplication of images already participating in the material transformation section.

Representative image metadata and supporting image resources remain distinct authoring concepts.

### Project files

Present available associated project files through appropriate local links or download references.

Native fabrication projects are saved configurations, not evidence that a process was executed successfully.

Explicitly associated supported native projects may be interpreted by independent read-only presentation cells. Project links and viewers consume the same colocated copy. Resource refresh is governed separately by the resource architecture. Do not import unrelated projects or persist extracted metadata during presentation.

Verify actual asset inclusion and download behavior separately from resource association.

### XS projects

Provide an independent XS viewer Python cell in the shared Notebook template. Identify associated local resources classified as `project` with an `.xs` extension (case-insensitive). Consume only the colocated copy, never the external source directly. Use the existing `lowkey_xs` extraction interface and small presentation helpers; do not introduce another native parser or generalized viewer framework.

For each available XS file, present its local filename, available equipment and project notes. Support independent opt-out of embedded notes. For each canvas, present its title, available material and processing mode, followed by tables grouped by saved processing module and operation. Include one row per resolved configuration with processing state, object count and relevant saved settings. Select columns from explicitly relevant parameters for the technology and operation, using established labels, units and applicability. Preserve raw settings in extraction; distinguish missing, unknown and inapplicable values without inventing defaults. Present enabled and ignored configurations normally; include hidden configurations in diagnostic mode. Exclude obsolete artwork references and alternative shadow bindings from current configurations. Preserve saved module designations without inferring installed hardware or execution. Do not infer one technology per native layer or one material per project.

Use existing presentation configuration, visibility and diagnostic conventions. Escape native text appropriately. Handle unavailable, malformed or unsupported files independently. Preserve existing project links. Defer explicit layer visualization, artwork previews, interactive tables and cross-project comparisons until justified. Saved fabrication configuration is not evidence of execution.

### Video resources

Present local video resources using appropriate browser media controls and fallback links.

Present supported YouTube resources using native Quarto video shortcodes and other external videos using appropriate links. Present video titles as headings and optional notes before media. Verify actual provider playback separately from generated markup.

Do not harvest remote metadata, download videos or generate persistent embed markup during rendering.

Browser playback and provider embedding may require network access. Distinguish successful rendering from successful playback.

### Additional presentation

Optional small Python helpers may read originating local YAML, look up actual numeric or named resource IDs and emit Markdown for lists, tables, local media and external links.

Reuse shared Notebook queries for related entries where useful. Do not introduce a parallel selector language.
### References

Present explicitly classified `reference` resources using available local or external locators, titles and optional notes. Reference classification expresses author intent; it does not automatically reclassify ordinary webpages or establish a bibliography schema.


Develop additional sections and thematic views from demonstrated content needs rather than speculative document classes.

### Presentation integrity

Rendering consumes stored metadata and authorized resources without modifying authored QMD or acquisition configuration. Only explicitly refresh-enabled local resource copies may be created or replaced under the resource refresh contract.

Preserve native Quarto headings, table of contents, listings, links and asset handling.

Resource association alone does not establish renderability, publication permission or successful asset inclusion.

Verify narrative, structured and hybrid rendering. Verify actual execution context, generated HTML, local assets and browser behavior where applicable.

No mandatory shortcode, generated QMD body, general template engine or render-time metadata harvesting.

## Native fabrication integration

Native fabrication projects are ordinary associated resources. Acquire selected files through existing resource workflows or maintain colocated files manually. Optional external source association and refresh follow the resource architecture. Never implicitly scan private workspaces. Preserve native bytes; exact content hashes establish identical copies, while embedded IDs and filenames are clues rather than stable identities.

The native file is authoritative for its saved fabrication configuration. Authored QMD describes inquiry, preparation, observations, results and interpretation. Do not maintain a software-owned fabrication YAML namespace, derived metadata synchronization state or intermediate fabrication records.

`lowkey_xs` owns read-only extraction, inspection and comparison of supported XS files. Preserve active device and mode, artwork, visibility, exclusions, profile overrides, actual material, technology and operation relationships, parameter applicability and unknowns. Do not infer Cartesian combinations. `lowkey_studies` owns resource acquisition, refresh and presentation helpers; Quarto owns rendering. Presentation consumes local resource copies and generates derived content at render time. Preserve regression fixtures and distinguish saved configuration from execution evidence, material compatibility and successful fabrication.

## Research and education

Preserve observations, dates, settings, units, materials, preparation, equipment, outcomes and uncertainty. Distinguish external inspiration, local evidence and saved configuration. Roadmaps express intentions; retain detailed UV roadmap. Missing evidence is not incompatibility. Recipes require evidence and limitations; ATOMM Materials Lab is optional. Support artistic inquiry and education without mandatory schemas. Develop thematic views from actual content, not inferred combinations. Verify material compatibility, extraction, optical safeguards, fire precautions and supervision.

## Website and publication

Quarto owns rendering, navigation, search, RSS and layout; CSS/SCSS styles and EJS formats native listings. Render to `docs/`; intended Pages source `main:/docs` subject to verification. Preserve CNAME, canonical URL, sitemap, RSS and explicit LLC link; STUDIO brand and Dark Workshop palette distinguish sites. Capabilities introduces effects, processes, materials and equipment; Notebook catalogs evidence; Research organizes investigations; Projects may curate local work. Link authoritative entries instead of duplicating them. Distinguish installed equipment, tested processes and exploratory possibilities. Do not imply public walk-in access or guaranteed feasibility. Review accessibility and mobile/desktop presentation.

Working collections may be external. Only explicitly authorized content enters public repository; Git history is public even when Quarto excludes content. No private designs, student data, credentials or unauthorized assets. Acquisition permission is not publication permission. Review output before authorized publication. Licensing requires human approval.

## Software boundaries and integrity

Keep discovery/query, configuration, external interfaces, policy resolution, audit, planning, metadata editing, filesystem application, presentation and CLI orchestration separable.

Prefer typed functions and existing dependencies. Native extraction remains read-only. Reject duplicate YAML keys; preserve unknown fields and authored bytes where unchanged.

Atomic per-document replacement is not a batch transaction or durability guarantee. Interactive authorization does not replace validation, collision checking or ordinary failure recovery.

Keep authored source editing independent of rendering. Only explicitly authorized local resource refresh may modify resource copies during rendering. Do not perform implicit import, derived metadata synchronization, publication or evidence review.

Preserve regression evidence independently of curated Notebook content. Testing and delivery practices are specified in PROMPTS; implementation progress and known coverage gaps belong in CHANGEPLAN.
