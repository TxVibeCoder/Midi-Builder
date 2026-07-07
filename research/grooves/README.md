# Groove Research: How to Use This Directory

`research/grooves/` documents genre/artist-specific *patterns* (what a given style's drums,
bass, and guitar actually play) as **optional composition-time reference**, distinct from
`research/<Instrument>.md` (general-purpose humanization: timing/velocity/articulation
behavior for an instrument regardless of genre). Per PROJECT_INTENT.md's genre-neutral
architecture: groove knowledge lives here, as a swappable input, never hardcoded into
`midi_builder/humanize/*.py`.

## Citation standard

Every claim in these docs is one of:
- **Sourced** — a real, checkable citation (academic paper, primary-source bio like a Hall
  of Fame page, a documented interview/analysis). Quoted material is short (under ~15 words)
  with attribution.
- **Reasonable synthesis** — not directly stated by any one source, but a defensible
  combination of multiple sourced facts (explicitly marked as such).
- **Unsourced heuristic** — a specific number (a swing percentage, a millisecond offset)
  that sounds precise but has no real citation behind it. These get flagged, not deleted —
  they're still useful starting points for sound design, just not facts.

This standard exists because a first attempt at a Texas shuffle groove (see
`texas_shuffle.md`) built from unverified assumptions came out "close but not quite right" —
real research turned up genre-defining specifics (four-on-the-floor kick, the actual bass
rhythm) that weren't guessable from general genre knowledge. A second research pass, using
ChatGPT-derived claims as a *starting hypothesis* to verify (not a source to transcribe),
found real citations for most qualitative claims but caught several fabricated specifics —
including one where a "58-60% swing ratio for Freddie King" claim turned out to trace back to
Miles Davis's unrelated tune "Freddie Freeloader," and an academic paper on John Lee Hooker
specifically showing his groove has no fixed ratio at all (Benadon & Gioia 2009, below).
**Numeric precision is the easiest thing for an LLM to fabricate — verify it before trusting it.**

## Humanize-by-role: a methodology, not a genre

The core idea worth keeping, independent of any specific genre doc: **don't apply the same
timing/velocity looseness to every instrument uniformly.** Decide who "owns" time in a given
style (the rhythm section, the vocal/lead phrasing, a foot stomp) and humanize everything
else *around* that anchor, with looser timing further from the anchor:

