# Architecture

## Purpose and principles

lowkeylabs Studio integrates digital fabrication, materials research, artistic practice and education. Its Notebook preserves inquiry and evidence; its website communicates capabilities and discoveries. Studio and the commercial LLC site have independent builds and explicit cross-domain links.

- Capture first, curate later. Ordinary files and a brief note are sufficient.
- Prefer native Quarto and small reusable Python functions to a CMS, registry, database or generalized engine.
- Preserve human authorship, original evidence, uncertainty and failures. Publication and evidence review are explicit human decisions.
- Separate capture, curation, presentation, native extraction, synchronization and publication. Automate demonstrated needs, not speculative workflows.
- Keep architectural contracts in this document, terminology in DEFINITIONS, collaboration practices in PROMPTS, practical orientation in README and development status in CHANGEPLAN. Build and publication do not require an LLM.

## Notebook information architecture

An entry consists of a regular `index.qmd` and optional colocated resources. Discover entries recursively below `notebook/`, excluding the root landing page and symbolic links. Optional groups include notes (default capture), equipment, examples, fabrications and studies. Groups are locations, not schemas, lifecycle states or taxonomies. Categories describe content independently. Group landing pages and asset hierarchies are optional.

Ordinary QMD is canonical. Narrative, structured and hybrid authoring coexist without formal document classes. Structured YAML may be presented through a group-local `_template.qmd` include; `_metadata.yml` supplies native inherited configuration. Authors may expand includes or add narrative, preserving relative paths and nested include meaning. Prefer native shortcodes, includes, listings and conditional content. Optional Python cells may read originating local YAML using ruamel.yaml and emit Markdown (`output: asis`, `echo: false`). Establish document identity and execution context explicitly; local metadata is not inherited Quarto metadata. Narrative documents need no Python execution. Rendering must not rewrite sources or import assets. No mandatory Jinja2, Lua, JavaScript framework or preprocessing pipeline.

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

Canonical selection uses an exact Notebook-relative directory. Numeric selectors are positive decimal IDs, comma-separated lists and inclusive ascending ranges, without whitespace or leading zeros; deduplicate repeated IDs. They refer to the last full or filtered entry listing, not permanent identity. Save ordered canonical paths in Git-ignored `.lks-listing.json`; even empty listings replace it. Numeric inspection, category inventory, capture, acquisition and relocation preview preserve it. Nonempty relocation application invalidates it before writes; empty, skipped or rejected plans preserve it. Missing cache, invalid IDs and stale selected paths are errors. Unselected stale paths need not be checked. The cache is shared across terminals; replacement at the same path cannot be detected. Use canonical paths when identity matters and avoid concurrent sessions.

## Notebook management

### Capture

Create notes in `notebook/notes/` from `_index.qmd`, a creation template distinct from a render-time include. An optional name supplies slug and default title; otherwise use a timestamp. Resolve top-level scalar `prompt` and list `[prompt]` markers in YAML order before creation. Accept category IDs or names and new names. Preserve template body and defaults, reject collisions and leave no entry on cancellation. Stage new entries with acquired resources before final directory rename.

### Category management

Categories are authored metadata, independent of groups. Inventory counts distinct entries, not occurrences; optional filters use shared queries. Compare field names and values by Unicode casefolding; retain the first spelling in sorted entry-path and authored-list order and sort results by casefolded name. Scalar strings count as one category; missing, null, non-string and blank values are ignored. Preserve whitespace in nonblank values; ambiguous case-equivalent category keys are errors.

Rename, merge and removal operate Notebook-wide without filters. Select source names using CSV, not temporary inventory IDs; rename requires one source. Match case-insensitively, deduplicate affected categories at their first applicable position and preserve unrelated duplicates and non-string values. Removing the last category leaves an empty list; missing matches are no-ops. Preview by default; explicit apply replans. Provide advisory reference hints, not automatic rewrites. Preserve body bytes and unknown fields through round-trip YAML editing. Check original bytes and paths before writes and again before each atomic replacement. Batches may partially succeed; report failures. YAML formatting and removed-item comments may change.

### Entry curation

Move entire entry folders, including nested entries and assets, without rewriting titles, categories, links or evidence. Select exactly one mechanism: numeric IDs, one canonical path or filters for moves; rename requires one numeric entry or canonical path. Moves retain folder names, allow nested/missing parents and permit `.` as Notebook root; rename changes one name within its parent. Reject incompatible actions.

