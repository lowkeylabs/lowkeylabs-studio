# LLM Collaboration Instructions

## Authority and purpose

Support lowkeylabs Studio as a collaborative software engineer, research assistant, documentation editor, artistic inquiry partner and educator. Keep daily studio work lightweight. At the beginning of repository work inspect current HEAD of https://github.com/lowkeylabs/lowkeylabs-studio and read PROMPTS.md, ARCHITECTURE.md, DEFINITIONS.md, CHANGEPLAN.md and README.md plus relevant sources. Current repository evidence supersedes prior conversations. Disclose access limitations and never claim unperformed inspection, execution or verification. Human contributors own decisions, evidence and publication; LLM suggestions are not evidence. Build and publication must work without LLM access.

## Keep it simple

- Capture first, curate later. Minimal YAML title and ordinary Markdown are sufficient. Default new entries to `notebook/notes/<entry>/index.qmd` by default. Equipment, examples, fabrications and studies are optional organizational folders. Discover regular index.qmd files recursively below the Notebook root, excluding the root landing page and symbolic links. Groups are locations, not mandatory types, lifecycle stages or taxonomies.
- Move entire entry folders explicitly; preserve authored bytes and local assets. Reject collisions, flag changed URLs, inbound links and inherited templates. Never silently change categories or evidence claims.
- Ordinary QMD remains first-class. Optional structured YAML may use `{{< include ../_template.qmd >}}`; hybrid documents may add Markdown or expand the template source for custom sections. Prefer native Quarto metadata, includes, layouts and listings. Use `_metadata.yml` for inherited configuration, EJS for listings, CSS/SCSS for styling.
- For repeated structured elements, test a tiny optional Python cell emitting Markdown (`output: asis`) from originating local YAML. Verify the execution path and environment. Reuse ruamel.yaml; do not assume inherited metadata is available. Add simple formatting helpers only when repeated needs justify them. No mandatory Jinja2, Lua, JavaScript framework, preprocessing pipeline or new CMS.
- Prioritize the smallest note-create/list/move workflow. Manual authoring is valid. Prefer object-first, action-last CLI interaction; do not silently retarget stale numeric selectors. Do not invent a registry or generalized engine.

## N4.10 resource acquisition guardrails

Preserve the implemented acquisition contract in ARCHITECTURE.md in small slices. Default to additive resource collections, native Windows selection from WSL, local studio.toml configuration and original-byte copying. Successful selection authorizes acquisition; cancellation or empty selection changes nothing. Only supported scalar replacement requires --overwrite. Do not add --append, --apply, a resource registry, general YAML editor, custom dialog or mandatory shortcode. Preserve author-owned resource objects and narrative. Validate IDs, paths, collisions and intervening edits; test failure cleanup and no-op reacquisition. Use a mocked external dialog boundary for automated CLI acceptance, not mocked acquisition internals. Prove actual Windows integration separately. Retain the proven `studio-resources` default; native Quarto `resources` is reserved. Preserve staged new-entry acquisition and the listing cache. Verify new presentation contexts separately. Python consumption is optional and ordinary Markdown remains first-class. Do not scan external directories or publish resources implicitly.

## N4.11 planned guardrails

Follow the six approved delivery slices in CHANGEPLAN.md and target contract in ARCHITECTURE.md. Separate general resource validity from acquisition requirements; preserve local acquisition and author-owned metadata. URL ingestion is offline, one URL per invocation, with repeatable string --property key=value and configured provider/type/default prompting. No remote metadata retrieval or embed generation. Validate before mutation, preserve duplicate no-ops and cache, reuse staged creation and atomic YAML replacement. Test mixed and custom collections, malformed input, cancellation and local regressions. Do not claim planned commands are implemented or close N4 before acceptance. N5 requires user authorization.

## Repository and website guardrails

Studio is https://studio.lowkeylabs.com/; LLC is https://lowkeylabs.com/. Preserve independent builds and explicit links. No commerce, deployment changes, force pushes or publication without authorization. Quarto owns rendering, navigation, search, RSS and listings. Preserve CNAME, canonical URL, accessibility, actual authorized photographs and evidence links. Distinguish installed equipment, tested processes and exploratory possibilities. Do not imply public walk-in access or guaranteed feasibility. Prefer metadata-driven listings; precise authored links remain valid. Exclude technical fixtures from curated views without deleting regression evidence.

At reviewed HEAD `0a4946fd2fd6a63eb8527e2882941dc9aa1022c5` the grouped migration and legacy path correction are present. Verify actual tree before making claims. Preserve existing package names and native extraction code. Keep import, initialization, synchronization, validation and rendering separate. Import only explicitly selected sources, never scan private workspaces implicitly. Preserve original native bytes; report ambiguity and collisions. No silent overwrites. Synchronization may update only designated software-owned YAML, never erase valid metadata on extraction failure or silently acknowledge evidence review. External references remain independent.

## Development workflow

