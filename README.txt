# Studio Notebook resource image cards — single slice

Base: lowkeylabs/lowkeylabs-studio `main` at commit
`71388a89c9ffa5f8a53063fad30a6d5c447a5c39`.

No repository writes were performed.

## Apply

From the Studio repository root (after checking out the base commit):

    git apply --check changes.patch
    git apply changes.patch

Then review `git diff`, run your normal project checks, and render the site.

## Scope

- Supporting images and before/after images emit native Quarto `.lightbox` Markdown,
  rather than raw HTML links to full-size images.
- Cards display the resource title (linked to a validated `url-parent` HTTP(S)
  URL, when present) and optional `notes` (or legacy `note`).
- CSS provides themed cards, responsive columns, hover/focus-within border emphasis.
- Existing tests are adjusted for generated Markdown, and focused tests cover
  the title link, notes, escaping, missing parent, and transformation/gallery paths.

## Verification

- 12 focused Python tests passed in the available environment.
- Local Pandoc confirmed native card and image markup produces actual HTML
  with a `.lightbox` image class.
- No Quarto CLI, Ruff, or Pyright was installed in the validation environment,
  so a full Quarto site render and those checks were **not** executed.
- The actual Quarto/GLightbox JavaScript interaction should be validated via
  your local Quarto render and browser. Existing `_quarto.yml` already sets
  `format.html.lightbox: true`.

No documents, sources, or resource assets in the GitHub repository were modified.
