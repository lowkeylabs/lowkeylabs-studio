# Architecture

## Purpose and boundaries

lowkeylabs Studio is an open studio laboratory for digital fabrication, materials research, artistic practice and education in Richmond, Virginia. We materialize and memorialize inquiry. Fabrication, research, art and design reinforce one another; education draws on all three.

Studio: https://studio.lowkeylabs.com/; repository: https://github.com/lowkeylabs/lowkeylabs-studio. The separate LLC site, https://lowkeylabs.com/, serves commercial customers. Studio is an initiative of lowkeylabs LLC, not a separate legal entity. Preserve independent builds and explicit cross-domain links.

## Principles

- Capture first, curate later. A brief note is a useful contribution.
- Keep content independent of presentation where useful, without imposing structured authoring.
- Prefer native Quarto and ordinary files over frameworks, databases and registries.
- Preserve evidence, uncertainty, failures, provenance and human authorship.
- Automate repetitive work only when it becomes a demonstrated burden.
- Publication and evidence review remain human decisions; no LLM is required to build the site.

ARCHITECTURE.md governs design; DEFINITIONS.md terminology; CHANGEPLAN.md implementation; PROMPTS.md collaboration; README.md practical use. Read all five at current HEAD before repository work.

## Notebook organization

Entries may reside at any depth below `notebook/`. Five convenient, optional organizational folders are:

| Group | Purpose |
| --- | --- |
| notes | Default capture location for new entries |
| equipment | Machines, stations and infrastructure |
| examples | Interesting work and references found elsewhere |
| fabrications | Locally designed or fabricated work and its native files |
| studies | Sustained or progressively elaborated inquiry |

Groups are locations, not document classes, lifecycle states or a taxonomy. Categories describe content independently. An entry owns its QMD and optional colocated images, videos, native projects, measurements and roadmaps. No mandatory asset hierarchy. Create a note with a title and optional narrative; move the entire folder when a more appropriate location emerges. Preserve authored bytes and local assets; reject destination collisions and review changed URLs, inbound links and inherited configuration. Never infer categories or evidence claims from a move.

The complete Notebook catalog should discover `**/index.qmd` relative to the Notebook root, excluding only the root landing page and symbolic links, and including equipment. Prefer native Quarto metadata-driven listings for relationships; precise authored links remain appropriate. Group landing pages are optional.

At reviewed HEAD `0a4946fd2fd6a63eb8527e2882941dc9aa1022c5`, N1–N2 grouped migration and legacy path correction are present. N3.1 introduces independent recursive catalog discovery; legacy maintenance retains its grouped scope pending separate review.

## Authoring and presentation

Ordinary QMD remains the canonical document. Three approaches coexist without formal document classes:

- Narrative: YAML front matter and ordinary Markdown.
- Structured: authored data in YAML, with an optional `{{< include ../_template.qmd >}}` in the body.
- Hybrid: structured data, optional include and custom Markdown sections.

A group may provide `_metadata.yml` for native inherited Quarto configuration and `_template.qmd` for reusable presentation. Authors can append custom sections or expand the template source into their own QMD. Moving an entry may change the parent template; verify compatibility, preserve or localize presentation if needed. Expansion must preserve relative paths and nested include meaning. Neither operation requires a custom engine.

Prefer native metadata shortcodes, includes, conditional content and listings. For repeated structured lists and tables, prototype Python in an included QMD cell with `echo: false` and `output: asis`. Read the originating document's local YAML using existing ruamel.yaml; verify the execution directory and document path rather than assuming an environment variable exists. Local front matter is not effective inherited Quarto metadata. Emit Markdown, not a parallel HTML document. Rendering must not rewrite sources or import assets. Start with simple functions for optional sections, bullet lists and tables only when repetition warrants them. Verify Python environment, heading/TOC integration, listings and render performance. Narrative QMD must work without Python execution.

Quarto owns publication, navigation, search, RSS and layout. CSS/SCSS owns visual styling; EJS may format native listings. No mandatory Jinja2, JavaScript framework, Lua extension, preprocessing pipeline or generated source copies.

## LKS and maintenance

Retain `lowkey-studies`, `lowkey_studies`, `lowkey_xs` and `lks`. LKS is a convenience for files, not a CMS. First support listing entries, creating minimal notes and explicitly moving complete folders. Prefer object-first, action-last CLI interaction; listing, capture, category maintenance and whole-folder relocation are implemented. Paths are canonical; numeric selections must not silently retarget when listings change. Manual editing and moving remain valid.