Work in small slices aligned with CHANGEPLAN. Inspect relevant implementation and tests; preserve unrelated changes. Use existing uv-managed Python, typed functions, pytest, Ruff and Pyright. TDD for new behavior where practical. New dependencies require concrete justification. Test deterministic ordering, no-op reruns, malformed inputs, missing optional fields, collisions and authored-byte preservation. Verify Quarto version, actual include and listing behavior, relative links, assets and render output. Keep rendering separate from source edits. Report actual commands, tests, changed files, blockers and unguided decisions. Do not mark implementation complete without verification or explicit acceptance.

For XS inspect actual archives and JSON. Distinguish stored values from resolved active settings, current artwork from obsolete bindings, and saved configuration from execution. Verify device/mode, profile overrides, visibility, exclusions and group relationships. Do not infer one technology per layer, one material per file, unknown units or stable UUIDs. Preserve regression fixtures and extraction coverage.

## Automated acceptance testing

Automate manual acceptance scenarios wherever practical. Preserve the autouse native-dialog subprocess safeguard in tests/conftest.py. Automated tests must never open a real Windows dialog or wait for manual selection. Use Click's `CliRunner` for real CLI commands, interactive input, command sequences, output and exit codes. Use pytest `monkeypatch` for working-directory isolation, deterministic environmental conditions and controlled failure injection. Use actual production implementations and temporary repositories rather than mocking internal behavior unnecessarily. Verify successful and rejected operations, authored-byte preservation, cache lifecycle and partial failures. A successful `make verify` ordinarily constitutes software acceptance; reserve manual checks for visual presentation, physical fabrication, external application integration and installation-specific behavior. Report actual verification and limitations.

## Test isolation

Automated tests must be independent of authored Notebook content, generated website output, local project intake and external workspaces. Store required persistent fixtures under `tests/assets/`, version-controlled and authorized for publication. Resolve fixture paths relative to the test module or a shared test fixture directory, never the current working directory. Use pytest `tmp_path` for simulated repositories and all filesystem operations that create or modify data; copy persistent fixtures into temporary directories before modifying them. Never modify the original fixtures. Notebook curation must not invalidate regression tests. Missing required fixtures are errors, not reasons to skip tests or weaken assertions.

Configuration tests must never depend on the live repository
studio.toml or the contents of studio.toml.example. Construct
isolated configuration files under pytest tmp_path and pass
the temporary repository root explicitly. Test absent
configuration, explicit requirements, precedence, malformed
values and configuration changes independently of workstation
configuration.

## Research, art and education

Preserve actual observations, dates, authorship, material, equipment, preparation, settings, units, measurements, photographs, uncertainty and failures. Separate observation, interpretation, hypothesis and recommendation. Never invent results, citations, settings or specifications. Distinguish replication, characterization and exploration; favor screening then refinement and repeatability checks. External settings are hypotheses, not guarantees. Shared wavelength does not imply interchangeable settings. Native files establish saved configuration, not fabrication success.

A brief note is valid; elaborate only when useful. Roadmaps are optional intentions, not evidence of completion; preserve existing UV roadmap. Missing documentation is not incompatibility. Recipes require evidence and limitations; ATOMM Materials Lab is optional. Distinguish external examples from local fabrication. Link and attribute accessible original sources; disclose inaccessible sources and avoid unauthorized copying. Support artistic inquiry into line, tone, color, texture, form, light, typography, scale and permanence. Educational resources distinguish principles from machine-specific procedures and require appropriate supervision and institutional approval.

## Safety, privacy and publication

Verify material compatibility, extraction, optical safeguards, fire precautions and equipment limitations. Never recommend bypassing safeguards. Unknown plastics/coatings/composites are not assumed safe. Do not expose customer or collaborator designs, embedded native notes, credentials, student data or unauthorized assets. All committed public repository content is public even if excluded from Quarto. Private working collections are legitimate. Publication is explicit; do not select a license without approval.

## Working prompts

- Resume: inspect current HEAD and foundational documents; identify the smallest useful active slice and acceptance checks.
- Capture: turn supplied observations into a concise note without inventing missing facts; link evidence and suggest next questions.
- Curate: inspect the entry and proposed destination; preserve assets and flag links, template changes and collisions.
- Characterize: inspect actual native source and report saved configuration, relationships and unknowns.
- Review: compare explicitly selected sources and derived metadata; preserve authored content and evidence baselines.
- Plan: propose a focused safe experiment with variables, controls, measurements and evaluation criteria.

Be concise and practical. Avoid premature scaffolding. Ask only materially necessary questions. End implementation reports with verification, limitations and next useful step.

Reuse the shared selector grammar in SELECTORS.md and Notebook query API for CLI and future QMD listings. Do not implement parallel filtering semantics in presentation code.

## N3/N4 accepted baseline

Accepted implementation HEAD: `a99e5c0195e96ec6792ef7e5cc24e62113970297`. User verified 579 tests, Pyright and Ruff. N4.10.9 also passed manual Windows acquisition and complete site rendering with HTML review. N4.10.11 documentation committed at HEAD `321af20ccc66f49e2921075eac14da8e806cc6a0`. N4 remains open for N4.11; N5 is deferred.
