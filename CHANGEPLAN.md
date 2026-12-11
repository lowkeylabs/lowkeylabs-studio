# Change Plan

## Approach

Implement the vision in ARCHITECTURE in small independently verifiable slices. Capture real content now. Record progress, acceptance, limitations and deferred work here; do not update other foundational documents merely to reflect milestone status. Git records revision history. Check off only verified or explicitly accepted work.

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
- [x] N4 Curation and resource acquisition.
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
  - [x] N4.11 Generalized resources and URL acquisition.
    - [x] N4.11.0 Design and delivery slices approved.
    - [x] N4.11.1 Generalized model and identity.
    - [x] N4.11.2 Configurable preparation and offline classification (679 tests).
    - [x] N4.11.3 Integrated URL and direct image acquisition (717 tests).
    - [x] N4.11.4 Real CLI acceptance with substituted HTTP transport (725 tests).
    - [x] N4.11.5 Documentation closeout.

## N5 — Optional presentation and metadata management

N5 extends the Notebook from capture, curation and resource acquisition into optional structured presentation and practical metadata maintenance. Ordinary QMD remains canonical. Native Quarto owns document rendering and website presentation. LKS provides independent authoring and maintenance conveniences.

- [x] N5.1 Minimal native `_template.qmd` include proof.
- [x] N5.2 Python execution context, originating document identification and presentation infrastructure (726 tests).
- [x] N5.3 Resource presentation and material transformation (731 tests).
  - [x] N5.3.1 Simplified native template architecture with independently ordered presentation cells.
- [x] N5.4 Metadata policy and audit.
  - [x] N5.4.0 Metadata and CLI design.
  - [x] N5.4.1 Shared entry selection.
  - [x] N5.4.2 Configurable metadata policy.
  - [x] N5.4.3 Read-only metadata audit (747 tests).
- [x] N5.5 Metadata normalization, preview and explicit application (768 tests).
- [ ] N5.6 Metadata repair, policy-aware creation and integrated acceptance.
  - [x] N5.6.1 Interactive metadata repair (780 tests).
  - [x] N5.6.2 CLI composition and explicit metadata assignments.
  - [x] N5.6.3 Interactive preview and final confirmation (786 tests).
  - [x] N5.6.4 Interactive representative image acquisition and repair (788 tests).
  - [x] N5.6.5 Policy-aware interactive note creation and resource acquisition (790 tests).
  - [ ] N5.6.6 Integrated acceptance and foundational documentation closeout.
    - [ ] N5.6.6a Narrow capture prompts and explicitly distinguish creation-time
      questionnaire from editorial expectations (implemented and committed; acceptance pending).
    - [ ] N5.6.6b Integrated regression tests, configuration examples and
      documentation reconciliation (implemented and committed; acceptance pending).

### Presentation decisions

Use an optional shared native `_template.qmd`, available through group-local includes. Keep initialization and presentation sections in separate Python cells. The template's physical section order determines presentation order.

Presentation supports material transformation, supporting images, project files and video resources. Presentation settings support normal, all and diagnostic modes. Named before/after images support material transformation; supporting image presentation avoids duplication of images already presented in that transformation.

Native Quarto metadata and local authored metadata remain distinct. Presentation consumes stored resource metadata without modifying sources or harvesting remote metadata.

Do not introduce a generalized document engine, mandatory shortcode, section registry, preprocessing pipeline or formal document classes. Related-entry sections and additional thematic views remain optional future work driven by actual content.

### Metadata management decisions

Use native Quarto metadata fields wherever appropriate. Retain `studio-resources` as the default structured resource collection.

Metadata policy defines expectations, defaults, category-specific requirements and preferred field ordering. Groups remain organizational locations rather than metadata schemas.

Keep audit, normalization and repair distinct:

- Audit reports findings without modifying entries.
- Normalization improves representation without inventing content.
- Repair makes explicitly authorized changes to authored metadata.
- Interactive creation uses template values, policy defaults and author input.

Canonical paths, numeric selectors and filters compose with supported maintenance actions. Standalone canonical selection displays and saves a one-entry listing. No hidden persistent selection scope is introduced.

Interactive repair and creation preview proposed changes and provide final confirmation. The default is acceptance; explicit cancellation remains available. Noninteractive maintenance retains explicit application requirements.

