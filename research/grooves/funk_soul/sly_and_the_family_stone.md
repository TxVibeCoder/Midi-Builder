# Sly and the Family Stone (~1967-1973)

Groove reference for `midi_builder/humanize/bass.py`, `drums.py`; see
`research/grooves/funk_soul/README.md` for the shared "straight 16th grid + syncopation,
not swing ratio" framing.

## Feel

**Larry Graham and slap bass — the nuance matters.** Graham's own account (Guitar World, No
Treble, Bass Musician Magazine interviews) is consistent and specific: as a teenager playing
bass/guitar in a duo with his organist mother after their drummer left and the organ broke,
he began thumb-thumping strings to emulate a kick drum and finger-plucking to emulate a snare
backbeat — his own term was "thumpin' and pluckin'." He reportedly said he "didn't even think
that my way of playing was anything special" at the time. **However**, percussive slap
technique on the *upright* (double) bass predates this by decades, documented in early-20th-
century New Orleans jazz (Bill Johnson, Pops Foster, Chester Zardis), used to project the
instrument acoustically before amplification — a real, documented dispute exists among
bassists/historians over "who invented slapping." **The defensible, precise claim: Graham
brought thumb-slap technique to the electric bass specifically (~1967-68), not slap technique
in absolute terms.** Treat "Graham invented slap bass" (unqualified) as an oversimplification
to correct, not repeat.

**Drum machine + live drumming** — Sly Stone was an early adopter of the Maestro Rhythm King
MRK-2 drum machine, most famously on "Family Affair" (1971) from *There's a Riot Goin' On*,
reportedly playing its preset (bossa-nova-derived) rhythm intentionally "askew" against the
groove, often layered with or replacing live drums during the mostly solo-overdubbed *Riot*
sessions. This is a genuinely distinctive, well-documented technical choice — a real
predecessor to programmed-drum-plus-live-instrument hybrid arrangements.

**Band character** — Rock & Roll Hall of Fame (1993 induction) confirms the band as
racially/gender-integrated, fusing funk/soul/psychedelia. A citable AllMusic framing: "James
Brown may have invented funk, but Sly Stone perfected it" — useful for the JB-tight vs.
Sly-looser contrast, though it's a journalistic assessment, not a technical analysis.

**Greg Errico** (original drummer, 1966-1971) is described (Wikipedia, Modern Drummer, Red
Bull Music Academy) as steady and pocket-heavy, heavily sampled later by hip-hop producers
(Dr. Dre, Public Enemy). No quantified timing/microtiming data exists for his playing — any
numeric claim would be an unsourced heuristic.

## MIDI guidance

| Parameter | Guidance | Confidence |
|---|---|---|
| Subdivision | Straight 16th grid, per the batch-level finding | Sourced (genre-level) |
| Bass articulation | Slap/thumb-and-pluck technique on electric bass — a real, specific, sourced technique, not just "funky bass" in general | Sourced |
| Drum machine layering | A real, documented arrangement technique (Family Affair) worth considering for a hybrid programmed/live feel | Sourced |
| Ghost-note density vs. JB-style | No source compares this directly — don't assert a specific difference | Not sourced either way |
| Tempo | Only crowd-sourced aggregator sites found | Unsourced heuristic |

## Applying this in code

No dedicated slap-bass articulation exists yet in `midi_builder/humanize/bass.py` — the
closest available tool is `apply_slide_or_hammer` (legato transitions), which doesn't model
the percussive attack/muted-string character slap technique needs. Flag this as a real gap
(worth a note constant or accent-velocity approach: sharp, short, high-velocity "thumb" hits
alternating with muted "pluck" ghost notes) rather than pretending existing functions cover
it — a genuine candidate for future module work if slap-bass-heavy funk becomes a frequent
request.

## Sources

- Larry Graham origin story — [Guitar World](https://www.guitarworld.com/features/how-larry-graham-invented-slap-bass), [No Treble](https://www.notreble.com/buzz/2021/04/15/larry-graham-the-origins-of-thumping-plucking-and-bass-history/), [Bass Musician Magazine](https://bassmusicianmagazine.com/2020/07/larry-graham-slap-bass-technique-what-prompted-this-whole-new-style/)
- Upright-bass slap precursors — [Slapping (music) — Wikipedia](https://en.wikipedia.org/wiki/Slapping_(music))
- Maestro Rhythm King / "Family Affair" — [Reverb.com](https://reverb.com/news/gear-tribute-the-maestro-rhythm-king-mrk2-sly-stones-favorite-drum-machine), [Medium/Cuepoint — Oliver Wang](https://medium.com/cuepoint/sly-stone-the-original-rhythm-king-da29241897b5), [Wikipedia — There's a Riot Goin' On](https://en.wikipedia.org/wiki/There's_a_Riot_Goin'_On)
- [Rock & Roll Hall of Fame — Sly and the Family Stone](https://rockhall.com/inductees/sly-and-family-stone/)
- Greg Errico — [Wikipedia](https://en.wikipedia.org/wiki/Greg_Errico), [Modern Drummer](https://www.moderndrummer.com/2015/09/greg-errico-on-sly-and-the-family-stones-fantastic-forgotten-concert-document-live-at-the-fillmore-east/), [Red Bull Music Academy Daily](https://daily.redbullmusicacademy.com/2019/03/give-the-drummer-some-greg-errico/)
