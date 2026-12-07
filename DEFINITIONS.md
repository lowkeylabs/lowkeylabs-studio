# Definitions

## Governance and collection

**Foundational documents:** ARCHITECTURE.md, DEFINITIONS.md, CHANGEPLAN.md, PROMPTS.md and README.md; authoritative version-controlled project context. PROMPTS.md governs human-directed LLM collaboration. Suggestions are proposals, not evidence.

**lowkeylabs Studio:** the overall open studio initiative for fabrication, research, artistic practice and education; an initiative of lowkeylabs LLC, not a separate legal entity. Public site: https://studio.lowkeylabs.com/; repository: https://github.com/lowkeylabs/lowkeylabs-studio.

**LLC site:** separate commercial website at https://lowkeylabs.com/. Its platform, transactions and publication are outside Studio scope.

**Notebook:** the evolving Studio knowledge collection, stored in repository `notebook/` for authorized publication; also the chronological public view at `notebook/index.qmd`.

**Notebook entry:** independently named immediate child directory of the selected collection root, containing `index.qmd` and optional resources. An uninitialized folder may temporarily lack QMD. The landing page is not an entry.

**Study:** a Notebook entry involving deliberate inquiry; also a historical generic term in existing maintenance software and technical documentation. Retain `lowkey-studies`, `lowkey_studies`, `lks` and `init-studies` identifiers.

**Study collection:** historical software term for the selected Notebook collection root; may reside outside the repository.

**Publication collection:** entries and resources explicitly authorized for public dissemination; may coincide with working collection.

**Fabrication workspace:** independently managed native projects, conventionally `local-projects/`, on local or shared storage.

**Study document:** historical software term for an entry's `index.qmd` narrative and YAML front matter. May be a note, project, method, investigation, experiment, reference, profile, lesson, tutorial or creative work. These are descriptive purposes, not mandatory types.

**Profile:** reference entry describing a machine, station, material, process or effect. Distinguish verified facts, installed configuration and exploratory possibilities.

**Station:** organized workspace supporting related activities. **Machine:** integrated fabrication or measurement system. **Tool:** functional component of a machine or station. These are descriptive distinctions, not storage hierarchies.

**Supporting resource:** local native fabrication file, artwork, model, image, video, measurement, roadmap or other relevant asset. No required asset hierarchy.

**Intake:** explicitly selected native project source for potential import. Conventional default is optional repository-relative Git-ignored `local-projects/`; alternative files or directories may be supplied. Fabrication workspace is not necessarily intake.

**Artifact ID:** current study folder identifier, optionally shared with Artifact Builder. Not immutable identity or required QMD field.

**Context:** optional meaningful first component of folder name, such as `investigation`, `method`, `note`, `tutorial`, `sample`, `fda`, `baird` or `lowkeylabs`. Known contexts may later be registered; unknown names remain valid.

## Public studio presentation

**Studio identity:** recognizable lowkeylabs STUDIO branding, distinct palette, typography, navigation and explicit LLC link. Dark Workshop is the initial proposed visual direction, not an immutable standard.

**Capability:** a process or resource available for consideration in studio work, qualified by equipment, materials, limitations and evidence. Not a promise of feasibility or access.

**Installed capability:** verified equipment or configuration present in the studio; does not imply a particular process has been validated.

**Tested process:** process with documented local trial evidence; specify outcome and limitations. A single successful test is not repeatability.

**Exploratory possibility:** proposed application or research question not yet locally established.

**Capabilities view:** visitor-facing introduction to creative possibilities, with Effects, Processes, Materials and Equipment views linking to authoritative Notebook profiles and evidence.

**Project (public view):** curated example of creative or fabrication work, possibly linked to one or more studies. Distinct from native fabrication project; not a required storage hierarchy or document type.

**Notebook view:** chronological, searchable and filterable public presentation of authorized entries, including failures and inconclusive results.

**Research view:** organized presentation of sustained investigations and their linked studies and roadmaps.

**Collaborator:** artist, maker, researcher, educator or other person working with the Studio under agreed conditions; does not imply open access or publication permission.

**Canonical site URL:** public Studio base URL used for Quarto metadata, sitemap and feeds; https://studio.lowkeylabs.com/.

**Technical fixture:** sample used for software development or regression verification; not automatically a visitor-facing project or evidence of fabrication.

