# Change Plan

## Approach

Capture real content now. Implement small independently verifiable slices; no mandatory templating, new CMS or schema. Preserve prior work and distinguish implemented behavior from plans. Check off only verified or explicitly accepted work.

Reviewed HEAD: `94ad6950dadf5bd0e91a14666d6a2d4c48c2e15d`. GitHub still has flat legacy equipment/study entries and nested examples. Python maintenance still targets the former `studies/` root. The five-group layout is an agreed target, not an implemented migration.

## Immediate priority — Notebook capture and curation

- [ ] N0 Review and accept the five revised foundational documents together.
- [ ] N1 Migrate existing authorized entries to `notebook/{notes,equipment,examples,fabrications,studies}/<entry>/`. Preserve assets and native files; distinguish external examples from local fabrications using actual evidence. Repair links and render/resource rules. Use native listings with explicit entry depth; complete Notebook catalog includes equipment. Verify landing pages/templates are not entries.
- [ ] N2 Correct legacy Python root and entry-depth assumptions in import, matching and initialization; retain package and CLI names and read-only inspection. Audit tests and run `make verify`.
- [ ] N3 Add minimal LKS listing and note creation. A title is sufficient; default to notes, create only a new folder and QMD, reject collisions. No mandatory assets, date, template or taxonomy. Prefer object-first/action-last interaction; establish exact CLI grammar with a small test. Paths are canonical; defer numeric selection until safe semantics are demonstrated.
- [ ] N4 Add explicit whole-folder curation between groups. Preserve bytes, reject collisions, report link/URL and inherited-template implications. Manual moves remain supported.
- [ ] N5 Prototype one optional `_template.qmd` with native Quarto include. Test narrative, structured and hybrid entries. If iteration is needed, use a small Python cell reading originating local YAML and emitting Markdown. Verify actual execution directory, environment, headings, TOC, listings and source immutability. Add reusable Python formatting helpers only when repetition warrants them. No generalized template engine or expansion command required.

Acceptance: ordinary note capture and curation work without XS, Python document execution or a template. Existing entries render and assets remain intact. No implicit private workspace scans or publication. Document actual commands and verification.

## Studio website workstream (S0–S4)

Retain prior completed work: S0 foundational/site alignment; S1 native theme, home, canonical URL and navigation; S2.0.1–3 initial Notebook rename, Quarto path changes and foundational alignment. Prior checks are historical, not verification of the new migration. The N work above supersedes the immediate S2.0.4 path correction scope. Do not reopen the entire website design.

- [ ] S2.0.4 Complete N1–N2 and verify default paths and zero-XS entries.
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
