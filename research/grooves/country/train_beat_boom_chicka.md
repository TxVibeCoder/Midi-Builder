# Train Beat / Boom-Chicka (Drummed)

A driving, up-tempo country/country-gospel groove built around a full drum kit — distinct
from `rockabilly.md`'s *drummerless* Tennessee Two "boom-chicka-boom" (bass + palm-muted
guitar only, no kit at all). This doc covers the later, full-band "train beat" descendant:
kick/snare/hi-hat carrying the same driving feel once a drummer is added to the mix. Groove
reference for `midi_builder/humanize/drums.py`; see `research/grooves/country/README.md`.

## Status: user-validated, not documentary-researched

Every other doc in this directory traces claims to PBS/Hall-of-Fame sources per the
citation standard in `research/grooves/README.md`. This one doesn't fit that framework —
it wasn't built from written research at all. It comes from a real church-band volunteer
musician (a domain practitioner, not a secondary source) iteratively correcting a
generated MIDI drum pattern by ear across several listening passes until it matched what
he'd actually use for a "funky farm night" country gospel set. That's a *different*, and
for this narrow practical purpose arguably *stronger*, kind of evidence than a citation —
but it's a single practitioner's confirmed preference for a specific use case, not a
claim about the genre broadly. Treat the numbers below as solid for "a driving country
gospel train beat," not as a universal country-drumming fact.

## The pattern

Steady, straight (no swing), 4/4. All three voices lock into a very specific relationship:

```
        beat 1              beat 2              beat 3              beat 4
       1  e  &  a          2  e  &  a          3  e  &  a          4  e  &  a
HiHat: ·  .  .  .          ·  .  .  .          ·  .  .  .          ·  .  .  .
Snare: .  x  X  .          .  .  X  .          .  x  X  .          .  .  X  .
Kick:  o  .  .  .          o  .  .  .          o  .  .  .          o  .  .  .
```

- **Hi-hat (closed):** steady quarter notes, all four beats, never stops or varies —
  the constant backbone under everything else.
- **Kick:** every beat (quarter notes), not just 1 & 3 — this was the first thing
  corrected from an initial draft that only had kick on the strong beats.
- **Snare carries zero downbeat hits.** This was the second, more important correction:
  an initial draft put a snare hit together with the kick on beats 1 & 3 (a more generic
  "boom-chick" reading) and put the *loudest* accent on the earlier of two 16th-note
  "pop" hits. Both were wrong. The corrected version:
  - The **"&" of every beat is the strong accent** (vel ~122, the loudest hit in the
    whole pattern) — never the downbeat itself.
  - Beats **1 & 3 get an additional softer pickup on the "e"** just before that accent
    (vel ~108) — a "double pop" leading into the "&". Beats 2 & 4 get only the single
    "&" hit, no pickup.
  - So the felt shape is: kick alone on the downbeat, then a quiet pickup + loud accent
    landing just past the halfway point of beats 1 & 3, and just the loud accent (no
    pickup) on beats 2 & 4.

## Applying this in code

Don't build this with `midi_builder.humanize.drums.humanize_drum_part` — its composite
unconditionally calls `apply_velocity_dynamics` (which re-randomizes velocity per-pitch
from a range, destroying a deliberately hand-set accent hierarchy like this one) and
`add_ghost_notes` (which will fill the open space around the downbeat with unwanted
extra hits). For a hand-specified accent pattern like this, compose
`humanize_timing` directly on notes with the exact velocities already set — timing
jitter only, no velocity re-randomization, no ghost notes, no swing.

## Sources

None — see "Status" above. If this pattern is ever cross-checked against a real
documentary/historical source on the country-gospel "train beat" specifically, upgrade
this doc's status accordingly rather than leaving it marked user-validated forever.
