Base HEAD: 811f02867ae57f5870d2c4b03fdd00e581bc67fa
Apply from repository root: git apply --check changes.patch && git apply changes.patch
Run usual verification and quarto render.
Default image uses notebook/_metadata.yml (not studio.toml) so Quarto can resolve it before rendering; explicit entry image takes precedence. Existing Studio confluence SVG is reused.
16 focused tests passed; Quarto integration test skipped here because Quarto is unavailable.
