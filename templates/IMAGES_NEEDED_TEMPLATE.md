# <Project> — generated photographic PNG assets

Generate only assets required by the approved beat sheet. Do not generate every object separately if a real clip or
single composed plate is more natural. Use `references/IMAGE_ASSET_WORKFLOW.md` for prompt and acceptance rules.

| ID | Filename | Subject / exact state | Shot(s) | Camera angle | Background / alpha | Resolution | Prompt | QC |
|---|---|---|---|---|---|---|---|---|
| P01 | `P01_<subject>.png` | <one clear subject> | <shot IDs> | <top / front / 3-quarter> | <transparent / plain> | <target> | <concise prompt> | <pending> |

## Before generation

- [ ] Asset is actually needed and is not better as real footage, a simple 2D graphic or selective 3D.
- [ ] Exact subject, state, material, camera angle and lighting are specified.
- [ ] Full silhouette and margin are requested; no unwanted text, logo or watermark.
- [ ] Variants preserve camera, crop, scale, lighting and identity.

## Reuse from asset library

| Asset | Path | Intended shot | Rechecked for this project? |
|---|---|---|---|
| <asset> | `assets/library/...` | <shot> | <yes/no> |

## Rejected assets

| File | Reason | Replacement / action |
|---|---|---|
| <file> | <specific defect> | <regenerate / use footage / replace with diagram> |
