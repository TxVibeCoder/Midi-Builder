# Modern Worship: Instrument Roles

Per-instrument arrangement guidance. See `README.md` in this directory for the dynamics-arc
and frequency-lane framework these roles fit into, and `research/grooves/README.md` for the
citation standard. Timing/velocity numbers below are **practitioner heuristics, not
independently sourced** — reasonable starting points, not researched facts (see this
directory's README for why that distinction matters less here than in the blues/country docs).

## Lead vocal / worship leader

Functions as the arrangement's conductor, not just the melody. Should stay simple and
intimate in verse 1 (avoid over-singing early), get clearer/less-ornamented into the final
chorus (the point is congregational singability, not vocal display), and become most
elastic/breath-like in tags and drops. If programming a guide vocal, favor phrase-based
timing variation (wide, ±20-60ms as a rough starting range) over fixed per-note jitter.

## Drums

Energy architecture more than rhythmic complexity — the Worship Leader Magazine three-level
framework (README.md) is the concrete version of this: no drums → light cymbal/hat → snare
added quietly → full groove with centered snare. Fills should function as *cues* (marking a
section change) rather than displays. Cymbal swells are essential for transitions into
choruses/bridges; toms are the standard bridge-build vocabulary; crashes mark arrivals.

Suggested timing (heuristic): kick ±2-5ms, snare +0 to +8ms, hats ±4-10ms, toms ±5-12ms —
tighter across the board than the blues/country docs, consistent with modern worship's
click/track-driven production norm.

## Bass

The "weight knob" — its main arrangement tool is *when it enters*, not what it plays. A
documented, sourced dynamic map: high-octave whole notes at low dynamics, high-octave with
roots/passing tones at medium, full low-octave locked with the kick at high dynamics
(Worship Leader Magazine, see README.md). Letting the bass enter low for the first time at
the emotional peak is one of the strongest tools in the format — don't spend it early.
Passing tones at phrase endings and slides into big arrivals are typical.

## Acoustic guitar

Rhythmic engine when there's no drummer, and a brightness/harmonic-familiarity layer when
there is one. Gets muddy fast if played as static block chords — needs real strum-direction
modeling: downstrokes stronger than upstrokes, upstrokes later and softer, a low-to-high
roll (heuristic: ~8-25ms) rather than a simultaneous strike, bass string slightly ahead of
the upper strings, and muted "chuck" strokes before rhythmic accents.

## Electric guitar (two distinct roles — don't let them duplicate)

**Rhythmic/delay guitar**: intro hooks, dotted-eighth or quarter-note delay motion, octave
lines, small 2-3-note chord fragments (not full voicings). If mocking up a delay pattern
without an actual delay effect, fake the repeats by stepping velocity down each repeat
(e.g. played note 100 → repeat 65 → repeat 42 → repeat 25), tempo-locked.

**Ambient/swell guitar**: volume swells, pad-like textures, high inversions, countermelodies.
Should enter late and leave early rather than playing constantly in the vocal's midrange —
timing precision matters much less here than volume-envelope shaping.

Running both roles as "big strummed chords with heavy delay" simultaneously is one of the
most common ways two guitars destroy arrangement clarity — keep the roles distinct.

## Piano

Primary harmonic/emotional instrument in a piano-led arrangement, but must simplify sharply
once a full band enters — PraiseCharts' own Worship Band Series guidance explicitly advises
this (see README.md), a real, sourced instruction, not just a general good idea. Left hand
should avoid fighting the bass (this is one of the most commonly cited full-band mud
sources); right hand carries broken chords, hooks, and inversions. Favor open voicings
(e.g. 1-5-1-2-3 rather than a closed root-position triad) over dense low-register chords.

## Pads / synths

The arrangement's glue, not a lead instrument — continuity between sections, not
moment-to-moment interest. The one clear, generalizable rule: **pads should be automated
(volume, filter, voicing), not humanized** — timing randomization barely matters for a
sustained pad the way it matters for a plucked/struck note. Keep register mid/high; avoid
muddy low thirds; smooth voice-leading between chords.

## Tracks / loops

Common and normalized in modern worship production (PraiseCharts' own catalog structure
confirms this — see README.md) — click, percussion loops, sub bass, synth pulses, risers,
impacts. Should add consistency/polish, not compete with the live band: a loop's sub-bass
fighting the bass player, or a busy synth pulse fighting the vocal, is a common failure mode
distinct from any individual instrument's own arrangement mistakes.

## Background vocals

Not decoration — a signal to the congregation about *when to join in*. Should be reserved
for lift moments (a key chorus phrase, the bridge build, the final chorus) rather than
present throughout; using BGVs on every section flattens their signaling value.

## Instruments with no dedicated humanize module yet in this project

Mandolin, banjo, dobro, fiddle, organ, and pedal steel all appear in the roots/gospel-leaning
variants of this style. No module exists for any of them in `midi_builder/humanize/` yet —
apply general musicality principles from this doc (phrase-led timing, avoid mechanical
repetition, respect the instrument's physical articulation) until a dedicated module is
built, per the pattern established in `skills/build-midi/SKILL.md` step 3 for uncovered
instruments.
