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

2. **Check the groove catalog.** If the idea names or clearly implies an artist, band, or
   specific style — "give me a Texas shuffle," "something like Albert Collins," "outlaw
   country feel" — check `research/grooves/CATALOG.md` (Name/Aliases columns) *before*
   composing:
   - **Match found** — read the matching doc. Let its "MIDI guidance" table inform the note
     data written in step 3: treat `Sourced` rows as load-bearing, `Unsourced heuristic`
     rows as an adjustable starting point, not a hard constraint. Cite which doc was used
     in the final report (step 7). If the doc's `Status` in the catalog is `lightweight`,
     say so in the report too (see the fallback below for what that means).
   - **No match, but an artist/genre was named** — run the lightweight auto-research
     fallback below before composing. Don't silently fall back to generic knowledge for a
     named artist without at least attempting this.
   - **No artist/genre named at all** ("a laid-back shuffle groove," "driving aggressive
     electronic beat") — proceed with step 1's general-knowledge groove/feel call; there's
     nothing in the catalog to check a generic feel description against.

   **Lightweight auto-research fallback.** Run 1-2 targeted web searches (not the full
   6-8-parallel-agent batch process used for planned research sessions — see
   `research/grooves/README.md`'s citation standard for that) to sanity-check: (a) the
   artist's actual genre/era/instrumentation, so the composition isn't wildly wrong (e.g.
   don't write a shuffle for someone who's actually a ballad artist), and (b) one or two
   concrete claims about their rhythmic signature if the searches turn any up easily. Don't
   invent specifics the searches don't support — fall back to the nearest *already-covered*
   style's general principles (per the "humanize by role" methodology in
   `research/grooves/README.md`) rather than fabricating genre-specific numbers. Write a
   short doc to `research/grooves/<appropriate_folder>/<artist_slug>.md` following the
   existing skeleton (Feel → MIDI guidance table → Sources), marking every claim
   `Unsourced heuristic` or `Reasonable synthesis` (a 1-2-search pass never earns
   `Sourced`), and add its row to `CATALOG.md` with `Status: lightweight` — in the same
   turn, not a follow-up. This persists the research so the next request for the same
   artist gets a catalog hit instead of re-running the searches, per the Compounding
   quality note below.

3. **Compose plain note data per instrument**, as unhumanized note dicts:
   `{"pitch": int, "start": float_seconds, "duration": float_seconds, "velocity": int}`
   (velocity can be a rough placeholder here — humanization overwrites it). This is where
   arrangement/composition judgment lives: chord progressions, melodic lines, drum patterns,
   bass lines, strum patterns. Convert beats to seconds via `seconds = beats * 60.0 / bpm`.
   If step 2 found a matching groove doc, this is where its guidance actually gets applied.

   **Track the song sections as concrete boundaries while composing, not just in prose.**
   Alongside the note data, build a `sections` list — `[{"name": str, "start": seconds,
   "end": seconds}, ...]` in chronological order, start inclusive/end exclusive, covering the
   whole song with no gaps — as you decide the intro/verse/chorus/etc structure from step 1.
   This is required input to step 6's structured output, so define it up front rather than
   reverse-engineering bar numbers from the note data afterward.

   **Stamp every note with the section it belongs to** — add a `"section": "<name>"` key
   (matching a name in the `sections` list) to each note dict as you compose it, or in one
   pass right after step 4's humanize call for that section's notes, before merging sections
   together. Don't skip this: without it, step 6 falls back to classifying notes into
   sections by their post-humanize timestamp, and a note nominally right on a bar-line
   boundary can jitter a few ms to either side and land in the wrong section's split file
   (e.g. a groove's first downbeat filed under the preceding section's silence). The tag
   survives humanization automatically for any note the module copies with `dict(n)`/`{**n}`
   (true of every current humanize module); only freshly-synthesized notes a module inserts
   on its own (ghost notes, flam grace notes) need the tag (re)applied afterward if you
   didn't already tag before calling humanize.

4. **Humanize each part** by calling the matching skill/module — do not hand-roll timing or
   velocity jitter here, the numbers already live in these modules:
   - Piano -> `humanize-piano` skill / `midi_builder.humanize.piano.humanize_piano_part`
   - Bass -> `humanize-bass` skill / `midi_builder.humanize.bass.humanize_bass_part`
   - Drums -> `humanize-drums` skill / `midi_builder.humanize.drums.humanize_drum_part`
   - Guitar (strummed) -> `humanize-guitar` skill / `midi_builder.humanize.guitar.humanize_guitar_part`
   - Pedal steel -> `humanize-pedal-steel` skill / `midi_builder.humanize.pedal_steel.humanize_pedal_steel_part`
     (also returns a `pitchbend` list for pedal/lever glides — see `write_midi`'s `part["pitchbend"]` in step 5)
   - Fiddle -> `humanize-fiddle` skill / `midi_builder.humanize.fiddle.humanize_fiddle_part`
   - An instrument with no research/humanize module yet: say so explicitly, apply only
     generic `humanize_timing`-style jitter (small, ±5-10ms) as a placeholder, and flag it
     as a gap for a future research + module session (per PROJECT_INTENT.md Core Goal 4)
     rather than inventing instrument-specific behavior.

5. **Assemble the `parts` list** — one dict per instrument, same shape throughout the rest of
   this pipeline:

   ```python
   parts = [
       {"name": "Piano", "notes": piano_result["notes"], "cc": piano_result["cc"], "channel": 0, "program": 0},
       {"name": "Bass", "notes": bass_notes, "channel": 1, "program": 33},
       {"name": "Drums", "notes": drum_notes, "channel": 9, "program": 0},  # GM channel 10 = drums
       {"name": "Guitar", "notes": guitar_notes, "channel": 2, "program": 25},
       # pedal steel's pitchbend list (glides) is a separate key from cc (swells):
       {"name": "Steel", "notes": steel_result["notes"], "cc": swell_cc, "pitchbend": glide_events, "channel": 3, "program": 25},
   ]
   ```

   Drum parts must go on MIDI channel 9 (channel 10 in 1-indexed GM convention) to hit the
   GM drum kit.

   **Track naming: Title Case, with the key embedded.** `<track-name>` (used as both the
   output folder name and the file prefix in step 6) is Title Case and must end with the
   track's key, e.g. `Four On The Floor Demo Am` (a minor triad/chord loop) or
   `Worship Ballad C` (major, no suffix letter needed beyond the tonic). Use `m` for minor, no
   suffix for major, `s`/`b` for sharp/flat tonics (`Fs` = F#, `Bb` = Bb). Give each `part` a
   Title Case `"name"` too (e.g. `"Electric Piano"`, not `"electric_piano"`) — it flows
   straight into the stems/sections filenames in step 6.

6. **Render the full structured track package** (always — this is a valued part of the
   deliverable, not optional) with `midi_builder.render.render_track`, using the *same*
   `parts` list and the `sections` list from step 3:

   ```python
   from midi_builder.render import render_track

   result = render_track(parts, bpm=bpm, output_root="output", track_name="<track-name>", sections=sections)
   ```

   This is standard practice for every track (not just on request) and lays out
   `output/<track-name>/` for easy DAW import:

   ```
   output/<track-name>/
     <track-name>.mid                       full arrangement, all instruments — the main deliverable
     <track-name>.mp3                       full mix demo, for listening before importing anywhere
     stems/
       <track-name> - <part>.mid            full-song per-instrument MIDI (drag onto its own DAW track)
       <track-name> - <part>.mp3            full-song per-instrument demo
     sections/
       01 - <Section Name> - <part>.mid     one flat file per section+instrument (not a
       02 - <Section Name> - <part>.mid     subfolder per section) — notes re-zeroed to start
       ...                                  at 0, an instrument silent in a section is omitted
   ```

   Section names are title-cased automatically for the filename even if you used snake_case
   tags internally (e.g. a `"groove_a"` section tag becomes `Groove A` in the filename).

   The section split is what actually saves DAW round-trips: dropping in the "Chorus" section
   files lets the user audition or rearrange just that chorus's parts without scrubbing through
   the whole-song MIDI to find the boundaries by ear.

   Requires FluidSynth + `assets/soundfonts/FluidR3_GM.sf2` + ffmpeg locally (see CLAUDE.md
   "Audio preview rendering" for install locations and known quirks on this machine — notably
   FluidSynth's combined short flags don't parse, `render.py` already handles this correctly).
   If FluidSynth or the soundfont is missing, say so explicitly and hand back the `.mid` file
   alone rather than silently skipping audio.

   (`render_previews`, the older flat-`output/`-single-file variant, still exists for a quick
   one-off preview that doesn't need the folder structure — but `render_track` is the default
   for anything meant to be a real deliverable.)

7. **Report what was built**: structure (naming the sections and their bar ranges), instruments,
   bpm/key, the track folder path (mix + stems + section splits), any placeholder/gap
   instruments from step 4, and which groove doc (if any) informed the composition per step 2.
   If something sounds wrong when played back, the fix belongs in the relevant research doc +
   humanize module (per the Working Philosophy in PROJECT_INTENT.md), not a one-off patch to
   this session's output.

## Compounding quality

This skill and the humanize-* skills are living documents. When a generated draft doesn't
sound right and the user gives feedback, trace the fix back to the *matching humanize module
and research doc*, not just the specific notes generated this session — that's the whole
point of this project (PROJECT_INTENT.md, Core Goal 3).
