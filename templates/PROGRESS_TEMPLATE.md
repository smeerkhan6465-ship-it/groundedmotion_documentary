# Reel progress

The AI keeps this file up to date. To pick up later (a new chat, another day), upload the reel folder (or its zip)
and say "continue my MM reel".

## The answers (from the start questions)
- Topic:
- Had at start: topic only / script / voice-over
- Length:            · Language:
- Facts + sources:
- Can make images:   yes / no
- Music:             code-made bed / own tracks (uploaded) / none
- Ending line:
- Folder:

## Steps
- [ ] 0. Cloud check passed (`scripts/check_cloud_env.py`)
- [ ] 1. Script written / checked → `SCRIPT.md` (user OK)
- [ ] 2. Voice-over uploaded → `assets/audio/voiceover.wav` (or .m4a / .mp3 if ffmpeg/PyAV exist)
- [ ] 3. Phrase times → `assets/audio/voiceover_timing.tsv` (listened + `scripts/align_voice.py`)
- [ ] 4. Beat sheet → `BEAT_SHEET.md` (user OK)
- [ ] 5. Images: reused from the library + list of missing ones → `IMAGES_NEEDED.md`
- [ ] 6. Missing images received in `assets/images_in/`, plates prepared, props cut out and checked
- [ ] 7. Reel built → `reel.py`
- [ ] 8. Music: `R.music(...)` set (or none), switch on the first fix line
- [ ] 9. Checks passed (`reel.py --check`, beat stills `--snap` looked at, mistakes list)
- [ ] 10. Stills / `--preview` video reviewed by the user, all notes fixed (user OK)
- [ ] 11. Final render, motion check PASS, loudness −14 LUFS (automatic) → final file:
- [ ] 12. Good new images added to the skill's `assets/library/`

## Waiting on the user
- (what Claude needs next, in one line)

## Notes