## Naming

Prefer descriptive names, optionally `<context>-<subject>` with underscores separating words in subject. Existing names such as `diode-cork-coasters` remain valid. Neither QMD title nor XS filename must match folder. Renaming may change URLs and incoming links; local relative references remain portable. Do not duplicate folder identity in front matter. Preserve original native filenames unless explicitly curated.

Import normalizes XS filename stem by lowercasing, replacing runs outside ASCII letters, digits, underscores and hyphens with one underscore, and stripping leading/trailing underscores and hyphens. Empty normalized names, occupied study names (case-insensitive), and distinct new contents competing for same normalized name are collisions. Import does not invent suffixes or overwrite folders. This is an import convention, not restriction on manually named studies.

## Import matching

Discovery examines immediate XS files in selected intake directory or single selected XS file, and immediate XS files within immediate study directories. XS suffix matching is case-insensitive. Unrelated files and symlink entries ignored; explicitly selected symlink paths rejected.

- **Identical:** SHA-256 matches one or more curated files, regardless of folder or filename. No new copy needed.
- **Changed:** nonidentical bytes, exactly one matching embedded project ID, and no conflicting filename candidate.
- **Ambiguous:** conflicting identity or filename candidates, missing identity when exact matching fails, or distinct new contents sharing embedded project ID in intake batch. Missing curated identity also prevents otherwise unmatched sources from confidently being classified as new.
- **New:** no exact, identity or case-insensitive filename match, with sufficient identity information to distinguish source.
- **Collision:** new source cannot be assigned normalized folder safely.
- **Imported:** new source copied unchanged into newly created study folder, with original filename and verified fingerprint.

These describe current implementation, not guarantee of persistent native identity. Phase 9 will review them; changed UUID alone does not establish unrelatedness. Exact matches take precedence over identity checks. Filenames alone do not establish identity. Malformed archives during identity extraction are errors. Conflicts require human reconciliation; import does not replace native files or initialize QMD. Batch import is not all-or-nothing transaction.

## Fabrication concepts

**Native fabrication project:** saved machine-oriented design/configuration document such as XS. Authoritative for saved configuration, not actual execution or successful outcomes.

**Study-owned project:** native fabrication file within study folder, authoritative for saved configuration within that study.

**External project:** native file outside study folder, independently managed and potentially changing.

**External reference:** authored association with external resource; not automatically included in derived fabrication metadata.

**Project identity:** embedded identifier when present, distinct from filename and study identity. Matching clue, not assumed globally unique or stable across saves, copies or versions.

**Equipment:** machine, station, tool or configuration supporting Studio activities.

**Technology:** process family, e.g. diode, CO2, UV, MOPA or inkjet.

**Operation:** processing action such as printing, cutting, filled engraving or vector engraving.

**Process:** method of intentionally transforming matter or preparing fabrication inputs; distinct from the desired or observed effect.

**Technique:** method such as selective ablation, surface marking or relief engraving.

**Fabrication workflow:** related operations producing artifact, e.g. sticker print-and-cut. Distinct from repository maintenance workflows.

**Canvas:** native manufacturing layout or surface.

**Layer:** native visual/organizational classification of artwork. May contain multiple technologies.

**Group:** artwork association that may have manufacturing semantics, including relationships between source and derived geometry.

**Artwork object:** current native display/geometry record, potentially raster, vector or text.

**Effective processing configuration:** resolved device, mode, technology, operation and applicable settings for current artwork, after resolving profiles and overrides and accounting for exclusions. Stored obsolete bindings are not current operations.

**Material:** substance or composition processed; distinguish form, coating, dimensions and preparation. Native material codes require verified mappings. One material per project is convention, not guarantee.

**Resolved settings:** base profile values with ordered active overrides applied. Applicability is applicable, inapplicable or undetermined; missing distinct from null.

**Semantic equivalence:** conservative equality of retained values and states within comparable canvas/operation/laser context, not physical interchangeability.

**Product development:** design and documentation of reusable product and manufacturing method.

**Customer fabrication:** realization and documentation of individual customized or bespoke artifact; reusable product relationship optional.

**Material operation:** explicit association of material, technology and operation, independent of particular settings or outcomes.

