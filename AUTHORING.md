# Notebook capture and curation workflow

The Notebook is an ordinary Quarto document collection. An entry consists of
`index.qmd` and any colocated assets. `notebook/notes/_index.qmd` is the
creation template; the template's front matter and body remain authoritative.
LKS should be an optional convenience rather than a substitute for writing QMD.

## Two-stage authoring

Start by capturing a usable entry with minimal interaction:

```sh
lks --new "Copper pendant"
```

With the default `[metadata.creation]` policy, a supplied name determines the
folder slug and title. The default author and current date are applied
silently; `description`, `categories`, `abstract` and other editorial fields are
*not* requested. The initial interactive choice is:

```text
Get image? [Y/n]:
```

Press Enter or `y` to choose a representative image from the configured
`camera` source; press `n` to skip. The native Windows file dialog appears
only after an affirmative choice. If the source is unavailable, a note can
still be created without an image. When an image is selected, supply
meaningful alternative text. The final preview ends with:

```text
Create or cancel [create]:
```

Press Enter to create; enter `cancel` to discard. New-entry resource
acquisition is staged before final publication. Selecting local resources or
providing a URL may result in resource-specific questions and validation
separate from the minimal note-creation prompts.

Running `lks --new` with no name prompts for a nonempty title, and uses a
timestamp-based folder. A template marker (`prompt` or `[prompt]` for
categories) intentionally requests additional input. Explicit template
values take precedence over policy defaults.

## Configure the questionnaire independently of editorial expectations

Copy `studio.toml.example` to the Git-ignored `studio.toml`. The relevant
sections are:

```toml
[metadata.default]
required = ["title", "description", "author", "date", "categories"]
recommended = ["image", "abstract"]

[metadata.defaults]
author = "lowkeylabs"

[metadata.creation]
prompt-fields = ["title"]

[metadata.creation.defaults]
date = "today"
```

`metadata.default` describes editorial expectations used during auditing and
repair. These fields are advisory **and do not create questions** in `--new`.
`metadata.defaults` and `metadata.creation.defaults` provide silent values
for otherwise missing fields. `metadata.creation.prompt-fields` is the narrow
list of fields to request **only when no value has already been supplied**.
For example, use `prompt-fields = ["title", "categories", "description"]` if
classifying during initial capture is worthwhile. Keep `title` in the list;
it is the only mandatory creation value. Image selection and image alternative
text are handled separately, not as general metadata prompts.

`notebook/notes/_index.qmd` may remain minimal:

```qmd
---
{}
---

{{< include ../_template.qmd >}}
```

## Return to the entry as often as useful

```sh
lks
lks 3 --audit
lks 3 --repair --interactive
lks 3 --repair description="First laser characterization" --apply
lks 3 --source=camera
lks 3 --url="https://www.youtube.com/watch?v=..."
```

Numeric IDs come from the last saved listing; refresh the listing before
using an ID when the Notebook may have changed. Use `--entry` with a canonical
Notebook-relative directory for an explicit stable selector.

`--audit` reports missing or malformed metadata without changing files.
`--repair --interactive` asks only about applicable findings, previews changes
and asks for final confirmation. Explicit `--repair field=value` previews
unless `--apply` is supplied. `--normalize` is a separate presentation-quality
operation; it does not invent narrative or evidence. Resource acquisition
adds assets to an existing entry without a second creation cycle.

A brief initial capture is valid. Descriptions, provenance, resource metadata,
experiment observations and category-specific expectations can be added later.
No background process edits, imports, renders or publishes an entry.

## Acceptance and preservation

Test `lks --new "Name"` with just an image answer and final confirmation,
then an unnamed `--new` requiring a title, optional image selection and
cancellation. Test a configured extra prompt and explicit template markers.
Exercise successive invocations for audit, repair and acquisition. Verify
unchanged template bytes, preserved authored body, no publish on cancel or
failed acquisition, no unrequested native file dialog, and a refreshed listing.
Run `make verify` locally and review the Quarto rendering separately.

Existing documentation under README, ARCHITECTURE, DEFINITIONS and CHANGEPLAN
is authoritative for remaining project contracts. This guide describes the
specific capture-to-curation interaction without replacing those documents.
