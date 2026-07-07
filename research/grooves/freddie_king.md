# Freddie King

Bridges Texas and Chicago blues, with a distinctly funkier/rock-oriented later era. Groove
reference for `midi_builder/humanize/drums.py`, `bass.py`, and `guitar.py`; see
`research/grooves/README.md`.

## Feel

Freddie King was born in Gilmer, Texas (1934); his family relocated to Chicago's South Side
in 1950, where he absorbed Chicago blues alongside his Texas roots (Wikipedia, corroborated
by NPR's Rock Hall induction coverage). "Texas Cannonball" is a real, widely-used nickname —
also the title of his 1972 Shelter Records album — confirmed by his 2012 Rock and Roll Hall
of Fame induction (performance category, inducted by ZZ Top's Billy Gibbons and Dusty Hill).

Two clearly distinct eras are well documented: his **Federal Records** period (1960-62)
produced the instrumental shuffles "Hide Away" and "San-Ho-Zay" — closer to the tighter
Chicago-shuffle tradition. His **Shelter Records** period (from 1969, with Leon Russell and
Denny Cordell), including *Getting Ready* (1971) and *Texas Cannonball* (1972), is
consistently described as blending blues with funk and rock — a real stylistic shift, not
just a label change.

**Important caution:** an earlier draft of this doc (based on unverified ChatGPT synthesis)
attributed a "58-66% swing ratio" to Freddie King specifically. That number could not be
verified anywhere — the only concrete "58-60%" swing figure found in searching was for Miles
Davis's *unrelated* tune "Freddie Freeloader" (same first name, different artist), which is
almost certainly where the fabricated claim originated. This is a useful cautionary example
of how AI-synthesized "facts" can silently mix up two things sharing a coincidental name —
verify anything that specific before trusting it.

## MIDI guidance

| Parameter | Guidance | Confidence |
|---|---|---|
| Era split | Federal-era material = tighter Chicago-shuffle feel; Shelter-era = funkier/rock-adjacent, may suit straight 16ths over triplet shuffle | Sourced |
| Bass | More driving/riff-based than Delta or Hopkins-style playing | Reasonable synthesis from the Chicago/electrified lineage |
| Drums | Strong backbeat; funkier on later material | Reasonable synthesis |
| Swing ratio | No King-specific figure exists — use the general shuffle range (see README) for Federal-era material, or consider straight/16th-note feel for Shelter-era funk material | **Do not attribute a specific percentage to Freddie King** — see caution above |

## Applying this in code

Pick an era before picking a groove: Federal-era King is closer to `chicago_blues.md`'s
guidance (tight shuffle, ensemble-driven); Shelter-era King leans toward straight 16th-note
funk humanization rather than a triplet-shuffle feel at all.

## Sources

- [Freddie King — Rock & Roll Hall of Fame](https://rockhall.com/inductees/freddie-king/)
- [Freddie King — Wikipedia](https://en.wikipedia.org/wiki/Freddie_King)
- [NPR — "Freddie King, Rock Hall Inductee"](https://www.npr.org/2012/04/12/150496715/freddie-king-rock-hall-inductee-patriarch-of-blues-rock)
- [Blues Chronicles — "Freddie King: Texas Cannonball"](https://blueschronicles.com/freddie-king-texas-cannonball-blues-legacy/)
