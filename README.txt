Apply from repository root: patch --dry-run -p1 < changes.patch
patch -p1 < changes.patch
Preview migration: lks --repair image-default=false
Apply only after checking selection: lks --repair image-default=false --apply
Use your normal entry selection/filter if required.
Run make verify and quarto render.