Keep native import, initialization, inspection, synchronization and validation independent of capture. Intake is explicit and optional; `local-projects/` is conventionally Git-ignored and may be external. Do not scan private workspaces during render or routine maintenance. Copy selected native bytes unchanged; never silently overwrite. Exact hashes establish identical copies; embedded IDs and filenames are clues, not stable identity. Report ambiguity, changes and collisions. Legacy maintenance retains its grouped discovery scope.

`lowkey_xs` owns read-only native extraction; `lowkey_studies` owns maintenance and optional presentation helpers. Colocated XS files establish saved configurations, not actual execution. External references are independently managed and do not feed derived fabrication metadata. Preserve active device/mode, artwork, visibility, exclusions, profile overrides, material/technology/operation relationships and unknowns; do not infer Cartesian combinations. Preserve native fixtures and extraction regression coverage.

Future synchronization may maintain an explicitly software-owned `fabrication` YAML namespace from zero or more colocated native files. Preserve authored fields and narrative, report failures without erasing valid metadata, and make unchanged reruns no-ops. Distinguish external project drift, metadata drift and evidence applicability; synchronization is not evidence review. Validation is read-only. Defer advanced schemas and comparisons until needed.

## Implemented local resource acquisition (N4.10)

Resource acquisition is additive capture, not general YAML editing or asset management. The Notebook entry remains the unit of organization; the author owns its QMD, metadata and narrative. Independent reusable resources may be ordinary Notebook entries, but acquisition never creates an entry per file. Keep acquired original files beside the host QMD; no mandatory asset directory, database or sidecar.

Use project-root `studio.toml` for workstation configuration, read with standard-library tomllib. Named sources resolve explicit directories or XDG user directories; explicit CLI paths also work. XDG locations are Linux user directories, not necessarily Windows folders. Resolve configured aliases before built-in XDG aliases; distinguish explicit paths from names. Do not change XDG configuration. Keep local configuration Git-ignored and provide a tracked example without private paths. Source determines the initial directory, not the resource type. Infer type from extension with configurable defaults and a generic file fallback.

The object-first CLI is `lks 3 --source=camera`, with optional `--select=PROPERTY` and scalar-only `--overwrite`. Exactly one existing numeric entry or `--new [NAME]` is required; these modes are mutually exclusive. Acquisition preserves the listing cache. The default collection is `studio-resources`; native Quarto `resources` remains reserved for file paths. Other explicitly selected collection properties follow the same additive convention. Native Windows OpenFileDialog launched from WSL using `pwsh.exe` (PowerShell 7, STA; no legacy fallback) returns selected paths only; Python owns validation, copying and metadata updates. Windows owns sorting and view preferences; right-click the file pane to configure them. Persistence across WSL shutdown was verified. Multiple selection is normal for collections; single selection for the native Quarto scalar `image`. Successful selection authorizes acquisition without `--apply`. Escape, Cancel, empty selection or failure before application leaves the entry unchanged. No secondary resource listing/cache, custom gallery or drag-and-drop interface.

For local acquisition, the collection is a YAML sequence of mappings, with each newly acquired record initially containing `id` (positive entry-local integer), `filename` (document-relative filename), `title` (filename-derived default), and `type`. Optional `id-name` is an author-defined unique word identifier, not purely numeric. Additional properties are author-owned. Allocate numeric IDs sequentially above the current maximum across resource collections in the entry; never renumber surviving objects. This simple allocation can reuse a deleted highest ID; document the limitation and revisit if permanent non-reuse becomes necessary. Numeric resource IDs are not list positions or CLI entry IDs. Reject ambiguous IDs and incompatible collection structures; do not convert arbitrary metadata. Preserve existing objects and their unknown fields. Append by default, including when only one file is selected; create a missing or null collection. No `--append` flag or collection replacement. `image` remains a scalar filename, with explicit `--overwrite` required for a populated value; no implicit scalar/list conversion or general scalar editor.

Validate the complete selection before mutation. Copy original bytes, never modify sources, reuse identical destination files, reject different-content filename collisions and duplicate selected destinations with differing content. Repeated association of an identical file is a no-op preserving authored metadata. Reject unsafe paths, reserved document/configuration destinations and symlink escapes. Detect intervening QMD changes, use round-trip YAML editing and atomic document replacement; clean up only newly created files on failure where safe and report incomplete recovery. No implicit file deletion, render, Git operation or publication. Selecting a file for a public repository requires authorization to store it there, including native embedded content and large media. Scalar replacement does not delete the old file.

