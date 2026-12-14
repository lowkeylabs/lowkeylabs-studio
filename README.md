# lowkeylabs Studio

An open studio laboratory for digital fabrication, materials research, artistic practice and education in Richmond, Virginia. *Materializing and memorializing inquiry.*

- [Studio website](https://studio.lowkeylabs.com/)
- [GitHub repository](https://github.com/lowkeylabs/lowkeylabs-studio)
- [lowkeylabs LLC](https://lowkeylabs.com/) — separate commercial website

The Notebook is a collection of ordinary Quarto documents and colocated resources. Capture first, enrich and curate later. LKS is an optional authoring convenience; Quarto owns rendering and presentation.

## Documentation

| Document | Responsibility |
| --- | --- |
| [ARCHITECTURE](ARCHITECTURE.md) | Design, behavioral contracts and configuration semantics |
| [DEFINITIONS](DEFINITIONS.md) | Shared terminology |
| [PROMPTS](PROMPTS.md) | Collaboration, development, verification and delivery practices |
| [CHANGEPLAN](CHANGEPLAN.md) | Development status, acceptance and deferred work |

## Getting started

Use WSL, Python 3.14, uv and Quarto. Native Windows file selection requires PowerShell 7.

```bash
git clone https://github.com/lowkeylabs/lowkeylabs-studio.git
cd lowkeylabs-studio
make pre-check
make setup
make verify
```

Copy `studio.toml.example` to `studio.toml` to customize acquisition sources, metadata policy and resource requirements. Keep local configuration private.

## Everyday commands

Run from the repository root. Use `uv run --locked lks` if `lks` is not on your shell path. See `lks --help` for available options.

### Capture

```bash
lks --new "Copper pendant"
lks --new
lks --new --source=camera --select=image
```

Named capture supplies a default title. Image-first capture selects an image before the creation questionnaire, offers filename-derived title and date hints where available, and registers the image as a supporting resource. Review the proposed entry before confirming creation. Configure additional questions through `[metadata.creation].prompt-fields`, independently of editorial expectations.

Manual authoring remains valid. Entries live under `notebook/`; new notes use `notebook/notes/_index.qmd` as their creation template.

### Discover and select

```bash
lks
lks --filter group=studies
lks --filter 'title contains (air,brush)'
lks 2,4-7
lks --entry notes/copper-pendant
lks --categories
```

Numeric IDs refer to the last saved listing. Refresh before using them when the Notebook may have changed. See the [selector grammar](ARCHITECTURE.md#metadata-selector-grammar).

### Edit and enrich

```bash
lks 3 --edit
lks 3 --open
lks 3 --source=camera
lks 3 --source=projects
lks 3 --source=camera --select=image --overwrite
lks 3 --url="https://www.youtube.com/watch?v=oAnziJrQTBA"
```

`--edit` opens a local browser editor for one selected entry. Edit metadata and resource descriptions, inspect media previews, and choose an existing local resource with **Use as page image**. Save changes explicitly. Stop the server with Ctrl+C and close the browser tab manually. Use `--open` to edit QMD directly in VS Code.

Acquire external images explicitly through `--url`. Supported direct raster image URLs are downloaded locally; retain `url` for the original source and `url-parent` for its contextual webpage. The page image and supporting image presentation use local files. Acquisition does not establish publication permission.

### XS viewer and resource refresh

The resource workflow retains local copies of external working files. Named roots reuse `[sources]` in private `studio.toml`. Acquisition identifies the selected file's containing configured source root, even when the selection dialog opens elsewhere.

Example project resource association:

```yaml
studio-resources:
  - id: 1
    type: project
    filename: ornament.xs
    source: projects
    source-path: ornaments/2026/ornament.xs
    refresh: true
    canvases:
      - name: Sticker
        notes: Printed first, then laser cut.
        images: [2]
```

The `images` list contains IDs of image resources in the same entry. Canvas associations use the canvas name saved in the XS project; a unique matching canvas receives the Studio notes and associated images. Associated images are presented beneath the corresponding canvas card rather than repeated in Supporting Images.

When refresh is explicitly enabled, an executing shared-template render checks the configured source and updates the local copy if the bytes changed. Set `refresh: false` to retain the captured copy and its source association. Without a source association, the resource remains an independent local copy. Missing external sources do not prevent using an available local copy. Review refreshed files and publication permission before committing or publishing.

The XS viewer reads colocated XS projects during shared-template rendering and presents project notes, canvas material and Studio notes, and per-canvas process tables. Enabled and ignored configurations appear normally; diagnostic mode also shows hidden configurations. Set `studio-presentation.sections.xs-viewer.enabled: false` to disable the viewer or `studio-presentation.sections.xs-viewer.show-notes: false` to suppress embedded project notes (nested YAML settings). Extracted settings are not written to YAML. Saved settings are not evidence of execution. See [resource architecture](ARCHITECTURE.md#resource-architecture).

### Maintain and curate

```bash
lks 3 --audit
lks 3 --repair --interactive
lks 3 --repair description="Initial observations" --apply
lks --filter 'categories=Creation' --repair categories+=Engraving
lks --filter 'categories=Creation' --repair categories+=Engraving --apply
lks 3 --normalize
lks 3 --normalize --apply
lks --entry notes/copper-pendant --move fabrications
lks --entry notes/copper-pendant --move fabrications --apply
lks --categories UV --rename "UV Laser"
lks --categories UV --rename "UV Laser" --apply
```

Audit is read-only. Noninteractive repair, normalization and curation preview by default; `--apply` authorizes changes. Interactive repair has its own final confirmation. Resource acquisition and visual editing have separate authorization semantics. Review relocation impacts and refresh the listing after moving entries.

### Present and verify

Use ordinary Markdown, structured metadata with the optional shared template, or both. See [Notebook presentation](ARCHITECTURE.md#notebook-presentation).

```bash
make preview
quarto render notebook/notes/copper-pendant/index.qmd
make render
make verify
```

For a fast software check, use `uv run --locked pytest -m "not slow"`; run the complete suite for acceptance.

Review generated `docs/`, links, accessibility and authorized assets before publication. Keep private material outside the public repository. See [PROMPTS](PROMPTS.md) for development and verification practices and [CHANGEPLAN](CHANGEPLAN.md) for outstanding acceptance work.
