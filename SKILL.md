---
name: groundedmotion-documentary
version: 3.0.0
description: >-
  Creates premium, professionally edited short-form documentary and explainer videos with a deliberate mix of
  generated photographic PNG assets, real footage where useful, 2D motion graphics, and selective code-built 3D.
  Uses a validation-first workflow for factual accuracy, asset quality, 3D geometry, object placement, framing,
  continuity, motion, audio and export. Sound effects use a 0.60 master gain. Use for cinematic documentary,
  science explainer, educational, product-story and narrative reels.
---

# GroundedMotion Documentary

A compact production system for videos that feel like a skilled documentary editor made them: clear editorial intent,
credible imagery, purposeful graphics, restrained sound design, strong rhythm and rigorous quality control.

## Creative north star

The video must feel **documented, observed and edited**, not like a slideshow, a game UI or a screen filled with
motion graphics. Choose the visual medium that best explains each beat. A scene may combine photographic PNG cutouts,
real footage, a designed environment, typography, diagrams and 3D—but it rarely needs all of them at once.

### The visual mix (mandatory decision for every scene)

Choose the smallest combination that tells the story clearly:

1. **Generated photographic PNG assets** — preferred for hero objects, people/hands, products, food, locations,
   evidence props and tactile details. Generate clean, high-quality images with transparent backgrounds when the
   image tool supports it; otherwise generate on a simple contrasting background and remove it carefully. Preserve
   realistic material, shape, lighting and camera perspective. Use PNG for reusable cutouts and state variations.
2. **Real footage / genuine photographs** — use when real-world behaviour, human presence, place, texture or proof
   matters more than graphic control. Prefer licensed/user-provided footage; never imply generated footage is real.
3. **2D motion graphics** — use for labels, restrained typography, arrows, timelines, counters, maps, callouts,
   highlights and simple explanatory overlays. Graphics must clarify evidence, not decorate empty space.
4. **Code-built 3D** — use selectively when spatial structure, mechanisms, scientific anatomy, controlled camera
   travel, repeatable states or physically plausible movement cannot be shown as clearly with PNG/footage/2D.
   Build only the geometry needed. Do not turn every scene into a 3D render.
5. **Hybrid scenes** — combine a photographic PNG/footage plate with one or two designed overlays or a 3D insert
   when this gives the clearest and most believable result.

Before building an asset, record its role and why its chosen medium is best. If a simple generated PNG or real clip
communicates better than a procedural model, do not code a 3D replacement. If a diagram is clearer than a photoreal
image, use a diagram. Avoid visual monotony by varying shot scale and visual evidence—not by adding random effects.

## Editorial standard

- Think like a documentary editor: every shot has a reason, an information hierarchy and a clear visual subject.
- Build a visual progression: establish context, show evidence, explain the mechanism, reveal consequence, then land
  the takeaway. Do not repeat the same composition just because the narration continues.
- Use a mix of wide / medium / macro / detail / graphic evidence shots. Let important shots breathe; cut on meaning,
  action, phrase changes or sound cues—not to an arbitrary timer.
- Keep motion motivated. Camera movement should reveal, follow, compare or emphasize something. Static shots are
  allowed when the image itself is strong. Never add motion solely to satisfy a numeric motion threshold.
- Prefer believable practical light, contact shadows, material texture, natural perspective and coherent depth.
- Use restrained transitions. Hard cuts, match cuts, motivated whip/tilt, object wipes and short dissolves are all
  valid when editorially justified. No transition is mandatory.
- Typography should be clean, consistent, readable on a phone and subordinate to the story. Use one clear type system
  with a deliberate hierarchy. Do not force a fixed font, notebook overlay, colour scheme or creator-specific layout.
- No random particles, gratuitous glow, fake HUD, unnecessary borders, excessive zooms, meaningless graphs or
  decorative animation that competes with the subject.
- Never use an image with baked-in gibberish text, fake labels, malformed logos or watermarks. Add accurate text in
  post-production as editable graphics.

## Accuracy and asset integrity

For every factual scene, define what the viewer should understand and what the image must not imply. Verify numbers,
units, mechanisms, anatomy, chronology and causal claims. Distinguish illustrative reconstructions from real evidence.

For every visual asset, check:
- semantic identity: it is the correct object/person/place and matches narration;
- geometry: proportions, components, orientation, connection points and visible details are plausible;
- composition: subject is correctly placed, supported, scaled and framed; no accidental crop or overlap;
- perspective and lighting: camera angle, shadows, reflections and depth agree across layers;
- continuity: the same object retains its identity, scale, orientation, state and screen position logic across shots;
- source and rights: record whether it is generated, user-supplied, licensed, public-domain or original.

For 3D objects, additionally specify units, dimensions, origin/pivot, local axes, front/up direction, transform,
materials, normals, bounding box, camera visibility, collision/support expectation and intended motion. Check mesh
normals, missing faces, intersections, floating parts, disconnected joints, impossible rotations and scale mismatch.

