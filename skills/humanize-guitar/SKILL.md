---
name: humanize-guitar
description: Use when generating or humanizing a strummed acoustic guitar MIDI part — applying direction-aware strum spread and velocity gradient, partial up-strum voicings, ring-vs-mute note duration, and muted/chuck percussive hits so a sequenced strum part sounds played, not stacked chords.
---

# Humanize Guitar (Strumming)

Applies the concrete numeric findings in [research/Guitar Strumming.md](../../research/Guitar%20Strumming.md)
via `midi_builder/humanize/guitar.py`. Prompt-based judgment still decides the chord
progression/strum pattern; this module only supplies the humanization numbers.

## Data model

A note is `{"pitch": int, "start": float_seconds, "duration": float_seconds, "velocity": int}`.
All functions take `(notes, bpm, rng=None, **params)` and return a new list — never mutate
the input. Pass a seeded `random.Random(seed)` for reproducible output.

## Entry point

```python
from midi_builder.humanize.guitar import humanize_guitar_part, add_muted_hit

chords = [
    {"start": 0.0, "duration": 1.0, "notes": [40, 47, 52, 55, 59, 64], "direction": "down"},
    {"start": 0.5, "duration": 0.5, "notes": [52, 55, 59, 64], "direction": "up"},
]
notes = humanize_guitar_part(chords, bpm=72, dynamic_level="mf")
notes = add_muted_hit(notes, bpm=72, position_beat=1.75, pitch_set=[43, 55, 62])
```

Each `chords` entry needs `start`, `duration`, `notes` (pitches in the voicing), and
`direction` (`"down"` or `"up"`) plus optional `downbeat: True` for the emphasis boost.
Up-strums automatically drop the lowest 2-3 strings (`UP_STRUM_DROP_STRINGS`) — real players
usually only catch the top 3-4 strings on an upstroke.

`dynamic_level` (one of `ppp..fff`) genuinely scales the output, not just a label — it moves
a whole song section quieter/louder while preserving the internal down/up contour: within any
given `dynamic_level`, downbeat down-strums sit two dynamic-ladder steps louder than the base
level, other down-strums one step louder, and up-strokes at the base level itself. That
contour (and the exact numbers) is what `VELOCITY_DOWNBEAT_DOWN`/`OTHER_DOWN`/`UP` encode at
`dynamic_level="mf"` — passing `"pp"` or `"ff"` shifts the whole contour up/down the
`DYNAMIC_VELOCITY_RANGES` ladder instead of reproducing the same velocities regardless of
the setting.

## Lower-level functions (compose these directly for finer control)

- `strum_chord(notes, bpm, direction="down", spread_ms=None, rng=None)` — staggers a simultaneous
  chord's onsets low-to-high (down) or high-to-low (up); defaults to `DOWN_STRUM_SPREAD_MS`/
  `UP_STRUM_SPREAD_MS`, or use `STRUM_SPREAD_TIGHT_MS`/`_MEDIUM_MS`/`_SLOW_MS` for a faster/slower feel.
- `apply_strum_velocity_shape(notes, direction="down", accent_curve=None, rng=None)` — tapers
  velocity by strike order (first-struck strings louder) plus jitter.
- `apply_velocity_dynamics(notes, dynamic_level, rng=None)` — one of `ppp..fff`, see
  `DYNAMIC_VELOCITY_RANGES`.
- `humanize_timing(notes, bpm, jitter_ms=(-8, 8), rng=None, pin_first_of_strum=True)` — jitters
  every note except the earliest in each onset cluster, which stays pinned to the grid.
- `add_muted_hit(notes, bpm, position_beat, pitch_set, velocity_range=(1, 30), duration_ms=(10, 30), rng=None)` —
  appends a short, low-velocity percussive "chuck" strum at a given beat position.

## Call order

`humanize_guitar_part` already composes per-chord strum spread → velocity shape, then a final
`humanize_timing` pass across the whole part. Call `add_muted_hit` separately afterward for
chuck strokes, since they aren't full chords in the `chords` list format.