### N5.6.6a–b design refinement (implemented; acceptance pending)

Keep entry creation a brief, repeatable first step. `notebook/notes/_index.qmd` owns
initial document structure and explicit values; author-controlled front matter
remains canonical. The built-in minimal template is deliberately sparse.

Do not turn `metadata.default.required`, `metadata.default.recommended` or
category-specific editorial expectations into an interactive capture form.
Instead, `[metadata.creation].prompt-fields` explicitly selects creation-time
questions, defaulting to `title`. A name supplied to `--new` satisfies title
without another prompt. When unnamed, title remains required. Only fields
listed in `prompt-fields`, or author-specified template markers, are prompted
through the general metadata questionnaire. Image choice and alternative text
are handled separately. Configured prompt fields are processed before silent
default insertion; explicit template values suppress ordinary configured prompts.
General and creation-specific metadata defaults are inserted silently when a
field is absent; literal template values take precedence.

An optional representative image is offered with `Get image? [Y/n]:` before
opening a native dialog. No dialog opens when declined, when a representative
image is already provided or when the template already specifies an image.
When a camera source is not configured, lightweight creation may continue
without an image; image-alt text is requested only when an image is supplied.
The entry and metadata are previewed, followed by `Create or cancel [create]:`.
Cancellation does not publish the staged entry.

Subsequent `lks` invocations remain the expected route to acquire resources,
audit findings, repair authored metadata, normalize representation and curate
entries. The selection cache is not an implicit ongoing editing scope. This
is progressive enrichment, not an additional document type or a new registry.

## Current priority — N5.6.6

Complete integrated acceptance and documentation reconciliation before returning to the Studio website workstream.

### Documentation

Retain the four foundational documents and this development plan. README is a concise overview and command reference; consolidate substantive AUTHORING guidance into ARCHITECTURE and DEFINITIONS before deleting AUTHORING.md. Do not treat this consolidation as accepted until reviewed.

- [ ] Reconcile CHANGEPLAN with actual milestones and acceptance evidence.
- [ ] Reconcile ARCHITECTURE with accepted metadata management, creation and presentation contracts.
- [ ] Update README with practical authoring and maintenance workflows.
- [ ] Extend DEFINITIONS with accepted terminology.
- [ ] Review PROMPTS; change only if collaboration practices materially change.

### Integrated acceptance

- [ ] Exercise minimal note creation with name-supplied title, date/author defaults
      and no prompts for descriptive editorial fields.
- [ ] Exercise unnamed note creation and configured additional creation prompts,
      including category selection and explicit template markers.
- [ ] Exercise affirmative/negative image choice before native selection,
      explicit image acquisition, alternative text and missing camera source.
- [ ] Discover the created entry using shared selectors.
- [ ] Audit missing or invalid metadata.
- [ ] Repair metadata through explicit assignments and interactive repair.
- [ ] Exercise interactive image repair and associated metadata updates.
- [ ] Normalize metadata and verify unchanged reruns.
- [ ] Curate the entry into an appropriate group.
- [ ] Render narrative, structured and hybrid documents.
- [ ] Verify rendered links, assets, headings, listings and source immutability.
- [ ] Verify default interactive acceptance and explicit cancellation.
- [ ] Exercise applicable acquisition and repair failure paths.
- [ ] Run software verification and record actual results.
- [ ] Review remaining limitations and explicitly accept or defer them.

Automate CLI workflows using isolated repositories and substituted external boundaries where practical. Retain manual acceptance for installation-specific Windows behavior, actual Quarto rendering and visual presentation.

Do not deploy or publish as part of this slice.

## Acceptance evidence and outstanding limitations

### N3 and N4

User verified the recorded software baselines; Ruff and Pyright were green at the accepted acquisition baselines. N4.10.1 isolated proof used Quarto 1.11.9 and Python 3.14.6: native `resources` rejected mappings; `studio-resources` passed lookup and linked asset checks. N4.10.2 used PowerShell 7.6.11: network/OneDrive paths, single/multiple selection, cancellation, invalid directory rejection and sorting persistence across WSL shutdown verified. Unicode filenames remain manually unverified. N4.10.9 manual Windows acquisition and full site rendering with HTML review accepted.

