# Albert Collins

Icy attack, space, and stop-time punctuation — a distinct Texas blues style, not a generic
shuffle-boogie player. Groove reference primarily for `midi_builder/humanize/guitar.py`; see
`research/grooves/README.md`.

**Correction to a common mistake:** Collins was inducted into the Blues Foundation Hall of
Fame, **not** the Rock and Roll Hall of Fame — don't cite a rockhall.com bio for him (there
isn't one). Use the Texas State Historical Association's handbook entry instead.

## Feel

Collins played a 1966 natural-ash Telecaster (later the basis for a 1990 Fender Custom
Artist signature model), earning the nickname "Master of the Telecaster" (Guitar World). He
used an open F-minor tuning (low to high: F-C-F-Ab-C-F), taught to him by his cousin Willow
Young, with a capo moved to different frets (commonly 5th, 7th, or 9th) to set the key —
confirmed by Wikipedia and a dedicated alternate-tunings archive. His "Ice Man" nickname ties
to song/album titles ("The Freeze," "Frosty," "Ice Pickin'," "Don't Lose Your Cool").

Multiple independent sources describe his technique consistently: percussive
fingerpicking (thumb + index finger, no pick), sharp/angular staccato phrasing, deliberate
use of silence as a structural element rather than filler, and a treble-forward EQ (bass
often rolled to zero) that produces sudden loud/bright accents against pulled-back quiet
passages. Guitar-lesson sources also describe stop-time arrangements around his phrase
endings and band hits.

## MIDI guidance

| Parameter | Guidance | Confidence |
|---|---|---|
| Groove | Tight shuffle or jump-blues pocket underneath his phrasing | Reasonable synthesis |
| Guitar articulation | Staccato, short note lengths, distinct start/end per note (no bleed/sustain) | Sourced (percussive fingerpicking, no-sustain attack) |
| Dynamics | Large, sudden loud/quiet contrast; silence is deliberate, not a gap to fill | Sourced |
| Band arrangement | Stop-time (band holds/rests while guitar punctuates) works well | Sourced (qualitative, guitar-lesson commentary) |
| Note duration ("35-70% of written value") | No source gives a percentage figure for his articulation | **Unsourced heuristic** — real and citable is the *qualitative* short/percussive/no-sustain character; the specific percentage is an invented number |

The scale-length effect from his high capo position (shorter vibrating string length →
faster natural decay, more percussive attack against the fretboard) is a real, physically
grounded reason his notes decay quickly — useful context if picking a duration-shortening
parameter, even though no source quantifies it.

## Applying this in code

The MIDI trick that matters most here isn't a timing parameter at all — it's *not* filling
every gap. If composing an Albert Collins-style part, deliberately under-populate the note
list (real rests, not just short note durations) before humanizing, and lean hard on
`guitar.py`'s velocity range to create the sudden loud/quiet contrast described above.

## Sources

- [Albert Collins — Wikipedia](https://en.wikipedia.org/wiki/Albert_Collins)
- [Texas State Historical Association — Collins, Albert](https://www.tshaonline.org/handbook/entries/collins-albert)
- [Guitar World — "Albert Collins: Master of the Telecaster"](https://www.guitarworld.com/features/albert-collins-master-of-the-telecaster)
- [Guitar World — "The Ice Man: A Tribute to Albert Collins"](https://www.guitarworld.com/lessons/ice-man-tribute-blues-great-albert-collins)
- [Rāga Junglism — Albert Collins tunings](https://ragajunglism.org/tunings/menu/albert-collins/)
- [Happy Bluesman — How Albert Collins Sounds](https://happybluesman.com/how-sound-albert-collins/)
- [Know Your Instrument — Albert Collins, Iceman of Blues Guitar](https://www.knowyourinstrument.com/albert-collins-iceman-blues-guitar/)
- [Guitar Chalk — Albert Collins Amp Settings](https://www.guitarchalk.com/albert-collins-amp-settings/)
