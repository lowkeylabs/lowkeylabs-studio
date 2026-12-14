# Change Plan

## Approach

Implement the vision in ARCHITECTURE in small, independently verifiable slices. Prioritize actual Studio content, creative practice, research and education over speculative software infrastructure. Capture real content now; introduce additional software only when demonstrated needs justify it.

Record development priorities, acceptance evidence, known limitations and deferred capabilities here. Keep architectural contracts in ARCHITECTURE, terminology in DEFINITIONS, collaboration practices in PROMPTS and practical orientation in README. Git records revision history; do not retain superseded implementation proposals for historical completeness.

## Current direction and Notebook closeout

Notebook resource refresh and XS viewer work have reached owner-reviewed acceptance through XS.12. Remaining priorities are website integration and Studio content, rather than further speculative Notebook infrastructure. Existing infrastructure supports lightweight and image-first capture, discovery, category maintenance, curation, local and external resource acquisition, metadata audit, repair and normalization, direct QMD editing and visual metadata editing.

The visual editor provides individual entry and resource enrichment, local image previews, video previews, additional YAML editing, explicit saves and selection of an existing local resource as the page image. Supporting image presentation uses local files; external image URLs retain provenance. Native Quarto remains responsible for rendering.

The owner reports all 953 tests across slow and non-slow runs, Pyright and Ruff passing after SA.3. The visual editor has been exercised manually. These results do not establish full browser playback, publication review or current website integration acceptance.

Retire the detailed N5.6.12 representative-image proposals. Visual selection supersedes interactive dot selection and its associated prompts, previews and tests. Do not implement parallel single-entry image selection merely for CLI symmetry. Batch resource-based image reassignment and alternate collection selection remain optional candidates, not scheduled work. Manual browser tab closure is sufficient; no heartbeat or automatic tab closure is planned.

Resume S2.0.5 following XS.12 acceptance. Record any remaining resource-refresh acceptance evidence separately.

### XS viewer and resource lifecycle closeout

- [x] XS.1–XS.8 — Local XS discovery, extraction, project and canvas presentation, grouped contextual processing tables, enabled/ignored/hidden states and native Quarto integration. Owner reports all 900 tests, Pyright and Ruff passing. Regression coverage uses repository-local fixtures, including X1 and M2 laser/inkjet projects. Visual and publication review remain separate.
- [x] SA.1 — Source association model: validate source-relative paths and Boolean authorization; resolve actual selected-path containment, nested roots, equal-root aliases and outside-root selections.
- [x] SA.2a — Resource metadata association, validation and preservation.
- [x] SA.2b — Acquisition transaction source identification and association.
- [x] SA.2c — CLI and image-first note creation integration. Owner reports 936 tests across slow and non-slow runs, Pyright and Ruff passing.
- [x] SA.2d — Visual editor source association and explicit refresh controls, with save validation and preservation tests. Owner reports 947 tests across slow and non-slow runs, Pyright and Ruff passing.
- [x] SA.3 — Source association integration acceptance: verify actual acquisition and editor workflows, changed dialog directories, existing records, validation and failure preservation using isolated roots.
- [x] XS.11–XS.12 — Canvas-specific Studio notes and image associations, inline project notes, refined canvas layout and exclusion of associated images from Supporting Images. Owner reports 991 slow and non-slow tests, Pyright and Ruff passing, and satisfactory manual site inspection after XS.12. XS presentation is accepted; clean publication and broader website integration remain separate.
- [ ] RF.1 — Refresh eligibility and transaction (implemented; formal acceptance evidence to reconcile): verify explicit Boolean authorization, disabled refresh without source access, missing configuration/source fallback, unchanged-byte no-ops, containment and symlink checks, collision handling, same-file rejection, atomic replacement and failure preservation.
- [ ] RF.2 — Notebook and Quarto refresh integration (implemented; formal acceptance evidence to reconcile): perform format-independent refresh before presentation; verify execution and caching behavior, local asset inclusion, source and authored-byte preservation, and clean checkout rendering without external sources.

Acceptance: each slice passes applicable local checks and owner review. No derived fabrication YAML, new synchronization commands or persistent synchronization state. Keep existing read-only inspection and comparison capabilities.

## S2 — Website organization and discovery

### S2.0 — Notebook integration

- [x] S2.0.1–3 Initial Notebook rename, Quarto path changes and foundational alignment.
- [x] S2.0.4 Complete N1–N2 and verify default paths and entries without native fabrication projects.
- [ ] S2.0.5 Review website integration following Notebook development.

#### S2.0.5 — Resume after resource lifecycle and XS viewer acceptance

