# Change Plan

## Approach

Implement the vision in ARCHITECTURE in small, independently verifiable slices. Prioritize actual Studio content, creative practice, research and education over speculative software infrastructure.

Capture real content now. Use the Notebook and LKS to support everyday Studio activities. Introduce additional software capabilities only when demonstrated needs justify them.

Record development priorities, progress, acceptance evidence, known limitations and deferred capabilities here. Keep architectural contracts in ARCHITECTURE, terminology in DEFINITIONS, collaboration practices in PROMPTS and practical orientation in README.

Git records revision history. Do not retain superseded implementation proposals merely for historical completeness. Distinguish implementation, verification, acceptance and explicit development closeout.

## Current direction

The Notebook development workstream has established the infrastructure needed for everyday Studio authoring:

- Lightweight entry capture.
- Metadata-based discovery and selection.
- Category management and entry curation.
- Local and external resource acquisition.
- Optional structured presentation.
- Metadata audit, normalization and repair.
- Progressive enrichment through successive authoring operations.

Close active Notebook feature development at N5.6.6. Do not initiate N5.7 without a demonstrated need and explicit authorization.

Resume the Studio website workstream, beginning with S2.0.5. Emphasize actual content, useful visitor-facing presentation and sustainable maintenance.

Retire legacy Phases 9–13. Incorporate their remaining relevant activities into the Studio website workstream, ongoing Studio operations and explicitly deferred capabilities.

## Notebook development — N0–N5

### N0–N2 — Foundations and migration

- [x] N0 Foundational design review.
- [x] N1 Grouped Notebook migration, authorized assets, links and listings.
- [x] N2 Legacy root and depth corrections; retain package and extraction interfaces.

### N3 — Discovery, capture and categories

- [x] N3.1 Recursive catalog.
- [x] N3.2 Predicate grammar, Boolean composition, substring matching and query integration.
- [x] N3.3 Category inventory.
- [x] N3.4–6 Template-driven creation, prompts, CLI and Quarto-compatible YAML.
- [x] N3.7 Category editing, preview, reference hints, explicit application and CLI acceptance.
- [x] N3.8 Atomic replacement, cleanup and closeout.

Established discovery and selection over ordinary Notebook entries without introducing a content registry, mandatory document schema or persistent editing session.

### N4 — Curation and resource acquisition

- [x] N4.1–5 Canonical selection, relocation planning, impact analysis, application and CLI.
- [x] N4.6 Documentation reconciliation.
- [x] N4.7 Unified selection, listing cache, numeric ranges and CLI acceptance.
- [x] N4.8 Batch relocation, directory creation, impact analysis, partial failure and CLI acceptance.
- [x] N4.9 Documentation reconciliation.
- [x] N4.10 Local resource acquisition.
  - [x] N4.10.0 Design and acceptance plan.
  - [x] N4.10.1 Quarto metadata and Python consumption proof.
  - [x] N4.10.2 Native Windows dialog proof.
  - [x] N4.10.3 Local configuration and extension classification.
  - [x] N4.10.4 Resource identity and validation.
  - [x] N4.10.5 Safe original-byte copying.
  - [x] N4.10.6 Round-trip association and scalar replacement.
  - [x] N4.10.7–9 Integrated transactions, CLI and staged new-entry acquisition.
  - [x] N4.10.10–11 Automated acceptance and documentation closeout.
- [x] N4.11 Generalized resources and URL acquisition.
  - [x] N4.11.0 Design and delivery slices.
  - [x] N4.11.1 Generalized resource model and identity.
  - [x] N4.11.2 Configurable preparation and offline classification.
  - [x] N4.11.3 Integrated URL and direct image acquisition.
  - [x] N4.11.4 CLI acceptance with substituted HTTP transport.
  - [x] N4.11.5 Documentation closeout.

Established independent curation and resource acquisition workflows supporting ordinary documents, photographs, artwork, native fabrication projects, videos and external references.

### N5 — Optional presentation and metadata management

