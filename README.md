# lowkeylabs Studio

An open studio laboratory for digital fabrication, materials research, artistic practice and education in Richmond, Virginia. Materializing and memorializing inquiry.

- Studio: https://studio.lowkeylabs.com/
- Repository: https://github.com/lowkeylabs/lowkeylabs-studio
- Separate LLC business site: https://lowkeylabs.com/

Studio is an initiative of lowkeylabs LLC. Fabrication, research, art and design reinforce one another; education draws on all three. The Studio serves artists, makers, collaborators, researchers and educators.

## Foundational documents

| Document | Purpose |
| --- | --- |
| [ARCHITECTURE](ARCHITECTURE.md) | Intended system design and behavioral contracts |
| [DEFINITIONS](DEFINITIONS.md) | Shared vocabulary |
| [PROMPTS](PROMPTS.md) | LLM collaboration, development and verification practices |
| [CHANGEPLAN](CHANGEPLAN.md) | Development roadmap, progress and acceptance |
| README | Project orientation and practical usage |

Read all five at current HEAD before repository development. Source and tests establish actual implementation; the architecture describes the intended system. No LLM is needed to build the site.

For the two-stage capture and curation workflow, see [AUTHORING](AUTHORING.md).

## Getting started

Use WSL, preferably on the Linux filesystem. SSH access is assumed; HTTPS is an alternative.

```bash
mkdir -p ~/projects
cd ~/projects
git clone git@github.com:lowkeylabs/lowkeylabs-studio.git
cd lowkeylabs-studio
make pre-check
make setup
make verify
```

The project uses Python 3.14, uv, Click, ruamel.yaml, pytest, Ruff, Pyright and Quarto. Consult project configuration for requirements and `make pre-check` for installed versions.

Copy `studio.toml.example` to `studio.toml` when local acquisition sources, metadata policy or resource acquisition requirements need customization. Keep local configuration private.

## Repository layout

```text
_quarto.yml              # website configuration
index.qmd                # home
capabilities/            # curated capabilities and research
assets/                  # shared website assets
custom.scss
styles.css
studio.toml.example      # example local configuration
studio.toml              # optional Git-ignored configuration
notebook/                # authorized collection
  index.qmd              # catalog
  _metadata.yml          # inherited Notebook configuration
  _template.qmd          # shared presentation template
  notes/
    _index.qmd           # creation template
    <entry>/index.qmd
  equipment/<entry>/index.qmd
  examples/<entry>/index.qmd
  fabrications/<entry>/index.qmd
  studies/<entry>/index.qmd
local-projects/          # optional Git-ignored workspace
src/lowkey_studies/      # maintenance and presentation helpers
src/lowkey_xs/           # read-only native extraction
tests/                   # automated tests and fixtures
proofs/                  # focused integration proofs
docs/                    # generated website
```

## Capture first, curate later

Create a note manually or use interactive capture. Groups are optional; notes are the default. A title and narrative are enough. For example, create `notebook/notes/copper-pendant/index.qmd`:

```markdown
---
title: Copper Pendant
---

## Notes

Initial observations.
```

Add authorized photos, videos, native files or models beside the QMD. No native file or template is required.

Render an entry with:

```bash
quarto render notebook/notes/copper-pendant/index.qmd
```

When appropriate, move the entire folder, reviewing links and inherited configuration.

The Notebook supports three complementary authoring approaches:

- Narrative: ordinary Markdown and optional front matter.
- Structured: authored metadata and resources presented through an optional shared template.
- Hybrid: structured presentation combined with locally authored narrative.

Choose whichever approach best communicates the work. An initial note can evolve into a more complete entry without changing its fundamental document format.

## LKS everyday commands

Run from repository root. Use `uv run --locked lks` in place of `lks` if it is not installed on your shell path.

Consult `uv run --locked lks --help` for actual available commands; examples below illustrate common workflows, not a complete CLI specification.

### List and query

```bash
lks
lks --filter categories=UV,Copper
lks --filter 'categories="Laser: UV","Mat: Copper"'
lks --filter 'title contains (air,brush)' --filter group=equipment
lks --filter group=studies
lks 2,4-7
lks --entry notes/copper-pendant
```