Resource consumption is independent of acquisition. Authors can use direct Markdown paths, native Quarto metadata where suitable, or ordinary Python blocks reading the originating QMD's local YAML. N4.10.1 verified the metadata key, local YAML lookup and Markdown/link publication in an isolated Quarto 1.11.9 / Python 3.14.6 proof. General include execution context remains N5 work. Numeric and named lookup must use actual IDs, not array positions. Ordinary Python iteration and filtering suffice initially; add small reusable functions only when useful. No custom shortcode requirement, parallel selector language, mandatory Python execution or generated QMD body. Verify publication of native downloads and media; metadata association alone is not proof of inclusion in rendered output.

Implementation boundaries: `config_loader.py` resolves sources and classifies extensions; `windows_dialog.py` handles native selection and path conversion; `resource_metadata.py` validates collections and allocates IDs; `resource_acquisition.py` plans and copies bytes; `resource_association.py` edits metadata in memory; `resource_transaction.py` coordinates copying, document replacement and recovery. `cli.py` orchestrates these APIs. New-entry acquisition uses `creation.py` and `prompting.py` to stage a complete entry in a hidden temporary directory before final rename.

N4.10 recognized custom collections by records containing both id and filename; N4.11 extends recognition as described below. Selected and default collections are always validated. Names and filenames are case-sensitive. Copies publish independent temporary bytes using destination hard links, requiring filesystem support. Recovery checks reported new files against expected fingerprints before removal. Exclusive workspace access is assumed; no locking, crash recovery or comprehensive concurrency guarantees. YAML formatting may normalize; unchanged documents and narrative bytes are preserved. Unicode filename handling remains manually unverified.

Defer resource deletion/reordering tools, cross-entry references and promotion, XS-specific extraction during capture and reusable presentation to later work. Manual QMD editing remains valid. Existing category and relocation preview/apply semantics are unchanged.

## Implemented generalized resources and URL acquisition (N4.11)

N4.11 extends the accepted local acquisition workflow without changing its commands or copying behavior. A resource is an author-owned YAML mapping with a positive entry-local `id` and nonempty string `type`. `title`, `filename`, `url`, `id-name` and arbitrary additional data are optional. Validate known fields when present; inline notes, observations and measurements need no locator. A mapping may contain both a local filename and an external reference; local acquisition supplies a filename, ordinary URL acquisition supplies a URL, and direct image acquisition supplies both. Preserve existing objects and entry-wide IDs. Recognize the default and explicitly selected collections, and other nonreserved top-level sequences containing resource-shaped mappings with `id` and `type` (also retain legacy `id` and `filename` recognition). Validate the entire recognized collection; unrelated sequences without these markers are not resources. This structural convention can recognize unrelated mappings with the same markers; authors should avoid ambiguous structures. No registry or migration.

URL acquisition uses one HTTP(S) URL per invocation: `lks 3 --url="https://www.youtube.com/watch?v=oAnziJrQTBA"`, optionally `--select=references`, or `lks --new "Intaglio" --url=...`. Preserve the original URL; derive type, provider and provider-id where reliably parseable using standard-library URL parsing. Recognize common YouTube watch/share/embed/shorts, Instagram post/reel and locally parseable Facebook post/video/reel forms. Unknown or unresolved sharing URLs remain usable generic links; default type is webpage. Validate host boundaries and identifiers; reject malformed URLs, credentials and non-HTTP(S) schemes. Ordinary URL acquisition performs no HTTP requests, redirect resolution, metadata harvesting or downloads. Direct raster image acquisition is the explicit network exception described below. No new dependencies. Do not store embed-url or generated HTML. N5 reconstructs presentation from stored metadata and supplies fallback links; browser playback may require network access.

Repeatable `--property key=value` supplies string metadata, including arbitrary nonrequired fields; split at the first equals sign, reject empty keys and repeated keys. Protect `id`, `filename`, `url`, `provider` and `provider-id` from overrides; permit an explicit nonempty type and validate optional id-name uniqueness. Required acquisition properties are configured separately from general resource validity:

```toml
[resource.required]
default = ["title"]

[resource.required.provider]
youtube = ["url", "title", "note"]
instagram = ["url", "title"]
facebook = ["url", "title"]

[resource.required.type]
webpage = ["url", "title"]
image = ["url", "title", "note"]
```

