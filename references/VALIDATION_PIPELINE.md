# Validation-first production pipeline

This is a hard gate system, not optional advice. Keep the gate report in `qc/` and block final export on any unresolved critical failure.

## Gate 0 — Input and runtime

- Inventory every input and confirm file readability, duration, dimensions, frame rate and audio streams.
- Check available renderers, codecs, fonts and Python/Node dependencies. Never install packages unless the user explicitly authorizes it and the environment permits it.
- For GPU rendering, record renderer, selected device, driver/runtime visibility and a short verified GPU render. A GPU name in system information is not proof that the renderer uses it.

## Gate 1 — Factual truth

For each factual beat, record:

- Exact claim from narration.
- Evidence/source and date, or mark `creative/non-factual`.
- Units, assumptions, uncertainty and calculation.
- What the visual is meant to teach.
- What the visual must NOT imply.

Check arithmetic independently. For science, engineering, health or safety topics, do not turn an uncertain association into a causal mechanism. If sources disagree, state the uncertainty and simplify the visual rather than inventing certainty.

**Blocker examples:** incorrect voltage path, wrong polarity, impossible anatomical route, misleading molecule interaction, unsupported statistic, wrong unit conversion, or a visual that implies a stronger claim than the script.

## Gate 2 — Beat and narration alignment

- Listen to the full voice-over; do not rely only on automatic transcription.
- Split it into phrase-level beats and align actual start/end times.
- Every important noun, action, contrast and number must have a matching visual cue.
- Titles must not contradict the voice-over. No title may obscure the hero object or critical evidence.
- A meaningful visual change should occur often enough to sustain attention, normally within 1–2.5 seconds. Do not add meaningless movement merely to satisfy a metric.
- A shot should hold long enough to understand the action. Fast cuts are not automatically better.

## Gate 3 — Asset and object contract

Before layout, create `SCENE_MANIFEST.json`. Every scene must declare its objects and intended spatial relationships.

For each object validate:

- Unique ID and valid asset path/procedural source.
- Position and dimensions within declared coordinate space.
- Rotation/orientation and expected front/up axis.
- Depth order and overlap intent.
- Anchor/pivot and support/contact relationship.
- Expected screen visibility and permitted cropping.
- Motion start/end state and whether it should persist across a cut.

For 3D assets additionally inspect:

- Bounding box dimensions and non-zero geometry.
- Object origin/pivot and local axes.
- Face normals/winding and visible side.
- Scale consistency and unit declaration.
- Mesh/component count, missing materials/textures and invalid transforms.
- Intersections, z-fighting, disconnected parts and unintended gaps.
- Whether the camera can see the intended face/label/connection.

Do not infer a successful 3D asset from a successful script execution. Render it and inspect the actual frame.

## Gate 4 — Layout and frame safety

At the actual output aspect ratio, inspect:

- Hero object is not unintentionally cropped or hidden.
- Titles, captions and critical objects stay inside platform-safe areas.
- No text clipping, collisions, unreadable contrast or accidental overlap.
- Object size and spacing are plausible and visually balanced.
- No object floats unless levitation is intentional and visually explained.
- Contact shadows, reflections and lighting agree with the environment.
- Camera framing preserves the complete action, not just the opening pose.
- All animation extrema are checked, not only the first frame.

Use a frame-by-frame bounding-box check where possible. Use contact sheets plus anomaly frames for visual review. For high-risk scenes, inspect all rendered frames at native size or at a frame rate sufficient to catch the action; disclose if this was not possible.

## Gate 5 — Motion and continuity

- Confirm easing, velocity, gravity, collision and object inertia are plausible for the scene.
- No sudden scale changes, teleporting, snapping, clipping, jitter, frame flicker or inconsistent object identity.
- Objects that travel between shots must enter/exit consistently, or the transition must intentionally reset the scene.
- Camera motion must have a reason: reveal, follow, compare, emphasize or explain. No perpetual zoom by default.
- Every critical state change is visible long enough to understand.
- Test loops, repeated particles and counters for discontinuities.
- Check at normal playback speed, not only paused frames.

## Gate 6 — Preview and AI visual critique

Produce:

1. Scene opening/middle/closing stills.
2. A contact sheet for the whole reel.
3. A low-resolution motion preview.
4. Anomaly frames flagged by image metrics or code assertions.

The reviewing agent must write concrete observations under:

- Factual/semantic correctness.
- Object geometry/orientation/connection.
- Placement/composition/safe areas.
- Lighting/material realism.
- Motion/continuity.
- Typography/legibility.
- Narration sync and pacing.

Each issue needs timestamp/frame, severity (`BLOCKER`, `MAJOR`, `MINOR`), what is wrong, why it matters, exact correction and retest required. Do not use vague comments such as “make it better”.

After a fix, rerender only affected scenes and rerun relevant gates. Then regenerate the full preview because local fixes can create transition or continuity problems.

## Gate 7 — Audio

- Listen to the complete mix and spot-check every SFX transition.
- Voice must remain intelligible; music and SFX must not mask consonants or important words.
- SFX must match visible contact/action and be synchronized to the actual frame, not merely placed near the beat.
- Check clicks, pops, clipping, abrupt cuts, dead air, duplicate sounds, phase issues and inconsistent ambience.
- Measure integrated loudness and true peak when a capable meter is available. If only sample peak is available, label it as sample peak, not true peak or LUFS.
- Keep stems or source tracks editable until final approval.

## Gate 8 — Full render and delivery QC

Check final file:

- Correct duration, aspect ratio, dimensions, frame rate, codec and audio stream.
- No black frames, frozen segments, missing frames, corrupted frames or accidental blank tails.
- No clipped titles, cropped hero objects, flickering textures, frame tearing or render artifacts.
- Audio/video sync remains correct from start to finish.
- Final mix meets the declared target, or the deviation is disclosed.
- Reopen and play the exported MP4. A successful render command alone is not acceptance.

## Severity policy

- **BLOCKER:** factual error, unsafe/misleading claim, impossible geometry, broken connection, critical object missing, title/hero cropped, broken render/audio, or major narration mismatch. No final export.
- **MAJOR:** obvious placement/material/motion/continuity defect, confusing explanation, poor readability, bad audio balance. Must fix before delivery unless user explicitly accepts it.
- **MINOR:** polish issue that does not mislead or disrupt comprehension. Log it and decide based on time.
- **UNVERIFIED:** no reliable check was possible. Never convert this to PASS.

## Efficient iteration policy

- Cache unchanged assets and scene renders.
- Validate changed scenes locally first, then validate all transitions touching them.
- Use proxy resolution and reduced samples for look-dev; use final settings only after visual approval.
- Keep a machine-readable report and a concise human-readable summary.
- Stop early on first blocker. Do not waste a full render on a known failure.
