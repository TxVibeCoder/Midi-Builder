# Country Waltz

3/4-time country ballads — a real, historically significant tradition, not an invented
category. Groove reference primarily for arrangement; see
`research/grooves/country/README.md`.

## Feel

"Tennessee Waltz" (Pee Wee King/Redd Stewart, written 1946; Patti Page's 1950 recording hit
#1 on both pop and country charts and is Tennessee's official state song) is a well-
documented country-waltz landmark, itself inspired by Bill Monroe's "Kentucky Waltz" (1946)
— confirming 3/4 waltz time as a real, named, recurring country tradition well before any
individual artist's specific catalog.

**Correction:** an earlier draft associated Ray Price and George Jones specifically with the
waltz subgenre. No source ties either artist to waltz-time by name — Price in particular is
shuffle-famous (see `ray_price_shuffle.md`), not waltz-famous. Use "country waltz ballads"
generally rather than naming those two artists for this specific form.

**On the rhythmic "sway":** the basic oom-pah-pah pattern (strong bass on beat 1, lighter
chords on 2-3) is standard, well-documented generic 3/4 waltz theory — not something written
about specifically for country music's version of it. One source (a drummer forum
discussion) notes a country-waltz variant sometimes differs from the traditional pattern
(bass on 1 *and* 2, snare accent on 3), which is a real documented variant, but the specific
claim of a deliberate rhythmic "lean" or delay on beats 2-3 is **not attested anywhere** —
treat it as a plausible implementation choice, not a documented fact.

## MIDI guidance

| Parameter | Guidance | Confidence |
|---|---|---|
| Basic pattern | Bass grounds beat 1, lighter chords on 2 and 3 | Sourced (generic waltz theory) |
| Country variant | Some country waltzes put bass on 1 *and* 2, snare accent on 3 — check which pattern fits the specific song rather than assuming one fixed form | Sourced (documented variant, not universal) |
| "Slight lean/delay" on beats 2-3 | **Unsourced heuristic** | Present as an implementation choice, not a fact, if used |
| Steel/fiddle | Long, behind-the-beat sighs and fills — consistent with steel's documented behavior across every other country doc in this collection | Reasonable synthesis |

## Applying this in code

The waltz feel comes primarily from the 3/4 meter and the bass/chord role split — this is a
composition-time (meter, chord rhythm) decision more than a humanization-parameter one.

## Sources

- [Tennessee Waltz — Wikipedia](https://en.wikipedia.org/wiki/Tennessee_Waltz)
- [Library of Congress National Recording Registry — "The Tennessee Waltz"](https://www.loc.gov/static/programs/national-recording-preservation-board/documents/The-Tennessee-Waltz_Dooley.pdf)
- [American Songwriter — "How the Tennessee Waltz Danced Into History"](https://americansongwriter.com/from-matchbox-to-masterpiece-how-the-tennessee-waltz-danced-into-history/)
