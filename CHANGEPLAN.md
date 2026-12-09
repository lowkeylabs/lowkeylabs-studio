# Change Plan

## Approach

Capture real content now. Implement small independently verifiable slices; no mandatory templating, new CMS or schema. Preserve prior work and distinguish implemented behavior from plans. Check off only verified or explicitly accepted work.

Last reviewed implementation HEAD: `af45d2252863896a0f92dc1230ccce033b0a8c16`. User accepted N4.11.4 with 725 tests, Ruff and Pyright green. N4.11.5 documentation reconciliation is pending acceptance. Groups are optional conventions.

## Immediate priority — Notebook capture and curation

- [x] N0 Review and accept the five revised foundational documents together.
- [x] N1 Migrate existing authorized entries to `notebook/{notes,equipment,examples,fabrications,studies}/<entry>/`. Preserve assets and native files; distinguish external examples from local fabrications using actual evidence. Repair links and render/resource rules. Use native listings with explicit entry depth; complete Notebook catalog includes equipment. Verify landing pages/templates are not entries.
- [x] N2 Correct legacy Python root and entry-depth assumptions in import, matching and initialization; retain package and CLI names and read-only inspection. Audit tests and run `make verify`.
- [x] N3 Add LKS listing, filtering and template-driven capture. Paths are canonical; numeric IDs are display-only until safe selection is implemented.
  - [x] N3.1 Recursive read-only listing of regular index.qmd files at any depth, excluding root landing page and symlinks. Verified locally.
  - [x] N3.2 Reusable metadata selectors and Notebook queries.
    - [x] N3.2.1 Predicate grammar.
    - [x] N3.2.2 Boolean composition.
    - [x] N3.2.2a Substring matching.
    - [x] N3.2.3 Notebook query API and CLI integration; verified locally.
  - [x] N3.3 Dynamic category discovery and counts; verified locally.
  - [x] N3.4 Copy notes/_index.qmd, using a timestamp folder or slug of the optional --new argument; preserve body and defaults, reject collisions; verified locally.
  - [x] N3.5 Prompt scalar `prompt` and list `[prompt]` fields in YAML order; optional argument defaults title; allow existing and new categories; cancellation leaves no entry; verified locally.
  - [x] N3.6 CLI integration; verified locally.
  - [x] N3.6.1 YAML quoting and Quarto compatibility; verified locally.
  - [x] N3.7 Category maintenance before N4 and N5.
    - [x] N3.7.1 Reusable round-trip YAML editing, preserving document body.
    - [x] N3.7.2 Rename, merge and remove categories with case-insensitive matching and deduplication.
    - [x] N3.7.3 Preview changes and report references in listings and selectors; no implicit rewrites.
    - [x] N3.7.4 CLI integration, explicit apply and acceptance tests.
  - [x] N3.8 Implementation closeout; documentation reconciled in N4.6.
    - [x] N3.8.1 Initial documentation reconciliation; superseded by N4.6.
    - [x] N3.8.2 Atomic per-document replacement, permissions, cleanup and failure tests.
