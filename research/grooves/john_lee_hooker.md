# John Lee Hooker

One-chord drone/boogie built on a foot-stomp pulse — a genuine outlier that resists standard
blues-form assumptions. Groove reference primarily for `midi_builder/humanize/guitar.py`;
see `research/grooves/README.md`.

## Feel

The Rock and Roll Hall of Fame's own induction page states it directly: "The blues according
to John Lee Hooker is a propulsive drone of a guitar tuned to open G, a foot stomping out a
beat that wouldn't know how to quit." Open-G tuning and the foot-stomp pulse are both
confirmed by this primary source, not just secondary commentary.

Craft Recordings' liner notes on the *Burnin'* reissue document that Hooker's early sessions
were often just guitar plus foot-stomping on a plywood board — no formal band. A full band
(drums, bass, second guitar, horns) only appears in his catalog later (1962's *Burnin'*),
marking a deliberate stylistic departure from his earlier stripped-down solo format.
Guitar-pedagogy sources (Jon MacLennan, Active Melody) describe his tendency to vamp on a
single chord, sidestepping the standard 12-bar form entirely.

**On swing ratio specifically:** a real academic study exists and it complicates any single
fixed-percentage answer. Benadon & Gioia, "How Hooker Found His Boogie: A Rhythmic Analysis
of a Classic Groove" (*Popular Music* 28/1, 2009), analyzes how his signature riff shifts
between ternary (triplet, 2:1 long-short) and near-binary (straightened-out) subdivision
*within the same performance* — his groove is not a fixed ratio, it moves. Any single
swing-percentage number (including the "55-63%" figure from an earlier unsourced pass)
should be understood as describing a moving target, not a fixed setting.

## MIDI guidance

| Parameter | Guidance | Confidence |
|---|---|---|
| Harmony | Often one chord or a minimal/loose tonal center — don't force chord changes every 4 bars | Sourced |
| Groove | Boogie pulse more than a formal shuffle grid | Sourced (qualitative) |
| Foot/pulse | Strong, present, quarter-note-driven — sometimes the *only* rhythmic element | Sourced |
| Swing | Shifts between swung and near-straight within one performance — don't lock to one ratio | Sourced (Benadon & Gioia) — this is stronger evidence than a fixed percentage would be |
| Drums | Optional — a full kit is a later-era addition, not the classic sound | Sourced |
| Specific ms/BPM figures | None found | **Unsourced heuristic** if used |

## Applying this in code

If a fixed `swing_amount` parameter is required (as `drums.py`'s `apply_swing` expects), treat
it as a rough average and consider varying it slightly across the piece rather than holding
one constant value — closer to the real, moving-target behavior the Benadon & Gioia analysis
documents. Strongly consider omitting drums/bass entirely for an authentic solo-Hooker
sound; a foot-stomp quarter pulse (even just a single low-velocity kick-like hit per beat) is
closer to the source material than a full kit.

## Sources

- [John Lee Hooker — Rock & Roll Hall of Fame](https://rockhall.com/inductees/john-lee-hooker/)
- [Craft Recordings — John Lee Hooker, *Burnin'*](https://craftrecordings.com/blogs/permanent-record/john-lee-hooker-burnin)
- Benadon, F. & Gioia, T. (2009). "How Hooker Found His Boogie: A Rhythmic Analysis of a Classic Groove." *Popular Music*, 28(1), 19-32. [Cambridge Core abstract](https://www.cambridge.org/core/journals/popular-music/article/abs/how-hooker-found-his-boogie-a-rhythmic-analysis-of-a-classic-groove/8D7FBBBC5487B91685D8E32BFDE7B046)
- Jon MacLennan and Active Melody guitar-lesson commentary on Hooker's one-chord vamping style
