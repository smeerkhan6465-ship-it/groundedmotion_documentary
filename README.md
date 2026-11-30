# GroundedMotion Documentary v3.0

A streamlined video-production skill for professional-looking short documentaries, explainers and narrative reels.
Its core visual principle is a **purposeful mix** of generated photographic PNG assets, real footage / photographs,
2D motion graphics and selective code-built 3D.

## What changed in v3.0

- Replaced the code-first visual bias with a shot-by-shot media decision: PNG, footage, 2D, 3D or hybrid.
- Added a dedicated photographic PNG generation / cutout / consistency workflow.
- Reframed the editorial target around documentary storytelling, shot variety, evidence, restraint and professional pacing.
- Removed rigid creator-style rules and arbitrary motion / transition quotas.
- Made SFX master gain 0.60 (60% linear amplitude) in the actual audio mixer.
- Added focused image-asset and 3D QA references.
- Reduced duplicated instructions and removed Python bytecode from the package.
- Kept the reusable rendering engine, approved asset library, fonts, SFX, useful templates and selected examples.

## Quick start

1. Read `SKILL.md`.
2. For each project, create `SCRIPT.md`, `BEAT_SHEET.md`, `ASSET_REGISTER.md` and `PROGRESS.md`.
3. Use `templates/IMAGES_NEEDED_TEMPLATE.md` to plan generated PNGs and `templates/SCENE_MANIFEST_TEMPLATE.json`
   for procedural / 3D scenes.
4. Read `references/IMAGE_ASSET_WORKFLOW.md` before generating image assets and `references/3D_QA.md` only when
   3D is needed.
5. Run structural validation:

   ```bash
   python scripts/validate_scene_manifest.py path/to/SCENE_MANIFEST.json --report path/to/qc/manifest_report.json
   ```

6. Render proxy previews, inspect contact sheets and watch the full cut before final export.
7. Run final-video QC:

   ```bash
   python scripts/qc_video.py path/to/final.mp4 --report path/to/qc/video_report.json
   ```

## SFX level

`mm_audio.py` applies a fixed 0.60 master multiplier to every SFX cue. This is 60% linear amplitude (approximately
-4.4 dB), before final mix loudness management. Individual cue levels may be lower, never higher by default.

## Limitations

Automated checks can catch structural and measurable faults, but cannot guarantee correct meaning, realism or taste.
Rendered-frame inspection and full-speed playback are mandatory. Report checks honestly.
