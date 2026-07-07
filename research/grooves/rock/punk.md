# Punk (Ramones-era, ~1974-1980)

A deliberate *contrast* case in this collection: every other groove doc documents where and
how to add humanization. Real research says punk's interesting finding may be closer to the
opposite. Groove reference for `midi_builder/humanize/drums.py`, `bass.py`, `guitar.py`; see
`research/grooves/rock/README.md` for the shared "straight-subdivision + backbeat" framing.

## Feel

The Ramones (Rock & Roll Hall of Fame, 2002, first-year eligibility) are the reference point.
Tommy Ramone (drummer, and effectively the band's original producer) described his own
approach directly in real, citable interviews: "eight notes across, with the 'one' on the
bass and the 'two' on the snare, fast and consistent," finding it "easier playing from the
wrists and fingers instead of the arms," and noting the sheer endurance demand of "play[ing]
at that tempo for an hour and fifteen minutes." Marky Ramone's later drumming is described
(journalism-tier, not primary-quote) as "blitzkrieg" style — fast, driving, minimal fills.

**The important nuance, worth stating plainly**: is "mechanical/robotic" actually the right
word? A real peer-reviewed source — D.M. Pearson, "Extreme Hardcore Punk and the Analytical
Challenges of Rhythm, Riffs, and Timbre in Punk Music" (*Music Theory Online* 25/1, 2019) —
argues standard BPM measurement itself breaks down at extreme punk tempos, and that raw speed
produces a *qualitative shift in feel*, not just a faster metronome. That's a genuine academic
source treating punk's speed as its own aesthetic category, not an absence of feel. **The
correct framing for this doc is "narrow, fast, consistent pocket is the aesthetic" — not
"punk needs zero humanization."**

The Ramones' 1976 debut album's famously minimal recording (Craig Leon, Plaza Sound Studios,
reportedly ~$6,400 over 7 days per music-journalism coverage) is a real, documented example of
deliberately raw/unpolished production as an aesthetic choice, framed by at least one source
as a direct reaction against "the bloated, self-indulgent foundations of arena rock" — a
useful, real contrast with `classic_arena_rock.md`'s Scholz/Boston meticulous-layering
approach in this same collection.

**No source found** connecting live tempo drift/inconsistency specifically to Ramones/punk
performances (there's general, non-punk-specific research on ensemble tempo drift in live
drumming, but nothing tying it to this genre specifically) — don't assert this as documented.

## MIDI guidance

| Parameter | Guidance | Confidence |
|---|---|---|
| Subdivision | Straight, fast, narrow — consistent with the genre-level finding, not swung | Sourced (genre-level) + Sourced (Tommy Ramone's own description) |
| Tempo | Aggregator sites (weak-tier) suggest Ramones ~170-180 BPM, Sex Pistols ~150 BPM, general range 150-180 BPM — plausible but **not independently verifiable**, treat as unsourced heuristic | Unsourced heuristic |
| Timing looseness | Should be narrower/tighter than any other doc in this collection — the "aesthetic is consistency," per Tommy Ramone's own words | Sourced (qualitative), no numeric figure |
| "Deliberately zero-feel/robotic" framing | **Contradicted by real academic source (Pearson 2019)** — don't use this framing | N/A |
| Production | Deliberately raw/minimal, not polished — a real, documented contrast to arena-rock layering | Sourced |

## Applying this in code

If any of this project's humanize modules are used for a punk-style part, the correct move is
a *narrower* jitter range than the module's default, not zero jitter — reflecting "narrow,
fast, consistent" rather than "no humanization at all." No specific narrower range is sourced
here; treat it as a deliberate, stated departure from default parameters rather than
inventing a new precise number. `apply_swing(notes, bpm, swing_amount=0.0)` still applies —
punk is straight, like the rest of this collection's rock docs.

## Sources

- [Rock & Roll Hall of Fame — Ramones](https://rockhall.com/inductees/ramones/)
- Tommy Ramone interview — [Perfect Sound Forever](https://www.furious.com/perfect/ramones.html)
- Tommy Ramone interview — [Tape Op #46](https://tapeop.com/interviews/46/tommy-ramone)
- D.M. Pearson, "Extreme Hardcore Punk and the Analytical Challenges of Rhythm, Riffs, and Timbre in Punk Music," *Music Theory Online* 25/1 (2019) — [mtosmt.org](https://mtosmt.org/issues/mto.19.25.1/mto.19.25.1.pearson.html)
- [Vintage King — "The Making of the Ramones' Ramones"](https://vintageking.com/blog/the-making-of-the-ramones-ramones/)