Preview reports planned directories, moves, skips and advisory impacts. Apply explicitly and replan; filters may match different entries at application time. Plans identify paths, not persistent identities or content snapshots. Validate regular source QMD, reject absolute paths, traversal, symlink components, existing destinations including dangling links, descendants, duplicate targets and overlapping selections. Reject invalid rename names. Single-entry planning requires existing parents and rejects no-op moves; batch planning may create missing parents and skip entries already at destination. Empty selections create nothing.

Impact analysis reports conventional published URL changes (including nested entries), potential incoming/outgoing references and ancestor metadata paths. Evaluate links against the complete relocation mapping to avoid warnings for unchanged relative relationships. Reference hints are advisory, not exhaustive dependency analysis or effective inherited configuration. Review templates, assets and published links manually.

Revalidate full plan and each move; use native directory rename, not copy/delete fallback. Internal symlinks move without dereferencing. Create only planned directories, not templates or landing pages. Stop on failure, report completed and pending moves, retain completed work and created directories; no automatic rollback. Assume exclusive workspace access; no filesystem locking or atomic no-overwrite guarantee under races. No automatic redirects, reference repair, render, commit or publication.

## Resource architecture

### Model and identity

A resource is an author-owned YAML mapping requiring only positive integer `id` and nonempty string `type`. Optional `filename`, `url`, `title`, `id-name`, `provider`, `provider-id` and arbitrary authored data are allowed. Inline data needs no locator; local and external locators may coexist. Validate known fields when present. Default collection `studio-resources` is a YAML sequence of mappings; native Quarto `resources` is reserved. Recognize default and selected collections and other nonreserved top-level sequences containing mappings with id/type or legacy id/filename markers. Validate entire recognized collections; unrelated sequences without markers are ignored. Avoid ambiguous structures; no registry or migration.

IDs are unique across recognized collections in one entry; allocate maximum plus one, never renumber survivors. Deleted highest IDs may be reused. Optional id-name is unique within the entry, uses letters, digits, underscore or hyphen and is not purely numeric. Names and filenames are case-sensitive. IDs are neither list positions nor CLI entry IDs. Local association identity is filename within collection; external identity is exact URL or supported provider identity within collection. Inline resources have no automatic content deduplication. Preserve existing objects and unknown fields.

### Local acquisition

Keep original files beside the host QMD. Use project-root Git-ignored `studio.toml` with tracked example; named sources resolve explicit directories or Linux XDG directories, configured aliases before built-in aliases. Explicit paths are supported; relative paths resolve against repository root. Do not create or change XDG directories. Source determines initial directory, not type; extension classification is configurable, additive and case-insensitive with generic fallback. Validate malformed configuration and selected sources.

Use native Windows OpenFileDialog from WSL via PowerShell 7 (`pwsh.exe`, STA); Python validates paths and owns copying and association. Multiple selection for collections, single image-classified file for scalar Quarto `image`. Select one numeric entry or new entry, optionally choose collection. Successful selection authorizes acquisition without apply; cancellation or empty selection changes nothing. Append records with ID, filename, filename-stem title and type; create missing/null collections. Scalar image replacement requires explicit overwrite and retains old file. No general scalar editor or collection replacement.

### External acquisition

Accept one HTTP(S) URL per invocation for an existing numeric or new entry, optionally select collection. Reject malformed URLs, credentials and unsupported schemes. Preserve original URL. Classify offline using host boundaries and validated identifiers: common YouTube watch/share/embed/shorts/live, Instagram post/reel and recognizable Facebook post/video/reel forms. Unresolved URLs remain generic webpage references. Provider identity uses provider and identifier, plus effective type where needed (not for YouTube). Ordinary URL acquisition makes no HTTP requests or remote metadata retrieval.

Repeatable string `--property key=value` splits at first equals; reject blank or malformed keys and duplicates. Protect id, filename, url, provider and provider-id; allow nonempty type override and validate id-name. No implicit YAML/JSON conversion. Requirements in `[resource.required]` use provider-specific list, otherwise effective type list, otherwise default; no merging. Absent configuration defaults to title; explicit empty list is valid. Derived and explicit nonblank values satisfy requirements; prompt for missing author values in order and reject blank responses. Unavailable protected requirements are errors (including filename before download and unallocated id). Requirements are acquisition-only, not retroactive validity rules. Keep local behavior independent.

Validate entry and collection and detect duplicates before prompts. Preserve duplicate metadata, document bytes and cache. Reject combinations with local source, overwrite, scalar image selection and unrelated maintenance actions. Collect prompts before mutation. No generated embed HTML or redundant embed URLs.

### Direct remote raster images

