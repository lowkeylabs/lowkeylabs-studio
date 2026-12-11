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

Resume the Studio website workstream, beginning with S2.0.5. Emphasize actual content, useful visitor-facing presentation and sustainable maintenance.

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

Notebook feature development is complete. Do not reopen Notebook development merely to address previously deferred capabilities.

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

---------------------

## Deferred Notebook enhancements — authoring experience

The following enhancements have been identified through actual Studio authoring, content acquisition, curation and publication activities.

These are recorded development candidates, not active development requirements. Their inclusion does not reopen the completed Notebook development workstream or supersede the current Studio website priorities.

Implement these enhancements when operational needs justify the effort and development is explicitly authorized. Review current HEAD and applicable foundational documentation before implementation.

### N5.6.12 — Representative image curation

Extend existing metadata repair workflows to support selection and reassignment of representative images using resources already associated with Notebook entries.

Image-first capture establishes an association between the representative image and the resource inventory. Subsequent curation should maintain that relationship without requiring repeated acquisition, manual filename transcription or direct YAML editing.

NOTE:  we already can use:

```bash
lks 20 --source=camera --select=image --overwrite
```
to select an image visually.

This new command would complement this, allowing a quick reset of the image from one already stored in the note.

#### N5.6.12a — Explicit image resolution

Extend the existing `--repair` command to resolve representative images by resource ID, resource name or local filename.

Proposed commands:

```bash
lks 20 --repair image=3
lks 20 --repair image=after
lks 20 --repair image=finished.jpg
```

Use existing preview and apply conventions:

```bash
lks 20 --repair image=3 --apply
```

Resolution conventions:

- A positive integer identifies a resource by `id`.
- A resource name identifies a resource by `id-name`.
- A filename identifies an existing local image within the selected entry.
- Resource identifiers are resolved independently within each entry.
- Resolution must be deterministic and unambiguous.
- Do not use fuzzy matching or silently substitute another image.

Review compatibility with existing image repair behavior before establishing the final command contract.

#### N5.6.12b — Representative image and resource integrity

Maintain the relationship between the representative image and the resource inventory.

Every locally stored representative image assigned through the enhanced LKS workflow should also be registered as an image in `studio-resources`.

- [ ] Validate the requested image before changing metadata.
- [ ] Verify that the selected resource identifies an eligible local image.
- [ ] Register valid manually maintained images that are not already associated with the entry.
- [ ] Reuse existing resource records rather than creating duplicates.
- [ ] Allocate new resource IDs using established allocation conventions.
- [ ] Preserve existing resource IDs, names, titles, notes and unrelated properties.
- [ ] Preserve previous representative image files and resource associations.
- [ ] Register a previous unregistered representative image when replacing it, provided that the previous image remains valid.
- [ ] Preserve unrelated metadata and authored document content.
- [ ] Apply metadata and resource association changes together through existing per-entry transaction mechanisms.

Do not copy, rename, delete or reacquire an existing image merely to change its representative designation.

An unsuccessful image resolution must not clear or replace an existing `image` or `image-alt` value.

Initially restrict representative image reassignment to validated local images. Remote image reassignment remains deferred.

#### N5.6.12c — Alternative-text maintenance

Update `image-alt` appropriately when the representative image changes.

Proposed precedence:

1. Explicit alternative text supplied by the author.
2. Alternative text associated with the selected resource, if available.
3. Selected resource title.
4. Notebook entry title.
5. Human-readable filename.

For example:

```bash
lks 20 --repair image=after \
    image-alt="Copper plate after laser engraving" \
    --apply
```

Preserve existing alternative text when the representative image remains unchanged, unless the author explicitly requests a change.

Derived alternative text is an editorial convenience, not proof of accessibility or accurate visual description.

#### N5.6.12d — Interactive dot selection

Introduce the dot value as a request for interactive image selection.

```bash
lks 20 --repair image=.
```

The interactive workflow should:

- Display the selected Notebook entry.
- Display eligible image resources using their actual resource IDs.
- Display resource names, titles and filenames where available.
- Identify the current representative image.
- Report missing or invalid image resources separately.
- Prompt for the desired image resource.
- Offer appropriate alternative text as an editable default.
- Present a concise summary of proposed changes.
- Request confirmation before applying changes.
- Support cancellation without modifying the entry.

Where the current representative image is an eligible resource, offer it as the default selection.

Initially restrict interactive dot selection to a single Notebook entry. Do not initiate interactive selection for every entry in a batch.

