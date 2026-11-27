# Change Plan

## Approach

Implement small independently verifiable slices, leaving a useful collection or functioning website at each stage. Research, artistic work and education may proceed independently of software milestones. Update foundational documents when decisions change. Check off work only after verification or explicit maintainer acceptance; retain limitations.

## Phase 1 — Architecture and repository foundation (historical)

- [x] Review the five foundational documents.
- [x] Confirm repository access and environment readiness.
- [x] Commit reviewed baseline.

Closeout: reviewed at `19071f50e7d093af69dc3c7d7a8c480e39bea2f3`, committed at `4c4785dc5c4f34eb7609103788d9cf09224892ba`. Environment readiness based on maintainer confirmation; exact local versions not independently verified. Original acceptance: purpose, collection, roadmaps, publication and collaboration documented.

## Phase 2 — Minimal Quarto website (historical)

- [x] Create configuration, Makefile, stylesheet and Home, Notebook and Research pages.
- [x] Create UV investigation entry.
- [x] Render and review local scaffold.
- [x] Commit generated publication files and marker.

Closeout: local rendering reported successful; HTML, search, listings, RSS and `.nojekyll` verified at `4b51d4768702acf8fa917cd195464d31e9742f5a`. Maintainer marked phase complete; interactive browser checks and live Pages configuration remain unverified. Original full acceptance included live site, links and assets; do not claim those checks passed.

## Phase 3 — Initial UV roadmap (historical)

- [x] Encode fourteen modules and 162 proposed topics in `roadmap.yml`.
- [x] Review structure, identifiers and exploratory scope.
- [x] Link roadmap from investigation and preserve published asset.

Closeout: roadmap committed at `93e3c42c28f463079726ecf79a7304216f9f2494`; four phases, fourteen modules, 162 topics and unique identifiers previously checked; source and published YAML matched. Maintainer marked complete. Topic wording review and live publication not independently confirmed. Original roadmap is historical research planning, not a claim of machine capability. Future simplified roadmap migration does not undo this milestone.

## Phase 4 — Architectural refinement and pilot

- [ ] 4.1 Review and adopt refreshed ARCHITECTURE, DEFINITIONS, README, PROMPTS and CHANGEPLAN.
- [ ] 4.2 Confirm pilot layout and intake retention/privacy policy; ignore Windows `*:Zone.Identifier` metadata and remove tracked sidecar only with approval.
- [ ] 4.3 Preserve existing UV investigation and detailed roadmap; plan explicit simplified migration, including links and Quarto resources.
- [ ] 4.4 Confirm representative XS fixtures are authorized for testing/public repository use; add X1 examples when available.

Baseline `f8e6610113796e556379509542dbbb3fca835516` contains three intake XS files with matching Git blobs in three differently named study folders, all lacking QMD; UV investigation has QMD and no XS. No scripts implemented. Acceptance: revised architecture adopted, pilot and privacy boundaries understood, no native or narrative loss. X1 characterization can follow in Phase 8.

## Phase 5 — Python foundation

- [ ] 5.1 Initialize minimal uv-managed package with pytest, Ruff, Pyright and appropriate YAML parsing/editing support.
- [ ] 5.2 Establish discovery of intake files and immediate study folders, safe paths and deterministic ordering.
- [ ] 5.3 Establish fixtures and tests for missing, malformed and ambiguous inputs; reject duplicate YAML keys.

Acceptance: clean environment runs tests, lint and type checks; no unnecessary framework; no dependency on Quarto for knowledge processing.

## Phase 6 — Import projects

- [ ] 6.1 Discover XS files, ignore unrelated files, match identical existing curated copies independent of folder names.
- [ ] 6.2 Create safely named folders and copy genuinely new files unchanged; report collisions, changed versions and ambiguous matches without overwrite.
- [ ] 6.3 Expose independent proposed `make import-projects` target.

Acceptance: current pilot produces zero new folders; new file produces one folder and unchanged copy, no QMD; renamed/consolidated folders recognized; repeated run no-op; conflicts reported. Define matching policy using actual fixtures, not filename alone.

## Phase 7 — Initialize studies

- [ ] 7.1 Create minimal default `index.qmd` for folders lacking one, including empty/manual folders.
- [ ] 7.2 Preserve existing QMD byte-for-byte; editable title and ordinary Quarto metadata, no invented experimental facts.
- [ ] 7.3 Expose proposed `make init-studies` target.

Acceptance: baseline creates three documents, leaves UV document unchanged; no XS required; rerun no-op; Quarto discovers initialized entries.

## Phase 8 — Native XS characterization and extraction

- [ ] 8.1 Inspect actual archive variants, project metadata, notes, reminder flags, covers, optional/null fields and export differences.
- [ ] 8.2 Resolve equipment, active modes, current artwork, layers, groups, profiles and overrides; distinguish obsolete bindings and exclusions.
- [ ] 8.3 Test hybrid inkjet/diode projects, sticker source/derived relationships, multiple canvases and repeated groups. Characterize X1 multi-laser samples and disabled objects when available.
- [ ] 8.4 Normalize relevant facts, preserve unknown codes/units and diagnostics; establish shared read-only extraction interface.

Acceptance: fixtures have independently checked expected values; malformed/unsupported sources fail clearly; no invented material mappings; current configurations distinguished from stale profiles; no native writes. Record unsupported X1 cases explicitly rather than claiming general support.

## Phase 9 — Metadata synchronization and drift

- [ ] 9.1 Establish minimal owned YAML namespace and per-file/aggregate fields based on fixtures; preserve authored metadata and narrative.
- [ ] 9.2 Synchronize zero, one or multiple XS files; handle additions, removals, renames, changes and extraction failures deterministically.
- [ ] 9.3 Implement read-only drift/check reporting for intake versus curated sources and XS versus YAML; validate authored assertions where comparable.
- [ ] 9.4 Characterize semantic differences and reviewed evidence baselines; choose representation only when needed. Never silently acknowledge changed evidence.
- [ ] 9.5 Expose proposed `make sync-metadata` and `make validate` targets.

Acceptance: unchanged reruns produce no diff; narrative and unrelated metadata preserved; zero-file notes valid; stale derived entries removed only after successful discovery/extraction; failures do not erase metadata; changed settings reported; unknown assertions distinguished from contradictions. File hashes and semantic comparisons tested as implemented.

## Phase 10 — Integrated maintenance and publication

- [ ] 10.1 Add explicit composite `make sync` (import, initialize, synchronize) and `make test`; document actual commands.
- [ ] 10.2 Generate selective processing summaries and cover derivatives if useful, without overwriting authored resources.
- [ ] 10.3 Exercise all four daily workflows: intake, elaboration, manual notes and publication.
- [ ] 10.4 Verify Quarto discovery, metadata listings, links, assets and privacy boundaries; ensure render does not mutate source. Verify live/interactive checks outstanding from Phase 2.

Acceptance: clean checkout can run documented maintenance and render; identical inputs produce deterministic source metadata; publication output excludes unintended intake/private assets; native downloads require explicit decision. No deployment changes without authorization.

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
