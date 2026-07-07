---
name: humanize-fiddle
description: Use when generating or humanizing a fiddle MIDI part — applying bow-direction accent shaping, real vibrato (CC1) oscillation, percussive "chop" backbeat hits, and bluegrass/old-time bowing character so a sequenced fiddle part sounds bowed, not plucked or synth-sustained.
---

# Humanize Fiddle

Applies the concrete numeric findings in [research/Fiddle.md](../../research/Fiddle.md) via
`midi_builder/humanize/fiddle.py`. Prompt-based judgment still decides the melodic line and
which notes get vibrato/chop treatment — this module supplies the humanization and
CC-generation numbers, not the note choices themselves.

## Data model

A note is `{"pitch": int, "start": float_seconds, "duration": float_seconds, "velocity": int}`.
All functions take `(..., rng=None, **params)` and return new data — never mutate the input.
Pass a seeded `random.Random(seed)` for reproducible output.

## Entry point

```python
from midi_builder.humanize.fiddle import humanize_fiddle_part, add_chop

result = humanize_fiddle_part(notes, bpm=120, dynamic_level="mf", start_bow_direction="down")
result["notes"] = add_chop(result["notes"], bpm=120, position_beat=1.5, pitch=69)
result["notes"]  # humanized notes, plus any chops appended
result["cc"]      # empty by default - vibrato is opt-in, see below
```

`start_bow_direction` sets whether the first note is treated as a down-bow (accented,
decrescendo-tendency per the research) or up-bow (unaccented, crescendo-tendency) —
`apply_bow_accent` then alternates automatically per the physical bowing pattern.

## Generating vibrato (opt-in, per-note — not automatic)

Vibrato is an arrangement decision (which sustained notes get it, not every note) — call
directly at composition time:

```python
from midi_builder.humanize.fiddle import generate_vibrato_cc

vibrato_cc = generate_vibrato_cc(note["start"], duration=note["duration"], bpm=120)
```

Emits CC1 (modulation, the most common convention — some sample libraries use CC2/CC21
instead, check the target instrument) oscillating around center value 64 at the measured
rate (5.7-6.3 Hz) and pedagogy-cited depth (~25-50 cents). This is a *stepped approximation*
of a sine oscillation, not a literal pitch-bend wobble — it's meant to crossfade a sample
library's recorded vibrato-depth layers, matching how commercial libraries implement it.

## Lower-level functions

- `humanize_timing(notes, bpm, jitter_ms=(-10, 10), rng=None)`
- `apply_velocity_dynamics(notes, dynamic_level, rng=None)` — one of `ppp..fff`
- `apply_bow_accent(notes, start_direction="down", rng=None)` — alternates down/up-bow
  velocity shaping per note in sequence
- `generate_vibrato_cc(start_time, duration, bpm, rate_hz=None, depth_cents=None, control=1, rng=None)`
- `add_chop(notes, bpm, position_beat, pitch, velocity_range=(70, 100), duration_ms=(15, 40), rng=None)` —
  a percussive near-frog bow strike, the bluegrass snare-substitute technique (real
  documented origin: Richard Greene for Bill Monroe's band); appends a short, punchy note

## When NOT to use verbatim

Double-stop timing offset and fiddle-specific slide/glissando duration are genuine research
gaps (see the research doc's Key Finding 5 and Details Section 3) — no source quantifies
either. If composing double-stops, near-simultaneous onset is the reasonable default, not a
sourced fact. For a true pitch-bend glide/slide (as opposed to vibrato), reuse
`midi_builder.humanize.pedal_steel.generate_pitch_glide` — the mechanism (a pitchwheel ramp
on a held note) is the same even though the physical cause (finger slide vs. mechanical
pedal) differs.
