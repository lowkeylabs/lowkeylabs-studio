# Change Plan

## Approach

Implement small, independently verifiable slices. Each phase should leave a useful repository or functioning website. Research may proceed independently of software milestones. Avoid creating placeholders for all planned research topics. Update architecture and definitions when experience changes a decision.

## Phase 1 — Architecture and repository foundation

- [x] 1.1 Review ARCHITECTURE.md, DEFINITIONS.md, CHANGEPLAN.md, PROMPTS.md and README.md.
- [x] 1.2 Confirm repository location, Git access and installed Python, uv and Quarto versions.
- [x] 1.3 Commit the reviewed foundational documents.

Phase 1 closeout: the five documents were reviewed at commit `19071f50e7d093af69dc3c7d7a8c480e39bea2f3`. Environment readiness and local Git access are based on the maintainer’s confirmation; exact local tool versions have not been independently verified. The reviewed baseline was committed at `4c4785dc5c4f34eb7609103788d9cf09224892ba`.

Acceptance: purpose, single collection, roadmap responsibilities, publication model, LLM collaboration practices and provisional conventions are documented; repository is accessible locally and the commit is recorded. No Python package or website scaffold is required yet.

## Phase 2 — Minimal Quarto website

- [x] 2.1 Create `_quarto.yml`, `.gitignore`, Makefile, stylesheet and Home, Notebook and Research pages.
- [x] 2.2 Create the UV investigation document as the first real collection entry.
- [ ] 2.3 Verify local rendering and preview with Quarto 1.11.9; verify discovery, navigation, search and listing filters.
- [ ] 2.4 Render to `docs/`, preserve required publishing assets, verify `.nojekyll`, commit and publish through GitHub Pages.

Acceptance: the site works locally and at https://lowkeylabs.com/studies/ including nested links and assets. Confirm actual Pages configuration before deployment. Document working commands in README.

Phase 2 review: local rendering succeeded per maintainer; generated HTML, search, listings, RSS and publication marker verified at `4b51d4768702acf8fa917cd195464d31e9742f5a`. Interactive browser checks and live deployment configuration remain unverified. Proceed to Phase 3 at maintainer direction without claiming full Phase 2 acceptance.

## Phase 3 — UV research roadmap

- [x] 3.1 Encode the agreed fourteen modules and 162 proposed topics in `roadmap.yml` alongside the UV investigation.
- [x] 3.2 Review identifiers, topic counts, objectives and exploratory scope.
- [ ] 3.3 Make the roadmap accessible from the investigation page; verify publication of the YAML asset.

Phase 3 partial progress: YAML parsed and checked for 4 phases, 14 modules, 162 topics and unique identifiers. Maintainer review of topic wording and Quarto publication verification remain.

Acceptance: the complete research plan is preserved in YAML without requiring 162 QMD files. Planned activities are clearly distinguished from demonstrated capabilities. Avoid duplicating the complete roadmap manually in QMD.

## Phase 4 — Actual laboratory notebook

- [ ] 4.1 Document UV fundamentals and anodized aluminum module scope as useful.
- [ ] 4.2 Capture the transparent-glass focusing note and initial K5 UV surface-marking experiment, including unsuccessful outcome and limitations.
- [ ] 4.3 Establish a K5 material profile and annotated xTool Academy and Materials Lab references.
- [ ] 4.4 Associate relevant documents with roadmap items; add available authentic assets and measurements without inventing missing data.
- [ ] 4.5 Establish lightweight authoring templates based on actual usage.

Acceptance: real observations, experiments, references and learning intentions are discoverable and linked. Missing information and untested hypotheses are explicit. A new note can be captured with minimal friction.

## Phase 5 — Python foundation

- [ ] 5.1 Initialize a minimal uv-managed Python package; introduce pytest, Ruff, Pyright and a safe YAML parser.
- [ ] 5.2 Parse roadmaps and validate structure, unique identifiers and duplicate keys.
- [ ] 5.3 Discover study documents and parse front matter; validate roadmap references.

Acceptance: focused tests cover valid and invalid input, missing optional fields, duplicate IDs and unresolved references. Python models are independent of Quarto. No unnecessary framework or database.

## Phase 6 — Roadmap generation

- [ ] 6.1 Generate a readable QMD roadmap view or include fragment from YAML.
- [ ] 6.2 Integrate generation into the local build and verify relative links and publication.

Acceptance: identical inputs produce identical generated source; generation never overwrites authored documents; generated output can be removed and rebuilt. Choose templates only if useful.

## Phase 7 — Progress and gaps

- [ ] 7.1 Resolve many-to-many relationships between documents and roadmap items.
- [ ] 7.2 Generate coverage reports distinguishing references, observations, experiments and outcomes.
- [ ] 7.3 Surface unanswered questions and candidate next steps without implying scientific completion.

Acceptance: adding a linked document changes the appropriate report on rebuild; unsuccessful results remain visible; missing documentation is not confused with incompatibility.

## Phase 8 — Thematic views

- [ ] 8.1 Add material, technology, learning and reference views using native listings where sufficient.
- [ ] 8.2 Generate cross-dimensional views and comparative tables where Python adds value.
- [ ] 8.3 Exercise extension to another laser technology without reorganizing the collection.

Acceptance: a single document appears in multiple relevant views without duplication. New technologies and materials require content and metadata rather than structural redesign.

## Phase 9 — Automated publication

- [ ] 9.1 Establish reproducible tool versions and CI validation.
- [ ] 9.2 Generate and render in GitHub Actions; verify deployment configuration before switching Pages source.
- [ ] 9.3 Document contribution and maintenance workflow; resolve licensing before inviting external contributions.

Acceptance: a clean checkout can validate, generate and render; failed validation prevents publication; the public site retains its stable URL.

## Deferred opportunities

Experimental analysis, sample identification, evidence grading, author registries, reference capture CLI, advanced faceted search, educational pathways and cross-laboratory synthesis. Promote these into implementation slices only when actual research needs justify them.
