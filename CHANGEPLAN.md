# Change Plan

## Approach

Implement the vision in ARCHITECTURE in small independently verifiable slices. Capture real content now. Record progress, acceptance, limitations and deferred work here; do not update other foundational documents merely to reflect milestone status. Git records revision history. Check off only verified or explicitly accepted work.

## Current priority

- [x] N4.11.4 External acquisition automated acceptance: user verified 725 tests, Ruff and Pyright green.
- [ ] N4.11.5 Documentation closeout: prior reconciliation committed; user requested consolidation of eight documents into five. Review consolidated architecture, glossary, collaboration guide, README and roadmap; retire specialized category, curation and selector documents after checking references. Accept documentation before closing N4.
- [ ] N4 closure: confirm documentation acceptance and record any remaining limitations; no new implementation required solely for consolidation.
- [ ] N5: deferred until explicit user authorization after N4 closure.

## Completed Notebook development

- [x] N0 Foundational design review.
- [x] N1 Grouped Notebook migration, authorized assets, links and listings.
- [x] N2 Legacy root/depth corrections; retain package and extraction interfaces.
- [x] N3 Discovery, selectors, capture and category management.
  - [x] N3.1 Recursive catalog.
  - [x] N3.2 Predicate grammar, Boolean composition, substring matching and query integration.
  - [x] N3.3 Category inventory.
  - [x] N3.4–6 Template-driven creation, prompts, CLI and Quarto-compatible YAML.
  - [x] N3.7 Category editing, preview, references, explicit apply and CLI acceptance (327-test baseline).
  - [x] N3.8 Atomic replacement, cleanup and closeout.
- [ ] N4 Curation and resource acquisition (implementation accepted; documentation closeout pending).
  - [x] N4.1–5 Canonical selection, planning, impact, application and CLI (338/354/359/368/379 tests).
  - [x] N4.6 Documentation reconciliation.
  - [x] N4.7 Unified selection, cache, numeric ranges and CLI acceptance (439 tests).
  - [x] N4.8 Batch planning, directory creation, impact, partial failure and CLI acceptance (472-test application baseline).
  - [x] N4.9 Documentation reconciliation.
  - [x] N4.10 Local resource acquisition.
    - [x] N4.10.0 Design and acceptance plan.
    - [x] N4.10.1 Quarto metadata and Python consumption proof.
    - [x] N4.10.2 Windows dialog proof.
    - [x] N4.10.3 Local configuration and extension classification (490 tests).
    - [x] N4.10.4 Resource identity and validation (524 tests).
    - [x] N4.10.5 Safe original-byte copying (539 tests).
    - [x] N4.10.6 Round-trip association and scalar replacement.
    - [x] N4.10.7–9 Integrated transaction, CLI and staged new-entry acquisition.
    - [x] N4.10.10–11 Automated acceptance and documentation closeout (579 tests).
  - [ ] N4.11 Generalized resources and URL acquisition.
    - [x] N4.11.0 Design and delivery slices approved.
    - [x] N4.11.1 Generalized model and identity.
    - [x] N4.11.2 Configurable preparation and offline classification (679 tests).
    - [x] N4.11.3 Integrated URL and direct image acquisition (717 tests).
    - [x] N4.11.4 Real CLI acceptance with substituted HTTP transport (725 tests).
    - [x] N4.11.5 Documentation closeout (see current priority).

## Acceptance evidence and outstanding limitations

User verified the recorded software baselines; Ruff and Pyright were green at the accepted acquisition baselines. N4.10.1 isolated proof used Quarto 1.11.9 and Python 3.14.6: native `resources` rejected mappings; `studio-resources` passed lookup and linked asset checks. N4.10.2 used PowerShell 7.6.11: network/OneDrive paths, single/multiple selection, cancellation, invalid directory rejection and sorting persistence across WSL shutdown verified. Unicode filenames remain manually unverified. N4.10.9 manual Windows acquisition and full site rendering with HTML review accepted.

N4.11.4 acceptance covers mixed video/image acquisition, explicit properties, provider aliases, duplicate no-ops, original URL/body/cache preservation, staged creation and cancellation, invalid MIME/signature, collisions and identical reuse. Configuration and HTTP tests are isolated. Dedicated external CLI acceptance coverage for custom collections, redirects, intervening document edits and replacement-failure recovery remains incomplete. Live HTTP and provider embedding are not established. Image checks are signature/MIME checks, not full decoding; socket timeout is not a total deadline. See architecture for transaction assumptions and protected requirements. Local copying uses destination hard-link support for independent temporary bytes, not links to sources.

Curation impact scanning recognizes common inline Markdown links/images and simple includes; reference-style Markdown, HTML, YAML, absolute Studio URLs and dynamic listings are not comprehensively analyzed. Code examples may produce false positives. Excluded directory names (docs, local-projects, tests, src, assets), hidden paths and symlinks can omit references; ancestor metadata reporting is not per-nested-entry inheritance analysis. Category reference hints use conservative case-insensitive substring scanning in authored QMD/YAML/EJS, not confirmed dependencies. Category replacement preserves permission bits but not guaranteed ownership, ACLs, extended attributes or hard-link identity; abrupt termination can leave temporary files. These are known limitations, not new acceptance blockers unless explicitly prioritized.

## Next workstream — optional presentation (N5)

Deferred until N4 closure and explicit authorization. Reuse the isolated Quarto proof; follow the presentation contract in ARCHITECTURE.

- [ ] N5.1 Minimal native `_template.qmd` include proof.
- [ ] N5.2 Verify Python execution context and originating document identification.
- [ ] N5.3 Read local YAML and emit Markdown; consume stored resource metadata, local images and external references, verify provider embedding and fallback links separately.
- [ ] N5.4 Reuse Notebook queries for optional related-entry sections.
- [ ] N5.5 Verify narrative, structured and hybrid rendering, headings, TOC, links, listings, assets and source immutability.
- [ ] N5.6 Accept verified workflow; update README only if practical guidance materially changes.

Acceptance: ordinary capture and narrative work without native projects, Python execution or templates. Optional presentation preserves sources and renders authorized assets; no generalized engine, mandatory shortcode or render-time metadata harvesting. Add reusable helpers only where repetition warrants them.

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