- [x] N5.1 Minimal native presentation include proof.
- [x] N5.2 Python execution context, originating document identification and presentation infrastructure.
- [x] N5.3 Resource presentation and material transformation.
  - [x] N5.3.1 Simplified native template architecture with independently ordered presentation cells.
- [x] N5.4 Metadata policy and audit.
  - [x] N5.4.0 Metadata and CLI design.
  - [x] N5.4.1 Shared entry selection.
  - [x] N5.4.2 Configurable metadata policy.
  - [x] N5.4.3 Read-only metadata audit.
- [x] N5.5 Metadata normalization, preview and explicit application.
- [x] N5.6.1 Interactive metadata repair.
- [x] N5.6.2 CLI composition and explicit metadata assignments.
- [x] N5.6.3 Interactive preview and final confirmation.
- [x] N5.6.4 Interactive representative image acquisition and repair.
- [x] N5.6.5 Policy-aware interactive note creation and resource acquisition.
- [x] N5.6.6a Lightweight capture and independent creation questionnaire implementation.
- [x] N5.6.6b Integrated regression test additions, configuration examples and foundational documentation reconciliation.

N5.6.6a–b implementation is committed. The checked implementation milestones do not establish a new verified software acceptance baseline.

The owner has authorized closure of active N5.6 feature development. Outstanding verification and documentation housekeeping are recorded below rather than treated as new development slices.

### N5 closeout

The foundational documentation establishes the accepted design direction for lightweight capture, progressive enrichment, optional presentation and independent metadata maintenance.

- [x] Simplify README to project orientation, practical commands and documentation references.
- [x] Consolidate capture and metadata management contracts into ARCHITECTURE.
- [x] Reconcile terminology in DEFINITIONS.
- [x] Review PROMPTS; retain existing collaboration and verification practices.
- [x] Retire the legacy Phase 9–13 development structure.
- [ ] Remove redundant AUTHORING.md.
- [ ] Record final local N5.6.6 software verification results.
- [ ] Record integrated manual acceptance results and explicitly accepted limitations.

No additional authoring guide, formal document schema, content registry or generalized presentation engine is required.

## Historical acceptance evidence

### Software verification

Retain the following previously recorded passing-test baselines. These are historical results, not evidence of verification against current HEAD.

| Slice | Passing tests |
| --- | ---: |
| N3.7 | 327 |
| N4.1–5 | 338 / 354 / 359 / 368 / 379 |
| N4.7 | 439 |
| N4.8 | 472 |
| N4.10.3 | 490 |
| N4.10.4 | 524 |
| N4.10.5 | 539 |
| N4.10.10–11 | 579 |
| N4.11.2 | 679 |
| N4.11.3 | 717 |
| N4.11.4 | 725 |
| N5.2 | 726 |
| N5.3 | 731 |
| N5.4.3 | 747 |
| N5.5 | 768 |
| N5.6.1 | 780 |
| N5.6.2–3 | 786 |
| N5.6.4 | 788 |
| N5.6.5 | 790 |
| N5.6.6a–b | Full local verification not yet reported |

Ruff and Pyright were reported green at the accepted acquisition baselines and at N5.6.5.

A partial independent check of N5.6.6 metadata policy changes passed 15 pytest cases under Python 3.13. This does not substitute for complete verification in the intended Python 3.14 working environment.

### Resource acquisition and curation

N4.10.1 established Quarto metadata and Python consumption using Quarto 1.11.9 and Python 3.14.6. Native Quarto `resources` rejected structured mappings; `studio-resources` supported lookup and linked asset presentation.

N4.10.2 established native Windows file selection using PowerShell 7.6.11, including network and OneDrive paths, single and multiple selection, cancellation, invalid directory rejection and sorting persistence across WSL shutdown.

N4.10.9 received manual Windows acquisition and full-site rendering acceptance with HTML review.

N4.11.4 established CLI acceptance for mixed video and image acquisition, explicit properties, provider aliases, duplicate no-ops, original URL preservation, document body and cache preservation, staged creation, cancellation, invalid MIME and signature rejection, collisions and identical-file reuse.

