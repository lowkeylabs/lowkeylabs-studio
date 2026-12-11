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
```

Named capture supplies the title; unnamed capture prompts for it. Default author and date are supplied silently. Answer `Get image? [Y/n]:` and review `Create or cancel [create]:`. Configure additional questions through `[metadata.creation].prompt-fields`, independently of editorial expectations.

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

### Enrich and maintain

```bash
lks 3 --source=camera
lks 3 --source=projects
lks 3 --source=camera --select=image --overwrite
lks 3 --url="https://www.youtube.com/watch?v=oAnziJrQTBA"
lks 3 --audit
lks 3 --repair --interactive
lks 3 --repair description="Initial observations" --apply
lks 3 --normalize
lks 3 --normalize --apply
```

Audit is read-only. Noninteractive repair and normalization preview by default; `--apply` authorizes changes. Interactive repair has its own final confirmation. Resource acquisition has separate authorization semantics; see [ARCHITECTURE](ARCHITECTURE.md#resource-architecture).

### Curate

```bash
lks --entry notes/copper-pendant --move fabrications
lks --entry notes/copper-pendant --move fabrications --apply
lks --categories UV --rename "UV Laser"
lks --categories UV --rename "UV Laser" --apply
```

Review relocation impacts and refresh the listing after moving entries. See [Notebook management](ARCHITECTURE.md#notebook-management).

### Present and verify

Use ordinary Markdown, structured metadata with the optional shared template, or both. See [Notebook presentation](ARCHITECTURE.md#notebook-presentation).

```bash
make preview
quarto render notebook/notes/copper-pendant/index.qmd
make render
make verify
```

Review generated `docs/`, links, accessibility and authorized assets before publication. Keep private material outside the public repository. See [PROMPTS](PROMPTS.md) for development and verification practices and [CHANGEPLAN](CHANGEPLAN.md) for outstanding acceptance work.
