# Humanizing Pedal Steel Guitar in MIDI: How Real Pedal Steel Works and How to Recreate It

## TL;DR
- **Pedal steel's defining trait is continuous pitch glide, not discrete pitch jumps.** Pedals (foot) and knee levers change specific strings' tension *while the string is ringing*, sliding smoothly from one pitch to another rather than fretting a new note. In MIDI this means pitch-bend events on a held note, not new note-on messages — the single biggest thing separating a convincing steel part from every other instrument in this project.
- **Volume-pedal swells are a real-time gain control, not a synthesized attack curve.** Players pick the string at full strength with the volume pedal rolled back (silent), then bring the pedal up afterward — the pick transient happens, it's just inaudible. This is mechanically different from a slow-attack envelope and should be modeled as a CC7/CC11 ramp starting from (or near) zero *after* the note-on, not a pre-baked fade-in.
- **E9 tuning (the standard for country/roots pedal steel) has a well-documented copedent** — specific strings, specific pedals, specific intervals. C6 (the western-swing/jazz tuning) is much more thinly documented online; treat any C6-specific numbers here as weaker-sourced than the E9 data.
- **Concrete timing numbers are largely absent from the literature** — how fast a pedal engages, how long a swell takes, and any quantified "behind the beat" figure for steel specifically are all unquantified in real sources, unlike (say) this project's strum-spread or melody-lead numbers for guitar/piano. Treat any specific millisecond figure for these as a design choice, not a researched fact.

## Key Findings

1. **Pedals and knee levers change string pitch by a fixed interval while the string rings.** GuitarPlayer's coverage of pedal-steel-style playing describes them as "calibrated to precisely raise the pitch of certain strings by either a half step or a whole step." The mechanical linkage (rod/finger assemblies under the cabinet, e.g. Sho-Bud vs. Emmons designs) determines how the pedal's foot travel maps to string tension change, and setups are commonly adjusted so pedal speed can match bar movement for in-tune legato pitch changes.

2. **The volume swell is a player-operated gain gesture, not an ADSR curve.** A dedicated pedal-steel resource describes picking the string at full strength with the volume pedal rolled back to silent, then raising the pedal afterward — the pick attack transient is real and happens at full force, it's simply inaudible until the volume comes up. This is a meaningfully different mental model from a synthesizer's slow-attack setting: the *timing* of the swell relative to the pick is a deliberate, expressive choice (a "sustain" technique parks the pedal partway; a full "swell" starts from near-zero), not a fixed envelope shape.

3. **E9 tuning has a specific, well-corroborated copedent.** The 10-string E9 tuning, low to high (string 10→1): D3-B2-E3-F#3-G#3-B3-E4-G#4-D#4-F#4. Pedal A raises strings 5 and 10 a whole step (B→C#); Pedal B raises strings 3 and 6 a half step (G#→A); Pedal C raises strings 4 and 5 a whole step each (E→F#, B→C#); knee levers perform additional half-step raises/lowers on strings 1, 2, 4, 7, 8, 9. This is corroborated across Wikipedia, Peterson Tuners, and the Steel Guitar Forum. C6 tuning's string pitches were found in only one unverified source, and its pedal/lever assignments were not found in this research pass — treat C6-specific detail as a real gap, not an oversight.

4. **No source quantifies glide duration, swell duration, or behind-the-beat timing for pedal steel specifically.** This is a genuine, confirmed gap in the available literature, not a search failure — pedal-steel instructional content (Premier Guitar, Steel Guitar Forum) discusses these qualities extensively in prose ("patience," "don't rush it," "match the pedal to the bar") without ever attaching a number. The closest available anchor is a *generic*, non-instrument-specific micro-timing threshold (roughly: a 10ms early/late deviation is imperceptible, beyond ~20ms becomes noticeable) — useful as a sanity check on jitter ranges, but not a steel-specific citation.

5. **MIDI pitch-bend range for steel emulation is inferable, not directly sourced.** Commercial pedal-steel sample libraries (Impact Soundworks, Wavelore, Ink Steel) implement per-string, scale-locked pitch changes rather than exposing a single global bend range, and no source explicitly recommends a specific semitone value for general-purpose MIDI pitch-bend range. Given the E9 copedent's changes are predominantly whole-step (2 semitones) with some half-step (1 semitone) and at least one documented minor-third (3 semitone) setup mentioned in passing, **a pitch-bend range of ±2 semitones is a reasonable default** for the common case, with the option to widen it for a specific pedal/lever combination that needs more — this is a design inference from the copedent data, not a direct citation.

