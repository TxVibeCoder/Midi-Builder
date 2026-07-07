# Mississippi Delta Blues

Solo/small-format rural blues (Robert Johnson / Son House era and adjacent). Groove
reference for `midi_builder/humanize/guitar.py` (and loosely `bass.py` if a thumb-bass part
is programmed) — see `research/grooves/README.md` for how these docs relate to the
general-purpose humanize modules.

## Feel

PBS's Delta blues page states the style is identified by "bottleneck and slide guitar, a
rough and rhythmic intensity, and raw, passionate vocalizing," further characterized by
"uneven rhyming patterns, minimal melody, spoken rather than sung lyrics, and moaning
vocalizations" — and notes Delta artists "worked solo, accompanying themselves on guitar or
harmonica." This is corroborated by Britannica's Mississippi Delta blues entry (solo/small
format) and multiple guitar-pedagogy sources on elastic phrasing and rubato intros, where the
12-bar form itself gets "stretched or shortened for effect" rather than treated as a fixed
grid.

**Delta timing is narrative, not sloppy.** The singer/guitarist stretches the bar because the
phrase matters more than the metronome — closer to spoken-word cadence than a band locking a
groove.

## MIDI guidance

| Parameter | Guidance | Confidence |
|---|---|---|
| Tempo | Rubato — let it drift across phrases rather than holding a fixed BPM | Sourced (qualitative): elastic phrasing is well-documented; no source gives a specific BPM-drift range — treat any numeric drift (e.g. "±3-8 BPM") as an unsourced heuristic, not a fact |
| Bar length | Don't force every phrase into strict 4-bar/12-bar symmetry | Sourced (qualitative) |
| Swing | Loose, shuffle-adjacent (~50-67%, the general triplet-swing range) | 50%/66.7% are arithmetic facts (see README); no Delta-specific ratio is sourced |
| Slide guitar | A genre hallmark, not an occasional embellishment | Sourced — PBS, Stringjoy |
| Vocal/guitar relationship | Guitar responds to and fills space left by the vocal, rather than running a fixed independent part | Reasonable synthesis of solo-format + rubato sourcing |

Millisecond-precision offsets for thumb-bass vs. treble-note timing, chord-roll spread, etc.
are not attested anywhere in the sources checked — any such numbers are production
heuristics, not documented facts about how Delta blues is actually played. If programming a
Delta-style part, treat `midi_builder/humanize/guitar.py`'s existing roll/jitter ranges as a
starting point and lean toward the *loose* end of its parameters, informed by the qualitative
guidance above, rather than inventing new precise constants.

## Applying this in code

Compose a sparse, rubato-friendly note timeline by hand (varying phrase lengths, not a rigid
grid) before running it through `guitar.py`'s humanization — the genre character comes from
the composition-time phrasing choices, not from a different set of humanize parameters.

## Sources

- [PBS — The Blues, Blues Road Trip, Mississippi Delta](https://www.pbs.org/theblues/roadtrip/deltastyle.html)
- [Britannica — Mississippi Delta blues](https://www.britannica.com/art/Mississippi-Delta-blues)
- [Chicago blues — Wikipedia](https://en.wikipedia.org/wiki/Chicago_blues) (for the Delta→Chicago electrification contrast)
- [Blues Guitar Institute — Delta Blues](https://www.bluesguitarinstitute.com/delta-blues)
- [Open University / OpenLearn — Discovering Music: The Blues](https://www.open.edu/openlearn/history-the-arts/discovering-music-the-blues/content-section-13)
- [Stringjoy — Delta Blues Guitar](https://stringjoy.com/delta-blues-guitar/)
- [How Music Works — Straight and Swing Timing](https://www.howmusicworks.org/510/Meter-and-Rhythm/Straight-and-Swing-Timing) (general swing-ratio range, not Delta-specific)