| Layer | Role | Typically tightest → loosest |
|---|---|---|
| Timekeeper (drums+bass, or a soloist's thumb/foot in solo styles) | Time authority | Tightest |
| Supporting rhythm instruments (rhythm guitar, piano comp) | Personality, reacts to the timekeeper | Looser |
| Lead fills / vocal-response phrases | Speech-like, most elastic | Loosest |

This isn't a new invention — it's already how `midi_builder/humanize/*.py` is built: each
instrument module has its own calibrated jitter range (drums tightest per Hellmer & Madison
2015 research in `research/Acoustic Drums.md`, bass/guitar looser). The addition here is
making the *why* explicit for composition-time decisions (which instrument to treat as the
anchor for a given groove), not a new code mechanism.

### What's actually backed by research vs. genre-neutral swing math

- **50% offbeat = straight, 66.7% = true triplet swing** — both are just arithmetic
  (straight eighths split a beat 50/50; a triplet split is 2:1 = 66.7/33.3), confirmed
  against DAW/production convention (MPC-style swing percentage) and academic sources alike.
- **Swing ratio is tempo-dependent, not a fixed genre constant** — Friberg & Sundström,
  "Swing Ratios and Ensemble Timing in Jazz Performance" (*Music Perception* 19/3, 2002):
  measured ratios move roughly 3.5:1 at slow tempos down toward 1:1 at fast tempos, a
  continuous relationship already implemented in `midi_builder/humanize/drums.py`'s
  `SWING_RATIO_BY_BPM`.
- **Microtiming (note-onset timing) alone is not sufficient to create groove/swing feel** —
  Davies, Madison, Silva & Gouyon, "The Effect of Microtiming Deviations on the Perception
  of Groove in Short Rhythms" (see [PMC5050221](https://pmc.ncbi.nlm.nih.gov/articles/PMC5050221/)):
  perfectly quantized and microtimed stimuli received statistically similar groove ratings;
  the authors call for widening the scope to syncopation, beat salience, and loudness.
  Senn et al., "Microtiming Deviations and Swing Feel in Jazz" ([Nature Sci. Reports](https://www.nature.com/articles/s41598-019-55981-3)):
  whether microtiming deviations enhance swing feel is "highly debated," and non-expert
  listeners show little sensitivity to it at all.
- **A single groove can shift between swung and straight feel within one performance,
  rather than sitting at one fixed ratio** — Benadon & Gioia, "How Hooker Found His Boogie:
  A Rhythmic Analysis of a Classic Groove" (*Popular Music* 28/1, 2009): John Lee Hooker's
  playing moves between ternary (triplet) and near-binary (straightened) subdivision within
  the same recording. Treat any single swing-percentage number as an approximation of a
  moving target, not a fixed setting.
- **What is NOT research-backed:** the common "light swing 55-58% / medium 59-63% / heavy
  68-72%" style percentage bands seen in production tutorials (including in earlier drafts
  of these docs) are DAW/MPC folklore, not measured perceptual thresholds — the closest real
  data point is the MPC3000's fixed hardware steps (50/54/58/62/66/71%), which is gear
  trivia, not a study of what listeners perceive as "light" vs. "heavy." Use them as rough
  production starting points, not citable genre facts.

## Docs in this directory

- `texas_shuffle.md` — SRV/Double Trouble Texas shuffle (drums + bass, some guitar detail)
- `chicago_blues.md` — Muddy Waters-era electrified ensemble blues
- `delta_blues.md` — solo/small-format rural blues (Robert Johnson/Son House-adjacent)
- `lightnin_hopkins.md` — Texas country blues, rubato/conversational phrasing
- `albert_collins.md` — staccato, space, stop-time Telecaster style
- `john_lee_hooker.md` — one-chord drone/boogie, foot-stomp pulse
- `freddie_king.md` — Texas-to-Chicago instrumental shuffle, funkier later era
- `country/` — 12 country styles (honky-tonk, Ray Price shuffle, Nashville Sound,
  Bakersfield, outlaw, western swing, bluegrass, rockabilly, Cajun/Tex-Mex, waltz,
  90s neotraditional), see `country/README.md`
- `modern_worship/` — arrangement/dynamics methodology (not a fixed rhythmic pattern like
  the other docs — see `modern_worship/README.md` for why this category is different)
- `rock/` — 4 rock styles (British Invasion, classic/arena rock, punk, 90s alt/grunge),
  see `rock/README.md` — the first collection here where the genre-level finding is that
  swing ratio doesn't apply at all (straight subdivision + backbeat instead)
- `funk_soul/` — 5 styles (James Brown, Sly and the Family Stone, Parliament-Funkadelic,
  Motown, Stax/Southern soul), see `funk_soul/README.md` — a third category distinct from
  both swing-ratio genres and rock: straight 16th-note grid plus syncopation/ghost notes as
  the defining mechanism (Danielsen 2006)

## CATALOG.md: the flat lookup table

`CATALOG.md` in this directory is a single flat index across every subfolder above —
`skills/build-midi/SKILL.md` checks it (Name/Aliases columns) before composing whenever an
idea names or implies an artist, band, or specific style, so a request like "give me an
Albert Collins feel" actually finds `albert_collins.md` instead of the doc sitting unused.

**Any time a new groove doc is added — from a planned research batch or from `build-midi`'s
lightweight auto-research fallback — add its row to `CATALOG.md` in the same commit.** The
per-folder "Docs in this directory" lists (this file, `country/README.md`,
`modern_worship/README.md`) stay too — they're the narrative index for humans reading this
directory; `CATALOG.md` is the flat lookup table the skill actually reads, and it must never
fall out of date. A missed row means `build-midi` silently treats an already-covered artist
as uncovered — that's the specific failure mode this rule exists to prevent.
