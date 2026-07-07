# Motown (James Jamerson, Benny Benjamin, the Funk Brothers, ~1959-1972)

Groove reference for `midi_builder/humanize/bass.py`, `drums.py`; see
`research/grooves/funk_soul/README.md`.

## Feel

**James Jamerson** is extremely well documented, primarily via Allan Slutsky's book/
documentary *Standing in the Shadows of Motown* (1989/2002), which analyzed his playing in
detail. Real, sourced characteristics: heavy chromatic runs, syncopation, ghost notes,
inversions, use of open strings, "melodic lines that were nonetheless locked to the drum
groove." Equipment specifics are also well documented and worth noting as they affect
articulation: a 1962 Fender Precision Bass nicknamed "The Funk Machine," La Bella flatwound
strings (.052-.110, rarely changed), volume and tone maxed, played with a single finger
("The Hook"). A direct 1983 *Musician* magazine quote: he worked from chord sheets but "start
doing what I felt," building lines around the lyric/melody rather than strictly the chart.
No documented measured rhythmic-analysis data (specific note-onset timing offsets) was found
for his "plays around the beat" characterization — that remains qualitative description
("syncopation," "dizzying syncopations," "locked to the groove"), not a quantified fact.

**Benny Benjamin** (drummer) — described (Wikipedia) as big-band/jazz-trained from the 1940s,
with a "dynamic style," credited as originator of the Motown drumbeat, known for tom-tom
fills and snare "slap." Producers, including Berry Gordy, reportedly insisted on the
Benjamin/Jamerson pairing specifically for sessions. No source found detailing exactly how
his pattern rhythmically interlocked with Jamerson's bass beyond this pairing anecdote — a
more specific technical claim here would need to be Reasonable synthesis, not Sourced.

**The Funk Brothers** — Motown's house band. **Correction**: they were not confirmed to have
a *group* Rock & Roll Hall of Fame induction (individual members — Jamerson 2000, Benjamin
2003 — were inducted separately); they did receive a Grammy Lifetime Achievement Award
(2004). Don't state a group RRHOF induction as fact. Their fixed-vs-free role structure is
documented: drums/guitar/piano/percussion held fairly fixed rhythmic roles while the bass had
more freedom, syncopating against the rest of the band.

**"The Motown Sound" as a term** — unlike some informal genre labels flagged elsewhere in
this project (e.g. "classic country," "arena rock"), this one is real and well-defined: Jon
Landau's 1971 *Rolling Stone* piece characterized it via simple structures with sophisticated
melodies, a four-beat drum pattern, horn/string arrangements, gospel call-and-response, a
"KISS principle," and Motown's famous Friday quality-control meetings.

**Tempo** — a genuine rarity in this project's research: a real peer-reviewed academic paper
exists. London, Freeman, et al., "Motown, Disco, and Drumming: An Exploration of the
Relationship Between Beat Salience, Melodic Structure, and Perceived Tempo," *Music
Perception* 37/1 (2019), used Motown-style stimuli at 105/115/125 BPM to study a "tempo
anchoring effect." **Important caveat**: this paper studies tempo *perception*, not a survey
of actual song tempos across the Motown catalog — don't overstate it as "Motown songs are
typically 105-125 BPM," that's not what the study measured.

## MIDI guidance

| Parameter | Guidance | Confidence |
|---|---|---|
| Subdivision | Straight 16th-adjacent grid, per the batch-level finding (though Motown's "four-beat drum pattern" per Landau is its own documented character, not identical to JB's syncopation-forward feel) | Sourced |
| Bass | Melodic, chromatic, syncopated, moving independently of/around the beat — the single most distinctive element of this style | Sourced (Slutsky's analysis) |
| Bass equipment/articulation | Flatwound strings + single-finger technique produces a specific attack/tone worth noting if program-selecting a GM bass patch | Sourced |
| Drums | Fixed, supportive role relative to the more independent bass — a documented ensemble-role structure | Sourced |
| Tempo | 105-125 BPM figures exist in a real academic paper, but describe perceived-tempo anchoring, not catalog-wide song tempo — cite carefully, don't overstate | Sourced (with important caveat) |

## Applying this in code

Jamerson's style is the strongest case in this whole project (so far) for treating bass as
the *lead* melodic voice rather than a supportive part — composition-time note choice
(chromatic passing tones, syncopated placement) matters more here than any
`humanize_bass_part` timing parameter. `apply_slide_or_hammer` and `add_ghost_notes` in
`bass.py` are both directly relevant given the documented ghost-note and legato-transition
character of his playing.

## Sources

- [Rock & Roll Hall of Fame — James Jamerson](https://rockhall.com/inductees/james-jamerson/)
- [James Jamerson — Wikipedia](https://en.wikipedia.org/wiki/James_Jamerson) (citing Allan Slutsky, *Standing in the Shadows of Motown*, 1989)
- [Benny Benjamin — Wikipedia](https://en.wikipedia.org/wiki/Benny_Benjamin)
- [The Funk Brothers — Wikipedia](https://en.wikipedia.org/wiki/The_Funk_Brothers)
- [Motown (the sound) — Wikipedia](https://en.wikipedia.org/wiki/Motown), citing Jon Landau, *Rolling Stone*, 1971
- London, J., Freeman, C., et al., "Motown, Disco, and Drumming: An Exploration of the Relationship Between Beat Salience, Melodic Structure, and Perceived Tempo," *Music Perception* 37/1 (2019) — [UC Press](https://online.ucpress.edu/mp/article/37/1/26/62818) / [PDF](https://cdn.carleton.edu/uploads/sites/721/2021/12/London-et-al-2019-MP-MDD.pdf)
