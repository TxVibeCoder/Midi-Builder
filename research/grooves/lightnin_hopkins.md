# Lightnin' Hopkins / Texas Country Blues

Distinct from the SRV-style "Texas shuffle" (`texas_shuffle.md`) — this is the older,
looser, conversational Texas country-blues tradition. Groove reference for
`midi_builder/humanize/guitar.py` and `bass.py`; see `research/grooves/README.md`.

## Feel

Smithsonian Folkways' *Texas Blues* collection describes Hopkins' recordings as capturing
"the spontaneity and raw emotionality of blues singer Lightnin' Hopkins," staying "true to
his characteristic style of improvisation and Texas country blues." Biographer Alan Govenar
adds: "What distinguished Hopkins as a blues artist was the spontaneity of his performance...
He rarely sang a song the same way twice."

Music theorist Ethan Hein's bar-by-bar analysis of "My California" documents real elasticity:
phrase lengths vary bar to bar, the only structural constant is the IV chord at phrase B,
Hopkins sometimes skips the V chord entirely, and there are real tempo/meter changes
mid-song. Hopkins himself is widely quoted: "Lightnin' change when Lightnin' want to
change." Note: in that same song, Hein describes the guitar part as "extremely minimal and
bare," sometimes just doubling the vocal, with "long stretches where he doesn't play anything
at all" — so a thumb-driven, constantly-present bass pulse is a *general tendency* in his
playing (per guitar-technique sources like Reverb/TrueFire lessons), not a universal rule
across his catalog. Some performances are far sparser than a steady pulse would imply.

## MIDI guidance

| Parameter | Guidance | Confidence |
|---|---|---|
| Tempo | Rubato, phrase-led — real tempo/meter changes happen mid-song, not just micro-drift | Sourced (Ethan Hein analysis) |
| Form | Loose/semi-free 12-bar — phrase lengths genuinely vary bar to bar | Sourced |
| Bass/thumb | Often the anchor when present, but not universal — some passages have minimal or no bass at all | Sourced, softened from a stronger original claim |
| Guitar fills | Respond to the vocal, can leave real silence | Sourced (qualitative) |
| Specific ms timing offsets (e.g. "licks land 20-60ms late") | No source gives any such number | **Unsourced — do not use as a cited fact** |

The honest takeaway: don't try to nail a fixed numeric "Hopkins feel." The defining
characteristic is that the form and timing genuinely change performance to performance and
even bar to bar within one performance — closer to a compositional/arrangement choice
(vary phrase length, allow real tempo changes at phrase boundaries) than a humanization
parameter tweak.

## Applying this in code

This is the strongest case in this project for making tempo itself a composition-time
decision (a real tempo-map with deliberate changes at phrase boundaries) rather than relying
on `humanize_timing`'s per-note jitter to create the loose feel — the elasticity documented
here is structural, not micro-timing noise.

## Sources

- [Smithsonian Folkways — Lightnin' Hopkins, Texas Blues](https://folkways.si.edu/lightning-hopkins/texas-blues/music/album/smithsonian)
- Alan Govenar, biographical writing on Hopkins (widely quoted on his spontaneity; see secondary coverage citing Govenar)
- [Ethan Hein — "Lightnin' Hopkins, 'My California'"](https://ethanhein.substack.com/p/lightnin-hopkins-my-california)
