# GroundedMotion Documentary — quick operating guide

## Default production approach

Make the video feel like a professionally edited mini-documentary. Use a deliberate blend of generated photographic PNG
cutouts, real footage / photographs, restrained 2D graphics and selective code-built 3D. Do not make every asset in
code and do not fill every frame with graphics. Pick the medium that best explains each shot.

## Stage order

1. Inspect inputs and runtime.
2. Lock factual script and voice timing.
3. Build beat sheet and shot-by-shot medium plan.
4. Generate / collect only required assets; inspect each before use.
5. Construct scenes and validate object / camera / geometry contracts.
6. Render proxy stills and motion previews; inspect contact sheets and risky frames.
7. Review full cut at normal speed; correct pacing, continuity, audio and story issues.
8. Render final and run export QC.

## Asset choice in one line

- Photographic PNG: hero props, products, hands, people, food, objects and tactile details.
- Real footage: authentic action, human behaviour, places and proof.
- 2D graphics: labels, maps, timelines, charts and simple explanations.
- 3D: mechanisms, anatomy, spatial relationships and controlled physical motion that 2D/PNG cannot explain well.

## Sound

All SFX cues pass through a fixed **0.60 master gain** (60% linear amplitude, about -4.4 dB). Keep cues selective and
synchronized. Voice leads; music ducks under speech.

## QC honesty

A successful script or manifest check is not proof that the image looks right. Inspect rendered frames and watch the
full cut. Mark anything not actually checked as `UNVERIFIED`. Never claim guaranteed error-free AI output.

## Local GPU

Verify the selected renderer and active device. RTX 4050 presence alone does not prove the render used it. In a cloud
runtime, do not claim access to the user's local GPU.
