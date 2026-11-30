# Photographic PNG asset workflow

Use this workflow when a shot benefits from a reusable still or cutout. The goal is a credible asset that integrates
naturally into a designed scene—not a collection of isolated AI-looking objects.

## Decide whether an image is needed

Generate a PNG for a hero object, product, food, person/hand, evidence prop or environmental detail when it is clearer,
more natural or faster than modelling it. Use real footage for authentic action and 3D for spatial/mechanical behaviour
that needs controllable movement. Do not generate a separate asset for every tiny decoration.

## Prompt recipe

Keep prompts short and specific. Include:
- exact subject and required state;
- material, colour and distinguishing details;
- camera angle / lens feel / perspective;
- lighting direction and softness;
- full-object framing and negative space;
- transparent background if supported, otherwise a plain contrasting background;
- output orientation / aspect ratio and resolution;
- exclusions: no text, labels, logos, watermark, extra objects or cropped edges.

Example structure:

> Photorealistic studio product photograph of [exact object and state], [material/details], [camera angle], soft
> directional key light from upper left with realistic contact shadow, entire object visible with breathing room,
> isolated on transparent background, portrait/square crop as specified, high detail, no text, no logo, no watermark,
> no extra objects.

Do not ask an image model to render precise labels, diagrams, UI text, numbers or equations. Add these as editable
2D graphics after generation.

## PNG requirements

- Prefer transparent PNG for isolated objects. If transparency is unavailable, use a simple flat background with strong
  subject separation and run a careful cutout / edge cleanup.
- Keep the full silhouette, correct camera angle and enough empty margin for motion.
- Do not use a background plate as a cutout prop. Do not use a cutout with baked-in floor shadows if it will be placed
  on a different surface; create or composite a matching contact shadow separately.
- For image sequences / states, maintain the same camera, crop, scale, lighting and identity. Change only the state
  that the narration requires.
- For people and hands, inspect anatomy, fingers, grip, object contact, skin texture and identity continuity.
- For products and mechanisms, inspect exact shape, ports, buttons, orientation, proportions and connection points.
- For scientific imagery, check the factual structure independently; photorealistic does not mean scientifically true.

## Asset acceptance checklist

Reject or regenerate if any apply:
- wrong subject, wrong state or misleading detail;
- malformed anatomy, fused parts, duplicated components or impossible grip;
- incorrect perspective or inconsistent light direction;
- clipped silhouette, poor resolution, excessive blur or compression artifacts;
- unwanted text, pseudo-letters, watermark or invented branding;
- inconsistent identity / scale between states;
- cutout halos, jagged edges, leftover background or baked shadow mismatch.

## Register and provenance

Record filename, source (generated / user-provided / licensed / public domain / original), prompt or source note,
resolution, intended scenes, transparency status, QC status and rights/attribution. Never describe generated imagery as
real documentary footage. Label reconstructions when the distinction matters to the viewer.