Review current HEAD and applicable foundational documents; `_quarto.yml`, render configuration, navigation and project paths; home, Capabilities, Equipment, Notebook and Research; Notebook discovery, listing configuration and fixture visibility; legacy paths and URLs, feeds, sitemap, CNAME and canonical domain; missing links and assets; clean rendering and source preservation.

Identify the smallest justified changes before S2.1. Preserve Studio identity and native Quarto. Do not introduce a CMS, registry, schema or rendering engine, redesign the entire site, modify the commercial LLC website or deploy without explicit authorization.

Acceptance: current website configuration and organization are understood and documented; material integration problems are corrected or explicitly deferred; a clean local render and representative output review establish readiness. Record actual verification before acceptance. Prior website checks do not establish acceptance of current HEAD.

### S2.1 — Equipment profiles

- [ ] Review profiles against actual installed inventory, descriptions, representative images and resources.
- [ ] Distinguish installed equipment, tested processes and exploratory possibilities.

Use ordinary Notebook entries as authoritative equipment profiles; avoid redundant descriptions.

### S2.2 — Capabilities organization

- [ ] Review Capabilities landing page and equipment listing.
- [ ] Organize visitor-facing capabilities, distinguishing equipment, technologies, processes, materials and effects where useful.

Do not impose a formal taxonomy or new schema merely for navigation.

### S2.3 — Capabilities and Notebook integration

- [ ] Connect capability descriptions to relevant Notebook entries using native listings and precise links.
- [ ] Review relationships among equipment, capabilities, examples, fabrications and studies.

### S2.4 — Materials, processes and effects

- [ ] Develop useful views from actual Notebook content and improve category consistency where useful.
- [ ] Support multiple technologies and materials without additional storage hierarchies.

Do not infer tested combinations from equipment capabilities alone.

### S2.5 — Thematic discovery

- [ ] Establish thematic listings and cross-links; review category filters, search and visitor discovery.
- [ ] Use native Quarto listings wherever sufficient; add shared query helpers only for demonstrated needs.

### S2.6 — Studio identity and collaboration

- [ ] Review purpose, identity, navigation and visitor orientation.
- [ ] Clarify research, education, artistic inquiry and collaboration opportunities; add About content when warranted.

Avoid implying public walk-in access, guaranteed feasibility or unestablished services.

### S2 acceptance

Visitors can discover actual equipment, capabilities, materials, processes, effects and relevant Notebook content through coherent navigation, listings and links. The website distinguishes established capabilities, documented results and exploratory possibilities while remaining compatible with ordinary QMD authoring.

## S3 — Content, research and education

### S3.1 — Representative projects and creative work

- [ ] Curate representative fabrications, projects and creative work; improve metadata and resources.
- [ ] Connect work to relevant capabilities and investigations without duplicating authoritative entries.

Distinguish local work from external inspiration. Obtain authorization before publishing customer-specific work.

### S3.2 — Research organization

- [ ] Review Research landing page and existing investigations; preserve detailed UV roadmap and simplify future roadmaps where appropriate.
- [ ] Organize actual questions, observations, methods and evidence; connect equipment, materials, processes and outcomes.

Roadmaps express intentions, not completed work. Research organization does not require completion of every investigation or inferred coverage.

### S3.3 — Education and knowledge sharing

- [ ] Develop educational resources from actual Studio activities and connect them to investigations and fabrication examples.
- [ ] Present methods, settings, preparation, outcomes and limitations supported by evidence.

Distinguish documented methods from untested suggestions and external references.

### S3.4 — Galleries, comparisons and summaries

- [ ] Develop galleries, comparisons, selective summaries and derivatives where actual content warrants them.
- [ ] Review supporting images, material transformation, video, references and project file presentation.

Prefer native Quarto and existing helpers; avoid redundant assets and speculative infrastructure.

### S3 acceptance

Visitors can discover representative work, understand investigations and access useful educational material. Presentation distinguishes inspiration, saved configurations, observations, tested methods and uncertainty. New content does not require new software for each investigation.

## S4 — Publication and sustainability

### S4.1 — Presentation quality and accessibility

- [ ] Review desktop/mobile presentation, headings, navigation, alternative text, contrast and keyboard accessibility.
- [ ] Verify links, local and external media, native downloads, generated HTML, listings and asset inclusion.

Distinguish successful rendering from browser playback, provider embedding and asset availability.

### S4.2 — Privacy, authorization and licensing

- [ ] Review public repository content and assets, publication authorization, licensing, attribution, contribution and reuse guidance.
- [ ] Review separation of private working material and public content.

Public Git history is public even when Quarto excludes content. Acquisition permission does not establish publication permission.

### S4.3 — Rendering and reproducibility

- [ ] Verify clean checkout rendering, authored and external source immutability, authorized local refresh behavior, navigation, search, feeds, sitemap, canonical URLs and assets.
- [ ] Review reproducibility and record material dependency/environment limitations.

