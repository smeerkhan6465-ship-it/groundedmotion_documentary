# Selective 3D construction and QA

Use code-built 3D only when spatial accuracy, a mechanism, anatomy, controlled movement or repeatable states genuinely
benefit from it. Prefer a photographic PNG, real clip or simple 2D diagram when those are clearer.

## Before modelling

Write a one-sentence purpose and define the viewer's required understanding. Specify real-world or consistent
normalized units, dimensions, origin/pivot, local axes, front/up direction, required components, connections, camera
angle, material and expected motion. Identify what must remain visible and what may be occluded.

## Geometry checks

- Dimensions and proportions match a trusted reference or declared scale.
- Local axes and orientation are explicit; no accidental axis flips or upside-down objects.
- Required parts exist and are connected correctly; no floating, duplicated or missing components.
- Mesh normals face correctly; surfaces have no unintended holes, inverted faces or obvious intersections.
- Moving pivots are located at the real joint / hinge / centre of rotation.
- Contact, support and collision expectations are defined; unsupported objects do not float.
- Materials, reflections and shadows match the scene's lighting and scale.
- Camera framing shows all critical geometry without accidental crop or perspective distortion.

## Motion checks

Render at least the start, midpoint, state-change / contact moment and end. Check for clipping, jitter, teleporting,
interpenetration, broken joints, implausible acceleration, incorrect rotation direction and object identity drift.
For a physical or scientific claim, validate the mechanism against a reliable reference before animation.

## Required report

For each critical 3D asset, record `PASS`, `FAIL`, `WARNING` or `UNVERIFIED` for dimensions, orientation, topology,
connections, placement, contact, camera visibility, animation and factual correctness. Structural code checks are not
proof that the model is visually or scientifically correct; inspect rendered frames.
