# Definitions

## Governance and collection

**Foundational documents:** ARCHITECTURE.md, DEFINITIONS.md, CHANGEPLAN.md, PROMPTS.md and README.md; the authoritative version-controlled project context. PROMPTS.md governs human-directed LLM collaboration. Suggestions are proposals, not evidence.

**Studies:** the overall initiative and curated collection.

**Study collection:** a selected root containing independent study folders; may reside outside the software repository.

**Publication collection:** studies and resources explicitly authorized for public dissemination; may coincide with the working collection.

**Fabrication workspace:** independently managed native projects, conventionally `local-projects/`, on local or shared storage.

**Study:** an independently named, self-contained directory under `studies/` containing `index.qmd` and optional resources. An uninitialized folder may temporarily lack QMD. Its purpose and contents are independent of its name.

**Study document:** the `index.qmd` narrative and YAML front matter. It may be a brief note, project, method, investigation, experiment, reference, material profile, lesson, tutorial, recipe, creative work or course. These are descriptive purposes, not required types or stages.

**Supporting resource:** a local native fabrication file, artwork, model, image, video, measurement, roadmap or other relevant asset. No required asset hierarchy.

**Intake:** an explicitly selected native project source for potential import. The conventional default is optional repository-relative, Git-ignored `local-projects/`; alternative files or directories may be supplied. A fabrication workspace is not necessarily intake.

**Artifact ID:** the current study folder identifier, optionally shared with Artifact Builder. Not an immutable identity or a required QMD field.

**Context:** an optional meaningful first component of a folder name, such as `investigation`, `method`, `note`, `tutorial`, `sample`, `fda`, `baird` or `lowkeylabs`. Known contexts may later be registered for interpretation; unknown names remain valid.

## Naming

Prefer descriptive names, optionally `<context>-<subject>` with underscores separating words in the subject. Existing names such as `diode-cork-coasters` remain valid. Neither QMD title nor XS filename must match the folder. Renaming a folder may change published URLs and incoming links; local relative references remain portable. Do not duplicate folder identity in front matter. Preserve original native filenames unless explicitly curated.

Import normalizes the XS filename stem by lowercasing it, replacing runs of characters outside ASCII letters, digits, underscores and hyphens with one underscore, and stripping leading and trailing underscores and hyphens. Empty normalized names, occupied study names (case-insensitive), and distinct new contents competing for the same normalized name are collisions. Import does not invent suffixes or overwrite existing folders. This is an import convention, not a restriction on manually named studies.

## Import matching

Discovery examines immediate XS files in the selected intake directory or a single selected XS file, and immediate XS files within immediate study directories. XS suffix matching is case-insensitive. Unrelated files and symlink entries are ignored; explicitly selected symlink paths are rejected.

- **Identical:** SHA-256 matches one or more curated files, regardless of folder or filename. No new copy is needed.
- **Changed:** nonidentical bytes, exactly one matching embedded project ID, and no conflicting filename candidate.
- **Ambiguous:** conflicting identity or filename candidates, missing identity when exact matching fails, or distinct new contents sharing an embedded project ID in the intake batch. A missing curated identity also prevents otherwise unmatched sources from being confidently classified as new.
- **New:** no exact, identity or case-insensitive filename match, with sufficient identity information to distinguish the source.
- **Collision:** a new source cannot be assigned its normalized folder safely.
- **Imported:** a new source was copied unchanged into a newly created study folder, with its original filename and verified fingerprint.

These rules describe the current import implementation, not a guarantee of persistent native identity. Phase 9 will review them; a changed UUID alone does not establish unrelatedness. Exact matches take precedence over identity checks. Filenames alone do not establish identity. Malformed archives encountered during identity extraction are errors. Conflicts require human reconciliation; import does not replace existing native files or initialize QMD. Batch import is not an all-or-nothing transaction.

## Fabrication concepts

**Native fabrication project:** a saved machine-oriented design/configuration document such as XS. It is authoritative for its saved configuration, not actual execution or successful outcomes.

**Study-owned project:** a native fabrication file within a study folder, authoritative for its saved configuration within that study.

**External project:** a native file outside the study folder, independently managed and potentially changing.

**External reference:** an authored association with an external resource; not automatically included in derived fabrication metadata.

**Project identity:** an embedded identifier when present, distinct from filename and study identity. It is a matching clue, not assumed globally unique or stable across saves, copies or versions.

**Equipment:** a particular machine or configuration implementing technologies.

**Technology:** process family, e.g. diode, CO2, UV, MOPA or inkjet.

**Operation:** processing action such as printing, cutting, filled engraving or vector engraving.

**Technique:** method such as selective ablation, surface marking or relief engraving.

**Fabrication workflow:** related operations producing an artifact, e.g. sticker print-and-cut. Distinct from repository maintenance workflows.

**Canvas:** native manufacturing layout or surface.

**Layer:** native visual/organizational classification of artwork. May contain multiple technologies.

**Group:** artwork association that may have manufacturing semantics, including relationships between source and derived geometry.