Numeric entry IDs refer to the last saved entry listing. They are temporary selectors, not permanent entry identifiers. Refresh before selecting if another session may have changed the listing.

Canonical entry selection uses a Notebook-relative directory path:

```bash
lks --entry studies/copper-engraving
```

Standalone canonical selection displays the selected entry and saves a one-entry listing. The entry can subsequently be selected as ID 1.

A later unqualified command does not implicitly operate on the previously selected entry. Specify a selector whenever the action should be restricted to particular entries.

See [selector grammar](ARCHITECTURE.md#metadata-selector-grammar) for full query semantics.

### Interactive note creation

```bash
lks --new
lks --new "UV copper deep engrave"
```

New notes use `notebook/notes/_index.qmd`, currently a minimal front-matter and
shared-template include. With a supplied name, creation uses the folder slug
and supplies the title without another question. Without a name, the folder
uses a timestamp and the author is asked for a nonempty title.

The default `[metadata.creation].prompt-fields` list contains only `title`.
When the title is supplied, the initial question is:

```text
Get image? [Y/n]:
```

Press Enter or `y` to select a representative image from the configured camera
source, opening the native file dialog *after* that choice. Enter `n` to skip.
If a source is unavailable, creation can continue without an image. Supply
alternative text when an image is selected. Preview the proposed document and
respond to the final confirmation:

```text
Create or cancel [create]:
```

Press Enter to create or enter `cancel` to abandon creation. New entries with
acquired resources are staged before publication into the Notebook. Refresh
the listing after creation.

Editorial fields such as `categories`, `description` and `abstract` are not
asked merely because policy expects them. `[metadata.defaults]` and
`[metadata.creation.defaults]` supply silent values for missing metadata,
including author and date. To request additional initial fields, explicitly
list them under `[metadata.creation].prompt-fields`, or put a supported
`prompt` marker in the authored creation template. Explicit literal template
values take precedence over policy defaults. An unsupplied title is the only
blocking metadata requirement. Other fields can be supplied by later LKS
invocations or manual editing. See [AUTHORING](AUTHORING.md).

### Category inventory and maintenance

```bash
lks --categories
lks --filter group=examples --categories
lks --categories UV --rename "UV Laser"
lks --categories 'UV,"UV Laser"' --merge "UV Laser"
lks --categories Obsolete --remove
lks --categories UV --rename "UV Laser" --apply
```

Inventory reports categories and the number of entries using them.

For category transformations, preview first, then append `--apply` to write. Use category names rather than temporary inventory IDs.

Review reference hints and Git diffs; render separately.

### Entry curation

```bash
lks
lks 2,4-7
lks 2,4-7 --move products
lks 2,4-7 --move products --apply
lks --filter categories=UV --move products/ornaments
lks --entry notes/copper-pendant --move fabrications
lks --entry notes/copper-pendant --move fabrications --apply
lks --entry fabrications/copper-pendant --rename mopa-copper-pendant --apply
```

Preview before apply; each invocation replans.

Refresh the listing after relocation. Review links and inherited templates.

If a batch fails, inspect completed and pending moves, refresh the listing and replan remaining work; do not assume rollback.

Manual whole-folder moves are also valid.

## Metadata authoring

Use native Quarto fields wherever practical.

For example:

```yaml
---
title: UV Engraving on Copper
description: Initial characterization of UV laser marking on copper.
author: lowkeylabs
date: "2026-12-11"
categories:
  - Study
  - "Laser: UV"
  - "Mat: Copper"
image: copper-sample.jpg
image-alt: Copper sample with a grid of laser-marked regions.
abstract-title: Overview
abstract: |
  This entry investigates the appearance of laser-marked copper
  under different processing conditions.
---
```

This is an illustrative entry, not a record of an actual experiment.

Use `description` for a concise listing summary and `abstract` for a more substantial overview.

Use `date` for the significant initial entry date. Preserve historical dates. Set `date-modified` explicitly when documenting a substantive revision.

Categories describe the content independently of its folder location. Technology and material prefixes are useful conventions, not mandatory taxonomy rules.

The representative `image` is distinct from supporting image resources. Supply meaningful alternative text where appropriate.

Additional authored metadata is permitted. Consult ARCHITECTURE for metadata semantics and maintenance contracts.

### Metadata policy

Metadata policy defines useful authoring expectations rather than a mandatory document schema.

The built-in policy expects title, description, author, date and categories, and generally recommends a representative image and abstract.

Additional expectations may apply to categories such as Equipment, Study and Creation. For example, Creation entries may expect named before and after images.

The policy also supports metadata defaults, creation-specific defaults and preferred field ordering.

Consult `studio.toml.example` for supported configuration. Keep metadata policy separate from resource acquisition requirements and presentation settings.

Ordinary narrative entries remain valid even when audit reports unmet expectations. Metadata expectations do not automatically become creation prompts; `metadata.creation.prompt-fields` determines the fields prompted during capture.

## Metadata maintenance

Use audit, normalization and repair for different purposes.

| Action | Purpose | Authorization |
| --- | --- | --- |
| `--audit` | Identify missing or invalid metadata | Read-only |
| `--normalize` | Improve metadata representation | Preview; explicit `--apply` |
| `--repair` with assignments | Change specified authored values | Preview; explicit `--apply` |
| `--repair --interactive` | Collect and review proposed corrections | Final interactive confirmation |

### Audit

```bash
lks --audit
lks 1-5 --audit
lks --filter group=equipment --audit
lks --entry studies/copper-engraving --audit
```

Audit reports findings for selected entries using applicable metadata policy and supported validity checks.

Use audit to identify missing descriptions, dates, categories, images, alternative text and other applicable metadata.

Audit also checks recognized resource structures and applicable named image expectations.

Audit makes no changes. It does not establish experimental validity, image quality or publication permission.

### Normalization

```bash
lks --normalize
lks 1-5 --normalize
lks --filter group=equipment --normalize
lks --entry studies/copper-engraving --normalize
lks --entry studies/copper-engraving --normalize --apply
```

Normalization establishes consistent representation. It may reorder fields, normalize supported date and category representations, supply configured stable defaults and reorder recognized resource mapping fields.

Normalization preserves authored content and resource identities. It does not invent descriptions, historical dates or experimental results.

Review the preview before applying changes. An unchanged normalization rerun should require no further modifications.

### Explicit metadata repair

```bash
lks 3 --repair title="Copper Engraving"
lks 3 --repair title="Copper Engraving" --apply
lks 1-5 --repair author=lowkeylabs --apply
lks 3 --repair date=2026-12-11
lks 3 --repair draft=false
lks 3 --repair 'categories=["Study", "Laser: UV", "Mat: Copper"]'
```

Canonical paths and filters can also select entries:

```bash
lks --entry studies/copper-engraving --repair title="UV Engraving on Copper"
lks --filter group=equipment --repair author=lowkeylabs
```

Explicit repair supports ordinary authored fields, including custom metadata, with appropriate value validation.

Quote arguments containing spaces or structured YAML values so the shell passes each assignment as one argument.

Review proposed changes and append `--apply` to write.

Use resource acquisition and appropriate resource editing workflows for structured resource collections rather than unrestricted general metadata replacement.

### Interactive metadata repair

```bash
lks 3 --repair --interactive
lks 1-5 --repair --interactive
lks --entry studies/copper-engraving --repair --interactive
lks --filter group=equipment --repair --interactive
```

Interactive repair uses audit findings to identify metadata requiring attention.

Respond to applicable prompts, skip fields when appropriate and review the proposed changes.

When a representative image needs repair, the workflow can offer native file selection from the configured camera source. Select one supported image and provide alternative text when requested.

At the final confirmation:

```text
Apply or cancel [apply]:
```

Press Enter to apply the proposed changes. Enter `cancel` to leave the selected entries unchanged.

A separate `--apply` is not needed for interactive repair.

Do not combine interactive repair with explicit metadata assignments.

Replacing a representative image association does not automatically delete the previously associated file.

Batch repair is not an all-or-nothing transaction. Review any reported failures before continuing.

## Local resource acquisition

Copy `studio.toml.example` to local `studio.toml` and customize source paths. Keep this configuration private. Example:

```toml
[sources.camera]
path = "/mnt/c/Users/example/Pictures"

[sources.projects]
path = "/mnt/l/local-projects"

[sources.downloads]
xdg = "DOWNLOAD"
```

Native Windows selection from WSL requires PowerShell 7 (`pwsh.exe`). Right-click the file pane to configure sorting.

Select files to acquire; cancellation makes no changes. Explicit acquisition uses exactly one numeric entry or new-entry creation.

```bash
lks 3 --source=camera
lks 3 --source=camera --select=photographs
lks 3 --source=projects
lks 3 --source=downloads
lks --new "Copper pendant" --source=camera
lks --new "Crystal" --source=camera --select=image
lks 3 --source=camera --select=image --overwrite
```

Collection acquisition is additive; no `--apply` is needed for acquisition into an existing entry.

Explicit scalar `image` replacement requires overwrite authorization if populated. Interactive repair provides a separate confirmed workflow for representative image replacement.

New-entry acquisition remains subject to creation confirmation.

Use `--select=image` when acquiring a representative image rather than supporting resources. An explicit representative image selection avoids the need for a second image-selection dialog during creation.

Refresh the listing to see newly created notes. Use only authorized resources.

## URL acquisition

```bash
lks 3 --url="https://www.youtube.com/watch?v=oAnziJrQTBA"
lks 3 --url="https://www.youtube.com/watch?v=oAnziJrQTBA" --select=references
lks 3 --url="https://www.youtube.com/watch?v=oAnziJrQTBA" --property title="Plate preparation" --property note="Investigate laser alternatives"
lks --new "Intaglio Plate Preparation" --url="https://www.youtube.com/watch?v=oAnziJrQTBA"
```

Optional acquisition requirements in local studio.toml (illustrative, not mandatory defaults):

```toml
[resource.required]
default = ["title"]
[resource.required.provider]
youtube = ["url", "title", "note"]
instagram = ["url", "title"]
facebook = ["url", "title"]
[resource.required.type]
webpage = ["url", "title"]
image = ["url", "title", "note"]
```

Supply author properties explicitly or respond to prompts.

When creating a new entry with an external resource, additional acquisition-specific prompts may occur during staged preparation after creation confirmation.

Direct supported raster image URLs acquire original image bytes into the entry; ordinary URL acquisition stores references without downloading.

For example, substitute an authorized actual image URL for `https://example.com/plate.png`:

```bash
lks 3 --url="https://example.com/plate.png" --property title="Plate"
```

Resource metadata can mix local, external and inline records:

```yaml
studio-resources:
  - id: 1
    filename: portrait.jpg
    title: Original portrait
    type: image
  - id: 2
    type: video
    url: https://www.youtube.com/watch?v=oAnziJrQTBA
    provider: youtube
    provider-id: oAnziJrQTBA
    title: Plate preparation
  - id: 3
    type: observation
    note: Investigate laser alternatives
```

Use direct Markdown references to local files and external links as needed.

Metadata association alone does not render or publish content. See ARCHITECTURE for resource contracts and CHANGEPLAN for known limitations.

## Optional Notebook presentation

### Using the shared template

For structured or hybrid authoring, include the shared presentation template through the appropriate group-local path.

For an entry immediately below a group that provides `_template.qmd`:

```markdown
{{< include ../_template.qmd >}}
```

Adjust the relative include path for other entry depths.

The shared template consumes local metadata and associated supporting resources. It does not replace the entry's authored narrative.

The presentation template provides sections for:

- Material transformation.
- Supporting images.
- Project files.
- Video resources.

Sections are controlled by presentation settings, applicable categories and resource availability.

Authors can omit the template, add narrative before or after it, or expand the template into the local document for customization.

### Material transformation

Use named before and after image resources to describe an observed transformation.

For example:

```yaml
categories:
  - Creation
studio-resources:
  - id: 1
    id-name: before
    type: image
    filename: before.jpg
    title: Material before processing
  - id: 2
    id-name: after
    type: image
    filename: after.jpg
    title: Material after processing
  - id: 3
    type: image
    filename: detail.jpg
    title: Detail of processed material
```

This example assumes that the referenced files exist beside the QMD.

The named images identify their intended transformation roles. Resource IDs remain independent numeric identifiers.

When the transformation section presents the before and after images, the supporting image gallery avoids repeating them.

Named image associations can be authored directly in YAML. Creation currently reports applicable named image expectations rather than automatically acquiring those images.

### Presentation modes

Use local `studio-presentation` metadata to override the inherited presentation mode.

```yaml
studio-presentation:
  mode: normal
```

Available modes:

| Mode | Purpose |
| --- | --- |
| `normal` | Ordinary presentation |
| `all` | Inspect available sections without ordinary category restrictions |
| `diagnostic` | Inspect presentation sections and resource availability |

Presentation modes do not modify authored metadata.

Consult the shared template and presentation configuration for supported section and layout settings.

### Presentation and rendering

Render an individual entry:

```bash
quarto render notebook/studies/copper-engraving/index.qmd
```

Or preview the website:

```bash
make preview
```

Inspect the actual output, including headings, table of contents, images, links, downloads and video controls.

External video resources provide links. Provider-specific embedding should not be assumed merely because provider metadata is present.

Keep rendering independent of metadata maintenance and acquisition.

## Suggested everyday workflow

A typical Notebook authoring session might proceed as follows.

### Capture

```bash
lks --new "Copper Pendant"
```

The supplied title and configured defaults require no initial metadata
questionnaire. Choose whether to get an image and confirm creation; fill
optional metadata in later invocations.

### Discover

```bash
lks --entry notes/copper-pendant
```

This saves a one-entry listing for subsequent numeric selection.

### Acquire supporting resources

```bash
lks 1 --source=camera
lks 1 --source=projects
```

Acquire only resources relevant to the entry. Native projects are optional.

### Review metadata

```bash
lks 1 --audit
lks 1 --repair --interactive
lks 1 --normalize
```

Apply normalization after reviewing its preview if changes are desired:

```bash
lks 1 --normalize --apply
```

### Curate

```bash
lks 1 --move fabrications
lks 1 --move fabrications --apply
```

Refresh the listing after relocation:

```bash
lks --entry fabrications/copper-pendant
```

### Present and review

Add narrative or the optional presentation template as appropriate.

```bash
quarto render notebook/fabrications/copper-pendant/index.qmd
git status --short
git diff
```

Review the entry, associated resources and rendered output.

This is an illustrative workflow, not a mandatory lifecycle. Capture a brief observation whenever useful; improve and curate it later.

## Development and verification

| Command | Purpose |
| --- | --- |
| `make pre-check` | Tool versions |
| `make setup` | Locked Python environment |
| `make test` | Tests |
| `make verify` | Tests, lint, format check and type checking |
| `make check` | Checks including formatting and coverage; may modify formatting |
| `make coverage` | Coverage |
| `make lint` / `make format-check` / `make typecheck` | Individual checks |
| `make format` | Format sources |
| `make preview` | Local Quarto preview |
| `make render` | Render to docs/ |
| `make inspect-project SOURCE=path LEVEL=summary FORMAT=text` | Read-only XS inspection (summary/detail/raw, text/json) |
| `make import-projects SOURCE=path` | Explicit legacy import |
| `make init-studies` | Legacy missing-QMD initialization |

Consult typed source and tests for Python APIs.

Keep native import and inspection separate from capture. Colocated native files establish saved configuration, not proof of fabrication.

Automated software verification does not replace manual review of native file dialogs, actual Quarto output, browser playback or physical fabrication results.

See PROMPTS for development and verification practices and CHANGEPLAN for accepted baselines and outstanding work.

## Publication

```bash
make render
git status --short
git diff
```

Review authorized assets, links, accessibility, generated output and evidence before committing and publishing.

Public Git history is public even when content is excluded from the site. Keep private customer and collaborator materials, credentials and student data outside the public repository.

Verify Pages settings before deployment changes. Studio and LLC builds remain independent. Licensing requires explicit approval.
