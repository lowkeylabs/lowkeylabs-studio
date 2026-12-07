# Change Plan

## Approach

Implement small independently verifiable slices. Research, artistic work and education proceed independently of software milestones. Update foundational documents when decisions change. Check off work only after verification or explicit maintainer acceptance; retain limitations.

## Studio website workstream — immediate priority

This workstream runs independently of Phases 9–13; existing phase numbers and outstanding work are retained. Baseline: `d5add588ba77474256182e6d6ad8d9c25f4d72d2` (Create CNAME). Foundational revisions are proposed for maintainer review; no implementation or deployment is implied.

### S0 — Foundational alignment

- [ ] S0.1 Review and accept revised ARCHITECTURE, DEFINITIONS, CHANGEPLAN, PROMPTS and README.
- [ ] S0.2 Inspect current Quarto configuration, CNAME location, render rules and Pages settings; record actual state and migration gaps.

Acceptance: Studio and LLC boundaries, public audiences, content architecture, terminology and implementation sequence agree across all five documents.

### S1 — Distinct Quarto identity

- [ ] S1.1 Correct Studio canonical URL and obsolete repository/domain references; preserve CNAME and verify sitemap, feed and search output. Coordinate old URL redirects separately if needed.
- [ ] S1.2 Implement Dark Workshop theme using native Quarto Bootstrap and custom SCSS/CSS; prominent lowkeylabs STUDIO identity, explicit LLC Site link, distinct background, typography and accents.
- [ ] S1.3 Redesign home around capabilities, projects and notebook; retain “Materializing and memorializing inquiry.” Add navigation only to existing pages or pages created in the same slice.
- [ ] S1.4 Preview and render; inspect mobile/desktop navigation, keyboard focus, contrast, code, tables, listings, search and long-form readability. Verify CNAME survives render and no unintended assets publish.

Acceptance: unmistakable Studio identity, valid navigation and canonical metadata, reproducible Quarto render, no LLC changes, no new runtime framework. Theme colors are starting proposals, subject to visual review.

### S2 — Capabilities and collaboration

- [ ] S2.1 Add process-first Capabilities landing page, equipment and materials pages; use actual studio photography and verified specifications.
- [ ] S2.2 Document X1, M2, Prusa XL, finishing and imaging/computational design; link representative evidence and manufacturer resources. Expand individual machine pages as useful.
- [ ] S2.3 Distinguish installed equipment, tested processes and exploratory possibilities; state limitations, safety and collaboration expectations. Add About page and explicit LLC link.

Acceptance: prospective artist can understand what is available, find relevant materials/processes and evidence, and identify how to initiate a collaboration without assuming public access or guaranteed feasibility.

### S3 — Projects and notebook discovery

- [ ] S3.1 Add curated Projects gallery using authorized actual work and links to underlying studies; no duplicate experimental narratives.
- [ ] S3.2 Improve notebook summaries, dates, categories and images where evidence exists; keep chronological listing, filters, search and RSS. Exclude technical fixtures from curated visitor views without deleting regression evidence.
- [ ] S3.3 Connect Research, Projects and Capabilities to relevant studies; prefer native listings and curated links until reliable metadata supports more automation.

Acceptance: one study may appear in multiple views without duplication; failed and inconclusive observations remain discoverable; no invented dates, results or material associations.

### S4 — Publication review

- [ ] S4.1 Review generated output, public assets, licensing, attribution, private collaborator/customer material and native downloads; verify live Pages and custom domain only after authorized publication.
- [ ] S4.2 Record maintenance workflow and outstanding issues; add educational/reference views only when content justifies them.

Acceptance: independent Studio publication with verified domain and navigation; no deployment changes without authorization.

## Phase 9 — Study maintenance and metadata synchronization