HTTP and configuration tests used isolated or substituted boundaries. Live provider embedding and comprehensive live HTTP behavior were not established.

### Presentation

Native include and Python execution proofs were accepted.

N5.3 and N5.3.1 received user-reported successful software verification, full rendering and manual presentation review.

The upstream Jupyter TCP encryption warning observed during Quarto execution was accepted for the current workflow. Independent CurveZMQ verification succeeded. No dependency downgrade, local patch or warning suppression was introduced.

### Metadata maintenance

Metadata audit, normalization and repair received user-reported software verification through N5.6.5.

Manual interactive representative image repair and cancellation were accepted at N5.6.4.

N5.6.5 changed default final interactive confirmation from cancellation to acceptance for creation and repair. Automated acceptance was established; integrated manual acceptance remains to be recorded.

### Outstanding N5.6.6 verification

Complete the following checks in the owner's working repository and record actual results. These are verification activities, not authorization for additional feature development.

- [ ] Run `make verify` and record pytest, Ruff and Pyright results.
- [ ] Exercise named and unnamed minimal capture, silent defaults, configured creation prompts and explicit template prompt markers.
- [ ] Exercise optional image acquisition, explicit image acquisition, missing camera source, alternative text and cancellation.
- [ ] Exercise successive discovery, acquisition, audit, repair, normalization and curation operations.
- [ ] Verify default interactive acceptance and explicit cancellation.
- [ ] Exercise applicable acquisition and repair failure paths.
- [ ] Verify unchanged normalization reruns and preservation of authored content.
- [ ] Render representative narrative, structured and hybrid documents.
- [ ] Verify generated HTML, links, assets, headings, listings and source immutability.
- [ ] Record any newly observed limitations and explicitly accepted deferrals.

Automate repeatable CLI workflows using isolated repositories and substituted external boundaries where practical. Retain manual verification for installation-specific Windows behavior, actual Quarto rendering and visual presentation.

Do not claim full acceptance until supported by recorded evidence or an explicit acceptance decision.

## Studio website workstream — S0–S4

### S0–S1 — Foundations and identity

- [x] S0 Foundational and website alignment.
- [x] S1 Native theme, home page, canonical URL and navigation.

Retain the independent Studio and commercial LLC websites, explicit cross-domain links and established Studio identity.

### S2 — Website organization and discovery

#### S2.0 — Notebook integration

- [x] S2.0.1–3 Initial Notebook rename, Quarto path changes and foundational alignment.
- [x] S2.0.4 Complete N1–N2 and verify default paths and entries without native fabrication projects.
- [ ] S2.0.5 Review website integration following Notebook development.

S2.0.5 includes legacy URLs, feeds, CNAME, fixture visibility, clean rendering, navigation and asset inclusion.

Prior website checks are historical and do not establish acceptance of the current repository.

#### S2.1 — Equipment profiles

- [ ] Review equipment profiles against actual installed Studio inventory.
- [ ] Verify equipment descriptions, representative images and associated resources.
- [ ] Distinguish installed equipment, tested processes and exploratory possibilities.

Use ordinary Notebook entries as authoritative equipment profiles. Avoid maintaining redundant equipment descriptions.

#### S2.2 — Capabilities organization

- [ ] Review the Capabilities landing page and equipment listing.
- [ ] Establish a useful visitor-facing organization of Studio capabilities.
- [ ] Distinguish equipment, technologies, processes, materials and effects where useful.

Do not impose a formal taxonomy or new document schema merely to organize website navigation.

#### S2.3 — Capabilities and Notebook integration

- [ ] Connect capability descriptions to relevant Notebook entries.
- [ ] Prefer native Quarto listings and precise links over duplicated content.
- [ ] Review the relationship among equipment, capabilities, examples, fabrications and studies.

#### S2.4 — Materials, processes and effects

- [ ] Develop useful materials, processes and effects views from actual Notebook content.
- [ ] Review existing category conventions and improve consistency where useful.
- [ ] Support entries involving multiple technologies or materials without imposing additional storage hierarchies.

Do not infer tested material and technology combinations from equipment capabilities alone.

