# Chicago Blues

Urban, amplified, ensemble-driven blues — the electrified evolution of Delta blues via the
Great Migration. Groove reference for `midi_builder/humanize/drums.py`, `bass.py`, and
`guitar.py` together (this is a full-band style); see `research/grooves/README.md`.

## Feel

Britannica states Chicago blues "developed... based on earlier blues idioms, such as Delta
blues, but performed in an urban style," with the Delta's acoustic guitar/harmonica
"augmented with electric guitar, amplified bass guitar, drums, piano... and sometimes
saxophone." Wikipedia (citing scholarly sources) frames this through the Great Migration:
Muddy Waters, Howlin' Wolf, Willie Dixon, and Jimmy Reed were all Mississippi-born and
relocated to Chicago. Muddy Waters' 1943 move and shift to amplified electric guitar is
well documented (Britannica), and his classic backing band — Otis Spann (piano), Jimmy
Rogers (guitar), Little Walter (harmonica) — is described as a tightly integrated unit, a
real contrast to Delta blues' solo/small-format tradition. Little Walter's amplified
harmonica innovation (2008 Rock & Roll Hall of Fame inductee, the first harmonica player
inducted) reinforces the "amplified ensemble" character of the style.

**What's directly sourced:** the urban/electrified/ensemble character itself, and the
tighter, more integrated backing band compared to Delta blues.

**What's reasonable synthesis, not directly stated by any one source:** that Chicago blues
sits at a specific "moderate" tightness — looser than nothing, tighter than Delta, but not
necessarily as hard-driving as the SRV-style Texas shuffle. No source makes this three-way
comparison explicitly; it's inferred from each style's documented character individually.

## MIDI guidance

| Parameter | Guidance | Confidence |
|---|---|---|
| Tempo | Stable — minimal drift, unlike Delta/Hopkins' rubato | Reasonable synthesis (contrast with the rural solo-blues docs above) |
| Form | Usually strict 12-bar | Reasonable synthesis |
| Rhythm section | Tighter/more disciplined than Delta — "the heavy rhythm section of drums and bass" is a real documented feature | Sourced (Wikipedia/Britannica instrumentation) |
| Swing ratio ("60-67%") | Numerically consistent with the general shuffle-swing range (see README), but not specifically documented for Chicago blues as distinct from other shuffle styles | **Unsourced as a Chicago-specific figure** — present as general shuffle background, not a genre-specific citation |
| Per-instrument ms offsets | No academic or documented source ties specific numbers to Chicago blues specifically | **Unsourced heuristic** |

## Applying this in code

This is the closest style in this collection to what `midi_builder/humanize/drums.py` and
`bass.py` already assume by default (tight rhythm section, moderate swing) — a Chicago blues
part is a reasonable case for using the humanize modules close to their default parameters,
in contrast to the rural solo styles above (which need composition-level rubato) or the
SRV/Texas shuffle (which needs the specific four-on-the-floor pattern documented in
`texas_shuffle.md`).

## Sources

- [Chicago blues — Britannica](https://www.britannica.com/art/Chicago-blues)
- [Chicago blues — Wikipedia](https://en.wikipedia.org/wiki/Chicago_blues)
- [Muddy Waters — Britannica](https://www.britannica.com/biography/Muddy-Waters)
- [Little Walter — Wikipedia](https://en.wikipedia.org/wiki/Little_Walter)
- [64 Parishes — Little Walter](https://64parishes.org/entry/little-walter)
- [The Ethan Hein Blog — swing-ratio range for groove-based American music](https://www.ethanhein.com/wp/2023/i-made-a-new-track-for-teaching-swing/)
