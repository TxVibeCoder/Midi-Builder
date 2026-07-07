# Modern Worship: Arrangement & Dynamics

Unlike the other docs under `research/grooves/` (which document specific genre/artist
*rhythmic patterns* — a Texas shuffle's kick pattern, a bluegrass mandolin chop), this
directory documents modern worship's defining characteristic: **arrangement and dynamics
architecture**, not a fixed groove. See `research/grooves/README.md` for the general
citation standard this follows.

## Why this is a different kind of doc

The blues and country research batches were mostly historical/artist-specific factual
claims (swing ratios, named techniques, biographical facts) that needed checking against
primary sources — and several turned out to be fabricated. This modern-worship research is
different in kind: it's overwhelmingly **arrangement philosophy and production practice**
(dynamics arcs, frequency-lane assignment, "vertical" songwriting), not historical claims.
Only three specific claims were attributed to named sources, and all three checked out:

- **Worship Leader Magazine**, "Serving the Song, Serving the Spirit: A Drummer and Bass
  Player's Guide to Dynamics in Worship" — confirmed real
  ([worshipleader.com](https://worshipleader.com/technology/serving-song-spirit-dynamics-worship/)),
  and the actual article is more specific than the paraphrase suggested. It defines three
  dynamic levels: **Low** (drums on light cymbal/closed hi-hat, no snare yet; bass enters
  high-octave whole notes, played lightly), **Medium** (drums add snare with a light touch
  near the rim; bass stays high-octave, adding roots and passing tones), **High** (drums
  play a full groove with snare centered and louder; bass drops to the low octave and locks
  tightly with the kick). This is the single most concrete, well-sourced piece of guidance
  in this whole batch — use it directly.
- **PraiseCharts' Worship Band Series** — confirmed. Their Piano-Vocal scores do advise
  simplifying/"staying out of the way" when a full band is present, and the Rhythm/Lead
  Sheet parts exist specifically to support that ([praisecharts.com](https://www.praisecharts.com/general-pages/worship-band-series/)).
- **PraiseCharts' catalog including multitracks, patches, and orchestrations** — confirmed
  ([praisecharts.com](https://www.praisecharts.com/products/multi-tracks),
  [praisecharts.com/patches](https://www.praisecharts.com/patches)).

Everything else below — specific tempo ranges, millisecond timing windows, velocity numbers
— is **practitioner heuristic, not independently sourced**. It was never presented as a
citation to a named source in the first place (unlike some of the fabricated blues/country
claims), so there's nothing to "catch" here — just be clear with yourself that these are
reasonable production starting points to adjust by ear, not researched facts.

## The core idea: worship songs develop "vertically"

Where a blues or country song usually develops by changing what's *played* (a new riff, a
chord substitution, a bass walk), a modern worship song often develops by changing *how many
layers are present and in what register* — the chord progression can stay nearly static for
an entire song while the arrangement still builds from a single vocal to a full band. The
question at each section boundary isn't "what chord comes next," it's **"what layer enters
next, and what emotional job does it serve?"**

This has a direct implication for `build-midi`: for a modern-worship-style request, the
composition-time planning (step 1 of `skills/build-midi/SKILL.md`) needs a *dynamics arc*
across sections at least as much as a chord progression — arrangement density is the primary
compositional tool here, not harmonic movement.

## Dynamics arc (a 7-level scale, loosely)

| Level | Typical section | What's present |
|---|---|---|
| 0 | Pre-service / prayer / intro | Pad only, maybe sparse piano |
| 1 | Verse 1 (intimate entrance) | Lead vocal + one harmonic instrument (piano or acoustic) + pad; no drums/bass |
| 2 | Late verse / pre-chorus (motion begins) | Add hat/shaker, high-octave bass, broken-chord piano — motion without arrival |
| 3 | Chorus 1 | Full-ish band, but restrained — "arrival," not the peak |
| 4 | Bridge build | Layers added incrementally across repeats — see below |
| 5 | Final chorus / anthem | Fullest arrangement — congregational, not soloistic |
| 6 | Drop / tag | Strip back down (often to just piano/pad + vocal) after the peak, let the room sing |

The Worship Leader Magazine three-level framework above (Low/Medium/High) maps roughly onto
levels 1-2, 3, and 5 of this scale for the drums+bass pairing specifically — use it as the
concrete, sourced version of the more general 7-level arc.

## Frequency lanes: the core anti-mud principle

Because harmony is often simple and sustained (many instruments could play through the same
chord for bars at a time), the main arrangement risk is everyone filling the same frequency
range simultaneously. Assign lanes instead of stacking:

| Lane | Typical owner |
|---|---|
| Sub / low end | Kick, bass, sub track |
| Low-mid body | Piano left hand, acoustic body, low electric, toms |
| Midrange (vocal's lane) | Lead vocal — always wins this lane, nothing should compete with it |
| High shimmer | Cymbals, pads, octave guitar, synth textures |
| Air / atmosphere | Reverb tails, swells, shimmer |

The "one new thing per section" rule follows from this: each section should typically
add or remove one primary element, not several at once — three simultaneous changes make
the lift feel diffuse rather than clear.

## Docs in this directory

- `instrument_roles.md` — per-instrument arrangement guidance (drums, bass, acoustic,
  two distinct electric guitar roles, piano, pads/synths, tracks, background vocals)
- `templates.md` — five song-type arrangement templates (big anthem, upbeat praise,
  6/8 ballad, gospel-influenced, acoustic/intimate)
