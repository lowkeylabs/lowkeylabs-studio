# Definitions

## Core concepts

**Studies:** the overall initiative and authoritative collection of knowledge documents.

**Study document:** an independently maintained, coherent unit of knowledge, represented by a directory containing `index.qmd` and optional assets.

**Roadmap:** a structured statement of research intentions associated with a larger study. It describes planned work, not evidence of results.

**Roadmap item:** an identifiable planned phase, module or topic. Items can be linked to multiple study documents.

**Listing:** a native Quarto view of documents selected from the collection.

**Generated view:** a reproducible page or report derived from authoritative source files by software.

**Technology:** a fabrication process family, such as UV, CO2, diode or MOPA laser processing.

**Equipment:** a particular machine or configuration implementing a technology.

**Material:** the substance or composition being processed. Form, coating, dimensions and preparation are separate characteristics where relevant.

**Technique:** a method of processing, such as surface marking, selective ablation or relief engraving.

## Project governance and collaboration

**Foundational documents:** the version-controlled project context comprising `ARCHITECTURE.md`, `DEFINITIONS.md`, `CHANGEPLAN.md`, `PROMPTS.md` and `README.md`. These are governance documents, not study documents.

**LLM collaboration guide (`PROMPTS.md`):** the authoritative project-specific instructions and reusable working prompts for LLM-assisted development, research, documentation, artistic inquiry and education. It governs collaboration practices, not the architecture or metadata schema.

**LLM-assisted collaboration:** human-directed work in which an LLM assists with planning, analysis, implementation or authoring. Human contributors remain responsible for decisions and verification. LLM-generated suggestions are not experimental evidence.

**Project context:** the current foundational documents, relevant repository state and source evidence needed for a task. Earlier conversations may inform work but do not replace current repository context.

## Document types

The following vocabulary is an initial convention, not a mandatory schema.

| Type | Purpose |
|---|---|
| `note` | Informal observation, question or laboratory record |
| `investigation` | Open-ended inquiry or larger research program |
| `experiment` | Documented test with methods, conditions and outcomes |
| `reference` | Annotated external resource |
| `material` | Material characterization and consolidated knowledge |
| `module` | Curated grouping of research or learning topics |
| `lesson` | Explanation of a concept or principle |
| `tutorial` | Guided practical procedure or exercise |
| `recipe` | Processing method supported by documented evidence, with limitations |
| `project` | Applied design or fabrication activity |
| `work` | Creative artifact or collection and its interpretation |
| `course` | Curated instructional sequence |

A note need not become another document type. Create separate documents when they represent distinct intellectual contributions; preserve links and provenance.

## Naming conventions

Initial proposed convention: type-first, descriptive directory slugs, lowercase ASCII letters, digits and hyphens. Each directory contains `index.qmd`.

```text
studies/
  investigation-uv-laser/index.qmd
  module-uv-fundamentals/index.qmd
  note-2026-11-22-uv-glass-focus/index.qmd
  experiment-uv-k5-surface-marking-001/index.qmd
  material-k5-crystal/index.qmd
  reference-xtool-materials-lab/index.qmd
```

Use `<type>-<technology>-<material>-<subject>` where appropriate; technology and material qualifiers are optional. References may use source and subject. Dates are useful for chronological notes; experiment sequences distinguish repeated tests. Author or equipment qualifiers may resolve collisions. Avoid encoding module order in filenames. Keep published slugs stable even if classification changes; metadata is authoritative. This convention is provisional until exercised with actual documents.

Document-local assets may use `artwork/`, `models/`, `data/`, `photos/` or other meaningful names when needed. Avoid empty placeholder directories.

## Metadata

Initial authoring convention uses native Quarto fields plus a document type. Additional fields are optional until needed. Example:

```yaml
---
title: Initial UV Surface Marking of K5 Crystal
author: lowkeylabs
date: 2026-11-22
description: An initial attempt to mark transparent crystal.
document-type: experiment
categories: [UV, Glass, Experiment]
technologies: [uv]
materials: [k5-crystal]
equipment: [xtool-x1-uv-5w]
roadmap-items: [UV-L03.01, UV-L03.02]
status: completed
outcome: unsuccessful
---
```

Use Quarto's native author representation for multiple authors. Categories support presentation; structured fields support precise relationships and queries. Do not assume Quarto infers material hierarchies or independent facets. Controlled vocabularies and automatic category derivation are deferred.

Suggested workflow statuses: planned, active, completed, deferred. Suggested experiment outcomes: successful, partial, unsuccessful, inconclusive. Status and outcome are independent; a completed experiment may be unsuccessful. Missing outcome means unknown or not applicable, not failure. These vocabularies remain provisional.

## Roadmaps

An optional `roadmap.yml` resides alongside the owning study document. Initial proposed structure:

```yaml
id: uv-laser
title: Exploring the Capabilities of the UV Laser
objectives:
  - Characterize UV laser interactions with materials.
phases:
  - id: UV-foundations
    title: Foundations
    modules:
      - id: UV-L01
        title: Fundamentals and Calibration
        topics:
          - id: UV-L01.01
            title: Wavelength and Absorption
          - id: UV-L01.02
            title: Optical Configuration and Focal Distance
```

Optional objectives, questions, prerequisites and expected artifacts may be added as needed. List order expresses intended sequence; identifiers are stable, not positional. Initially require globally unique linkable item IDs across roadmaps; use technology or program prefixes to avoid collisions. Cross-roadmap references and formal schema versioning can be refined later. Use simple YAML mappings, sequences and scalars; avoid custom tags and aliases. Quote ambiguous strings. Reject duplicate keys when validation is implemented.

Documents declare `roadmap-items` to associate themselves with planned work. Do not maintain duplicate lists of associated documents in the roadmap. A topic can exist without a corresponding QMD file. A document can exist without a roadmap association.

## Evidence and progress

**Documented coverage:** a roadmap item has associated knowledge documents. Reference coverage, observation coverage and experimental coverage should be distinguishable.

**Research gap:** an unanswered question, missing evidence or planned item lacking relevant documentation. Automated reports identify candidates for review, not scientific conclusions.

**Experimental provenance:** the source, equipment, material, preparation, conditions, methods and evaluation needed to interpret a result.

**Repeatability:** the ability to obtain comparable results under substantially identical documented conditions. One successful attempt is not proof of repeatability.

**Reproducibility:** the ability to obtain comparable results under documented changed conditions, such as a different operator or laboratory. State which conditions changed.

**Transferability:** the applicability of a method to another machine, material or configuration. Transferability requires evaluation rather than an assumption that settings are interchangeable.

**Processing envelope:** a characterized range of settings producing acceptable outcomes under specified conditions.

**Next step:** an authored research action or a clearly labeled derived suggestion. A linked document does not automatically mark a topic complete. Formal evidence grades and progress calculations are deferred until real examples justify them.