Use provider-specific requirements if present, otherwise effective type-specific requirements, otherwise default; no merging. Missing configuration defaults to title for URL acquisition. An explicit empty list means no additional requirements. Validate configuration and reject requirements for unavailable protected fields rather than prompting for invented identities. Derived and explicit nonblank values satisfy requirements; prompt for missing author-supplied values in configured order, reject blank required values. Configuration changes do not invalidate existing resources. Keep local acquisition behavior unchanged; reusable preparation may support it later.

Validate entry and collection, parse URL and check duplicates before prompting. Within the selected collection, compare provider identity (including subtype where necessary) or exact URL; preserve authored metadata on reacquisition, do not mutate. Local identity remains filename; inline data has no automatic content deduplication. Allocate IDs across recognized collections. Collect all prompts before persistent mutation; cancellation, invalid input and duplicate acquisition leave existing bytes and listing cache unchanged. Reuse round-trip YAML editing, intervening-edit detection, atomic replacement and staged new-entry publication. Ordinary URL acquisition performs no file copying; direct image acquisition downloads and associates a local file. Reject combinations with --source, --overwrite, scalar image selection or unrelated maintenance options; --property is initially URL-only. Preserve exclusive workspace assumptions. No implicit render, Git operation or publication; URLs and authored notes must be authorized for public storage.

Automated tests cover offline parsing, malformed configuration, property precedence, prompts, duplicate aliases, mixed collections, ID uniqueness, cancellation, new-entry staging, image validation, collision and reuse, and local regression behavior using temporary repositories and real CLI acceptance. Actual embed compatibility and reusable presentation belong to N5; remote metadata enrichment is deferred.

Direct remote image acquisition is an explicit exception to offline URL acquisition. Recognize supported raster image extensions (PNG, JPEG, GIF, WebP, TIFF and BMP) from the URL path, independent of query parameters and fragments. Validate the decoded basename. Download original bytes into temporary storage, validate the response, and use the local acquisition transaction to publish the file beside the host QMD. Preserve the supplied URL, including its query string, across redirects; associate the local filename only on successful acquisition. Reuse identical destination bytes and reject different-content collisions.

`resource_download.py` validates HTTP(S) redirect targets, response MIME type and format signatures, with a 25 MiB response limit and a 20-second socket timeout. Signature checks are not full image decoding; the socket timeout is not an overall download deadline. No ordinary webpage or social media scraping, video downloading or SVG acquisition. Publication authorization remains the author's responsibility.

Implementation boundaries: `resource_requirements.py` loads and resolves acquisition requirements independently of the local source and extension configuration in `config_loader.py`; `resource_url.py` classifies URLs and image candidates offline; `resource_preparation.py` validates explicit properties and collects prompts; `resource_external.py` checks duplicates and plans additive association using the existing entry-wide allocation and validation machinery; `resource_download.py` handles direct image retrieval; `resource_transaction.py` coordinates association, copying, intervening-document checks, atomic replacement and failure cleanup. `cli.py` integrates existing-entry and staged new-entry acquisition. No registry or general metadata editor is introduced.

Required protected fields must already be available at preparation time. In particular, requiring `filename` for a remote image currently fails preparation because the filename is associated later; requiring an allocated `id` also fails preparation. Provider identity for providers other than YouTube includes the effective type where applicable, so an explicit type override can affect duplicate identity. Recovery assumes exclusive workspace access and does not guarantee recovery from a process crash.

Accepted implementation baseline: HEAD `af45d2252863896a0f92dc1230ccce033b0a8c16`; user verified 725 tests, Ruff and Pyright. External CLI acceptance substitutes HTTP transport and verifies mixed video/image acquisition, provider aliases, duplicate no-ops, original URL and body preservation, listing cache stability, staged new-entry success/cancellation/failure, invalid MIME/signature, collisions and identical reuse. Dedicated external end-to-end coverage for redirects, intervening document edits, replacement-failure recovery and custom collection selection remains incomplete. Live provider embedding and live HTTP integration have not been established by these tests. N4.11.5 documentation acceptance remains pending; N5 requires explicit authorization.

## Test isolation

Automated acquisition tests substitute the external dialog and HTTP transport boundaries as appropriate. Configuration tests create isolated temporary studio.toml files with explicit test values; neither live workstation configuration nor the tracked example is a test dependency. No automated acquisition test requires live HTTP access. The autouse fixture in `tests/conftest.py` blocks native dialog subprocesses; protocol tests explicitly mock that boundary. No automated test may require manual selection.