#### S2.5 — Thematic discovery

- [ ] Establish useful thematic listings and cross-links.
- [ ] Use native Quarto listing capabilities wherever sufficient.
- [ ] Introduce shared Notebook query helpers only where demonstrated presentation needs justify them.
- [ ] Review category filters, search and visitor discovery.

#### S2.6 — Studio identity and collaboration

- [ ] Review Studio purpose, identity, navigation and visitor orientation.
- [ ] Clarify opportunities for research, education, artistic inquiry and collaboration.
- [ ] Add an About page or other supporting content when warranted.

Avoid implying public walk-in access, guaranteed fabrication feasibility or services not established by the Studio.

#### S2 acceptance

Visitors can discover actual equipment, capabilities, materials, processes, effects and relevant Notebook content through coherent navigation, listings and links.

The website accurately distinguishes established capabilities, documented results and exploratory possibilities. Organization remains compatible with ordinary QMD authoring and progressive enrichment.

### S3 — Content, research and education

#### S3.1 — Representative projects and creative work

- [ ] Curate representative fabrications, projects and creative work.
- [ ] Improve titles, descriptions, representative images and supporting resources.
- [ ] Connect representative projects to relevant capabilities and investigations.
- [ ] Establish useful project presentation without duplicating authoritative Notebook entries.

Distinguish local work from external examples and inspiration. Obtain appropriate authorization before publishing customer-specific work.

#### S3.2 — Research organization

- [ ] Review the Research landing page and existing investigations.
- [ ] Preserve the detailed UV research roadmap.
- [ ] Simplify future roadmaps where appropriate.
- [ ] Organize research content around actual questions, observations, methods and evidence.
- [ ] Connect investigations to relevant equipment, materials, processes and outcomes.

Roadmaps express intentions, not proof of completed work. Research coverage must reflect actual evidence rather than inferred combinations or placeholder entries.

Research organization does not require completion of every investigation.

#### S3.3 — Education and knowledge sharing

- [ ] Develop useful educational resources from actual Studio activities.
- [ ] Connect explanatory material to documented investigations and fabrication examples.
- [ ] Present methods, settings, preparation, outcomes and limitations where supported by evidence.
- [ ] Review opportunities to connect research, creative practice and education.

Distinguish documented methods from untested suggestions and external references.

#### S3.4 — Galleries, comparisons and summaries

- [ ] Develop galleries and comparative views where actual content warrants them.
- [ ] Introduce selective summaries and derivatives when they improve understanding.
- [ ] Review supporting image, material transformation, video and project file presentation.
- [ ] Avoid redundant asset collections and speculative presentation infrastructure.

Prefer native Quarto and existing presentation helpers. Add narrowly scoped reusable functionality only where repeated needs are demonstrated.

#### S3 acceptance

Visitors can discover representative Studio work, understand ongoing investigations and access useful educational material.

Presentation accurately distinguishes inspiration, saved fabrication configurations, local observations, tested methods and uncertainty.

The Studio can continue adding content without requiring additional website architecture or software development for each new investigation.

### S4 — Publication and sustainability

#### S4.1 — Presentation quality and accessibility

- [ ] Review desktop and mobile presentation.
- [ ] Review headings, navigation, image alternative text, contrast and keyboard accessibility.
- [ ] Verify internal and external links.
- [ ] Verify local media, external media references and native project downloads.
- [ ] Review generated HTML, listings and asset inclusion.

Distinguish successful rendering from successful browser playback, provider embedding and actual asset availability.

#### S4.2 — Privacy, authorization and licensing

- [ ] Review public repository content and published assets.
- [ ] Verify publication authorization for customer work, photographs, native projects and external resources.
- [ ] Review licensing and attribution practices.
- [ ] Establish appropriate contribution and reuse guidance.
- [ ] Review separation of private working material and public content.

A public repository is not private storage. Quarto exclusion does not remove content from Git history.

Resource acquisition permission does not establish publication permission.

#### S4.3 — Rendering and reproducibility

