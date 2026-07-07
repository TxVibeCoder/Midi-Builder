# Bakersfield Sound

Bright, electric, driving — a deliberate reaction against the Nashville Sound's polish.
Groove reference for `midi_builder/humanize/drums.py`, `bass.py`, `guitar.py`; see
`research/grooves/country/README.md`.

## Feel

Well documented as a direct reaction: Buck Owens is quoted describing the Nashville Sound as
"soft, easy, sweet recordings... a gallon of maple syrup," and the Country Music Hall of
Fame's own published book, *The Bakersfield Sound: Buck Owens, Merle Haggard, and California
Country*, backs the reaction narrative — electric instrumentation, honky-tonk influence,
rock-and-roll energy, and a more prominent backbeat than either honky tonk or the Nashville
Sound.

## MIDI guidance

| Parameter | Guidance | Confidence |
|---|---|---|
| Overall character | Electric, tight, backbeat-forward — a deliberate contrast with Nashville Sound smoothness | Sourced (Owens quote, CMHOF book) |
| Guitar | Bright Telecaster, short/articulate notes, strong pick attack | Reasonable synthesis of the "electric instrumentation, rock-and-roll energy" sourcing |
| Drums | Tighter and more present than honky tonk | Reasonable synthesis |
| Swing ratio ("54-60%") | **Unsourced heuristic** — traces to the same unverified MPC-step table flagged in the country README | Don't present as a citable fact |

## Applying this in code

Less lazy/loose than honky-tonk humanize settings, less polished/smooth than Nashville
Sound settings — shorter note lengths, less reverb, stronger attack. A useful midpoint
reference: pull `bakersfield.md` toward the tighter end of `honky_tonk.md`'s parameters.

## Sources

- [Bakersfield sound — Wikipedia](https://en.wikipedia.org/wiki/Bakersfield_sound)
- Country Music Hall of Fame Press, *The Bakersfield Sound: Buck Owens, Merle Haggard, and California Country*
