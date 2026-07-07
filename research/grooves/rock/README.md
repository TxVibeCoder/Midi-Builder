# Rock Groove Research

Four rock-subgenre docs, researched from scratch (no secondhand ChatGPT dump to verify this
time — each doc originates real citations directly). See `research/grooves/README.md` for
the citation standard (Sourced / Reasonable synthesis / Unsourced heuristic) this follows.

## The key structural finding: rock isn't swing-ratio-driven at all

Every prior batch in this collection (blues, country) is fundamentally about *swing ratio* —
how far off-beat subdivisions get pushed toward a triplet feel. Rock is a genuinely different
case, confirmed by real academic sources: Open Music Theory (Gotham et al., the widely-used
open textbook) explicitly treats the "basic rock beat" as straight-eighth/sixteenth-note
subdivision by *default*, with swing presented as a deviation belonging to jazz/shuffle/blues
territory, not something rock pedagogy frames as its baseline at all. The defining rhythmic
concept for rock instead is the **backbeat** — snare accent on beats 2 and 4 — confirmed via
Open Music Theory's "Drumbeats" chapter and Cairns, "Switching the Backbeat" (*Music Theory
Online* 28/1, 2022).

**Practical implication**: don't try to assign a swing percentage to any rock subgenre below.
What actually varies subgenre to subgenre is backbeat strength/consistency, subdivision
density (8th vs. 16th-note hi-hat/rhythm-guitar patterns), and palm-muting intensity — real,
sourced themes across drum- and guitar-pedagogy sources, but qualitative, not a numeric table.
Where a doc below needs a concrete `swing_amount` parameter for
`midi_builder/humanize/drums.py`'s `apply_swing`, the correct value is 0.0 (straight) as the
default for all four styles, not a genre-specific percentage.

## Tempo ranges: treat as folklore unless stated otherwise

Every subgenre search for BPM ranges turned up only crowd-sourced tempo-database sites
(SongBPM, GetSongBPM, BPM Database) — the same unverified-aggregator category already flagged
for swing-percentage tables in the top-level README. No dedicated academic or measured-tempo
study was found for any of the four styles below. Individual song BPMs from these databases
are fine to cite as illustrative examples ("commonly reported," not "measured"), but a
genre-wide range should never be presented as sourced fact.

## Docs in this directory

- `british_invasion.md` — early Beatles/Rolling Stones (~1963-1966); Ringo Starr and Charlie
  Watts' distinctive, non-generic playing styles
- `classic_arena_rock.md` — Led Zeppelin/John Bonham, Queen, Boston (~1968-1980); heavily
  layered production and a famously well-documented (but numerically unquantifiable) drummer
- `punk.md` — Ramones-era (~1974-1980); a genuine *contrast* case — fast/narrow/consistent is
  its own documented aesthetic, not "zero humanization"
- `90s_alt_grunge.md` — Nirvana/Soundgarden/Pearl Jam (~1988-1996); loud-quiet-loud dynamics,
  Soundgarden's exceptionally well-documented odd time signatures