- [ ] N4 Add explicit whole-folder curation between arbitrary directories. Preserve bytes, reject collisions, report link/URL and inherited-template implications. Manual moves remain supported.
  - [x] N4.1 Canonical entry selection (338 tests).
  - [x] N4.2 Move and rename planning (354 tests).
  - [x] N4.3 Advisory impact reporting (359 tests).
  - [x] N4.4 Explicit application (368 tests).
  - [x] N4.5 CLI integration (379 tests).
  - [x] N4.6 Initial combined N3/N4 documentation reconciliation; superseded by N4.9.
  - [x] N4.7 Unified entry selection.
    - [x] N4.7.1 Reusable selection API.
    - [x] N4.7.2 Repository-local listing cache.
    - [x] N4.7.3 Numeric IDs, lists and ranges (422 tests).
    - [x] N4.7.4 Positional CLI selection.
    - [x] N4.7.5 Automated CLI acceptance (439 tests).
  - [x] N4.8 Batch relocation.
    - [x] N4.8.1 Batch planning.
    - [x] N4.8.2 Missing destination directory planning and creation.
    - [x] N4.8.3 Batch-aware impact reporting.
    - [x] N4.8.4 Application and partial failure reporting (472 tests).
    - [x] N4.8.5 CLI integration and automated acceptance.
  - [x] N4.9 Documentation reconciliation accepted; superseded by N4.10.11.
  - [x] N4.10 Additive local resource acquisition (accepted).
    - [x] N4.10.0 Reconcile foundational documentation and acceptance criteria; review and accept this plan.
    - [x] N4.10.1 Isolated Quarto proof: resolve `resources` naming conflict, load originating local YAML from Python, retrieve by numeric ID and optional ID-name, emit Markdown, verify linked images, video and native downloads in output; no source rewrites. Record actual environment and chosen metadata key.
    - [x] N4.10.2 Native Windows OpenFileDialog proof from WSL: initial directories, single/multiple selection, Unicode/spaces, Windows/WSL conversion, OneDrive/network paths, cancellation versus errors.
    - [x] N4.10.3 Project-root studio.toml, tracked example and ignore policy; explicit paths, configured aliases and XDG resolution; configurable extension classification. Test absent/malformed configuration and unavailable sources.
    - [x] N4.10.4 Resource metadata and identity: list of mappings, sequential entry-local IDs, optional unique ID-name, filename-derived title and type; validate existing structures without rewriting authored objects.
    - [x] N4.10.5 Safe local acquisition planning and copying: original bytes, identical reuse, collision and path validation, no source mutation, reserved destination protection.
    - [x] N4.10.6 Round-trip additive YAML association and scalar image replacement; duplicate no-op, incompatible types rejected, preserve comments/body/unknown fields.
    - [x] N4.10.7 Integrated acquisition, intervening-edit detection, atomic QMD replacement and safe failure cleanup; report incomplete recovery.
    - [x] N4.10.8 CLI integration: one entry, --source, optional --select and scalar-only --overwrite; implicit apply on successful selection, cancellation no-op. Preserve existing listing/cache and maintenance semantics.
    - [x] N4.10.9 Acquisition during new entry creation; gather selection before creating entry, cancellation leaves no entry.
    - [x] N4.10.10 Automated end-to-end acceptance using real CLI and temporary repositories, substitute only external dialog boundary; verify repeated acquisition, scalar replacement, cancellation, collisions, malformed metadata, concurrent edits and failure recovery. Manual Windows integration remains installation-specific.
    - [x] N4.10.11 Reconcile documentation and closeout after verification and acceptance.
  - [ ] N4.11 Generalized resources and configurable URL acquisition (active).
    - [x] N4.11.0 Generalized resource model and configurable URL acquisition architecture; six delivery slices approved.
    - [x] N4.11.1 Generalized resource model, collection recognition, identity and validation. Require only id and type; allow local, external, inline and combined locators; preserve local acquisition behavior and entry-wide identity. User accepted all tests green.
    - [x] N4.11.2 Configurable acquisition preparation: ordered provider/type/default requirements, offline URL classification, raster image candidate recognition, repeatable string key=value properties, protected fields and prompting. Produce a validated candidate without persistent mutation or network access. Tests use isolated temporary studio.toml files, never live configuration or the tracked example. Accepted: 679 tests, Ruff and Pyright green.
    - [x] N4.11.3 Integrated acquisition: entry-aware validation and duplicate detection before prompting, ID allocation, additive association, atomic persistence, existing and staged new-entry CLI integration. Load source/type configuration and acquisition requirements separately. Support one --url per invocation, repeatable --property and optional --select; reject incompatible local-source and scalar-image modes. Explicit direct raster image acquisition downloads validated original bytes into the entry directory, preserves the supplied URL and records the local filename. Bound download size and use a socket timeout, validate redirects and filenames, reuse identical bytes, reject collisions, and recover from failures without changing authored content or cache. Accepted: 717 tests, Ruff and Pyright green.
    - [x] N4.11.4 Automated end-to-end acceptance using real CLI and temporary repositories. Verify mixed video/image acquisition, provider aliases, explicit properties, duplicate no-ops, listing cache preservation, new-entry image acquisition and cancellation, invalid MIME/signature, collisions and identical-file reuse. Substitute HTTP transport; no live network or workstation configuration dependencies. Accepted: 725 tests, Ruff and Pyright green.
    - [ ] N4.11.5 Reconcile foundational documentation, actual commands and verification; close N4 only after acceptance. N5 requires explicit user authorization. Documentation replacement supplied for review; acceptance pending.
