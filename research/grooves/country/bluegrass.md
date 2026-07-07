# Bluegrass

Acoustic precision with real physical drive — not "loose country," a tight, hard-driving
string-band machine. Groove reference primarily for `midi_builder/humanize/guitar.py` and
`bass.py` (no dedicated mandolin/banjo module exists yet in this project); see
`research/grooves/country/README.md`.

## Feel

PBS's Ken Burns *Country Music* bluegrass page states, near-verbatim: "In the 1940s,
bandleader Bill Monroe began experimenting with string band music... that together created
bluegrass: a propulsive, hard-driving sound... that remains popular today." The rhythm-
section role division is well-documented pedagogy, not just genre lore: bass on beats 1 and
3 ("boom"), mandolin "chop" on 2 and 4 functioning as a snare-like backbeat, guitar driving
the "boom-chick" pattern — multiple bluegrass-pedagogy sources explicitly compare
mandolin-to-snare and bass-to-kick-drum roles. Banjo rolls providing forward eighth-note
subdivision is standard/well-established description, though less directly quoted in the
sources checked.

Tempo tends to push forward during solos, especially from high-skill players — real and
widely discussed in player forums/pedagogy, but never quantified.

## MIDI guidance

| Parameter | Guidance | Confidence |
|---|---|---|
| Bass | Beats 1 and 3, the "kick drum" of the ensemble | Sourced (pedagogy) |
| Mandolin chop | Beats 2 and 4, short/percussive, the "snare" of the ensemble | Sourced (pedagogy) |
| Guitar | Boom-chick, alternating bass notes into strummed chords | Reasonable synthesis |
| Banjo | Rolling eighth-note subdivision, mechanically consistent but dynamically alive | Reasonable synthesis |
| Tempo push into solos ("1-3 BPM") | Real tendency, but the specific BPM figure is **unsourced heuristic** | Keep the qualitative tendency, drop the number |
| Swing | Usually straight/minimal — this is a driving eighth-note feel, not a shuffle | Reasonable synthesis, consistent with "hard-driving" sourcing |

## Applying this in code

Bluegrass fails in MIDI most often when the banjo is too randomized — per the pedagogy
sourcing above, the roll pattern itself should stay mechanically steady (that's the "engine"
of the sound) while velocity/dynamics carry the human variation, not timing chaos.

## Sources

- [PBS Ken Burns Country Music — "Bluegrass"](https://www.pbs.org/kenburns/country-music/branches-of-country-music-bluegrass)
- [Chop chord — Wikipedia](https://en.wikipedia.org/wiki/Chop_chord)
- [Tunefox — Mandolin Chop 101](https://www.tunefox.com/lessons/chopping-101/overview-and-what-is-the-chop/)
- [Picker's Guide — Bluegrass 101: Drive, Harmony and Form](https://pickersguide.com/bluegrass-101/the-music/drive-harmony-and-form/)