- [ ] Verify clean checkout rendering.
- [ ] Verify source and resource immutability during rendering.
- [ ] Verify generated navigation, search, feeds, sitemap, canonical URLs and asset references.
- [ ] Review reproducibility of the supported development and rendering environment.
- [ ] Record material dependency and environment limitations.

Do not introduce a mandatory preprocessing pipeline or LLM-dependent build process.

#### S4.4 — Sustainable maintenance

- [ ] Establish a practical content maintenance and review workflow.
- [ ] Exercise authorized publication from ordinary working collections.
- [ ] Review whether existing LKS commands adequately support everyday authoring.
- [ ] Introduce narrowly scoped automation or CI only where demonstrated needs justify it.
- [ ] Document material operational requirements in the appropriate foundational documents.

Prefer straightforward, maintainable workflows suitable for the actual size and needs of the Studio.

#### S4.5 — Deployment and live verification

- [ ] Verify intended GitHub Pages source and deployment configuration.
- [ ] Verify CNAME and canonical Studio domain.
- [ ] Deploy only with explicit authorization.
- [ ] Review live navigation, links, feeds, media and downloads.
- [ ] Verify continued independence of the Studio and commercial LLC websites.

#### S4 acceptance

The Studio website is accessible, accurate, maintainable and reproducibly renderable. Published content and assets are explicitly authorized.

The owner can maintain the website and Notebook using ordinary authoring practices without dependence on speculative software infrastructure or mandatory LLM involvement.

## Current priority — S2.0.5

Review the existing Studio website and repository following completion of active Notebook feature development.

### Scope

- Review current HEAD and applicable foundational documentation.
- Review `_quarto.yml`, render configuration, navigation and project paths.
- Review the home page, Capabilities, Equipment, Notebook and Research.
- Review Notebook discovery, listing configuration and fixture visibility.
- Review legacy paths, URLs, feeds, sitemap, CNAME and canonical domain configuration.
- Identify missing or broken links and asset references.
- Review clean rendering and source preservation.
- Identify the smallest justified changes needed before proceeding to S2.1.

Record outstanding N5.6.6 verification alongside this review. Do not reopen Notebook feature development merely to address previously deferred capabilities.

### Boundaries

- Preserve the established Studio identity and native Quarto architecture.
- Do not reopen the entire website design.
- Do not introduce a new CMS, registry, schema or rendering engine.
- Do not expand LKS unless an actual defect or demonstrated requirement warrants an explicitly authorized change.
- Do not modify the commercial LLC website.
- Do not deploy or publish without explicit authorization.

### Acceptance

The current website configuration and content organization are understood and documented. Material integration problems are corrected or explicitly deferred.

A clean local render and representative output review establish readiness for the subsequent equipment and capabilities work.

Record actual verification results before marking S2.0.5 accepted.

## Known limitations and outstanding coverage

These limitations are retained from previous development. They are not automatically new development requirements.

Address defects that materially affect current workflows. Defer enhancements that do not serve demonstrated needs. Record explicit acceptance of material limitations.

### Curation and category maintenance

- Relocation impact scanning recognizes common inline Markdown links, images and simple includes. Reference-style Markdown, HTML, YAML, absolute Studio URLs and dynamic listings are not comprehensively analyzed.
- Reference hints are advisory and may include false positives or omit dependencies.
- Ancestor metadata reporting does not establish effective inherited configuration for every nested entry.
- Category reference hints use conservative case-insensitive substring scanning rather than confirmed dependency analysis.
- Category replacement preserves permission bits but does not guarantee preservation of ownership, ACLs, extended attributes or hard-link identity.
- Batch operations may partially succeed. Abrupt termination may leave temporary files.

### Resource acquisition

- Unicode filenames remain manually unverified in the native Windows dialog workflow.
- Dedicated external CLI acceptance coverage remains incomplete for custom collections, redirects, intervening document edits and replacement-failure recovery.
- Live HTTP behavior has not been comprehensively established.
- Direct remote image validation checks MIME and format signatures rather than performing full image decoding.
- HTTP socket timeout is not a total request deadline.
- Local acquisition depends on destination hard-link support for publication of independent temporary bytes.
- Ordinary failure recovery is not crash recovery or filesystem locking.

