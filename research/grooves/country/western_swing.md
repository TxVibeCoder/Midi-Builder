# Western Swing

Jazz-informed country dance-band music — more jazz DNA than any other style in this
collection. Groove reference for `midi_builder/humanize/drums.py`, `bass.py`, `guitar.py`;
see `research/grooves/country/README.md`.

## Feel

The Country Music Hall of Fame's Bob Wills bio states, almost verbatim: western swing
"synthesized ragtime, traditional fiddle tunes, New Orleans jazz, blues, Mexican songs, and
big band swing" into dance music. PBS's western swing page corroborates: it "combined swing
band jazz, Mexican songs, blues, and traditional fiddling." Instrumentation is well
documented against the Bob Wills and His Texas Playboys lineup: fiddles, steel guitar (Leon
McAuliffe), electric/acoustic guitar, upright bass, piano, and on the larger band horns/
saxes/trumpets/trombones, with hot improvised (jazz-derived) solos.

## MIDI guidance

| Parameter | Guidance | Confidence |
|---|---|---|
| Instrumentation | Full dance band — fiddle, steel, guitar, bass, piano, optionally horns | Sourced |
| Solos | Hot, improvised, jazz-derived — passing chords and chromatic movement, not just I-IV-V | Sourced (jazz synthesis framing) |
| Swing feel | Lighter/less triplet-heavy than straight jazz swing — closer to a subtle long-short pairing than a strict 2:1 ratio | Sourced (qualitative — Open Music Theory, Western Flyers analysis of "New San Antonio Rose") |
| Swing ratio ("58-64%") | **Unsourced heuristic as a specific number** — the qualitative "lighter than straight swing" direction is real, the percentage is not | Use the qualitative guidance, not the number |

## Applying this in code

Chord vocabulary matters more here than in most other country styles — a western swing part
built only from plain I-IV-V triads will read as generic country-with-swing-drums. Add
secondary dominants, passing diminished chords, 6ths/9ths, and chromatic walkups to the
progression itself (a composition-time decision, not a humanize parameter).

## Sources

- [Country Music Hall of Fame — Bob Wills](https://www.countrymusichalloffame.org/hall-of-fame/bob-wills)
- [PBS Ken Burns Country Music — "Western Swing"](https://www.pbs.org/kenburns/country-music/western-swing-branches-of-country-music)
- Open Music Theory (general swing-ratio range documentation)
- Western Flyers blog, analysis of "New San Antonio Rose" swing feel
