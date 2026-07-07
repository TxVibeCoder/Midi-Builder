---
name: build-midi
description: Use when the user gives a short plain-language musical idea (e.g. "laid-back shuffle groove", "driving aggressive electronic beat") and wants a structurally complete, humanized MIDI draft file. Orchestrates arrangement decisions plus the per-instrument humanize-* skills into a written .mid file.
---

# Build MIDI

The idea -> draft pipeline for this project (see [PROJECT_INTENT.md](../../PROJECT_INTENT.md)
Core Goal 1). This skill is the orchestrator: it makes the high-level, prompt-based calls
(structure, instrumentation, note choices, groove/feel) and delegates the low-level,
research-backed numeric humanization to the per-instrument skills.

## Process

1. **Interpret the idea.** From the user's short description, decide: tempo/bpm, key,
   song structure (intro/verse/chorus/etc — not just a loop, per "What Done Looks Like"
   in PROJECT_INTENT.md), which instruments are appropriate, and the groove/feel
   (straight/swing/shuffle/syncopated/etc — a parameter, never a genre-locked assumption).
   Ask the user only if the idea is too ambiguous to make a reasonable call; otherwise
   make the reasonable call and note the assumptions made.

2. **Compose plain note data per instrument**, as unhumanized note dicts:
   `{"pitch": int, "start": float_seconds, "duration": float_seconds, "velocity": int}`
   (velocity can be a rough placeholder here — humanization overwrites it). This is where
   arrangement/composition judgment lives: chord progressions, melodic lines, drum patterns,
   bass lines, strum patterns. Convert beats to seconds via `seconds = beats * 60.0 / bpm`.

3. **Humanize each part** by calling the matching skill/module — do not hand-roll timing or
   velocity jitter here, the numbers already live in these modules:
   - Piano -> `humanize-piano` skill / `midi_builder.humanize.piano.humanize_piano_part`
   - Bass -> `humanize-bass` skill / `midi_builder.humanize.bass.humanize_bass_part`
   - Drums -> `humanize-drums` skill / `midi_builder.humanize.drums.humanize_drum_part`
   - Guitar (strummed) -> `humanize-guitar` skill / `midi_builder.humanize.guitar.humanize_guitar_part`
   - An instrument with no research/humanize module yet: say so explicitly, apply only
     generic `humanize_timing`-style jitter (small, ±5-10ms) as a placeholder, and flag it
     as a gap for a future research + module session (per PROJECT_INTENT.md Core Goal 4)
     rather than inventing instrument-specific behavior.

4. **Write the MIDI file** with `midi_builder.midi_io.write_midi`:

   ```python
   from midi_builder.midi_io import write_midi

   write_midi(
       parts=[
           {"name": "Piano", "notes": piano_result["notes"], "cc": piano_result["cc"], "channel": 0, "program": 0},
           {"name": "Bass", "notes": bass_notes, "channel": 1, "program": 33},
           {"name": "Drums", "notes": drum_notes, "channel": 9, "program": 0},  # GM channel 10 = drums
           {"name": "Guitar", "notes": guitar_notes, "channel": 2, "program": 25},
       ],
       path="output/<descriptive-name>.mid",
       bpm=bpm,
   )
   ```

   Drum parts must go on MIDI channel 9 (channel 10 in 1-indexed GM convention) to hit the
   GM drum kit. Output always goes in `output/` (gitignored — scratch, not source of truth).

5. **Render audio previews** (full mix + per-instrument stems, always — this is a valued
   part of the deliverable, not optional) with `midi_builder.render.render_previews`, using
   the *same* `parts` list from step 4:

   ```python
   from midi_builder.render import render_previews

   result = render_previews(parts, bpm=bpm, output_dir="output", base_name="<descriptive-name>")
   # result == {"mix": "output/<name>.mp3", "stems": {"Piano": "output/<name>_piano.mp3", ...}}
   ```

   Requires FluidSynth + `assets/soundfonts/FluidR3_GM.sf2` + ffmpeg locally (see CLAUDE.md
   "Audio preview rendering" for install locations and known quirks on this machine — notably
   FluidSynth's combined short flags don't parse, `render.py` already handles this correctly).
   If FluidSynth or the soundfont is missing, say so explicitly and hand back the `.mid` file
   alone rather than silently skipping audio.

6. **Report what was built**: structure, instruments, bpm/key, the MP3 mix + stem paths, and
   any placeholder/gap instruments from step 3. If something sounds wrong when played back,
   the fix belongs in the relevant research doc + humanize module (per the Working Philosophy
   in PROJECT_INTENT.md), not a one-off patch to this session's output.

## Compounding quality

This skill and the humanize-* skills are living documents. When a generated draft doesn't
sound right and the user gives feedback, trace the fix back to the *matching humanize module
and research doc*, not just the specific notes generated this session — that's the whole
point of this project (PROJECT_INTENT.md, Core Goal 3).
