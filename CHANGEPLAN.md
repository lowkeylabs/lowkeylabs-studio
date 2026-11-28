# Change Plan

## Approach

Implement small independently verifiable slices, leaving a useful collection or functioning website at each stage. Research, artistic work and education may proceed independently of software milestones. Update foundational documents when decisions change. Check off work only after verification or explicit maintainer acceptance; retain limitations.


## Phase 5 — Python foundation

- [x] 5.1 Initialize minimal uv-managed `lowkey_studies` package with Python 3.14, pytest, pytest-cov, Ruff, Pyright and appropriate YAML parsing/editing support (proposed ruamel.yaml). Commit the lock file, add a smoke test and development Makefile targets; preserve existing Quarto targets.
- [x] 5.2 Establish read-only discovery of explicitly selected intake files and immediate study folders, native files and missing QMD, safe paths and deterministic ordering. Handle absent optional default intake gracefully.
- [x] 5.3 Establish fixtures and tests for missing, malformed and ambiguous inputs; reject duplicate YAML keys.

Acceptance: clean environment runs tests, lint and type checks; no unnecessary framework; no dependency on Quarto for knowledge processing; clean checkout works without local-projects; existing Quarto targets preserved.

## Phase 6 — Import projects

- [x] 6.1 Discover XS files, ignore unrelated files, match identical existing curated copies independent of folder names.
- [x] 6.2 Create safely named folders and copy genuinely new files unchanged; report collisions, changed versions and ambiguous matches without overwrite.
- [x] 6.3 Expose independent proposed `make import-projects` target, defaulting to optional `local-projects/`, with explicit alternative source support.

Acceptance: explicitly supplied copies of the three curated pilot files produce zero new folders; new file produces one folder and unchanged copy, no QMD; renamed/consolidated folders recognized; repeated run no-op; conflicts reported. Define matching policy using actual fixtures, not filename alone.

## Phase 7 — Initialize studies

- [ ] 7.1 Create minimal default `index.qmd` for folders lacking one, including empty/manual folders.
- [ ] 7.2 Preserve existing QMD byte-for-byte; editable title and ordinary Quarto metadata, no invented experimental facts.
- [ ] 7.3 Expose proposed `make init-studies` target.

Acceptance: baseline creates three documents, leaves UV document unchanged; no XS required; rerun no-op; Quarto discovers initialized entries.

## Phase 8 — Native XS characterization and extraction

Confirm authorization for representative native fixtures before using them in public tests.

- [ ] 8.1 Inspect actual archive variants, project metadata, notes, reminder flags, covers, optional/null fields and export differences.
- [ ] 8.2 Resolve equipment, active modes, current artwork, layers, groups, profiles and overrides; distinguish obsolete bindings and exclusions.
- [ ] 8.3 Test hybrid inkjet/diode projects, sticker source/derived relationships, multiple canvases and repeated groups. Characterize X1 multi-laser samples and disabled objects when available.
- [ ] 8.4 Normalize relevant facts, preserve unknown codes/units and diagnostics; establish shared read-only extraction interface.

Acceptance: fixtures have independently checked expected values; malformed/unsupported sources fail clearly; no invented material mappings; current configurations distinguished from stale profiles; no native writes. Record unsupported X1 cases explicitly rather than claiming general support.

## Phase 9 — Metadata synchronization and drift

- [ ] 9.1 Establish minimal owned YAML namespace and per-file/aggregate fields based on fixtures; preserve authored metadata and narrative.
- [ ] 9.2 Synchronize zero, one or multiple XS files; handle additions, removals, renames, changes and extraction failures deterministically.
- [ ] 9.3 Implement read-only drift/check reporting for explicitly selected intake versus curated sources and XS versus YAML; validate authored assertions where comparable.
- [ ] 9.4 Characterize semantic differences and reviewed evidence baselines; choose representation only when needed. Never silently acknowledge changed evidence.
- [ ] 9.5 Expose proposed `make sync-metadata` and `make validate` targets.

Acceptance: unchanged reruns produce no diff; narrative and unrelated metadata preserved; zero-file notes valid; stale derived entries removed only after successful discovery/extraction; failures do not erase metadata; changed settings reported; unknown assertions distinguished from contradictions. File hashes and semantic comparisons tested as implemented.

## Phase 10 — Integrated maintenance and publication

- [ ] 10.1 Add explicit composite `make sync` (initialize, synchronize; no implicit import) and integrate the Phase 5 `make test` target; document actual commands.
- [ ] 10.2 Generate selective processing summaries and cover derivatives if useful, without overwriting authored resources.
- [ ] 10.3 Exercise all four daily workflows: intake, elaboration, manual notes and publication.
- [ ] 10.4 Verify Quarto discovery, metadata listings, links, assets and privacy boundaries; ensure render does not mutate source. Verify live/interactive checks outstanding from Phase 2.

Acceptance: clean checkout can run documented maintenance and render; identical inputs produce deterministic source metadata; publication output excludes optional local workspace and unintended private assets; native downloads require explicit decision. No deployment changes without authorization.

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