## Details

### 1. Mechanism: pedals, levers, and the copedent

A pedal steel guitar has no frets in the fingerboard sense — pitch is set by a metal bar the player slides along the strings (producing the instrument's signature glide between fretted-equivalent positions) combined with a set of floor pedals and knee levers that mechanically tighten or loosen specific strings by a fixed, calibrated interval while they're ringing. The mapping of "which pedal/lever changes which string(s) by how much" is called the instrument's **copedent** (from "chord" + "pedal arrangement").

For the standard E9 tuning (the tuning most relevant to the country/roots genres already covered in `research/grooves/country/`), the copedent commonly includes:
- **Pedal A**: raises strings 5 and 10 a whole step (B→C#)
- **Pedal B**: raises strings 3 and 6 a half step (G#→A)
- **Pedal C**: raises strings 4 and 5 a whole step each (E→F#, B→C#)
- **Knee levers**: additional half-step raises/lowers on strings 1, 2, 4, 7, 8, 9 (exact assignment varies by manufacturer/player setup)

Mechanical linkage design (Sho-Bud vs. Emmons being the two historically dominant approaches) affects how pedal foot-travel maps onto string tension, and by extension how fast a given player's instrument can execute a pitch change — but no source quantifies this in milliseconds. Players are advised to match pedal engagement speed to bar movement specifically so a pitch change lands in tune throughout the glide, not just at the start and end.

### 2. The volume swell

The characteristic pedal-steel "swell" — a note that fades in from nothing rather than starting with a percussive attack — is achieved by picking the string at full force with the volume pedal rolled all the way back (silent), then raising the volume pedal after the pick attack has already happened. The attack transient is real; it's simply not audible yet. This is why a genuine steel swell sounds different from a synthesizer's slow-attack setting: the pick noise/transient that a slow-attack envelope would smooth away is still physically present in a real swell, just hidden by the volume being at zero during it.

**In MIDI/CC terms**: model this as a note-on at full velocity, paired with a CC7 (channel volume) or CC11 (expression) ramp that starts at or near zero *at the same tick as the note-on* and rises to a target value over the swell duration — not a pre-attack fade that starts before the note-on, and not a note-on at reduced velocity. No source gives a concrete swell duration; treat any specific number as a design choice (a slow ballad swell will read as longer than a quicker rhythmic pedal-steel fill) rather than a fact to cite.

### 3. Tunings: E9 and C6

**E9** ("the Nashville tuning," most associated with vocal-style country leads and the honky-tonk/Ray-Price-shuffle/western-swing genres already documented in `research/grooves/country/`) has the well-corroborated string layout and pedal/lever assignments described in Key Finding 3 above.

**C6** (associated with western swing and jazzier steel playing — relevant to `research/grooves/country/western_swing.md`) is real and commonly used, but this research pass found only a single, unverified source for its string pitches and could not confirm its pedal/lever copedent at all. If a C6-specific part is ever needed, this is a genuine research gap to fill with a dedicated follow-up pass, not something to fill in with an inferred/guessed copedent.

### 4. Pitch-bend range and MIDI implementation

`midi_builder/midi_io.py` supports emitting `pitchwheel` events (mido's name for MIDI pitch bend) as of this project's pitch-bend/CC generalization work. A pedal steel part should use this directly for glides, rather than trying to approximate a glide with rapid discrete note-on/note-off retriggers (which would produce audible stepping, not the smooth continuous pitch change that defines the instrument).

MIDI pitch bend is a signed 14-bit value (-8192 to 8191) whose semitone range is set by the receiving synth/soundfont, not by the MIDI data itself (commonly via RPN 0,0 — pitch bend sensitivity). A **±2 semitone range** is a reasonable default matching the E9 copedent's predominant whole-step changes, verified against the actual rendering soundfont (`assets/soundfonts/FluidR3_GM.sf2`) rather than assumed, since default bend range varies by synth.

### 5. Timing and phrasing

This project's own genre research (`research/grooves/country/honky_tonk.md`, `research/grooves/country/western_swing.md`) already documents pedal steel qualitatively as playing behind the beat, entering late, and answering the vocal rather than playing constantly — that framing is unchanged and still the right composition-level guidance. What this instrument-level research adds is confirmation that **no source quantifies "behind the beat" for pedal steel with a specific millisecond figure** — it remains, correctly, an unsourced heuristic if a specific number is used, consistent with how this project already treats unverifiable precision elsewhere.