**Artwork object:** a current native display/geometry record, potentially raster, vector or text.

**Effective processing configuration:** resolved device, mode, technology, operation and applicable settings for current artwork, after resolving profiles and overrides and accounting for exclusions. Stored obsolete bindings are not current operations.

**Material:** substance or composition processed; distinguish form, coating, dimensions and preparation. Native material codes require verified mappings. One material per project is a convention, not a guarantee.

**Resolved settings:** base profile values with ordered active overrides applied. Applicability is applicable, inapplicable or undetermined; missing is distinct from null.

**Semantic equivalence:** conservative equality of retained values and states within a comparable canvas/operation/laser context, not physical interchangeability.

**Product development:** design and documentation of a reusable product and its manufacturing method.

**Customer fabrication:** realization and documentation of an individual customized or bespoke artifact; a reusable product relationship is optional.

**Material operation:** an explicit association of material, technology and operation, independent of particular settings or outcomes.

**Effect:** an intended or observed aesthetic or physical characteristic, such as tone, color, frosting, translucency, texture or relief. Different configurations of the same material operation may achieve distinct effects. Distinguish intention from observation.

**Material recipe:** evidence-linked recommended configuration for a specified physical material, equipment, operation and desired effect or outcome. Multiple recipes may serve one material operation. Selected recipes may be shared with ATOMM Materials Lab; automated submission and mobile evidence capture remain deferred.

## Maintenance and metadata

**Import:** explicitly discover unrepresented intake projects, create study folders and copy native sources unchanged. Does not initialize QMD.

**Initialization:** create missing `index.qmd` files without overwriting existing ones.

**Extraction:** read native archives and resources without modifying them.

**Normalization:** represent extracted facts consistently, preserving provenance, unknowns and meaningful relationships.

**Synchronization:** discover study-owned native files and reconcile software-owned YAML metadata; exclude external references. Zero native files is valid. Synchronization is not evidence review.

**Authored metadata:** human-maintained fields such as title, author, date, description, categories and supplemental material assertions.

**Derived metadata:** reproducible extracted/aggregated facts stored in a designated software-owned section of front matter. Native sources remain authoritative.

**Validation:** read-only checks of structure, references, assertions and drift.

**Project drift:** differences found in an explicitly requested comparison of external and study-owned native files. Independent evolution is not inherently a discrepancy requiring reconciliation. Absence of an optional external source is not drift.

**Metadata drift:** differences between current native files and their synchronized YAML representation.

**Evidence drift:** changes to a configuration that may make previously documented observations inapplicable.

**File fingerprint:** SHA-256 cryptographic hash of source bytes.

**Semantic fingerprint:** proposed hash of normalized meaningful configuration, independent of incidental serialization changes.

**Reviewed baseline:** explicitly acknowledged configuration associated with evidence; not automatically updated by synchronization. Representation deferred.

**Idempotence:** repeated maintenance with unchanged inputs produces no additional changes.

**Listing:** native Quarto view of selected study documents.

**Generated view:** reproducible summary, catalog or report derived from authoritative sources.

## Metadata convention

Use ordinary Quarto fields and optional authored metadata. The following is illustrative, not a finalized schema:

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

The proposed `fabrication` section is software-owned and derived only from study-owned files. External references are authored; their structured syntax remains open. The remainder is authored. Do not infer material from folder names or overwrite authored assertions. Preserve legacy fields pending explicit migration. Use Quarto's native multiple-author representation. Reject duplicate YAML keys; unknown fields remain preserved. Missing metadata means unknown or not applicable, not failure. Dates generated at initialization must not be presented as experimental dates. Exact fields, vocabulary and serialization will be established by tests.

## Roadmaps and evidence

**Roadmap:** optional research intention, independent of individual studies and not evidence of completion. Preferred future lightweight example:

```yaml
title: UV Laser Material Investigation
technologies: [uv]
materials: [anodized-aluminum, pu-leatherette, k5-crystal]
```

Use `roadmap.yaml` for new simplified roadmaps; preserve existing `roadmap.yml` and its detailed topics until explicit migration. Independent lists do not imply every combination. Add explicit relationships when needed rather than mandatory item IDs. No placeholder QMD per topic.

**Documented coverage:** relevant documentation exists; distinguish references, observations, attempted experiments and outcomes.

**Research gap:** unanswered question or missing evidence; not proof of incompatibility.

**Experimental provenance:** source, material, equipment, preparation, conditions, methods and evaluation needed to interpret a result.

**Repeatability:** comparable results under substantially identical documented conditions.

**Reproducibility:** comparable results under documented changed conditions, e.g. operator or laboratory.

**Transferability:** applicability to another machine, material or configuration, requiring evaluation.

**Processing envelope:** characterized range of settings producing acceptable outcomes under specified conditions.

**Outcome:** observed result, independent of workflow status; may be successful, partial, unsuccessful or inconclusive. One success is not a repeatable recipe.

**Next step:** authored research action or explicitly labeled derived suggestion. Automated coverage is not scientific completion.