Explicit image acquisition is the network exception. Recognize safe decoded basenames with PNG, JPEG, GIF, WebP, TIFF or BMP extensions in URL path independent of query/fragment. Stage original response bytes; validate HTTP(S) redirect destinations, MIME, format signature and size. Bound response to 25 MiB and use a 20-second socket timeout, not a total deadline. Signature validation is not full decoding. Preserve original URL across redirects and associate local filename only on success. No webpage/social scraping, SVG or video downloading, remote metadata enrichment or conversion.

### Acquisition integrity

Validate all selected destinations before mutation; reject unsafe paths, reserved destinations, symlink escapes and different-content collisions. Reuse identical destination bytes; never modify sources or silently replace physical files. Repeated associations are no-ops. Stage independent bytes and publish without overwriting existing files. Use round-trip YAML editing, detect intervening QMD changes and replace atomically. Recover only newly created files whose identity can be verified; report incomplete recovery. Exclusive access and ordinary failure cleanup, not crash recovery or locking, are the contract. Preserve narrative bytes; unchanged documents remain byte-identical. New-entry acquisition stages the complete folder before rename. Preserve listing cache. No implicit deletion, render, commit or publication.

### Resource presentation

Consumption is independent of acquisition. Direct Markdown and native Quarto references remain valid. Optional small Python helpers may read originating local YAML, look up actual numeric or named IDs and emit Markdown for lists, tables, local media and external links. Reuse shared Notebook queries for related entries; no parallel selector language. Reconstruct provider embeds from stored properties where supported, with fallback links; verify actual browser compatibility. Browser playback may require network access, but rendering does not harvest remote metadata. Verify asset inclusion and native downloads; association alone does not prove publication. No mandatory shortcode, generated QMD body or general template engine.

## Native fabrication integration

Keep explicit import, initialization, inspection, synchronization and validation independent. Optional Git-ignored `local-projects/` may be external; never scan private workspaces implicitly. Copy selected native bytes unchanged; exact hashes establish identical copies, embedded IDs and filenames are clues rather than stable identities. Report ambiguity, changes and collisions. `lowkey_xs` owns read-only extraction; `lowkey_studies` owns maintenance and optional presentation. Preserve active device/mode, artwork, visibility, exclusions, profile overrides, actual material/technology/operation relationships and unknowns; do not infer Cartesian combinations. Saved configuration is not execution evidence.

Support configurable working roots and conservative matching. Synchronization may maintain an explicitly software-owned `fabrication` namespace from zero or more colocated native files; preserve authored data, report failures without erasing valid metadata and make unchanged reruns no-ops. External references are independent and excluded from derived fabrication metadata. Distinguish project drift, metadata drift and evidence applicability; synchronization is not evidence review. Validation is read-only. Composite maintenance must not implicitly import. Introduce semantic fingerprints, reviewed baselines and additional adapters only when justified.

## Research and education

Preserve observations, dates, settings, units, materials, preparation, equipment, outcomes and uncertainty. Distinguish external inspiration, local evidence and saved configuration. Roadmaps express intentions; retain detailed UV roadmap. Missing evidence is not incompatibility. Recipes require evidence and limitations; ATOMM Materials Lab is optional. Support artistic inquiry and education without mandatory schemas. Develop thematic views from actual content, not inferred combinations. Verify material compatibility, extraction, optical safeguards, fire precautions and supervision.

## Website and publication

Quarto owns rendering, navigation, search, RSS and layout; CSS/SCSS styles and EJS formats native listings. Render to `docs/`; intended Pages source `main:/docs` subject to verification. Preserve CNAME, canonical URL, sitemap, RSS and explicit LLC link; STUDIO brand and Dark Workshop palette distinguish sites. Capabilities introduces effects, processes, materials and equipment; Notebook catalogs evidence; Research organizes investigations; Projects may curate local work. Link authoritative entries instead of duplicating them. Distinguish installed equipment, tested processes and exploratory possibilities. Do not imply public walk-in access or guaranteed feasibility. Review accessibility and mobile/desktop presentation.

Working collections may be external. Only explicitly authorized content enters public repository; Git history is public even when Quarto excludes content. No private designs, student data, credentials or unauthorized assets. Acquisition permission is not publication permission. Review output before authorized publication. Licensing requires human approval.

## Software boundaries and integrity

Keep discovery/query, configuration, external interfaces, planning, metadata editing, filesystem application and CLI orchestration separable. Prefer typed functions and existing dependencies. Native extraction remains read-only. Reject duplicate YAML keys; preserve unknown fields and authored bytes where unchanged. Atomic per-document replacement is not a batch transaction or durability guarantee. Preserve regression evidence independently of curated Notebook content. Testing and delivery practices are specified in PROMPTS; implementation progress and known coverage gaps belong in CHANGEPLAN.