- [ ] N5 (deferred until N4 closure and user authorization; reuse N4.10 compatibility proof) Prototype one optional `_template.qmd` with native Quarto include. Test narrative, structured and hybrid entries. If iteration is needed, use a small Python cell reading originating local YAML and emitting Markdown. Verify actual execution directory, environment, headings, TOC, listings and source immutability. Add reusable Python formatting helpers only when repetition warrants them. No generalized template engine or expansion command required.
  - [ ] N5.1 Minimal native include proof of concept.
  - [ ] N5.2 Verify Python execution context and originating document identification.
  - [ ] N5.3 Read local YAML and emit Markdown.
  - [ ] N5.4 Reuse Notebook queries for optional related-entry sections.
  - [ ] N5.5 Verify narrative, structured and hybrid rendering, links, headings, TOC, listings and source immutability.
  - [ ] N5.6 Document verified authoring workflow and close N5.

N4.10 acceptance: one simple command selects and adds resources without explicit apply, preserves authored content and source bytes, never silently replaces files, and supports direct Markdown and proven Python consumption. No custom shortcode, resource deletion editor, cross-entry management, URL capture or XS extraction required.

Acceptance: ordinary note capture and curation work without XS, Python document execution or a template. Existing entries render and assets remain intact. No implicit private workspace scans or publication. Document actual commands and verification.

N4.10.1: user verified Quarto 1.11.9 with Python 3.14.6; `resources` rejected mappings, `studio-resources` passed rendering, lookup and asset checks. N4.10.2: user verified `pwsh.exe` 7.6.11, network and OneDrive paths, single/multiple selection, cancellation, invalid directory rejection, and sorting persistence across WSL shutdown. Unicode filenames remain unverified. N4.10.3 accepted by user: 490 tests, Ruff and Pyright green at HEAD `dacca8ef4b642c619c2fa696880dcf0f2214dfeb`. N4.10.4 accepted: 524 tests, Ruff and Pyright green at HEAD `72fb465f3c3734ff03c6868315fae30c5a9ad079`. Custom collections are recognized by records containing both id and filename; the selected and default collections are always validated. Names and filenames are case-sensitive; titles default to the filename stem. N4.10.5 accepted: 539 tests, Ruff and Pyright green at HEAD `a29955e1a5f846a2e4d8a627af584e97512aae15`. Copies stage independent bytes in the destination directory and publish via a temporary-file hard link, then remove the temporary name. No source hard links. Requires destination hard-link support and exclusive workspace access; partial completion is reported for later recovery. N4.10.6 associates document bytes in memory using round-trip YAML; accepted. Image selection requires one image-classified filename and explicit overwrite for a populated scalar. YAML formatting may normalize; unchanged documents and narrative bytes are preserved.

N4.10.7–11 accepted: integrated copying and atomic association, CLI integration, staged new-entry creation, automated acceptance and documentation closeout. User verified 579 tests, Ruff and Pyright at `a99e5c0195e96ec6792ef7e5cc24e62113970297`; manual Windows acquisition and complete site rendering were also accepted during N4.10.9. Documentation committed at `321af20ccc66f49e2921075eac14da8e806cc6a0`. Recovery assumes exclusive workspace access; no crash-recovery guarantee.

N4.11 acceptance: local acquisition remains regression-free; local, external and inline resources coexist. Provider requirements override type requirements, which override defaults without merging; explicit empty lists are valid. Requirements apply only at acquisition, not retroactively. Preserve original URLs and authored metadata. Recognize supported direct raster images offline from the URL path (PNG, JPEG, GIF, WebP, TIFF and BMP); actual network access is limited to explicit image acquisition. Validate response bytes, retain original URL across redirects and record filename only after successful acquisition. No SVG downloading, webpage image extraction, social media scraping, video downloading, remote metadata enrichment or embed generation in N4.11. Publication permission remains the author's responsibility. All configuration and HTTP tests are isolated from live configuration and internet resources. Run full pytest, Ruff and Pyright before acceptance.

N4.11 verification history: N4.11.2 accepted at `b8ffcffb349dd91361e32e7c965de7e79d27db88` (679 tests); N4.11.3 accepted at `7647887c912f3f752de4fafa1bfef885ac504c24` (717 tests); N4.11.4 accepted at `af45d2252863896a0f92dc1230ccce033b0a8c16` (725 tests). Ruff and Pyright were green at each accepted baseline.