The dot convention may eventually support interactive resolution of other metadata fields. Do not implement generalized dot-based editing as part of this increment.

#### N5.6.12e — Resource collection selection

Use the existing `--select` option to identify the resource collection used for representative image resolution, subject to review of existing command semantics.

Default to `studio-resources`.

The following proposed commands are equivalent:

```bash
lks 20 --repair image=.
lks 20 --repair image=. --select=studio-resources
```

An alternative collection may be selected explicitly:

```bash
lks 20 --repair image=. --select=photographs
```

Explicit resource ID and resource name resolution should also respect the selected collection.

When an image is selected from another collection, ensure that it is also appropriately registered in `studio-resources`, following established resource identity and ID allocation conventions.

Do not duplicate the underlying image file.

Preserve the original resource collection and its associations.

Review the existing acquisition meaning of `--select`, including scalar metadata targets, before extending its use to representative image repair.

#### N5.6.12f — Batch representative image maintenance

Support noninteractive representative image reassignment across selected Notebook entries.

For example:

```bash
lks --filter 'categories=Creation' --repair image=after
```

Apply the proposed changes explicitly:

```bash
lks --filter 'categories=Creation' \
    --repair image=after --apply
```

Support whole-Notebook selection using established selection conventions.

Resolve the requested image independently within each selected entry.

Missing named images are expected during batch processing and should not prevent processing of other eligible entries.

Skip an entry without modifying its image metadata when:

- The requested resource does not exist.
- The requested resource is not an image.
- The associated file is missing or invalid.
- The resource identifier is ambiguous.
- The filename is unsafe or unsupported.
- Resource registration cannot be completed safely.

Report the reason for each skipped entry.

Distinguish updated, unchanged, skipped and failed entries in the operation summary.

Repeated execution against unchanged inputs should not create duplicate resources, alter unrelated metadata or cause unnecessary document rewrites.

Batch operations remain collections of per-entry transactions rather than all-or-nothing transactions.

#### N5.6.12g — Preview and reporting

Preserve the established distinction between preview and application.

Provide concise, human-readable reporting of:

- Current and proposed representative images.
- Current and proposed alternative text.
- Proposed resource registrations.
- Entries requiring no changes.
- Skipped entries and reasons.
- Actual failures.
- Aggregate operation results.

Do not require authors to inspect complete YAML documents to understand routine image reassignment.

Preview operations must not modify documents, resources or image files.

Interactive confirmation must accurately describe the changes that will be applied.

#### N5.6.12h — Automated verification

Provide automated coverage for:

- Resource ID resolution.
- Resource name resolution.
- Local filename resolution.
- Interactive dot selection.
- Interactive cancellation and invalid selections.
- Default and alternative resource collections.
- Automatic registration of manually maintained images.
- Preservation of previous representative images.
- Resource ID allocation and duplicate prevention.
- Alternative-text precedence and preservation.
- Missing files and unsupported image formats.
- Unsafe paths and ambiguous resource identifiers.
- Batch processing with mixed eligible and ineligible entries.
- Preview immutability.
- Repeated execution and idempotence.
- Transaction failure recovery.
- Preservation of unrelated metadata and authored content.
- Compatibility with existing image acquisition and repair workflows.

Prefer existing test fixtures, resource validation functions and transaction mechanisms over parallel implementations.

Native Windows file selection is not required for choosing images already associated with an entry.

#### N5.6.12 acceptance

Authors can safely select representative images from existing Notebook resources without reacquiring or duplicating image files.

Interactive selection supports efficient individual entry curation. Explicit resource selection supports repeatable batch maintenance.

Representative image metadata and resource associations remain consistent. Missing or invalid resources do not cause loss of existing image designations.

Automated verification establishes successful operation, cancellation, failure handling, preview behavior and preservation of unrelated content.

### Implementation discipline

Before implementing either increment:

- Reload HEAD and review existing implementation and tests.
- Determine which proposed behaviors are already available.
- Review locally developed template changes and reconcile them with committed source.
- Identify the smallest remaining implementation changes.
- Preserve existing command conventions and ordinary QMD authoring.
- Update ARCHITECTURE and DEFINITIONS when new contracts are established.
- Update README and PROMPTS only where their respective responsibilities warrant changes.
- Record actual verification results and remaining limitations.

Do not introduce additional foundational documents, dependencies, resource registries or generalized command frameworks merely to accommodate these enhancements.

These development candidates remain deferred until explicitly authorized. Continue ordinary Studio authoring and the established website workstream in the meantime.