## Mandatory workflow and gates

Read only the references needed for the current stage. Keep project notes concise and avoid repeating these rules in
multiple files.

1. **Intake** — inspect the supplied script, voice, references, assets and project. Ask only for missing essentials.
2. **Story lock** — verify claims and numbers; create a concise beat sheet aligned to actual narration timing.
3. **Visual treatment** — choose the PNG / footage / 2D / 3D mix shot by shot. Explain why each hero asset uses that
   medium. Create an asset list and prompts before generation.
4. **Asset QC** — inspect generated PNGs and footage before use. Reject malformed, low-resolution, inconsistent,
   text-corrupted, wrongly oriented or badly lit assets. Do not silently patch a fundamentally bad asset with effects.
5. **Scene construction** — build layered compositions with independent control over elements that need animation.
   Use the scene manifest for multi-scene projects or any 3D-heavy scene.
6. **Preflight** — run structural checks before rendering: missing files, invalid timing, duplicate IDs, dimensions,
   transforms, off-frame placement, safe areas, unbound references and unsupported media.
7. **Preview** — render low-resolution stills and motion previews. Create contact sheets and inspect every scene plus
   detected anomaly frames. For high-risk scenes (faces, hands, text, science, machinery, 3D), inspect more frames,
   including action start, contact/state-change and action end.
8. **Editorial review** — review the full video at normal speed for story, pacing, continuity, visual clarity,
   transitions, narration sync, SFX timing and music balance. Fix problems and re-preview affected sections.
9. **Final render and QC** — render only after critical issues pass. Check duration, frame rate, dimensions, codec,
   black/frozen frames, audio peaks/loudness, sync and final playback.
10. **Delivery** — provide the video/project, a short QC report and any remaining warnings. Never claim a check that
    was not actually performed.

## Audio standard

- Voice is the lead. Keep it intelligible, natural and consistent; remove distracting noise without making it sound
  over-processed.
- Music supports emotion and pacing, never competes with speech. Duck it under dialogue and use intentional fades.
- **SFX master gain is fixed at 0.60 (60% linear amplitude) by default.** Apply this global multiplier to every SFX
  cue after its individual cue level. Do not raise individual cues above this master ceiling unless the user explicitly
  requests a different mix. A 0.60 amplitude multiplier is approximately -4.4 dB relative to the authored cue level.
- Use SFX sparingly and sync them to visible actions or meaningful editorial beats. Avoid stacking impacts, whooshes
  and clicks on every movement. Silence is also a valid design choice.
- After the full mix, measure integrated loudness and true/sample peak where tools permit. Do not infer loudness from
  waveform appearance. If true-peak measurement is unavailable, report sample-peak only.

## Efficient production rules

- Reuse suitable approved assets and cached renders; do not regenerate unchanged work.
- Generate only assets that are actually used. Prefer one strong hero PNG with a few useful variations over many
  redundant images.
- Use proxy resolution for look-development. Render only changed scenes after edits; rebuild the full timeline only
  when dependencies require it.
- Keep prompts specific and compact: subject, material, camera angle, lighting, background, crop, output format and
  exclusions. Avoid repeating the full style manifesto in every prompt.
- Inspect actual runtime capabilities before installing dependencies or choosing GPU paths. Do not assume a cloud
  environment can access the user's local GPU.
- Use GPU rendering only when the renderer confirms the active device. Preserve a CPU fallback and report which path
  was used. For an RTX 4050, verify the process/device rather than relying on the hardware name alone.
- Do not over-model: use 3D only where it improves understanding or controllability. Do not create custom code for
  assets that can be represented more simply with a good PNG or footage plate.

## Required project files

Create only what the project needs. For a normal production use:
- `SCRIPT.md` — approved narration, factual notes and sources;
- `BEAT_SHEET.md` — timing, spoken phrase, shot purpose, medium, action, camera, titles, sound and transition;
- `ASSET_REGISTER.md` — file, source, role, dimensions, rights and QC status;
- `PROGRESS.md` — gate status, blockers and next step;
- `qc/` — concise reports, contact sheets, anomaly frames and final QC;
- `SCENE_MANIFEST.json` — required for multi-scene procedural builds or any scene with important 3D geometry.

## Approval and honesty

If the user asks for analysis first, analyse only and wait for approval before editing or rendering. Obtain approval before
expensive final renders when the creative direction has not been approved. Use `PASS`, `FAIL`, `WARNING` and
`UNVERIFIED` accurately. Automated checks cannot guarantee semantic or artistic correctness; visual inspection and
normal-speed playback remain mandatory.

## Reference routing

- Production gates and QC thresholds: `references/VALIDATION_PIPELINE.md`
- Shot design and camera motivation: `references/camera_to_explain.md`
- Audio and SFX usage: `references/sound_and_music.md`
- Image-generation and cutout specifications: `references/IMAGE_ASSET_WORKFLOW.md`
- 3D and geometry checklist: `references/3D_QA.md`
- Story and script structure: `references/script_writing.md`
