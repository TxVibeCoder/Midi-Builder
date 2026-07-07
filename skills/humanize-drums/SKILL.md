---
name: humanize-drums
description: Use when generating or humanizing an acoustic drum-kit MIDI part — applying tempo-matched swing, per-instrument micro-timing and push/lay-back offsets, terraced velocity dynamics, ghost notes, and flams so a sequenced drum pattern sounds played, not machine-gunned.
---

# Humanize Drums

Applies the concrete numeric findings in [research/Acoustic Drums.md](../../research/Acoustic%20Drums.md)
via `midi_builder/humanize/drums.py`. Prompt-based judgment still decides the pattern/arrangement
(what hits go where, fills, song-section energy); this module only supplies the humanization numbers.

## Data model

A note is `{"pitch": int (GM drum map), "start": float_seconds, "duration": float_seconds, "velocity": int}`.
GM pitch constants are exported: `KICK=36, SNARE=38, SIDE_STICK=37, CLOSED_HH=42, PEDAL_HH=44,
OPEN_HH=46, RIDE=51, CRASH_1=49, CRASH_2=57`. All functions take `(notes, bpm, rng=None, **params)`
and return a new list — never mutate the input. Pass a seeded `random.Random(seed)` for
reproducible output.

## Entry point

```python
from midi_builder.humanize.drums import humanize_drum_part, KICK, SNARE, CLOSED_HH

result = humanize_drum_part(notes, bpm=100, dynamic_level="mf", swing_amount=0.4)
```

`dynamic_level` is one of `pp, p, mp, mf, f, ff` (see `DYNAMIC_LEVEL_OFFSETS`).
`swing_amount` is 0.0 (straight) to 1.0 (full tempo-matched swing ratio, interpolated from
`SWING_RATIO_BY_BPM` — swing loosens at slow tempos, tightens toward straight at fast ones).
Groove/feel is always a parameter here, never a hardcoded branch — straight, swing, and
anything in between are the same code path.

## Lower-level functions (compose these directly for finer control)

- `apply_swing(notes, bpm, swing_amount=0.0, subdivision="8th")` — delays the off-beat
  subdivision toward the tempo-matched ratio; run this FIRST, before jitter, since it repositions
  notes onto swung grid points that jitter then perturbs.
- `humanize_timing(notes, bpm, jitter_ms_by_instrument=None, rng=None)` — Gaussian per-instrument
  jitter (kick/crash tight, snare/hats looser) plus systematic push/lay-back (`SYSTEMATIC_OFFSET_MS`:
  hats ~4ms early, snare ~8ms late for a laid-back feel — cap at `LAID_BACK_SNARE_MAX_MS`=17.4ms).
- `apply_velocity_dynamics(notes, dynamic_level="mf", accent_map=None, rng=None)` — per-instrument
  velocity ranges shifted by dynamic level; `accent_map` keys by note index or `start` time to add +15.
- `add_ghost_notes(notes, bpm, density=0.4, velocity_range=(20, 45), rng=None, snare_pitch=SNARE)` —
  fills 16th-note slots between existing snare hits.
- `apply_flam(notes, target_pitch, flam_offset_ms=(10, 30), flam_velocity_ratio=0.6, rng=None)` —
  turns matching hits into grace-note + main-hit pairs.

## Call order

`humanize_drum_part` runs swing → ghost notes → velocity dynamics → timing jitter, in that
order — ghost notes need the swung grid to place into, velocity needs the final note set
(including ghosts) before dynamics are applied, and timing jitter runs last.
