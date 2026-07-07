---
name: humanize-bass
description: Use when generating or humanizing a bass guitar MIDI part — applying pocket/push-layback timing, velocity dynamics with accents, articulation-driven note length, ghost notes, and slide/hammer-on legato so a sequenced bass line sounds played, not typed in.
---

# Humanize Bass

Applies the concrete numeric findings in [research/Bass Guitar.md](../../research/Bass%20Guitar.md)
via `midi_builder/humanize/bass.py`. Prompt-based judgment still decides the note choices
(walking line, root-fifth, slap pattern, etc.); this module only supplies the humanization numbers.

## Data model

A note is `{"pitch": int, "start": float_seconds, "duration": float_seconds, "velocity": int}`.
All functions take `(notes, bpm, rng=None, **params)` and return a new list — never mutate
the input. Pass a seeded `random.Random(seed)` for reproducible output.

## Entry point

```python
from midi_builder.humanize.bass import humanize_bass_part

result = humanize_bass_part(notes, bpm=100, dynamic_level="mf", articulation="normal")
```

`dynamic_level` is one of `ghost, ballad, mp, mf, f, ff` (see `VELOCITY_RANGES`).
`articulation` is one of `staccato, normal, legato` (see `NOTE_LENGTH_FRACTION`).

## Lower-level functions (compose these directly for finer control)

- `humanize_timing(notes, bpm, jitter_ms=(-10, 10), pocket_offset_ms=0.0, rng=None)` — per-note
  jitter plus a constant pocket offset; use `LAID_BACK_TICKS`/`PUSHED_TICKS` or
  `NEGATIVE_MEAN_ASYNC_BASS_MS` (~-17ms) as a starting `pocket_offset_ms` for a bass that sits
  behind/ahead of the drum grid.
- `apply_velocity_dynamics(notes, dynamic_level, accent_beats=None, rng=None)` — pass a set of
  note *indices* in `accent_beats` to boost downbeats/accents by `VELOCITY_ACCENT_BOOST`.
- `apply_note_lengths(notes, bpm, articulation="normal", rng=None)` — must run before timing
  jitter shifts `start`, since duration is computed as a fraction of the beat.
- `add_ghost_notes(notes, bpm, density=0.25, velocity_range=(1, 20), rng=None)` — fills gaps
  between consecutive notes with low-velocity ghost/dead notes.
- `apply_slide_or_hammer(notes, technique, rng=None)` — `technique` is `"slide"`, `"hammer_on"`,
  or `"pull_off"`; all render as a short legato overlap (10-40ms) between adjacent notes. For a
  true pitch-bend slide instead, see the `SLIDE_BEND_*` constants (not yet wired into a function).

## Call order

`humanize_bass_part` runs velocity → note length → ghost notes → timing jitter, in that order —
note length must be set before ghost notes are inserted into the gaps, and timing jitter runs
last so it doesn't get overwritten by duration changes.
