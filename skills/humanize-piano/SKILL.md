---
name: humanize-piano
description: Use when generating or humanizing a piano MIDI part — applying melody-lead voicing, chord-roll timing, terraced velocity dynamics, and syncopated sustain-pedal (CC64) events so a sequenced piano part sounds played, not typed in.
---

# Humanize Piano

Applies the concrete numeric findings in [research/Piano.md](../../research/Piano.md)
(melody lead ~20-30ms per Goebl 2001, terraced Logic-style pp-fff velocity table,
syncopated legato pedaling) via `midi_builder/humanize/piano.py`. Prompt-based judgment
still decides voicing/arrangement/dynamic shape; this module only supplies the numbers.

## Data model

A note is `{"pitch": int, "start": float_seconds, "duration": float_seconds, "velocity": int}`.
All functions take `(notes, bpm, rng=None, **params)` and return a new list — never mutate
the input. Pass a seeded `random.Random(seed)` for reproducible output.

## Entry point

```python
from midi_builder.humanize.piano import humanize_piano_part

result = humanize_piano_part(left_hand_notes, right_hand_notes, bpm=90, dynamic_level="mf")
result["notes"]  # humanized left+right hand notes, "hand" key set on each
result["cc"]     # list of {"time": float_seconds, "value": 0-127} CC64 (sustain) events
```

`dynamic_level` is one of `ppp, pp, p, mp, mf, f, ff, fff` (per-section dynamics — verses
quiet, choruses loud, etc; pick per song section, not once for the whole piece).

## Lower-level functions (compose these directly for finer control)

- `humanize_timing(notes, bpm, jitter_ms=(-8, 8), rng=None)` — quantization jitter.
- `voice_melody(notes, lead_ms=(20, 30), velocity_boost=(15, 30), rng=None)` — advances +
  boosts the top note of each onset cluster in the right hand.
- `roll_chord(notes, per_note_ms=ROLL_AUDIBLE_MS_PER_NOTE, rng=None)` — spreads a simultaneous
  chord bottom-to-top; use `ROLL_SUBTLE_MS_PER_NOTE`/`ROLL_EXPRESSIVE_MS_PER_NOTE` for less/more.
- `apply_velocity_dynamics(notes, dynamic_level, rng=None)` — maps dynamic name to velocity range.
- `generate_pedal_cc(chord_onset_times, bpm, press_delay_ms=(20, 60), rng=None)` — lift-then-press
  CC64 pairs at each new chord onset (syncopated pedaling: lift at the new chord, press 20-60ms after).

## When NOT to use verbatim

Left-hand voicings below MIDI 48 (C3) should stay root/fifth/octave only — the module doesn't
enforce this (`MUD_ZONE_CEILING_MIDI` is a reference constant, not applied automatically);
choose voicings upstream before calling `humanize_piano_part`.