N4.11.4 acceptance covers mixed video/image acquisition, explicit properties, provider aliases, duplicate no-ops, original URL/body/cache preservation, staged creation and cancellation, invalid MIME/signature, collisions and identical reuse. Configuration and HTTP tests are isolated. Dedicated external CLI acceptance coverage for custom collections, redirects, intervening document edits and replacement-failure recovery remains incomplete. Live HTTP and provider embedding are not established. Image checks are signature/MIME checks, not full decoding; socket timeout is not a total deadline. See ARCHITECTURE for transaction assumptions and protected requirements. Local copying uses destination hard-link support for independent temporary bytes, not links to sources.

Curation impact scanning recognizes common inline Markdown links/images and simple includes; reference-style Markdown, HTML, YAML, absolute Studio URLs and dynamic listings are not comprehensively analyzed. Code examples may produce false positives. Excluded directory names (docs, local-projects, tests, src, assets), hidden paths and symlinks can omit references; ancestor metadata reporting is not per-nested-entry inheritance analysis. Category reference hints use conservative case-insensitive substring scanning in authored QMD/YAML/EJS, not confirmed dependencies. Category replacement preserves permission bits but not guaranteed ownership, ACLs, extended attributes or hard-link identity; abrupt termination can leave temporary files. These are known limitations, not new acceptance blockers unless explicitly prioritized.

### N5 presentation

Native include and Python execution proofs were accepted. N5.3 and N5.3.1 received user-reported successful software verification, full rendering and manual presentation review.

Presentation uses local metadata and authorized resources. External video references currently provide links; provider-specific embedding is not established as a verified general capability.

The upstream Jupyter TCP encryption warning observed during Quarto execution was accepted for the current workflow. Independent CurveZMQ verification succeeded. No dependency downgrade, local patch or warning suppression was introduced.

### N5 metadata maintenance

User-reported software acceptance:

| Slice | Passing tests |
| --- | ---: |
| N5.4.3 | 747 |
| N5.5 | 768 |
| N5.6.1 | 780 |
| N5.6.2–3 | 786 |
| N5.6.4 | 788 |
| N5.6.5 | 790 |

Pyright and Ruff were reported green at the N5.6.5 baseline.

Manual interactive image repair and cancellation were accepted at N5.6.4. N5.6.5 changes the default final interactive confirmation from cancellation to acceptance for creation and repair. Automated acceptance of this change is established; integrated manual acceptance remains outstanding.

N5.6.6a–b implementation is committed, but no new full software acceptance baseline has been reported.
A partial independent check of the delivered metadata policy changes passed 15
pytest cases under Python 3.13. Complete software verification (`make verify`)
and manual Quarto/Windows acceptance must be performed in the user's working
repository; do not mark these proposals accepted until those checks succeed.

### N5 limitations and follow-up

- Metadata expectations are advisory during creation, except that a nonempty title is required.
- Named image expectations, including before/after images, are reported but not automatically acquired during creation.
- Optional representative image acquisition does not establish a source fingerprint before final creation confirmation.
- Explicit external resource acquisition may collect additional properties after creation confirmation.
- Custom list-valued template prompt markers other than categories are rejected with a targeted error; richer list prompting is deferred.
- Additional failure-path coverage for combined metadata repair and image acquisition remains desirable.
- Interactive repair operates through per-entry transactions; a batch is not an all-or-nothing transaction.
- Existing representative image files are not automatically removed when metadata associations change.
- Metadata audit is not exhaustive schema validation, image decoding or publication review.
- Normalization is representation maintenance, not semantic correction or evidence validation.
- No automatic date-modified update is required for normalization or routine metadata maintenance.

Review these limitations during N5.6.6. Record explicitly accepted deferrals rather than silently expanding the slice or claiming unsupported functionality.

## Studio website workstream (S0–S4)

Retain prior completed work: S0 foundational/site alignment; S1 native theme, home, canonical URL and navigation; S2.0.1–3 initial Notebook rename, Quarto path changes and foundational alignment. Prior checks are historical, not verification of the new migration. The N work above supersedes the immediate S2.0.4 path correction scope. Do not reopen the entire website design.

Resume this workstream after N5.6.6 acceptance and explicit authorization. Prioritize actual Studio content and useful visitor-facing presentation over speculative software infrastructure.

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