N4.11 limitations: direct image acquisition checks MIME and file signatures, not full image decoding. The 25 MiB size limit and 20-second socket timeout do not establish a total download deadline. HTTP(S) redirects are validated; the original URL is retained. Configuration requirements for unavailable protected fields, including filename before image download, are rejected. Exclusive workspace access remains required; no crash recovery or filesystem locking. Additional external CLI acceptance coverage for custom collections, redirect handling, intervening document edits and recovery after document replacement failure remains unverified by the N4.11.4 acceptance file. These limitations do not negate the accepted implementation baseline. No live provider embedding or live HTTP integration is claimed.

N5 will consume the stored resource metadata, including local images and external provider references, through optional native Quarto/Python presentation. Verify provider embedding separately; no render-time metadata harvesting.

## Studio website workstream (S0–S4)

Retain prior completed work: S0 foundational/site alignment; S1 native theme, home, canonical URL and navigation; S2.0.1–3 initial Notebook rename, Quarto path changes and foundational alignment. Prior checks are historical, not verification of the new migration. The N work above supersedes the immediate S2.0.4 path correction scope. Do not reopen the entire website design.

- [x] S2.0.4 Complete N1–N2 and verify default paths and zero-XS entries.
- [ ] S2.0.5 Review legacy URLs/feed, CNAME, fixture visibility, clean render and live deployment when authorized.
- [ ] S2.1–2.3 Review existing equipment profiles and equipment capabilities listing against actual inventory and grouped paths.
- [ ] S2.4–2.6 Develop useful materials/processes/effects views, cross-links and collaboration guidance from actual content; add About when warranted.
- [ ] S3.1–3.3 Curate representative projects, improve Notebook summaries and connect Research/Capabilities through native listings or precise links.
- [ ] S4.1–4.2 Review public assets, licensing, attribution, privacy, accessibility, native downloads and maintenance workflow; verify live site only after authorization.

Acceptance: visitors discover actual equipment, creative possibilities and evidence without assuming public access or guaranteed feasibility. Independent LLC and Studio builds remain intact.

## Deferred maintenance and research phases

These retain the earlier phase identifiers and intent. They are not prerequisites for N1–N5 or everyday authoring.

### Phase 9 — Native maintenance and metadata

- [ ] 9.1 Configurable roots, external working collections and conservative identity matching.
- [ ] 9.2 Minimal software-owned YAML based on fixtures, preserving actual material/technology/operation associations.
- [ ] 9.3 Synchronize zero or more colocated XS files, handling additions/removals/renames/errors without erasing valid metadata.
- [ ] 9.4 Optional external references, excluded from derived metadata.
- [ ] 9.5 Read-only validation and explicit comparisons.
- [ ] 9.6 Semantic differences and reviewed evidence baselines when justified.
- [ ] 9.7 Document sync/validate commands when implemented.

Acceptance: deterministic, non-destructive maintenance; no inferred evidence or mandatory native files; external references independent; unchanged reruns no-op.

### Phase 10 — Integrated maintenance and publication

- [ ] 10.1 Optional composite initialization/synchronization, never implicit import.
- [ ] 10.2 Selective summaries and derivatives when useful.
- [ ] 10.3 Exercise manual authorized publication from working collections.
- [ ] 10.4 Verify clean checkout render, links, privacy and source immutability.

### Phase 11 — Thematic views

- [ ] 11.1 Native listings for meaningful themes.
- [ ] 11.2 Comparisons/galleries only when actual content warrants them.
- [ ] 11.3 Exercise mixed technologies without imposing new storage hierarchies.

### Phase 12 — Roadmaps and research coverage

- [ ] 12.1 Preserve detailed UV roadmap; simplify future roadmaps when useful.
- [ ] 12.2 Document actual material/technology inquiries.
- [ ] 12.3 Coverage from evidence, not inferred Cartesian combinations or placeholders.

### Phase 13 — Continued development

- [ ] 13.1 Capture actual observations, including unsuccessful experiments.
- [ ] 13.2 Elaborate tested methods, art and educational resources.
- [ ] 13.3 Reproducible CI/rendering if warranted; verify Pages settings before changes.
- [ ] 13.4 Resolve licensing and contribution policy before broad reuse.

Defer registries, advanced schemas, generalized templating, redirects automation, native format adapters and evidence grading until actual use justifies them.
