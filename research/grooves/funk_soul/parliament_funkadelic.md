# Parliament-Funkadelic (George Clinton, Bootsy Collins, ~1970-1980)

Groove reference for `midi_builder/humanize/bass.py`, `drums.py`; see
`research/grooves/funk_soul/README.md` for the shared "straight 16th grid + syncopation, not
swing ratio" framing.

## Feel

**Bootsy Collins vs. his James Brown-era playing** — genuinely well documented via a Relix
interview with Collins himself. On James Brown's direct influence: Brown *"told me to slow
down and that I was playing too much"* — real, first-person evidence that JB actively
constrained Collins toward a tighter pocket, useful context for why P-Funk-era Collins reads
as looser by contrast (he was let off that leash, not simply playing differently by
temperament). On his effects-laden tone: *"Until I found the Mu-Tron, I never heard anything
that made the bass sound totally wacko"* — his rig (Mu-Tron III envelope filter, Big Muff
fuzz, Morley Fuzz/Wah, MXR delay, Eventide Harmonizer) is corroborated across Guitar World,
Reverb, and Mixdown Magazine. The "looser/more melodic than JB-era" characterization is not
stated as a single direct comparison anywhere found — it's a defensible combination of the
"slow down" quote plus his separately-documented effects-laden, syncopated 16th-note/slap
style — tag as Reasonable synthesis, not a single sourced fact.

**"The One," P-Funk's extension of the concept** — directly sourced, same Relix interview.
Collins on Brown's original instruction: *"He told me to play that first beat and emphasize
that with the drummer."* Clinton's extension, per Collins: *"Everything was on the
one—everybody was emphasizing the one—even the vocals. So George took it to another
degree."* And Collins' own gloss: *"The power of the one is all of us collectively going in
the same direction together."* This is strong, direct, first-person sourcing — among the best
in this whole research batch.

**George Clinton's arrangement philosophy** — described (Britannica, CultureSonar, and other
reputable secondary/tertiary sources — not primary interviews) as wilder and more
improvisational than Brown's tighter song structures, with extended sci-fi stage narratives;
biographer Kris Needs called it "weighty funk-rock littered with experimental urges." No
academic/musicological source found comparing actual song *lengths* or structural specifics
directly against James Brown's catalog — don't assert a specific structural claim beyond the
general "looser, more jam-oriented" characterization.

**Drummers** — Jerome "Bigfoot" Brailey is noted (secondary aggregation of Rolling Stone/RRHOF
"greatest drummers" lists) for "steady kick drum, shifty hi-hat action, intricately
unpredictable snare patterns," with his own quoted explanation of his nickname: *"It's because
of how I hit the bass drum. I like that push in the music."* — treat this quote as
Sourced-but-verify-primary before final citation, since it was found via secondary
aggregation. No comparable technique-specific material was found for Tyrone Lampkin, the
other key P-Funk drummer — flag as no citable detail beyond his presence/credits.

## MIDI guidance

| Parameter | Guidance | Confidence |
|---|---|---|
| Subdivision | Straight 16th grid, per the batch-level finding | Sourced (genre-level) |
| Bass | Looser, more effects-laden, more exploratory than James Brown-era funk bass — real contrast, though the direct comparison itself is synthesis | Reasonable synthesis, built from two Sourced facts |
| "The One" | A core, explicitly stated organizing concept — not just a downbeat accent but a whole-band (including vocals) emphasis philosophy | Sourced (direct Collins quote) |
| Arrangement | Looser, more jam-oriented, extended song structures vs. JB's tighter form | Sourced (qualitative, secondary/tertiary sources) |
| Ghost-note density vs. JB-style | No source compares this directly — don't assert a specific difference | Not sourced either way |
| Tempo | No real source found | Unsourced heuristic |

## Applying this in code

`apply_swing(notes, bpm, swing_amount=0.0)` as with the rest of this batch. The "everybody
emphasizes the one, including vocals" concept is a composition-level arrangement decision
(accent the downbeat across every instrument's part, not just the drums) more than a single
humanize-module parameter — worth calling out explicitly in `skills/build-midi/SKILL.md`
step 3 if this doc's `Status` is ever referenced for a P-Funk-style request.

## Sources

- Bootsy Collins direct quotes ("slow down," "power of the one," Mu-Tron) — [Relix: "Bootsy Collins on James Brown, George Clinton and the Power of the One"](https://relix.com/articles/detail/bootsy-collins-on-james-brown-george-clinton-and-the-power-of-the-one/)
- [Guitar World — Bootsy Collins on Parliament's P-Funk](https://www.guitarworld.com/features/bootsy-collins-on-parliaments-pfunk)
- [Reverb News — Bootsy Collins bass technique roundup](https://reverb.com/news/learn-to-play-the-bass-techniques-of-bootsy-collins)
- [Rock & Roll Hall of Fame — Parliament-Funkadelic](https://rockhall.com/inductees/parliament-funkadelic/)
- Jerome "Bigfoot" Brailey quote — secondary aggregation, verify primary before final citation (zerotodrum.com and related coverage)
