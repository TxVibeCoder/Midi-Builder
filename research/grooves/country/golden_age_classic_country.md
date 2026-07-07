# "Classic Country" / Golden Age of Country Music

**Terminology correction:** "classic country" is a radio-format marketing label (used for
1950s-1990s hits programming), not a defined music-history genre period. Historians use
**"Golden Age of country music"** (roughly mid-1940s to late 1970s) for the Hank Williams /
Kitty Wells / Patsy Cline / George Jones / Loretta Lynn era this doc is actually describing.
See `research/grooves/country/README.md`.

## Feel

There isn't a distinct rhythmic pattern unique to this era/label the way there is for honky
tonk or the Ray Price shuffle — "Golden Age" spans multiple overlapping styles (honky tonk,
Nashville Sound, early rockabilly-adjacent country) unified more by a production/arrangement
philosophy than a specific groove: **the song and vocal are the focus, the band frames
rather than drives.**

## MIDI guidance

| Parameter | Guidance | Confidence |
|---|---|---|
| Arrangement density | Sparse — avoid busy drum fills; a brush, light kick, simple bass, acoustic guitar, and steel can carry a whole track | Reasonable synthesis, consistent with the honky-tonk "spare sound" sourcing |
| Tempo | Stable, unless a ballad calls for a rubato intro | Reasonable synthesis |
| Rhythmic pattern | Defer to `honky_tonk.md` or `ray_price_shuffle.md` depending on the specific song's feel — this era doesn't have its own distinct groove | N/A — this doc is about arrangement philosophy, not rhythm |

## Applying this in code

Don't reach for this doc looking for a new humanize parameter — it's a reminder to
under-arrange, not a new timing pattern. Use `honky_tonk.md` or `ray_price_shuffle.md` for
the actual groove, and keep the note count low.

## Sources

- [Classic country — Wikipedia](https://en.wikipedia.org/wiki/Classic_country) (confirms the radio-format framing and the "Golden Age" historiographic alternative)
