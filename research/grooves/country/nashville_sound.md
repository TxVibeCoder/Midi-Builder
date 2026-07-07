# Nashville Sound

Smooth, studio-polished country production — the deliberate softening of honky-tonk's rough
edges. Groove reference primarily for arrangement/production choices rather than a specific
rhythm pattern; see `research/grooves/country/README.md`.

## Feel

The Country Music Hall of Fame's Owen Bradley bio describes his production approach almost
verbatim to how it's often paraphrased: he'd "put singers out front, using rhythm sections
consisting of guitars, bass, drums, and piano to provide basic support and adding background
harmony parts or string sections as needed." Bradley and Chet Atkins are credited as
co-creators of the style; Patsy Cline and Jim Reeves (produced by Bradley) and Eddy Arnold
(worked with Atkins) are accurately associated with it.

**Citation nuance:** the specific phrase "smooth instrumentation, background vocals, and
string sections" describing RCA Studio B as the "birthplace of the Nashville Sound" traces
to syndicated AP-style news copy, not confirmed as the Country Music Hall of Fame's own
verbatim wording — CMHOF does operate and describe Studio B as historically significant to
the style (they run it as a historic site), just not necessarily in that exact phrasing.
Cite the CMHOF Studio B pages for the *fact* of its significance; don't over-attribute the
specific adjectives to CMHOF's own voice.

## MIDI guidance

| Parameter | Guidance | Confidence |
|---|---|---|
| Drums | Very controlled, low variation | Reasonable synthesis from "smooth" production framing |
| Bass | Smooth, legato, supportive | Reasonable synthesis |
| Strings/background vocals | A defining addition vs. plain honky-tonk — Bradley's "adding background harmony parts or string sections as needed" | Sourced |
| Overall philosophy | Arranged and controlled, not "jammed" — fewer random timing offsets, more deliberate expression (volume swells, legato overlaps, phrase-shaped velocity) | Reasonable synthesis |
| Specific ms timing offsets | None found in any source | **Unsourced heuristic if used** |

## Applying this in code

This is the country-side case (parallel to `chicago_blues.md` on the blues side) for using
the humanize modules closer to their tighter/default parameters rather than reaching for
loose, rubato composition choices — the Nashville Sound's whole identity is *control*.

## Sources

- [Country Music Hall of Fame — Owen Bradley](https://www.countrymusichalloffame.org/hall-of-fame/owen-bradley)
- [Country Music Hall of Fame — Historic RCA Studio B](https://www.countrymusichalloffame.org/experiences/studio-b)
