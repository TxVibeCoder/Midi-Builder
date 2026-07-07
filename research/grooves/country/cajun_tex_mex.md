# Cajun / Tex-Mex / Conjunto

Accordion-driven dance music with a distinct lineage from the blues/Nashville-rooted styles
elsewhere in this collection — Texas-Mexican conjunto's own German/Mexican polka heritage.
Groove reference primarily for arrangement (no dedicated accordion humanize module exists
yet in this project); see `research/grooves/country/README.md`.

## Feel

The Texas State Historical Association's handbook states, near-verbatim: Texas-Mexican
conjunto musicians "adopted the accordion — the main instrument in conjunto music — and the
polka from nineteenth-century German settlers in northern Mexico." The Country Music Hall of
Fame's Flaco Jiménez tribute confirms, verbatim: "Flaco Jiménez was a paragon of Tejano
conjunto music — exemplifying not only its sound, but its culture-blending spirit with his
richly melodic accordion playing." Both citations are strong and direct.

**Correction on swing feel:** an earlier draft characterized Cajun two-step as reliably
"straight/bouncy, not triplet-swung" as a clean genre distinguisher from blues shuffle. Real
sources note Cajun two-steps are **often played with genuine swing feel**, due to Western
swing's historical influence on the tradition — this varies by song and era and shouldn't be
asserted as a fixed rule.

## Common feels

- **Polka/two-step**: bass on strong beats, accordion/fiddle/guitar chopping the offbeats —
  the "oom-pah" pattern.
- **Waltz**: bass on beat 1, chords on 2 and 3 (see `country_waltz.md` for the 3/4-time
  treatment generally).
- **Cajun two-step**: more driving, fiddle/accordion-led, sometimes swung (see correction
  above — don't assume it's always straight).

## MIDI guidance

| Parameter | Guidance | Confidence |
|---|---|---|
| Instrumentation | Accordion + fiddle as lead voices, guitar on offbeat chops | Sourced |
| Bass | Strong root-fifth or root-chord motion on strong beats | Reasonable synthesis |
| Swing feel | Variable — don't assume always-straight; check the specific song/era | Sourced (correction) |
| Accordion articulation | Should "breathe" — bellows swells, phrase-shaped dynamics, not sustained pad-like notes | Reasonable synthesis of the instrument's physical nature (bellows-driven), not a specific citation |

## Applying this in code

No accordion/fiddle humanize module exists in this project yet. If programming this style,
prioritize phrase-shaped dynamics (crescendo/decrescendo within a bellows "breath") over
per-note timing jitter — the physical instrument doesn't sustain like a keyboard pad, and
treating it like one is the most common way to make it sound fake.

## Sources

- [Texas State Historical Association — Texas-Mexican Conjunto](https://www.tshaonline.org/handbook/entries/texas-mexican-conjunto)
- [Country Music Hall of Fame — Flaco Jiménez (1939-2025)](https://www.countrymusichalloffame.org/flaco-jimenez-1939-2025)
- [Cajun music — Wikipedia](https://en.wikipedia.org/wiki/Cajun_music)
- [64 Parishes — Cajun Music](https://64parishes.org/entry/cajun-music)
