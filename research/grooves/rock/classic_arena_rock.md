# Classic / Arena Rock (Led Zeppelin, Queen, Boston, ~1968-1980)

Groove reference for `midi_builder/humanize/drums.py`, `guitar.py`; see
`research/grooves/rock/README.md` for the shared "straight-subdivision + backbeat, not
swing-ratio" framing.

## Feel

**John Bonham** is the single most-cited drummer in this era, and genuinely well documented —
Rock & Roll Hall of Fame (Led Zeppelin, 1995 induction), Modern Drummer's "John Bonham: The
Soul Of Rock Drumming," and DRUM! Magazine's technical breakdown of his sixtuplet-based fills
and bare-hand tom/cymbal technique (influenced by Max Roach, Gene Krupa, Buddy Rich, Joe
Morello per Wikipedia, cross-checkable). Real, specific "behind the beat" descriptions are
attached to named tracks ("Black Dog," "When the Levee Breaks," "Whole Lotta Love") in DRUM!
Magazine's coverage.

**Important caution, directly relevant to this project's own track record**: no dedicated
academic or trade-press source assigns Bonham a specific numeric swing ratio or millisecond
timing offset — searches for one turned up nothing but the general Friberg & Sundström jazz
literature (already cited generically in `research/grooves/README.md`, not about Bonham) and
irrelevant results. **Do not attribute any specific percentage or ms figure to Bonham** — this
is exactly the pattern that produced the fabricated "Freddie King swing ratio" (actually Miles
Davis's "Freddie Freeloader") caught earlier in this project. His feel is real and well
described qualitatively; it is not quantified anywhere citable.

**Queen / Brian May** — directly sourced from May's own words (Guitar World, GuitarPlayer
interviews): *Queen II*'s "Father To Son" as a "nine-part guitar thing," an "expedition into
proper orchestrating of the guitar," building "guitar orchestras" via multi-tracked layering.

**Boston / Tom Scholz** — well documented across two independent outlets (Sweetwater InSync,
Louder): built songs instrument-by-instrument alone in his basement studio over roughly five
years pre-release, layering multiple identical guitar takes with tape-echo pitch variance for
a "wall of sound" effect, with meticulous control over tone/stereo placement/EQ/compression.

**"Arena rock" as a term**: confirmed informal/journalistic, not a scholarly music-history
category — Wikipedia's Arena rock article describes it as "loosely defined," originating as a
critics' pejorative, also called AOR/stadium rock/corporate rock. Same pattern as "classic
country" turning out to be a radio-format label rather than a historiographic period in the
country research batch — treat any specific "arena rock production checklist" as journalistic
consensus, not a scholarly-sourced fact.

## MIDI guidance

| Parameter | Guidance | Confidence |
|---|---|---|
| Subdivision | Straight, per the genre-level finding — no swing ratio | Sourced (genre-level) |
| Drums (Bonham-style) | Powerful, tom-heavy fills with a documented "behind the beat" qualitative character; sixtuplet-based fill vocabulary | Sourced (qualitative), no numeric figure exists |
| Guitar/production layering | Multi-tracked, deliberately orchestrated (May) or meticulously stacked (Scholz) rather than a single simple guitar part — an arrangement/production decision, not a humanize-parameter one | Sourced |
| Tempo | No reliable range found — treat as unsourced heuristic if used | Unsourced heuristic |
| Any Bonham-specific swing % or ms offset | **Fabrication risk — do not use** | N/A |

## Applying this in code

Use `apply_swing(notes, bpm, swing_amount=0.0)` — straight, per the genre finding. Bonham's
documented feel is better represented through fill vocabulary and dynamics (tom-heavy,
powerful) than through timing-jitter parameters this project doesn't have real numbers for.
For Queen/Boston-style parts, the more consequential decision is at the composition/arrangement
level (`skills/build-midi/SKILL.md` step 3): multiple guitar/vocal layers on different
tracks/channels, not a single-track humanization tweak.

## Sources

- [Rock & Roll Hall of Fame — Led Zeppelin](https://rockhall.com/inductees/led-zeppelin/)
- [Modern Drummer — "John Bonham: The Soul Of Rock Drumming"](https://www.moderndrummer.com/2010/07/john-bonham/)
- [DRUM! Magazine — "10 Ways To Sound Like John Bonham"](https://drummagazine.com/10-ways-to-sound-like-john-bonham-2/)
- [John Bonham — Wikipedia](https://en.wikipedia.org/wiki/John_Bonham)
- [Guitar World — Brian May, "the ultimate interview"](https://www.guitarworld.com/features/brian-may-queen-the-ultimate-interview)
- [GuitarPlayer — Brian May interview](https://www.guitarplayer.com/players/brian-may-discusses-queens-back-catalogue-legacy-and-his-iconic-tone)
- [Sweetwater InSync — "Studio Innovators: Tom Scholz"](https://www.sweetwater.com/insync/studio-innovators-tom-scholz-techniques-tricks-legacy/)
- [Louder — "How Boston's Tom Scholz created an entire genre in his basement"](https://www.loudersound.com/bands-artists/boston-rock-band-history)
- [Arena rock — Wikipedia](https://en.wikipedia.org/wiki/Arena_rock)