Automated tests must be independent of authored Notebook content, generated website output, local project intake and external workspaces. Store required persistent fixtures under `tests/assets/`, version-controlled and authorized for publication. Resolve fixture paths relative to the test module or a shared test fixture directory, never the current working directory. Use pytest `tmp_path` for simulated repositories and all filesystem operations that create or modify data; copy persistent fixtures into temporary directories before modifying them. Never modify the original fixtures. Notebook curation must not invalidate regression tests. Missing required fixtures are errors, not reasons to skip tests or weaken assertions.

## Website and publication

Use native Quarto website rendering to `docs/`, intended Pages source `main:/docs` subject to verification. Preserve CNAME, canonical URL, sitemap, RSS, search and links. STUDIO navbar brand, explicit LLC link and Dark Workshop palette distinguish the sites. Review accessibility, mobile and desktop presentation. Capabilities introduces effects, processes, materials and equipment; Notebook catalogs evidence; Research organizes investigations; Projects may curate local work. Link authoritative entries rather than duplicate them. Distinguish installed equipment, tested processes and exploratory possibilities. Do not imply public walk-in access or guaranteed feasibility.

Working collections may be external; only explicitly authorized resources enter the public repository. Public Git history is public even if Quarto excludes a page. No private customer designs, student data, credentials or unauthorized assets. Render does not publish by itself; review changes before authorized publication. Licensing remains undecided.

## Research and education

Preserve observations, actual dates, settings, units, physical materials, preparation, equipment, outcomes and uncertainty. Distinguish external inspiration from local evidence and saved configuration from successful fabrication. Optional roadmaps express intentions, not completion; retain the existing detailed UV roadmap. Missing evidence is not incompatibility. Recipes require evidence and limitations; ATOMM Materials Lab is an optional destination. Verify material compatibility, extraction, optical safeguards, fire precautions and appropriate supervision. Support artistic inquiry and educational resources without mandatory schemas or invented results.

## Shared selectors

The independent selector engine in `lowkey_studies.selectors` is specified in [SELECTORS.md](SELECTORS.md). `lowkey_studies.notebook.query_entries` compiles expressions before discovery and evaluates local metadata plus a reserved filesystem-derived `group` field. Multiple expressions combine with AND. CLI and future QMD consumers share this API; native Quarto listings are unchanged.

## Implemented capture and category maintenance

`notebook.py` discovers and queries entries using `selectors.py`; `categories.py` derives inventory. `creation.py` copies `notes/_index.qmd`; `prompting.py` resolves top-level prompt markers before creation. The creation template differs from the optional render-time `_template.qmd`.

`frontmatter.py` provides read-only parsing and in-memory round-trip editing. `category_edit.py` transforms values; `category_preview.py` computes exact before/after bytes and conservative reference hints; `category_apply.py` checks paths and original bytes before writing. `cli.py` orchestrates these APIs. Preview is default; application is explicit. No reference is rewritten automatically. Replacement is atomic per document using a temporary sibling file with preserved permission bits; batches are not transactional.

## Implemented whole-folder curation

`notebook.select_entry` selects exact Notebook-relative paths. `selection.py` resolves explicit paths or metadata filters; `listing_cache.py` saves ordered canonical paths in the Git-ignored repository-local `.lks-listing.json`; `numeric_selection.py` resolves one-based IDs, lists and inclusive ranges against that snapshot. Full and filtered entry listings replace it, including empty listings. Numeric inspection, category inventory and relocation previews preserve it. Nonempty relocation application clears it before writes. The cache is shared across sessions and is not an identity registry.

`move_plan.py` and `move_apply.py` validate and rename individual directories. `batch_move_plan.py` validates the complete selection, records skipped entries and missing destination parents. `move_impact.py` analyzes URLs, simple references against the complete mapping, and ancestor metadata. `batch_move_apply.py` revalidates, creates missing parents and applies moves in deterministic order, reporting completed and pending operations on failure. All CLI moves use the batch API; rename remains single-entry. Select with a numeric expression, one `--entry PATH`, or repeatable `--filter` for moves. Preview by default; append `--apply` to execute. No content rewriting, automatic group configuration, copy/delete fallback or rendering. Plans are path-based, not snapshots; batches are nontransactional and assume exclusive filesystem access. See [CURATION.md](CURATION.md).