No mandatory preprocessing pipeline or LLM-dependent build.

### S4.4 — Sustainable maintenance

- [ ] Establish practical content maintenance and review; exercise authorized publication from ordinary working collections.
- [ ] Review everyday LKS authoring; introduce automation or CI only for demonstrated needs.
- [ ] Document material operational requirements in the appropriate foundational documents.

### S4.5 — Deployment and live verification

- [ ] Verify intended Pages source, deployment configuration, CNAME and canonical domain.
- [ ] Deploy only with explicit authorization; review live navigation, links, feeds, media and downloads.
- [ ] Verify independence of Studio and commercial LLC sites.

### S4 acceptance

The website is accessible, accurate, maintainable and reproducibly renderable. Published content is explicitly authorized. The owner can maintain the website and Notebook using ordinary authoring practices without speculative infrastructure or mandatory LLM involvement.

## Known limitations and outstanding coverage

These are not automatically new development requirements. Correct material defects and record explicit acceptance or deferral of limitations.

### Curation and metadata maintenance

- Relocation and category reference hints are advisory, not exhaustive dependency analysis; inherited metadata reporting is not effective configuration resolution.
- Replacement preserves permission bits but not necessarily ownership, ACLs, extended attributes or hard-link identity. Batch operations may partially succeed; abrupt termination may leave temporary files.
- Editorial expectations are advisory during capture except for a nonempty title. Named images are not automatically acquired; generalized list prompts beyond categories are unsupported.
- Optional image selection does not fingerprint the source before creation confirmation; external acquisition may collect properties after confirmation. Combined repair/acquisition failure coverage remains desirable.
- Repair is per-entry; existing image files are retained. Audit is not exhaustive schema, image decoding or publication review. Normalization is not semantic correction. Routine edits do not automatically update `date-modified`.

### Acquisition

- Native Windows Unicode filename selection remains manually unverified. External CLI coverage for custom collections, redirects, intervening edits and replacement failure is incomplete; live HTTP is not comprehensively verified.
- Remote raster validation checks MIME and signatures, not full decoding; socket timeout is not a total deadline. Local acquisition requires destination hard-link support. Ordinary recovery is not crash recovery or locking.
- Missing local image copies are reported rather than automatically downloaded. Direct image URL recognition is extension-based; unsupported URLs may remain references.

### Visual editing and presentation

- Visual editing is single-entry, with dedicated cards for `studio-resources`. Additional YAML is not exhaustive schema validation; resource identity and provider consistency still warrant audit and review. Use exclusive editing; external byte checks are not filesystem locking or multi-tab concurrency control.
- Local image selection validates supported filenames and availability, not decoded image quality. SVG and TIFF may be selectable without an editor preview. Existing remote page-image values are reported rather than silently rewritten. Other authoring paths are not a universal image-validation gate.
- YouTube embedding is implemented; other external video providers may use links. Local editor video serving has no range-request support. Browser playback, embedding and visual accessibility require manual review.
- Quarto may infer listing thumbnails despite `image: false`. Resource association alone does not establish inclusion, renderability or publication permission. The upstream Jupyter TCP encryption warning remains an accepted environment limitation.

## Deferred capabilities

Reconsider only when actual Studio activities demonstrate sufficient need and development is explicitly authorized.

- Batch representative image reassignment by resource identity, alternate collection selection and registration of manually maintained representative images where repeated authoring needs warrant them. Preserve existing associations and files; no implicit acquisition or deletion.
- Additional native format viewers, read-only extraction and comparison presentation where actual content warrants them. Derived fabrication YAML synchronization and associated fingerprint/baseline infrastructure are retired, not deferred.
- External working collections where public/private content management exceeds existing practices; composite maintenance commands or additional verification where repeated workflows justify them.
- Registries, advanced schemas, generalized templating, automated redirects, evidence grading and other infrastructure only when actual use establishes value.

Ordinary authoring remains valid without native projects, source associations, refresh or extraction.

## Ongoing Studio operations

Capture observations, failures and uncertainty; document materials, preparation, equipment, settings and outcomes; develop artistic work, tested methods and educational resources; maintain equipment and capability profiles; acquire and attribute resources; enrich and curate entries; maintain research roadmaps; review evidence and applicability; publish only authorized content. These are ordinary operations, not outstanding software milestones.

## Development discipline

Review HEAD and foundational documents before each authorized slice. Establish the actual problem, determine whether existing workflows address it, and identify the smallest justified change. Preserve ordinary QMD, native Quarto, human authorship and independent publication authorization. Record actual verification and limitations; implementation, passing tests and rendering are not comprehensive acceptance. Follow PROMPTS for delivery and verification.
