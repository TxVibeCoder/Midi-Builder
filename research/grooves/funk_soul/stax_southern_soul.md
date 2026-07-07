# Stax / Southern Soul (Al Jackson Jr., Booker T & the M.G.'s, ~1962-1975)

Groove reference for `midi_builder/humanize/drums.py`, `bass.py`; see
`research/grooves/funk_soul/README.md`. The natural contrast case within this batch against
`motown.md` — both are house-band-driven soul, but documented as rhythmically distinct.

## Feel

**Al Jackson Jr.** is exceptionally well sourced, including real first-person testimony. Sam
Moore (of Sam & Dave, who worked directly with Jackson) is quoted at length: "a human
metronome," "tight, spare, relentless," "when you play less, you can lock in more
effectively" — and a vivid contrast: "You can listen to Buddy Rich blow at full blast for
twenty minutes, but Al got the same effect with one snare hit." Stax engineer Terry Manning,
quoted in DRUM! Magazine: "He had better time than anyone; we called him the Human
Metronome." Duck Dunn (the M.G.'s bassist), same source: "Al could go back and forth, from
2/4 to 4/4 in a bridge, to change it" — real evidence of rhythmic sophistication underneath
the "spare/restrained" reputation, not just simplicity. **Note**: a claim that Motown/Funk
Brothers drummers specifically praised Jackson could not be verified in this research pass —
don't use that specific framing.

**Stax vs. Motown sound — a real, sourced contrast**, not just assumption. The same DRUM!
Magazine piece explicitly contrasts Jackson's "straighter, more up-and-down" feel against
Motown's Benny Benjamin's "jazzier, more interactive style" — a direct, citable technical
comparison between the two styles this batch covers, genuinely useful for distinguishing
`motown.md` from this doc. More broadly, Stax is documented as grittier and more
horn-driven, Motown as more polished/pop-oriented — though this broader framing draws on
lower-tier secondary sources and should be presented as general consensus, not a single
authoritative citation.

**Booker T & the M.G.'s** — Stax's house band, confirmed (Rock & Roll Hall of Fame,
Stax Records' own site) backing Otis Redding, Sam & Dave, Carla Thomas, the Staple Singers,
Aretha Franklin, and others, plus their own instrumental hits including "Green Onions."

**Duck Dunn vs. James Jamerson** — a real, explicit pairing exists in bass-journalism
sources (Know Your Bass Player, No Treble): "Duck was to Memphis soul what Jamerson was to
Motown," framing Dunn as repetitive, hook-based, and economical versus Jamerson's
improvisatory, harmonically complex, chromatic style. Music-journalism tier, not academic,
but a clean, citable, direct comparison.

**A specific documented arrangement detail**: on "Green Onions," Jackson's hi-hat plays an
angular, unswung pulse against the band's swung feel (DRUM! Magazine) — a real, specific,
sourced cross-rhythm detail worth noting as a concrete example of "spare drumming, real
rhythmic sophistication" rather than just restraint.

## MIDI guidance

| Parameter | Guidance | Confidence |
|---|---|---|
| Drums | Extremely tight, restrained, minimal fills — "less is more" as a real, quoted philosophy, not just an absence of technique | Sourced (Sam Moore, Terry Manning quotes) |
| Drums vs. Motown | Straighter/more "up-and-down" than Benny Benjamin's jazzier Motown style — a direct, sourced contrast | Sourced |
| Bass (Duck Dunn) | Economical, riff-based, repetitive/hook-driven — contrasts with Jamerson's busier melodic style | Sourced (music-journalism tier) |
| Cross-rhythm detail | Unswung hi-hat against a swung band feel is documented for "Green Onions" specifically — a real technique, not a genre-wide rule | Sourced (one specific song) |
| Tempo | Only crowd-sourced aggregator sites found (~136-137 BPM for "Green Onions") | Unsourced heuristic |

## Applying this in code

This is the batch's clearest case for *less* humanization density than James Brown or
P-Funk — the sourced "less is more"/"one snare hit" philosophy argues for sparse note data
at the composition stage (step 3 of `skills/build-midi/SKILL.md`) rather than dense
ghost-note-filled patterns run through generous `add_ghost_notes` density. `apply_swing(...,
swing_amount=0.0)` still applies at the grid level, but the "Green Onions" unswung-hi-hat-
against-swung-band detail is a reminder that different instruments in the same song can
legitimately sit at different points on a straight/swing spectrum simultaneously — worth
keeping in mind if this doc ever informs a real composition.

## Sources

- Sam Moore quotes on Al Jackson Jr. — [Robert Doerschuk, Substack: "Sam Moore Remembers Al Jackson Jr."](https://robertdoerschuk.substack.com/p/sam-moore-remembers-al-jackson-jr)
- [DRUM! Magazine — "Al Jackson Jr.: The Sound Of '60s Soul"](https://drummagazine.com/al-jackson-jr-the-sound-of-60s-soul/) (Terry Manning and Duck Dunn quotes, Motown contrast, "Green Onions" hi-hat detail)
- [Rock & Roll Hall of Fame — Booker T & the M.G.'s](https://rockhall.com/inductees/booker-t-and-mgs/)
- [Stax Records — Booker T & the M.G.'s](https://staxrecords.com/spotlight/booker-t-the-m-g-s/)
- [Memphis Music Hall of Fame — Al Jackson Jr.](https://memphismusichalloffame.com/inductee/aljacksonjr/)
- Duck Dunn / Jamerson comparison — [Know Your Bass Player](https://knowyourbassplayer.com/2015/01/15/2015-1-15-duck-dunn/), [No Treble](https://www.notreble.com/buzz/2014/04/25/bass-players-you-need-to-know-donald-duck-dunn/)
