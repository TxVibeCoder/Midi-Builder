---
name: humanize-pedal-steel
description: Use when generating or humanizing a pedal steel guitar MIDI part — applying continuous pitch-bend glides for pedal/lever changes, real-time volume-pedal swells (CC7/CC11), and behind-the-beat phrasing so a sequenced steel part sounds played, not stepped through discrete pitches.
---

# Humanize Pedal Steel

Applies the concrete numeric findings in [research/Pedal Steel.md](../../research/Pedal%20Steel.md)
via `midi_builder/humanize/pedal_steel.py`. Prompt-based judgment still decides which notes
swell or glide (an arrangement decision) — this module supplies the humanization and
CC/pitch-bend generation numbers, not the note choices themselves.

## Data model

A note is `{"pitch": int, "start": float_seconds, "duration": float_seconds, "velocity": int}`.
All functions take `(..., rng=None, **params)` and return new data — never mutate the input.
Pass a seeded `random.Random(seed)` for reproducible output.

**This module is the only one in the project (alongside `fiddle.py`) that produces
`pitchbend` events** — `midi_builder/midi_io.py`'s `write_midi` accepts an optional
`part["pitchbend"]` list of `{"time": float_seconds, "value": int}` (signed 14-bit,
-8192..8191) alongside `notes`/`cc`. CC events now also carry their own `"control"` field
(defaulting to 64 if omitted, for backward compatibility with piano's sustain-pedal CC).

## Entry point

```python
from midi_builder.humanize.pedal_steel import humanize_pedal_steel_part

result = humanize_pedal_steel_part(notes, bpm=72, dynamic_level="mf", pocket_offset_ms=15.0)
result["notes"]      # humanized notes
result["cc"]          # empty by default - swells are opt-in, see below
result["pitchbend"]   # empty by default - glides are opt-in, see below
```

`pocket_offset_ms` is a positive-ms constant offset for the documented (but unquantified —
see the research doc) behind-the-beat feel; there's no sourced number to default it to, so
it defaults to 0.0 and is a per-call judgment.

## Generating swells and glides (opt-in, per-note — not automatic)

Swells and pitch glides are **arrangement decisions** — which specific notes swell in versus
attack normally, and which notes glide between pitches versus jump — so they're not baked
into `humanize_pedal_steel_part`. Call these directly at composition time:

```python
from midi_builder.humanize.pedal_steel import generate_volume_swell_cc, generate_pitch_glide

# A volume-pedal swell: pick is real, volume ramps in AFTER the note-on (not before it)
swell_cc = generate_volume_swell_cc(note["start"], bpm=72, control=11, target_value=100)

# A pedal/lever pitch glide: ramps pitchwheel from 0 to the bend value for a 2-semitone
# change, on a single held note (don't retrigger note-on/off for the "new" pitch)
glide = generate_pitch_glide(note["start"], bpm=72, semitones=2)
```

`generate_pitch_glide`'s `bend_range_semitones` parameter (default 2, matching the E9
copedent's predominant whole-step changes) must match whatever pitch-bend range the
rendering synth is actually configured for — verify against `assets/soundfonts/FluidR3_GM.sf2`
if a glide sounds wrong, per the research doc's Section 4 caveat.

## Lower-level functions

- `humanize_timing(notes, bpm, jitter_ms=(-10, 10), pocket_offset_ms=0.0, rng=None)`
- `apply_velocity_dynamics(notes, dynamic_level, rng=None)` — one of `ppp..fff`
- `generate_volume_swell_cc(start_time, bpm, swell_ms=(300, 1200), control=11, target_value=100, steps=12, rng=None)`
- `generate_pitch_glide(start_time, bpm, semitones, bend_range_semitones=2, glide_ms=(150, 400), steps=8, rng=None)`

## When NOT to use verbatim

`SWELL_DURATION_MS` and `GLIDE_DURATION_MS` are design heuristics, not sourced facts — no
real source quantifies either duration (see the research doc's Key Finding 4). Adjust by ear
per song rather than treating the defaults as researched numbers. C6 tuning is a documented
research gap — this module's `E9_TUNING` constant is E9-only.
