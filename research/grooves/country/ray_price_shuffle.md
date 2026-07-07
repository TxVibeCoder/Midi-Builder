# Ray Price Shuffle (Country)

The same "Ray Price Beat" origin already documented for blues in
[`research/grooves/texas_shuffle.md`](../texas_shuffle.md) (Ray Price's 1956 "Crazy Arms,"
four-on-the-floor kick, walking bass) — this doc adds the country-specific framing and
sourcing. See `research/grooves/country/README.md`.

## Feel

PBS's Ken Burns *Country Music* Texas Shuffle page confirms and extends the origin story:
"Crazy Arms" (1956) "featured a prominent walking bass line in 4/4 time, perfect for
dancing the Texas two-step, and it kept the fiddle and steel guitar front and center" —
explicitly framed as Price's country response to the rise of rock and roll. Musician Mel
Tillis is quoted describing the effect: "a beat that makes a slow song feel fast." Eddie
Stubbs is cited on the shuffle's cultural importance — it helped keep fiddle relevant in
country music at a time other styles were sidelining it.

**Key distinction from a blues shuffle:** a country Ray Price shuffle emphasizes walking
bass, dance motion, and clean steel/fiddle responses, rather than blues shuffle's grittier
guitar-riff-and-backbeat character. Same underlying rhythmic skeleton (four-on-the-floor
kick, walking bass, triplet-adjacent swing), different instrumental voice on top (fiddle and
steel lead, not blues guitar).

## Basic pattern

```
Beat:     1   &   2   &   3   &   4   &
Bass:     R       3       5       6/b7
Snare:            (2)             (4)
Guitar:   chick   chick   chick   chick
```

Walking bass moves through chord tones each beat (root-3rd-5th-6th/b7 vocabulary, same as
the generic blues-shuffle bass vocabulary documented in `texas_shuffle.md`), swung eighths,
with fiddle/steel filling the space the vocal leaves.

## MIDI guidance

| Parameter | Guidance | Confidence |
|---|---|---|
| Kick | Four-on-the-floor, same as the blues Texas shuffle | Sourced (same Ray Price origin as `texas_shuffle.md`) |
| Bass | Walking quarter/eighth pattern, R-3-5-6/b7 | Sourced (PBS: "prominent walking bass line") |
| Fiddle/steel | Front and center, not buried — a defining feature, not an embellishment | Sourced |
| Swing ratio ("62-67%") | **Unsourced heuristic** — no source ties a specific percentage to this style specifically (unlike the blues Texas shuffle, which has real academic backing via Friberg & Sundström for its ~66.7% figure at a specific tempo) | Flag clearly if used — don't imply the same rigor as the blues doc's number |

## Applying this in code

Reuse the drum pattern logic from `texas_shuffle.md` (four-on-the-floor kick, triplet
hi-hat/ghost-snare structure) and the bass R-5-b7 vocabulary — the country version's
distinguishing feature is arrangement (fiddle/steel lead voice, cleaner guitar chick rather
than blues rakes/riffs), not a different rhythmic skeleton. No dedicated fiddle/steel
humanize module exists yet in this project — apply general musicality (phrase-led timing,
avoid mechanical repetition) until one is built.

## Sources

- [PBS Ken Burns Country Music — "Texas Shuffle"](https://www.pbs.org/kenburns/country-music/texas-shuffle-branches-of-country-music)
- [`research/grooves/texas_shuffle.md`](../texas_shuffle.md) — the blues-side origin doc, same Ray Price source material
