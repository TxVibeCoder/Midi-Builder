# British Invasion (Early Beatles / Rolling Stones, ~1963-1966)

Groove reference for `midi_builder/humanize/drums.py`, `bass.py`, `guitar.py`; see
`research/grooves/rock/README.md` for the "rock is straight-subdivision + backbeat, not
swing-ratio" framing this and the other rock docs share.

## Feel

The Beatles' own Rock & Roll Hall of Fame bio describes their sound as "a revolutionary
synthesis of '50s rock & roll, tight pop harmonies, a Motown-inspired groove, and a taste for
risk." Two drummers of this era are documented as having genuinely distinctive, non-generic
playing rather than a stock "British Invasion beat":

**Ringo Starr** — George Martin, quoted in secondary coverage (primary source/book
unconfirmed in this research pass, so treat the attribution as real but not yet
primary-verified): "he is a good solid rock drummer. Above all, he does have an individual
sound." His famous open-hi-hat "figure eight" pattern and left-handed-on-a-right-handed-kit
playing are described (music-journalism tier sources) as producing an "unusual swing" —
**note**: despite that word "swing" appearing in secondary sources, this doesn't contradict
the README's straight-subdivision framing; no source ties Ringo to a measurable swing ratio,
and "unusual" here describes a qualitative feel, not a quantified triplet-leaning pattern.

**Charlie Watts** — much more solidly sourced. Victor Coelho (Professor of Music, Boston
University; co-editor of the *Cambridge Companion to the Rolling Stones*), writing in The
Conversation, confirms real jazz influences by name (Jelly Roll Morton, Charlie Parker,
Thelonious Monk, Chico Hamilton) and quotes: "There was a modesty in his playing that came
from his jazz learning."

**What could NOT be verified**: a specific "Ringo plays behind the beat" claim (no primary
source uses that framing), and a specific "Watts plays hi-hat only on beats 2 and 4"
technical claim (not in the Coelho article or anywhere else found). Both should be treated
as unverified if used, not stated as fact.

**Paul McCartney's bass** — multiple music-journalism sources (not a primary interview
quote in this pass) describe a real shift from static root-note bass playing (typical of
earlier rock and roll) to melodic, octave-driven, countermelodic lines, especially from
*Rubber Soul* onward, with McCartney's own acknowledged influence being James Jamerson
(Motown — consistent with the RRHOF bio's "Motown-inspired groove" framing above).

## MIDI guidance

| Parameter | Guidance | Confidence |
|---|---|---|
| Subdivision | Straight 8ths, not swung — matches the genre-wide finding in `README.md` | Sourced (genre-level, via Open Music Theory) |
| Drums | Simpler, more "solid"/foundational than later rock's showier drumming — real per-drummer character (Ringo, Watts) rather than a generic pattern | Sourced (character), Reasonable synthesis (the simplicity framing) |
| Bass | Prefer melodic/moving lines over static roots, especially later in this era — a real documented shift, not universal from the start of the era | Reasonable synthesis |
| Tempo | No reliable genre-wide range found — treat any specific BPM figure as an unsourced heuristic (see `README.md`) | Unsourced heuristic if used |
| "Behind the beat" / "hi-hat on 2 and 4" specifics | Neither claim independently verified | **Do not present as fact** |

## Applying this in code

Use `drums.py`'s `apply_swing(notes, bpm, swing_amount=0.0)` — i.e. don't swing this at all,
per the genre-level finding. The interesting humanization work here is per-instrument
character rather than a groove template: a McCartney-style bass part should move (root +
passing/melodic tones) rather than sit still, which is a composition-time (note choice)
decision more than a `humanize_bass_part` parameter.

## Sources

- [Rock & Roll Hall of Fame — The Beatles](https://rockhall.com/inductees/beatles/)
- [Rock & Roll Hall of Fame — The Rolling Stones](https://rockhall.com/inductees/rolling-stones/)
- Victor Coelho, "How Rolling Stones drummer Charlie Watts infused one of the greatest rock 'n' roll bands with a little jazz" — [The Conversation](https://theconversation.com/how-rolling-stones-drummer-charlie-watts-infused-one-of-the-greatest-rock-n-roll-bands-with-a-little-jazz-166719)
- George Martin quote on Ringo Starr, as reported by [Cheat Sheet](https://www.cheatsheet.com) (secondary source — primary interview/book not independently confirmed)
