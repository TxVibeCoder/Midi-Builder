# Outlaw Country

Less-produced, artist-controlled country — partly a sound, partly a documented business/
creative-control stance. Groove reference for `midi_builder/humanize/drums.py`, `bass.py`,
`guitar.py`; see `research/grooves/country/README.md`.

## Feel

The Country Music Hall of Fame's Waylon Jennings bio states this almost verbatim: he was
"dubbed an Outlaw in Nashville for demanding, and eventually getting, what rock groups had
been used to having for years — namely, the right to record the material he wanted, in the
studio he wanted, and with the musicians he wanted to use." That's a real, direct citation
for the "outlaw" framing itself — this is as much about creative control as any specific
sound.

**Waylon vs. Willie are documented as genuinely different feels**, though this distinction
comes from music journalism/biography rather than CMHOF specifically: Waylon's playing is
described as a tight, hard-driving, chugging groove; Willie Nelson's vocal and guitar
phrasing is elastic and behind-the-beat, famously summed up in a widely-quoted Waylon line:
"Willie wouldn't know where the beat is if it bit him in the butt."

## MIDI guidance

| Parameter | Guidance | Confidence |
|---|---|---|
| Overall character | Less "session-perfect" — dry, simple drums; sparse arrangements | Reasonable synthesis of the anti-Nashville-polish framing |
| Waylon-style | Tight, repetitive, chugging bass+guitar groove; firm/dry drums | Sourced (journalism/biography) |
| Willie-style | Elastic, behind-the-beat vocal/guitar phrasing over a steadier band | Sourced (journalism/biography, including the direct Waylon quote) |
| Swing ratio ("50-62%, groove-specific") | **Unsourced heuristic** | Don't present as a citable fact |

## Applying this in code

Pick a lane before picking parameters: a Waylon-style part should stay closer to
`bakersfield.md`'s tighter guidance (firm, driving), while a Willie-style part needs
composition-level rubato similar to `lightnin_hopkins.md` on the blues side — the vocal/lead
phrasing floats independently of a steady band, which is a structural/compositional choice,
not a humanize-parameter tweak.

## Sources

- [Country Music Hall of Fame — Waylon Jennings](https://www.countrymusichalloffame.org/hall-of-fame/waylon-jennings)
