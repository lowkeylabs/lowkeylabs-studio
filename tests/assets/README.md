# Native XS regression assets

These three committed Studio exports are test inputs, not manufacturing recipes.
Do not modify them in place. The three M2 examples in `studies/` are also
regression inputs; no duplicate copies or local workspace are required.

| File | Expected canvas artwork counts | Excluded counts | Configuration counts |
| --- | --- | --- | --- |
| test-x1-multi.xs | 38, 18, 38 | 0, 0, 0 | 26, 10, 2 |
| test-x1-operations.xs | 4, 4, 4, 4 | 0, 0, 0, 0 | 3, 3, 3, 3 |
| test-x1-operations-v2.xs | 4, 4, 4, 4, 4, 1 | 0, 0, 2, 1, 4, 0 | 4, 4, 2, 2, 0, 1 |

The operation files share a project ID. The revised v2 includes INNER_LASER,
BITMAP_3D, three material IDs and explicitly ignored artwork. The multi file
exercises infrared, UV and MOPA parameter grids. Native identifiers do not
establish physical laser specifications beyond the documented mapping.

Source: maintainer exports committed at 8da9596ae3e4ddf6a9446809e39bf12d64088eff.
