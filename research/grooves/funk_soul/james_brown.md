# James Brown (Clyde Stubblefield, Jabo Starks, ~1965-1972)

Groove reference for `midi_builder/humanize/drums.py`, `bass.py`; see
`research/grooves/funk_soul/README.md` for the "straight 16th grid + syncopation/ghost
notes, not swing ratio" framing shared across this batch.

## Feel

**"On the one"** — a documented shift toward emphasizing beat 1 as the strongest downbeat,
in contrast to the more backbeat-heavy (2-and-4-emphasized) feel of earlier soul/R&B.
Multiple independent music-journalism/history sources converge on this being introduced
starting with "Out of Sight" (1964) and cemented with "Papa's Got a Brand New Bag" and "I
Got You (I Feel Good)" (1965), with Brown verbally cueing the band "On the one!" — treat as
Sourced via journalistic/historical consensus rather than a single peer-reviewed citation,
since a first-person Brown quote wasn't located in this pass.

**"Funky Drummer" (1970), Clyde Stubblefield** — one of the most sampled drum breaks in
music history and genuinely well documented. Academic-adjacent analysis (The Conversation,
by academic authors) describes the break as a straight 16th-note hi-hat pattern with the
kick emphasizing the first two eighth-notes per bar, and a snare part blending syncopation,
ghost notes, and rimshots. Stubblefield himself, asked about his "ghost notes," said "I had
no idea what the ghost note was" — a real, direct quote worth including as a reminder that
technical vocabulary used to *describe* a feel doesn't necessarily match how the player
thought about it while playing.

**Jabo Starks**, the other key JB drummer, is documented (NPR, "The Original Funky Drummers
On Life With James Brown," 2015) in his own words contrasting himself with Stubblefield:
"We're two different drummers... Clyde plays the way that Clyde plays, which, nobody's gonna
play like Clyde. I play like I play... when he wanted to hear something different from
Clyde, he'd point to me." Starks came from a blues background versus Stubblefield's
soul/jazz roots; Stubblefield is reported to have called Starks "a groover."

**Bass** — Bootsy Collins (before P-Funk) and Bernard Odum both played in Brown's band.
Odum's shift from walking bass toward a syncopated, downbeat-emphasizing riff style is
documented in weaker-tier sources (general funk-bass explainer content, not a named
musicologist or primary interview) — treat as Reasonable synthesis, not hard-Sourced. No
direct interview confirms the specific mechanical claim that JB-era bass "locks tightly with
the kick" — real and highly plausible given everything else documented about this band's
tightness, but flag as Reasonable synthesis rather than a sourced technical fact.

## MIDI guidance

| Parameter | Guidance | Confidence |
|---|---|---|
| Subdivision | Straight 16th-note hi-hat grid, per the batch-level finding — no swing ratio | Sourced (genre-level, Danielsen 2006) |
| Kick | Emphasizes the downbeat ("on the one") more than earlier soul convention | Sourced (journalistic/historical consensus) |
| Snare | Blends syncopation, ghost notes, and rimshots on the "Funky Drummer" break specifically | Sourced |
| Bass/kick lock | Real and plausible but not independently sourced as a specific technical claim | Reasonable synthesis |
| Tempo | Only crowd-sourced aggregator sites found (~96-98 BPM for "Funky Drummer" specifically) | Unsourced heuristic |

## Applying this in code

Use `apply_swing(notes, bpm, swing_amount=0.0)` — straight 16th grid, per the batch finding.
`add_ghost_notes` is directly relevant here (unlike the rock docs) — this is a legitimately
ghost-note-centric style; `GHOST_NOTE_DEFAULT_DENSITY = 0.4` is a reasonable starting point,
no sourced number exists to refine it further (see the batch README's note on this gap).

## Sources

- Stubblefield "ghost note" quote and general characterization — [The Current: "Pride and pain: The story of the Funky Drummer"](https://www.thecurrent.org/feature/2020/02/11/pride-and-pain-the-story-of-the-funky-drummer)
- [The Conversation — "The story of the funky drummer: the most exploited man in modern music"](https://theconversation.com/the-story-of-the-funky-drummer-the-most-exploited-man-in-modern-music-73473)
- Jabo Starks quote — [NPR: "The Original Funky Drummers On Life With James Brown"](https://www.npr.org/2015/01/05/374818384/the-original-funky-drummers-on-life-with-james-brown)
- "On the one" historical consensus — 360°Sound, musicenthusiast.net, and related music-history coverage (secondary, multiple independent sources)
- [Guitar World — Bootsy Collins on the James Brown bass chair](https://www.guitarworld.com/)