- [ ] 9.1 Establish configurable study roots with repository-relative defaults; support explicit external roots without requiring private workspace access. Review existing import matching in light of nonpersistent native IDs.
- [ ] 9.2 Establish minimal owned YAML namespace and per-file/aggregate fields based on fixtures; preserve actual material–technology–operation associations, authored metadata and narrative. Defer formal product, customer, effect and recipe schemas until representative studies justify them.
- [ ] 9.3 Synchronize zero, one or multiple study-owned XS files; handle additions, removals, renames, changes and extraction failures deterministically.
- [ ] 9.4 Establish minimal optional authored external references as justified by representative studies; exclude them from derived fabrication metadata.
- [ ] 9.5 Implement read-only validation of study-owned XS versus YAML and comparable authored assertions; support explicitly requested external-reference checks and project comparisons. Independent external evolution does not require reconciliation.
- [ ] 9.6 Characterize semantic differences and reviewed evidence baselines; choose representation only when needed. Never silently acknowledge changed evidence.
- [ ] 9.7 Expose proposed `make sync-metadata` and `make validate` targets.

Acceptance: repository-relative and explicit external study roots work; external references do not feed derived metadata or block routine synchronization; native UUID changes do not invalidate colocated study membership; native files remain read-only; unchanged reruns produce no diff; narrative and unrelated metadata preserved; zero-file notes valid; stale derived entries removed only after successful discovery/extraction; failures do not erase metadata; changed settings reported; unknown assertions distinguished from contradictions. File hashes and semantic comparisons tested as implemented.

## Phase 10 — Integrated maintenance and publication

- [ ] 10.1 Add explicit composite `make sync` (initialize, synchronize; no implicit import) and integrate the Phase 5 `make test` target; document actual commands.
- [ ] 10.2 Generate selective processing summaries and cover derivatives if useful, without overwriting authored resources.
- [ ] 10.3 Exercise independent fabrication, documentation by copy/move/reference, investigation-first authoring, maintenance and explicit publication selection. Initially transfer approved studies/resources manually; defer automated publication transfer.
- [ ] 10.4 Verify Quarto discovery, metadata listings, links, assets and privacy boundaries; ensure render does not mutate source. Verify live/interactive checks outstanding from Phase 2, coordinating with S4.

Acceptance: clean checkout can run documented maintenance and render; identical inputs produce deterministic source metadata; publication output excludes optional local workspace and unintended private assets and does not depend on private external paths; native downloads require explicit decision. No deployment changes without authorization.

## Phase 11 — Thematic views

- [ ] 11.1 Use native listings for material, technology, operation, context, learning and reference views where sufficient.
- [ ] 11.2 Add generated comparisons or galleries when actual collection justifies them; introduce known-context registry only if useful.
- [ ] 11.3 Exercise additional technologies and mixed projects without reorganizing studies.

Acceptance: one study appears in multiple appropriate views without duplication; unknown metadata stays unknown; no false material/technology associations.

## Phase 12 — Simplified roadmaps and research coverage

- [ ] 12.1 Adopt lightweight optional `roadmap.yaml` format; preserve original UV detailed plan and migrate links/resources explicitly.
- [ ] 12.2 Start with UV and anodized aluminum, PU leatherette and K5 crystal as desired inquiry areas; expand when justified.
- [ ] 12.3 Generate coverage/gap reports from actual study associations, distinguishing references, attempts, outcomes and repeatability; avoid inferred Cartesian pairs.

Acceptance: roadmaps independent of study existence; no mandatory item IDs or placeholder documents; original intentions retained; missing documentation not confused with incompatibility or completion.

## Phase 13 — Continued studio development and publication maturity

- [ ] 13.1 Capture real observations, including transparent-glass focusing and unsuccessful K5 UV attempt, material studies and annotated references as useful.
- [ ] 13.2 Elaborate procedures, artistic investigations, finished artifacts and educational resources from evidence; preserve uncertainty and safety constraints.
- [ ] 13.3 Establish reproducible CI validation/rendering if warranted; verify Pages settings before deployment changes.
- [ ] 13.4 Resolve licensing and contribution policies before broad reuse or outside contributions.

Acceptance: real studio knowledge remains discoverable and extensible; tested methods distinguish evidence from hypotheses; publication reproducible without LLM. Studio authoring may proceed throughout earlier phases.

## Deferred opportunities

Additional native formats, material registries, advanced semantic fingerprints, sample IDs, evidence grading, redirects, advanced faceted search, reference ingestion, educational pathways and cross-laboratory synthesis. Promote only when actual use justifies them.
