# 90s Alternative / Grunge (Nirvana, Soundgarden, ~1988-1996)

Groove reference for `midi_builder/humanize/drums.py`, `guitar.py`; see
`research/grooves/rock/README.md` for the shared "straight-subdivision + backbeat" framing —
though this doc's most useful finding is a real, sourced *exception* to straight subdivision
(Soundgarden's odd meters, below).

## Feel

**Loud-quiet-loud dynamics** are directly confirmed in Kurt Cobain's own words (1994 Rolling
Stone interview, via secondary coverage): "When I heard the Pixies for the first time, I
connected with that band so heavily... We used their sense of dynamics, being soft and quiet,
and then loud and hard." On "Smells Like Teen Spirit" specifically: "I was basically trying to
rip off the Pixies. I have to admit it." This is real, primary-source, directly on-point. The
broader "this is THE defining Nirvana/grunge technique" framing is well-supported secondary
journalism (Reasonable synthesis), not a single primary claim, but the Cobain quote itself is
about as solid as citations get in this collection.

**Soundgarden's odd time signatures** are exceptionally well documented — Modern Drummer and
DRUM! Magazine coverage of drummer Matt Cameron, cross-referenced with Drumeo interviews with
Cameron himself: "My Wave" (5/4↔4/4), "Outshined" (7/8), "The Day I Tried to Live" (7/8↔4/4),
"Spoonman" (7/4 intro, 7/4↔4/4 verses), "Fell on Black Days" (6/4), "Limo Wreck" (15/8). This
is genuinely Sourced, not folklore — a real, citable exception to the "rock is straight
subdivision" default this collection otherwise assumes. Cameron is described (Modern Drummer)
as having an "uncanny ability to make odd time feel like straight time." No comparable
sourcing was found for Dave Grohl (Nirvana) using unusual meters — his reputation is for power
and force, not metric complexity; treat any Grohl/odd-meter connection as unsupported.

**Drop D and lower alternate tunings** are real and documented (Wikipedia, Guitar World,
GuitarTunePro): Soundgarden (Kim Thayil), Melvins, and King's X used drop D extensively,
citing Black Sabbath/Led Zeppelin influence, with a real mechanical rationale — one-finger
power chords instead of standard tuning's two/three-finger shape, enabling faster, more
aggressive strumming. Nirvana/Alice in Chains use of other lowered tunings is mentioned in
weaker (tuning-guide-tier, not journalism/interview-grade) sources — lower confidence.

**Grunge vs. "alternative rock"** are genuinely distinct, confirmed categories, not
interchangeable labels — grunge is a Seattle-originated subgenre *within* the broader
alternative-rock umbrella (which also spans R.E.M., Sonic Youth, college rock, post-punk,
gothic rock). **Production reaction**: well-documented that Butch Vig's polished, radio-ready
production on *Nevermind* led Nirvana to deliberately hire Steve Albini for the rawer,
live-tracked *In Utero* as a direct reaction — a real, citable contrast (though Albini himself
pushed back on being pigeonholed as "the grunge sound guy," worth noting as a caveat).

## MIDI guidance

| Parameter | Guidance | Confidence |
|---|---|---|
| Subdivision | Straight by default, per the genre-level finding — EXCEPT | Sourced (genre-level) |
| Time signature | Soundgarden specifically uses real odd meters (5/4, 7/8, 7/4, 6/4, 15/8, sometimes shifting mid-song) — this is the one rock doc in this collection where meter itself, not swing, is the notable rhythmic parameter | Sourced |
| Dynamics | Deliberate loud/quiet contrast at the *section* level (verse quiet, chorus loud) is a real, primary-sourced compositional technique, not a performance-humanization one | Sourced |
| Guitar tuning | Drop D enables faster, more aggressive single-finger power-chord strumming — informs articulation/velocity choices, not timing | Sourced |
| Tempo | No reliable range found (aggregator-only, ~80-170 BPM claimed) — treat as unsourced heuristic | Unsourced heuristic |

## Applying this in code

For a Nirvana-style part: the loud-quiet-loud dynamic is a composition/arrangement decision
(step 3 of `skills/build-midi/SKILL.md` — which sections get full band vs. stripped-down
instrumentation), not a `humanize_*_part` parameter. For a Soundgarden-style part: the meter
itself needs to be composed correctly (odd time signatures affect how `beats * 60.0 / bpm`
maps to bar structure) before any humanization runs — this is the first doc in the whole
`research/grooves/` collection where getting the time signature right matters more than any
per-note humanization choice.

## Sources

- Kurt Cobain quote on the Pixies — [Far Out Magazine](https://faroutmagazine.co.uk/kurt-cobain-favourite-pixies-song/)
- [Rock & Roll Hall of Fame — Nirvana](https://rockhall.com/inductees/nirvana/)
- Matt Cameron / Soundgarden odd-meter coverage — [DRUM! Magazine](https://drummagazine.com/drum-december-2012-issue-release/), Modern Drummer (via secondary citation), Drumeo interviews
- [Drop D tuning — Wikipedia](https://en.wikipedia.org/wiki/Drop_D_tuning)
- Steve Albini / *In Utero* production reaction — Wikipedia (Steve Albini), Ultimate Guitar, Grunge.com