**Effect:** intended or observed aesthetic or physical characteristic, such as tone, color, frosting, translucency, texture or relief. Different configurations of same material operation may achieve distinct effects. Distinguish intention from observation.

**Material recipe:** evidence-linked recommended configuration for specified physical material, equipment, operation and desired effect or outcome. Multiple recipes may serve one material operation. Selected recipes may be shared with ATOMM Materials Lab; automated submission and mobile evidence capture deferred.

## Maintenance and metadata

**Import:** explicitly discover unrepresented intake projects, create study folders and copy native sources unchanged. Does not initialize QMD.

**Initialization:** create missing `index.qmd` without overwriting existing ones.

**Extraction:** read native archives and resources without modifying them.

**Normalization:** represent extracted facts consistently, preserving provenance, unknowns and meaningful relationships.

**Synchronization:** discover study-owned native files and reconcile software-owned YAML; exclude external references. Zero native files valid. Not evidence review.

**Authored metadata:** human-maintained fields such as title, author, date, description, categories and supplemental material assertions.

**Derived metadata:** reproducible extracted/aggregated facts stored in designated software-owned section. Native sources remain authoritative.

**Validation:** read-only checks of structure, references, assertions and drift.

**Project drift:** differences in explicitly requested comparison of external and study-owned files. Independent evolution not inherently discrepancy. Absence of optional external source not drift.

**Metadata drift:** differences between current native files and synchronized YAML.

**Evidence drift:** configuration changes that may make previous observations inapplicable.

**File fingerprint:** SHA-256 cryptographic hash of source bytes.

**Semantic fingerprint:** proposed hash of normalized meaningful configuration independent of incidental serialization changes.

**Reviewed baseline:** explicitly acknowledged configuration associated with evidence; not automatically updated by synchronization. Representation deferred.

**Idempotence:** repeated maintenance with unchanged inputs produces no additional changes.

**Listing:** native Quarto view of selected Notebook entries.

**Generated view:** reproducible summary, catalog or report derived from authoritative sources.

## Metadata convention

Use ordinary Quarto fields and optional authored metadata. Illustrative, not finalized schema:

```yaml
---
title: Cork Coasters
author: lowkeylabs
date: 2026-11-27
material: cork
categories: [Coasters]
fabrication:
  technologies: [diode]
  projects:
    - file: Baird-calavera.xs
      name: Baird-calavera
      equipment: xtool-m2
---
```

Proposed `fabrication` section is software-owned and derived only from study-owned files. External references authored; structured syntax open. Remainder authored. Do not infer material from folder names or overwrite authored assertions. Preserve legacy fields pending explicit migration. Use Quarto native multiple-author representation. Reject duplicate YAML keys; preserve unknown fields. Missing metadata means unknown or not applicable, not failure. Dates generated at initialization must not be presented as experimental dates. Exact fields, vocabulary and serialization established by tests. No new mandatory metadata fields for Studio views; use curated links until evidence supports filtering.

## Roadmaps and evidence

**Roadmap:** optional research intention, independent of individual studies and not evidence of completion. Preferred future lightweight example:

```yaml
title: UV Laser Material Investigation
technologies: [uv]
materials: [anodized-aluminum, pu-leatherette, k5-crystal]
```

Use `roadmap.yaml` for new simplified roadmaps; preserve existing `roadmap.yml` and detailed topics until explicit migration. Independent lists do not imply every combination. Add explicit relationships when needed rather than mandatory item IDs. No placeholder QMD per topic.

**Documented coverage:** relevant documentation exists; distinguish references, observations, attempted experiments and outcomes.

**Research gap:** unanswered question or missing evidence; not proof of incompatibility.

**Experimental provenance:** source, material, equipment, preparation, conditions, methods and evaluation needed to interpret result.

**Repeatability:** comparable results under substantially identical documented conditions.

**Reproducibility:** comparable results under documented changed conditions, e.g. operator or laboratory.

**Transferability:** applicability to another machine, material or configuration, requiring evaluation.

**Processing envelope:** characterized range of settings producing acceptable outcomes under specified conditions.

**Outcome:** observed result, independent of workflow status; may be successful, partial, unsuccessful or inconclusive. One success not repeatable recipe.

**Next step:** authored research action or explicitly labeled derived suggestion. Automated coverage is not scientific completion.
