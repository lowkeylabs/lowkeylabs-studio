# Change Plan

## Approach

Capture real content now. Implement small independently verifiable slices; no mandatory templating, new CMS or schema. Preserve prior work and distinguish implemented behavior from plans. Check off only verified or explicitly accepted work.

Accepted implementation HEAD: `a99e5c0195e96ec6792ef7e5cc24e62113970297`. User verified 579 tests, Pyright and Ruff. N4.10.9 also passed manual Windows acquisition and complete site rendering with HTML review. N4 remains open for N4.11 before N5.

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
  - [x] N4.9 Documentation reconciliation consolidated in N4.10.11.
  - [x] N4.10 Additive resource acquisition (implementation and documentation accepted).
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
    - [x] N4.10.10 Automated end-to-end acceptance using real CLI and temporary repositories, substitute only external dialog boundary; verify repeated acquisition, scalar replacement, cancellation and collisions through CLI lifecycle tests; malformed metadata, intervening edits and failure recovery covered by earlier component tests, not exhaustive end-to-end failure injection. Manual Windows integration remains installation-specific.
    - [x] N4.10.11 Documentation reconciliation committed at HEAD `321af20ccc66f49e2921075eac14da8e806cc6a0`; N4 remains open.
  - [ ] N4.11 Generalized resources and configurable offline URL acquisition.
    - [ ] N4.11.0 Foundational documentation and requirements; delivered for acceptance.
    - [ ] N4.11.1 Generalized resource model, collection recognition, identity and validation; preserve local regression behavior.
    - [ ] N4.11.2 Configuration, URL parsing, property resolution and prompting; prepare validated candidates without persistent mutation.
    - [ ] N4.11.3 Resource association, atomic persistence and CLI integration for existing and staged new entries.
    - [ ] N4.11.4 Automated end-to-end acceptance, including local regression and failure cases.
    - [ ] N4.11.5 Documentation reconciliation and closure; close N4 only after acceptance.
- [ ] N5 (deferred until N4 is complete and the user authorizes progression; reuse N4.10 compatibility proof) Prototype one optional `_template.qmd` with native Quarto include. Test narrative, structured and hybrid entries. If iteration is needed, use a small Python cell reading originating local YAML and emitting Markdown. Verify actual execution directory, environment, headings, TOC, listings and source immutability. Add reusable Python formatting helpers only when repetition warrants them. No generalized template engine or expansion command required.
  - [ ] N5.1 Minimal native include proof of concept.
  - [ ] N5.2 Verify Python execution context and originating document identification.
  - [ ] N5.3 Read local YAML and emit Markdown.
  - [ ] N5.4 Reuse Notebook queries for optional related-entry sections.
  - [ ] N5.5 Verify narrative, structured and hybrid rendering, links, headings, TOC, listings and source immutability.
  - [ ] N5.6 Document verified authoring workflow and close N5.

N4.10 acceptance: one simple command selects and adds resources without explicit apply, preserves authored content and source bytes, never silently replaces files, and supports direct Markdown and proven Python consumption. No custom shortcode, resource deletion editor, cross-entry management, URL capture or XS extraction required.

N4.11 acceptance: mixed local, external and inline resources; offline URL acquisition with configured required properties and explicit overrides; duplicate and cancellation no-ops; existing and staged new entries; preserved authored bytes and listing cache; no local acquisition regressions; tests, Ruff and Pyright green. See ARCHITECTURE.md for the target contract. N5 owns embedding and presentation; remote enrichment is deferred.

Acceptance: ordinary note capture and curation work without XS, Python document execution or a template. Existing entries render and assets remain intact. No implicit private workspace scans or publication. Document actual commands and verification.

N4.10.1: user verified Quarto 1.11.9 with Python 3.14.6; `resources` rejected mappings, `studio-resources` passed rendering, lookup and asset checks. N4.10.2: user verified `pwsh.exe` 7.6.11, network and OneDrive paths, single/multiple selection, cancellation, invalid directory rejection, and sorting persistence across WSL shutdown. Unicode filenames remain unverified. N4.10.3 accepted by user: 490 tests, Ruff and Pyright green at HEAD `dacca8ef4b642c619c2fa696880dcf0f2214dfeb`. N4.10.4 accepted: 524 tests, Ruff and Pyright green at HEAD `72fb465f3c3734ff03c6868315fae30c5a9ad079`. Custom collections are recognized by records containing both id and filename; the selected and default collections are always validated. Names and filenames are case-sensitive; titles default to the filename stem. N4.10.5 accepted: 539 tests, Ruff and Pyright green at HEAD `a29955e1a5f846a2e4d8a627af584e97512aae15`. Copies stage independent bytes in the destination directory and publish via a temporary-file hard link, then remove the temporary name. No source hard links. Requires destination hard-link support and exclusive workspace access; partial completion is reported for later recovery. N4.10.6 accepted by user: tests, Ruff and Pyright green at HEAD `9fd98c3202521207ae64f530c0eb36765db790b6`. Image selection requires one image-classified filename and explicit overwrite for a populated scalar. YAML formatting may normalize; unchanged documents and narrative bytes are preserved.

N4.10.7 accepted: 560 tests, Ruff and Pyright green at HEAD `21b574905b95b2cdba47a2d7386e5b958c98d492`. Recovery removes only reported newly created files whose fingerprints still match, under exclusive workspace access. Changed or unremovable files are reported. No crash recovery or filesystem locking.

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

N4.10.8 accepted: 572 tests, Pyright, Ruff and manual Windows acquisition green at HEAD `85e2fc3adea7211f94ab102ebbd64ff077a8b113`. N4.10.9 stages new entries in a hidden temporary directory and publishes only after successful acquisition; exclusive workspace access remains required. 

N4.10.9 accepted at HEAD `50b80ac9e3fa781110abcb9a80bf53f0dba52471`: 576 tests, Pyright, Ruff, manual acquisition and complete site render green. N4.10.10 accepted at HEAD `a99e5c0195e96ec6792ef7e5cc24e62113970297`: 579 tests, Pyright and Ruff green. N4.10.11 documentation is committed and accepted for progression. N4.11 six-slice strategy is approved; N4.11.0 documentation is pending acceptance. N4 remains open.
