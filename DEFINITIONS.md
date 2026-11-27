# Definitions

## Governance and collection

**Foundational documents:** ARCHITECTURE.md, DEFINITIONS.md, CHANGEPLAN.md, PROMPTS.md and README.md; the authoritative version-controlled project context. PROMPTS.md governs human-directed LLM collaboration. Suggestions are proposals, not evidence.

**Studies:** the overall initiative and curated collection.

**Study:** an independently named, self-contained directory under `studies/` containing `index.qmd` and optional resources. An uninitialized folder may temporarily lack QMD. Its purpose and contents are independent of its name.

**Study document:** the `index.qmd` narrative and YAML front matter. It may be a brief note, project, method, investigation, experiment, reference, material profile, lesson, tutorial, recipe, creative work or course. These are descriptive purposes, not required types or stages.

**Supporting resource:** a local native fabrication file, artwork, model, image, video, measurement, roadmap or other relevant asset. No required asset hierarchy.

**Intake:** an explicitly selected native project source before curation. The conventional default is optional, machine-specific, Git-ignored `local-projects/`; alternative files or directories may be supplied. Not an authoritative publication collection.

**Artifact ID:** the current study folder identifier, optionally shared with Artifact Builder. Not an immutable identity or a required QMD field.

**Context:** an optional meaningful first component of a folder name, such as `investigation`, `method`, `note`, `tutorial`, `sample`, `fda`, `baird` or `lowkeylabs`. Known contexts may later be registered for interpretation; unknown names remain valid.

## Naming

Prefer descriptive names, optionally `<context>-<subject>` with underscores separating words in the subject. Import starts from the XS filename stem; safe normalization and collision handling must be documented. Existing names such as `diode-cork-coasters` remain valid. Neither QMD title nor XS filename must match the folder. Renaming a folder may change published URLs and incoming links; local relative references remain portable. Do not duplicate folder identity in front matter. Preserve original native filenames unless explicitly curated.

## Fabrication concepts

**Native fabrication project:** a saved machine-oriented design/configuration document such as XS. It is authoritative for its saved configuration, not actual execution or successful outcomes.

**Project identity:** an embedded identifier when present, distinct from filename and study identity. It is a matching clue, not assumed globally unique across copies or versions.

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

## Maintenance and metadata

**Import:** explicitly discover unrepresented intake projects, create study folders and copy native sources unchanged. Does not initialize QMD.

**Initialization:** create missing `index.qmd` files without overwriting existing ones.

**Extraction:** read native archives and resources without modifying them.

**Normalization:** represent extracted facts consistently, preserving provenance, unknowns and meaningful relationships.

**Synchronization:** discover native files in a study and reconcile software-owned YAML metadata. Zero native files is valid. Synchronization is not evidence review.

**Authored metadata:** human-maintained fields such as title, author, date, description, categories and supplemental material assertions.

**Derived metadata:** reproducible extracted/aggregated facts stored in a designated software-owned section of front matter. Native sources remain authoritative.

**Validation:** read-only checks of structure, references, assertions and drift.

**Project drift:** differences between explicitly selected intake and curated native files representing the same project. Absence of an optional intake source is not drift.

**Metadata drift:** differences between current native files and their synchronized YAML representation.

**Evidence drift:** changes to a configuration that may make previously documented observations inapplicable.

**File fingerprint:** cryptographic hash (proposed SHA-256) of source bytes.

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

The proposed `fabrication` section is software-owned. The remainder is authored. Do not infer material from folder names or overwrite authored assertions. Preserve legacy fields pending explicit migration. Use Quarto's native multiple-author representation. Reject duplicate YAML keys; unknown fields remain preserved. Missing metadata means unknown or not applicable, not failure. Dates generated at initialization must not be presented as experimental dates. Exact fields, vocabulary and serialization will be established by tests.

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
