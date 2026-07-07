# Honky-Tonk

The foundational "working band in a loud room" country feel. Groove reference for
`midi_builder/humanize/bass.py`, `drums.py`, and `guitar.py`; see `research/grooves/country/README.md`.

## Feel

PBS's Ken Burns *Country Music* honky-tonk page quotes musician Ray Benson describing the
shift from western swing's big bands to honky-tonk's leaner sound: "you went from
twenty-four people down to eight people. It was a single fiddle instead of three fiddles...
No piano; no horns; and a spare kind of sound." That's the defining honky-tonk trait — not
a specific rhythm pattern, but a *reduction*: small combo, no horns, vocal and fiddle/steel
up front. The page confirms Hank Williams and Ernest Tubb as central figures; other commonly
cited honky-tonk artists (Lefty Frizzell, Ray Price, Faron Young, George Jones) are real and
well-documented elsewhere, just not on this specific PBS page — cite them independently, not
via PBS.

## Grooves

**Two-beat honky tonk**: bass on 1 and 3, chord/chop on 2 and 4 — the basic dancehall pulse.

**4/4 shuffle honky tonk**: this is the Ray Price / Texas shuffle pattern specifically — see
`ray_price_shuffle.md` for the full, separately-sourced treatment (walking bass, swung
eighths, steel/fiddle fills).

## MIDI guidance

| Parameter | Guidance | Confidence |
|---|---|---|
| Ensemble size | Small — fiddle, steel, acoustic rhythm, bass, light/brushed drums; no horns, minimal piano | Sourced (Ray Benson quote) |
| Bass (two-beat) | Tight, dependable | Reasonable synthesis |
| Snare/brush | Slightly behind the bass | Unsourced heuristic — no specific ms figure is attested |
| Steel/fiddle fills | Answer the vocal, don't play constantly | Reasonable synthesis (consistent with the "leave space" principle documented across multiple country/blues docs in this project) |
| Specific ms timing offsets | None found in any source | **Unsourced heuristic if used** |

## Applying this in code

The single biggest arrangement mistake for honky-tonk MIDI isn't a timing parameter — it's
density. Match the "eight people, no horns, spare" description by deliberately keeping the
instrument count and note density low, and let `guitar.py`/`bass.py`'s existing humanization
ranges do the timing work rather than inventing new precise offsets.

## Sources

- [PBS Ken Burns Country Music — "Honky-Tonk"](https://www.pbs.org/kenburns/country-music/honky-tonk-branches-of-country-music)
