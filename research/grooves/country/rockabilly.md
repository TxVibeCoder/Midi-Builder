# Rockabilly

Sun Records-era country plus early rock-and-roll spark. Groove reference for
`midi_builder/humanize/drums.py`, `bass.py`, `guitar.py`; see
`research/grooves/country/README.md`.

## Feel

PBS's Ken Burns *Country Music* rockabilly page confirms it as "a precursor of rock and
roll" with practitioners "from Jerry Lee Lewis to Carl Perkins, Conway Twitty to Wanda
Jackson" (the page discusses Elvis and Johnny Cash elsewhere, just not in that specific
named sentence — cite the direct quote, not a broader paraphrase). Slapped upright bass,
lean trio instrumentation, and tape slapback echo are all well documented as core to the
Sun Records sound.

**Correction on Johnny Cash's "Tennessee Two" specifically:** Marshall Grant played a
*steady walking bass line* (not simple hits confined to beats 1 and 3), and Luther Perkins
created the percussive "chick" by palm-muting the bass strings — described as an evolving
eighth-note pattern, not strictly offbeats-only. Most importantly: the original **Tennessee
Two had no drummer at all** — drums were added later, at which point the group became the
Tennessee Three. Don't assert a snare-on-2-and-4 pattern for the earliest, most iconic
recordings; that came after the "Two" became the "Three."

## MIDI guidance

| Parameter | Guidance | Confidence |
|---|---|---|
| Bass | Slapped upright, percussive attack, walking pattern (not just 1-and-3 hits) | Sourced, corrected from an earlier oversimplified draft |
| Guitar | Palm-muted "chick" rhythm, tape slapback echo character | Sourced |
| Drums | Genuinely absent on the earliest recordings — don't assume a kit is present by default | Sourced (Tennessee Two had no drummer) |
| Overall | Minimal, lean, energetic | Sourced |

## Applying this in code

If modeling classic early Cash/Sun Records specifically, seriously consider omitting drums
entirely (matching the documented lineup) rather than adding a generic backbeat — the
slapped bass and muted-guitar chick carry the rhythmic drive on their own.

## Sources

- [PBS Ken Burns Country Music — "Rockabilly"](https://www.pbs.org/kenburns/country-music/rockabilly-branches-of-country-music)
- [Country Music Hall of Fame — Marshall Grant oral history](https://www.countrymusichalloffame.org/about/collections/oral-history/marshall-grant)
- [Luther Perkins — Wikipedia](https://en.wikipedia.org/wiki/Luther_Perkins)
- [The Tennessee Three — Wikipedia](https://en.wikipedia.org/wiki/The_Tennessee_Three)