### Metadata maintenance and capture

- Editorial expectations remain advisory during creation, except that a nonempty title is required.
- Named image expectations are reported but do not cause automatic acquisition.
- Optional representative image selection does not establish a source fingerprint before final creation confirmation.
- Explicit external resource acquisition may collect additional properties after creation confirmation.
- Generalized list-valued template prompts beyond categories are not supported.
- Additional failure-path coverage for combined metadata repair and image acquisition remains desirable.
- Interactive repair operates through per-entry transactions rather than an all-or-nothing batch transaction.
- Existing representative image files are not automatically removed when metadata associations change.
- Metadata audit is not exhaustive schema validation, image decoding or publication review.
- Normalization is representation maintenance, not semantic correction or evidence validation.
- Routine metadata maintenance does not automatically update `date-modified`.

### Presentation

- External video references currently provide links. General provider-specific embedding has not been established as a verified capability.
- Resource association alone does not establish asset inclusion, browser renderability or publication permission.
- The observed upstream Jupyter TCP encryption warning remains an accepted environment limitation.

### Acceptance status

Historical verification remains valid as evidence of the recorded baselines, not as proof of current HEAD behavior.

N5.6.6 final local verification and integrated manual acceptance remain to be recorded. Development closeout does not silently waive these checks.

## Deferred capabilities

The following capabilities are not scheduled development phases. Reconsider them only when actual Studio activities demonstrate sufficient need.

### Native fabrication integration

- Configurable native project working roots and conservative project identity matching.
- Additional read-only extraction of native fabrication settings.
- Explicitly software-owned fabrication metadata derived from actual native project files.
- Synchronization between independently managed native projects and colocated copies.
- Read-only native project validation and explicit comparisons.
- Semantic fingerprints and reviewed evidence baselines.
- Additional native fabrication format adapters.

Existing resource acquisition and presentation are sufficient for associating native project files with Notebook entries.

Do not require native extraction, synchronization or derived fabrication metadata for ordinary authoring, research documentation or website presentation.

### Working collections and maintenance

- External working collections where public and private content management exceeds current file-based practices.
- Optional composite maintenance commands where repeated sequences of existing commands become demonstrably inefficient.
- Additional metadata repair and acquisition conveniences driven by actual authoring experience.
- Additional automated verification where repeated manual checks justify the effort.

### Infrastructure

Defer content registries, advanced schemas, generalized templating, automated redirects, evidence grading and additional infrastructure until actual use establishes their value.

Prefer extending existing native Quarto and LKS capabilities narrowly rather than introducing parallel systems.

## Ongoing Studio operations

The following activities are ordinary Studio practices, not outstanding software development milestones:

- Capture observations, including unsuccessful experiments and uncertainty.
- Document materials, preparation, equipment, fabrication settings and outcomes.
- Develop artistic work, tested methods and educational resources.
- Maintain equipment profiles and capability descriptions.
- Acquire and document relevant local and external resources.
- Enrich and curate Notebook entries.
- Maintain research roadmaps and document actual investigations.
- Review evidence, limitations, provenance and applicability.
- Review and publish explicitly authorized content.
- Identify recurring workflow problems through actual use.

Use the established Notebook and LKS workflows to support these activities. Allow real content and operational experience to inform future development priorities.

## Development discipline

Maintain small, independently verifiable development slices.

Before introducing a new capability, establish the actual problem, determine whether existing workflows address it and identify the smallest justified change.

Preserve ordinary QMD authoring, native Quarto rendering, human ownership of content and independent publication authorization.

Keep documentation responsibilities distinct. Do not introduce additional foundational documents when existing documents can accommodate the required material.

Record actual acceptance evidence, known limitations and explicit deferrals. Do not equate implementation, committed tests or successful rendering with comprehensive acceptance.

The objective is a useful, sustainable Studio supporting creative practice, fabrication, research and education, rather than continual expansion of its supporting software.
