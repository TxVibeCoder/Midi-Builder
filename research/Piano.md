# Humanizing Acoustic Piano in MIDI: A Complete Technical Guide

## TL;DR
- A convincing MIDI piano is built from four interacting layers a real pianist controls independently: a clean, supportive **left hand/bass**, a **voiced-on-top right hand/melody** played roughly 30 ms ahead of and louder than the accompaniment, expressive **sustain-pedal work (CC64)** that changes on every harmony, and **terraced dynamics** mapped from musical pp–ff to MIDI velocity. Program these as separate voices and the part comes alive.
- The biggest "fake" giveaways are all fixable with numbers: chord notes hitting on the exact same tick (spread them ~1–25 ms bottom-to-top), identical velocities (randomize ±3–8), melody buried at accompaniment level (raise it 15–30 velocity units and nudge it a few ms early), no pedal or pedal glued down (redraw CC64 on every chord change), and perfect quantization (add ±5–10 ms / ~5–10 ticks of jitter).
- For the worship use-case: think in song sections. Verses pp–mp (velocity ~35–64), choruses f–ff (~90–120), with texture — octaves, wider voicings, higher register, faster subdivisions — doing as much work as raw velocity. This parallels the "dynamics by section" logic in your drum and guitar reports, and the 6/8 ballad feel shares the same compound-meter humanization.

## Key Findings

1. **Velocity on a piano is tone, not just volume.** A harder strike is louder *and* brighter/harmonically richer. Sample libraries capture this with multiple discrete velocity layers (from ~12 in Addictive Keys up to 100 in VSL's Vienna Imperial, which offers "up to 100 velocities per key" and "1,200 recorded samples per key" from the Bösendorfer Imperial 290-755 — Sound On Sound called this "a 500 percent technical improvement on other sound companies' best efforts"), and physical-modeling instruments like Pianoteq render all 127 continuously. This is why a flat, single-velocity MIDI part sounds synthetic no matter how good the piano — you're only triggering one timbre.

2. **The two hands are never perfectly synchronized, and the melody leads.** Werner Goebl's peer-reviewed study (*J. Acoust. Soc. Am.* 110(1):563–572, July 2001, "Melody lead in piano performance: expressive device or artifact?") found that "an emphasized voice (the melody) tends to be played not only louder than the other voices, but also about 30 ms earlier (melody lead)," rising "up to 40–50 ms" when the melody is strongly emphasized. Whether deliberate or a by-product of higher velocity, the practical takeaway is identical: voice the top note louder and slightly earlier.

3. **Pedaling is a performance, not a switch.** Real pianists change the pedal *just after* each new harmony ("syncopated"/legato pedaling) to connect without blurring. In MIDI this is CC64; drawn as continuous data it also supports half-pedaling. The single most common fake-piano error is leaving CC64 down across chord changes (mud) or never using it (dry).

4. **Intensity is built from texture and register, not only velocity.** Adding octaves in the bass, fuller/wider right-hand voicings, moving up the keyboard, and faster subdivisions all raise perceived intensity — the core mechanism behind worship "builds."

5. **Low close intervals sound muddy.** Keep thirds and dense voicings above roughly C3; below that, use root, root-fifth, or octaves only. When a bass guitar is present, the pianist should move up and thin out (a documented worship-band convention: "play up an octave," "don't use your left hand").

## Details

### 1. How the piano works and how it maps to MIDI

**The 88-key range and MIDI note numbers.** A standard piano runs from **A0 to C8**. In the common DAW/MIDI convention these map to **MIDI note 21 (A0) up to 108 (C8)**, with **middle C = C4 = MIDI note 60** and A4 (concert-pitch A440) = MIDI 69. A handy identity: on an 88-key piano, **MIDI note number = physical key number + 20** (key 1 = A0 = MIDI 21; key 40 = middle C = MIDI 60; key 88 = C8 = MIDI 108). Each semitone multiplies frequency by 2^(1/12) ≈ 1.05946; middle C ≈ 261.63 Hz.

*Octave-naming ambiguity.* MIDI note 60 is labeled **C4** by most DAWs and the Acoustical Society of America / Yamaha convention, but the older General MIDI convention and some software (Cubase, older Roland/Akai gear) call it **C3**, and a few call it C5. The MIDI *number* (60) is unambiguous; the octave *label* is not. When a converted part lands an octave off, it's almost always this C3/C4 mismatch — a 12-semitone shift, not a mystery. Reference anchors to memorize: **A0=21, C1=24, C2=36, C3=48, C4/middle C=60, C5=72, C6=84, C7=96, C8=108.**

**Velocity → loudness AND tone.** MIDI Note-On carries a 7-bit velocity 0–127 (velocity 0 = Note-Off, so 1–127 are usable). On a real piano a faster hammer strike is both louder and brighter (more high harmonics). Sample libraries reproduce this with **velocity layers** — discrete recordings at increasing dynamics: Addictive Keys ~12, Ivory II grands up to 18–20, Keyscape up to 32, Embertone Walker 36, VSL Vienna Imperial up to 100. More layers = smoother timbral transitions. Cheaper libraries fake it with a single loud sample plus a velocity-controlled low-pass filter (softer = darker), which is why they sound "off" — the timbre change is a filter, not a real pp recording. Physical-modeling instruments (Pianoteq, Roland V-Piano) synthesize the tone in real time, giving genuinely continuous response across all 127 velocities. Note a practical trap flagged in UA's Ravel manual: the very top velocity layer is a "braced-fingers" maximum that sounds unnatural in normal chordal playing — many budget controllers fire velocity 127 too easily, so avoid maxing everything out.

**The three pedals and their MIDI CCs.**
- **Sustain / damper — CC64 (right pedal).** Lifts all dampers so struck strings ring and *all* strings resonate sympathetically. The "big one." Strictly per spec CC64 is on/off (0–63 = up, 64–127 = down), but libraries that support **half-pedaling** (Ivory, Garritan CFX with "Partial Pedaling" enabled, VI Labs, Pianoteq's progressive pedal) respond to continuous 0–127 values. Whether a DAW lets you draw continuous CC64 is a DAW/instrument limitation, not a MIDI one — you can pencil in continuous values.
- **Sostenuto — CC66 (middle pedal).** Sustains only the notes already held when the pedal goes down; everything played after is unaffected. Used for holding a bass pedal-tone while the hands move freely above it.
- **Una corda / soft — CC67 (left pedal).** On a grand, physically shifts the action so hammers strike two strings instead of three and contact softer felt. Invented by Bartolomeo Cristofori (first appearing as a hand stop on his 1722 piano), the una corda "primarily modifies the timbre, not just the volume, of the piano" — it produces a warmer, muted color, not merely a quieter sound. Premium libraries include dedicated una-corda samples with their own release trails (VI Labs Modern D, Ravenscroft 275, Synthogy Ivory) precisely because that tonal color can't be faked by lowering volume.

**Key release, dampers, sympathetic resonance.** When you release a key, its damper drops onto the string and the note stops — modeled in MIDI by Note-Off. Good libraries add **release samples** (the damper-drop "chuff" and residual string ring, triggered by note length and velocity) and **key-off/pedal noise**. **Sympathetic resonance** — undamped strings vibrating in sympathy with struck ones, strongest with the pedal down — is a major realism cue. Sample libraries capture it with pedal-down sample sets and "harmonic resonance modeling" (Synthogy's term); Pianoteq models it physically, including the **duplex scale** (the shimmering undamped string segments) and **re-pedaling** (re-catching a still-ringing note by pressing the pedal after the strike). Some producers even side-chain a sampled piano into Pianoteq purely for its resonance engine.

### 2. The left hand / bass line

**Common patterns by style:**
- **Single root notes** — simplest, safe foundation (worship "bass note" pattern).
- **Root–fifth** — adds depth without clutter; ubiquitous in pop and worship. Works for major and minor since root+5 is common to both.
- **Octaves** — reinforces bass, strengthens rhythm; classical, pop, blues.
- **Broken chords / arpeggios** — spread chord tones for flowing textures; ballads, romantic styles, new age.
- **Alberti bass** — classical low-high-middle-high pattern (e.g., C-G-E-G); gentle motion under a melody.
- **Stride** — low bass note on beats 1/3, chord jump up on 2/4; ragtime, swing.
- **Walking bass** — stepwise/scalar quarter notes; jazz, blues.
- **Block chords** — full chords in the left hand; hymns, ballads.
- **Ostinato** — a repeating rhythmic/melodic bass figure; cinematic, minimalist.

**Harmonic and rhythmic role.** The left hand is the bass player + rhythm section of a one-person band: it defines the harmony's root motion and drives the pulse. A useful mental model from the pedagogy: left hand = bass/drums, right hand = singer/guitars; if both are busy all the time it sounds cluttered.

**Voicing and the "mud zone."** Playing a full close-position triad low sounds muddy because closely-spaced intervals below a certain pitch beat against each other and against the harmonics. Practical rules from multiple sources: **avoid full triads and close thirds in the lowest register; keep the bottom note of a left-hand voicing roughly at or above C2–C3, and dense/close voicings above ~C3.** Jazz rootless-voicing pedagogy formalizes this with the "rule of thumb": keep the lowest note of a left-hand voicing between **C3 and middle C (C4)** — lower gets muddy, higher gets thin. (This is a real acoustics issue: mud lives roughly 150–400 Hz and below; low-interval-limit charts codify how low each interval can go before it turns to mush.)

**Interacting with a real bass instrument.** When a bass guitar is present, the pianist's left hand should get out of the way — play sparser, higher, or drop out entirely. This is standard worship-band guidance ("play up an octave so you don't fight the guitar," "don't use your left hand if there's a bass player") and jazz practice (leave the root to the bassist; use rootless voicings in the tenor register C3–A4). In MIDI terms: if your arrangement already has a bass track, thin the piano's left hand above ~C3 and let the bass own everything below.

**Timing/dynamics vs. the right hand.** The left hand is generally quieter than the melody and, per the melody-lead research, tends to land slightly *behind* the melody's top note. It usually keeps steadier time (the classical/Chopin rubato model: left hand steady, right hand flexes).

### 3. The right hand / melody

**Melody-on-top voicing.** The core skill: the melody (usually the top note of the right hand) must be **louder** than the notes beneath it, even within a single chord struck by one hand. Pedagogy calls this "voicing." In MIDI you simply assign the top note a higher velocity than the inner voices. Balance rule from the literature: melody louder/brighter, accompaniment quieter — a listener instantly senses when this balance is "off" even if they can't name why.

**Voicings, inversions, color tones.** Right-hand chords use inversions to keep smooth voice leading and to place the melody on top. Pianists add color tones (add9, sus2/sus4, 6ths, maj7) — very characteristic of worship (sus chords, add9) and jazz (9/11/13 extensions). **Drop-2 voicings** (take the 2nd-from-top note down an octave) are the standard way to open up a four-note chord so it isn't muddy and the melody breathes; the bottom note sits in the left hand, the top three in the right.

**Phrasing.** Real melodic lines are shaped: crescendo into the peak of a phrase, decrescendo at the end; **agogic accents** (lengthening an important note); **rubato**; and "breathing" (tiny time/space at phrase ends). In MIDI, shape a phrase by drawing a velocity arc across its notes rather than leaving them flat.

**Dynamic independence of the hands.** A hallmark of good playing: forte in one hand, piano in the other — and even within the right hand, the melody finger plays louder than the accompaniment fingers. This is the single most important thing to replicate: never give melody and accompaniment the same velocity.

**Grace notes, ornaments, rolled chords.**
- **Rolled (arpeggiated) chords:** pianists rarely strike all notes simultaneously; they roll bottom-to-top. In MIDI, offset each note's start. A subtle, "not perfectly stacked" roll is ~**1–5 ms per note**; an audible hand-roll is ~**10–25 ms per note**; a deliberately expressive roll can go higher (up toward ~50 ms between notes). Roll from the lowest note up so the melody note (top) arrives last — or, for melody-lead emphasis, treat the melody note separately and let it lead.
- **Grace notes:** an **acciaccatura** (slashed, "crushed") is played as short as possible *before* the beat, with the main note landing *on* the beat; an **appoggiatura** is longer, played *on* the beat taking about half (or two-thirds of a dotted note) the main note's value. There's no universal millisecond standard — it's tempo/style dependent — but a documented reference is Dorico's default short grace note ≈ 1/4 of a 120-BPM quarter note ≈ **125 ms**. For pop/worship MIDI, placing a grace note ~30–125 ms ahead of the beat works depending on tempo.

### 4. Sustain and pedaling (in depth)

**What the damper pedal does.** Pressing it lifts every damper so (a) struck notes keep ringing after you release the keys, (b) you can connect notes your fingers can't physically join (legato), and (c) all strings resonate sympathetically, enriching tone. As Anton Rubinstein put it, "the pedal is the soul of the piano."

**Syncopated / legato pedaling — the key technique.** The beginner instinct is to press the pedal *with* the chord; this smears harmonies together. Correct technique: play the new chord, then press the pedal *just after* (a fraction of a second later), and lift the pedal exactly as the next chord sounds — "the foot goes up when the hand goes down." This "clears" the previous harmony so each chord rings cleanly. **Change the pedal on every harmony change.** Debussy's warning still holds: "abusing the pedal is only a means of covering up a lack of technique, and… making a lot of noise is a way to drown the music you're slaughtering."

**Representing pedaling in MIDI.**
- **On/off:** write CC64 = 127 to press, CC64 = 0 to release.
- **Timing:** to emulate syncopated pedaling, place the CC64 = 0 (lift) *exactly at or a hair before* the new chord's Note-On, then CC64 = 127 (re-press) ~20–60 ms *after* that Note-On. This is the difference between a pro-sounding MIDI piano and a muddy one.
- **Half-pedaling:** on libraries that support it, draw continuous CC64 values (e.g., ~50–90) for partial damper contact — a subtle sustain that decays faster, useful for thinning texture.

**Pedal vs. fingers (note durations).** You can hold a note two ways: physically overlap the MIDI note durations (finger legato / "finger pedaling," e.g., holding Alberti-bass notes into each other) or lift the fingers and let CC64 sustain them. Both matter: overlapping note-offs create finger legato independent of the pedal, while CC64 governs the wash. Program them separately — don't rely on the pedal to paper over notes that end too early, and don't let both stack into mud.

**Resonance and color.** Pedal-down playing should trigger the library's sympathetic-resonance/pedal-down samples (or Pianoteq's modeled resonance). Una corda (CC67) adds a distinct softer, felt-like *color* — reach for it in intimate verses/intros, not just to get quieter.

**Common pedal mistakes (and fixes):**
- *Pedal down too long across chord changes* → muddy blur. Fix: lift CC64 at every harmony change.
- *No pedal at all* → dry, disconnected, "typed-in." Fix: add legato pedaling under sustained/ballad sections.
- *Pedal pressed exactly with the chord* → smears the attack. Fix: press ~20–60 ms after the Note-On.
- *Pedal always fully down* → no dynamic/textural contrast. Fix: clear it, use half-pedal and pedal-up passages for clarity.

### 5. Intensity / dynamics (in depth)

**Dynamic levels → MIDI velocity.** Musical dynamics (pp–ff) are *relative*, and every library maps them differently, so use your ears — but a widely-cited starting map comes straight from Apple's Logic Pro step-input manual: "There are eight velocity values—represented by the traditional volume indicators ppp, pp, p, mp, mf, f, ff, and fff. These correspond to MIDI velocity values 16, 32, 48, 64, 80, 96, 112, and 127, respectively." This is corroborated by academic MIDI datasets:

| Dynamic | Logic value | Common working range |
|---|---|---|
| ppp | 16 | 1–16 |
| pp | 32 | 16–32 |
| p | 48 | 32–48 |
| mp | 64 | 48–64 |
| mf | 80 | 64–80 |
| f | 96 | 80–96 |
| ff | 112 | 96–112 |
| fff | 127 | 112–127 |

Note the ceiling: fff–fffff all collapse to 127. Pianoteq's interface treats the 8 marks (ppp–fff) as roughly equidistant across 0–127. Different keyboards output different ranges (some cheap controllers only span ~25–105), so a per-instrument **velocity curve** is often needed to match your controller and the library.

**Velocity curves.** A velocity curve remaps incoming velocity to the timbre/loudness you want (linear, logarithmic, or custom). Most serious pianos (Pianoteq, Ravenscroft, Ivory) include an editable curve and a calibration assistant. If your programmed part feels too soft or too aggressive across the board, adjust the curve rather than re-editing every note.

**Shaping across a phrase and a whole song.** Draw velocity arcs across phrases (crescendo to the peak, ease off at cadences). Across a song, use **terraced dynamics by section** — the worship "build":
- **Intro:** sparse, soft (pp–p, vel ~30–50), often una corda / open voicings.
- **Verse:** intimate (p–mp, ~40–64), simple left hand, space for the vocal.
- **Chorus:** full (f–ff, ~90–120), octaves in the bass, fuller/wider voicings, higher register, more pedal.
- **Bridge:** either pull *way* back (breakdown to pp) or push to the song's climax — contrast is the point.

**Accents and sforzando.** Bring out an important note by spiking its velocity ~15–30 units above its neighbors (a documented voicing trick is to also play it a few ms early). Sforzando = a sharp single-note accent, i.e., a local velocity spike.

**Intensity beyond velocity.** Crucially, loudness is only one lever. Perceived intensity also rises with **texture** (add octaves, thicker chords, more notes), **register** (higher = brighter/more intense), **range/spread** (wider spacing between hands), **rhythmic density** (eighths → sixteenths, arpeggios), and **pedaling** (more sustain = bigger wash). Worship builds lean heavily on these: a chorus can feel huge even without much velocity increase if you add bass octaves, widen the right hand, and move up the keyboard.

### 6. Humanization techniques

**Timing humanization (jitter).** Real playing is never perfectly quantized. Apply small random timing offsets: DAW defaults are instructive — **Logic's Humanize randomizes by ~10 ticks; Reaper guides suggest 10–20 ticks** for position. In milliseconds that's roughly **±4–10 ms**. Keep it subtle; dedicated humanizer plugins allow up to ±100 ms but that's extreme. Use lighter jitter on exposed melody, slightly more on inner voices.

**Hand-spread (melody lead).** The two hands aren't locked together. Per Goebl/Palmer/Repp, the melody's top voice typically leads the accompaniment by **~20–30 ms** (rising to 40–50 ms with strong emphasis). Implement by nudging the top melody note ~20–30 ms earlier than the bass/inner notes on beats where you want emphasis (and let the melody be louder, which on a real piano partly *causes* the lead).

**Rolled vs. block chords.** As above: don't stack chord notes on the identical tick. Spread ~1–5 ms for a "natural, not-perfectly-together" block chord, 10–25 ms for an audible roll, bottom-to-top.

**Velocity humanization.** Never repeat identical velocities. Randomize ±3–8 units around your target, and make sure the *structural* differences (melody > accompaniment, downbeats > offbeats) are larger than the random jitter so the shaping still reads.

**Rubato.** Expressive push/pull of tempo. Two ways to implement: (1) a **tempo map** (draw tempo changes — slow into cadences, push into climaxes), which moves everything together; or (2) note-timing offsets that flex the melody while the left hand stays steadier (the classical Chopin model). Ballads and classical want more rubato; anthemic 4/4 worship and pop want a steadier grid with only micro-timing.

**Note duration / overlap.** Legato = overlap consecutive note-offs into the next note-on (finger legato). Staccato = shorten durations well below the notated value. Vary release times slightly (±10–20 ticks) as part of humanization. Overlapping is also how you get finger-pedaling on Alberti/broken-chord figures without CC64.

**Voice leading / inner voices.** Keep inner voices moving smoothly (small steps, held common tones) rather than jumping in parallel. In code, treat each voice as its own line so inner voices can be shaped and timed independently.

### 7. Style / genre considerations

- **Worship / contemporary Christian (primary use):** open, sustained voicings; sus2/add9 color; arpeggios and "pad"-style sustained chords; strong dynamic builds by section. Common keys: G, C, D, E (guitar-friendly). Two feels: the **6/8 (or 12/8) ballad** (compound triplet feel, ~50–75 BPM, wave-like, for reflective/response moments — think "Goodness of God," "Reckless Love") and the **4/4 anthem** (~80–110 BPM, steady, congregational — the most common worship range). Left hand often just roots/octaves/fifths; when a full band plays, thin the left hand and let bass + pads carry the low end. The 6/8 feel and section-based dynamics are exactly where this connects to your guitar and drum reports: count 6/8 "in two" with triplet subdivisions, and share the same terraced-dynamics and micro-timing logic across all three instruments.
- **Pop / ballad:** block chords or arpeggios under a lyrical melody, melodic fills between vocal phrases, generous but cleared pedal.
- **Classical:** widest dynamic range (true pp to ff), complex pedaling (legato, half, flutter), significant rubato, precise articulation.
- **Jazz (brief):** rootless left-hand voicings (Bill Evans A/B shapes, 3-5-7-9 or 7-9-3-5, kept C3–C4), left-hand comping, walking bass, extended/altered chords, swing (delay the offbeat eighth). Leave roots to the bassist.
- **Gospel (brief):** full chords, fast runs and fills, walk-ups/walk-downs (Ray Charles-style dominant→tonic moves), bluesy color, wide dynamics.
- **New age / cinematic:** sustained, arpeggiated, ambient; lots of pedal and resonance, slow evolving dynamics, felt/una-corda tones.
- **Boogie / blues / stride (brief):** driving left-hand ostinato (boogie bass: root-3-5-6-♭7) or stride (bass note + chord jump), swung, energetic.

### 8. Practical MIDI implementation and tools

**Concrete starting settings.**
- **Velocity by dynamic:** pp ~30, p ~45, mp ~60, mf ~75, f ~95, ff ~112 (adjust to your library by ear).
- **Melody vs. accompaniment:** melody +15 to +30 velocity above inner voices; bass typically between (supportive, not louder than melody).
- **Hand-spread (melody lead):** top melody note ~20–30 ms early on emphasized beats.
- **Rolled-chord spread:** 1–5 ms (subtle) to 10–25 ms (audible), bottom-to-top; expressive rolls up to ~50 ms.
- **Timing jitter:** ±5–10 ms (≈ ±5–10 ticks at 480 PPQ near 100–120 BPM).
- **Velocity jitter:** ±3–8 units.
- **Pedal:** CC64=127 pressed ~20–60 ms *after* the chord; CC64=0 at the next harmony change.

**Tick math (essential reference).** Formula: **ticks = ms × PPQ × BPM ÷ 60000.** A quarter note always equals PPQ ticks (480 or 960); its duration in ms = 60000 ÷ BPM.

At **120 BPM** (quarter = 500 ms):
| ms | 480 PPQ | 960 PPQ |
|---|---|---|
| 10 ms | 9.6 ticks | 19.2 ticks |
| 20 ms | 19.2 ticks | 38.4 ticks |
| 30 ms | 28.8 ticks | 57.6 ticks |
| 50 ms | 48 ticks | 96 ticks |

At **70 BPM** (worship ballad; quarter = 857 ms):
| ms | 480 PPQ | 960 PPQ |
|---|---|---|
| 10 ms | 5.6 ticks | 11.2 ticks |
| 20 ms | 11.2 ticks | 22.4 ticks |
| 30 ms | 16.8 ticks | 33.6 ticks |
| 50 ms | 28 ticks | 56 ticks |

So near 120 BPM at 480 PPQ, **1 tick ≈ 1 ms** — a convenient rule of thumb.

**How DAW/MIDI tools help.** DAWs offer velocity and timing randomization (Logic's MIDI Transform → Humanize; Reaper's randomize; Cubase's editors), swing/groove templates, pencil-drawing of CC lanes (draw CC64 pedal shapes, CC11 expression), and tempo maps for rubato. Draw pedal as its own automation/CC lane. Use groove/quantize strength at ~50–65% rather than 100% to keep some human looseness.

**How sample-based virtual pianos work (described generally).** They record each note at many velocity layers (12–100), often with multiple "round robins" (alternate takes) to avoid the "machine gun" effect on repeats, plus release samples, pedal/key noise, una-corda samples, and sympathetic/pedal-down resonance. Examples and their emphases: **Native Instruments Noire** (Nils Frahm's Yamaha CFX, "Particles" engine, felt option), **Alicia's Keys / The Gentleman** (Kontakt pianos), **Spitfire** pianos (intimate/felt textures), **Synthogy Ivory II/3** (up to 18–20 layers, harmonic-resonance modeling, half-pedal, una corda), **Garritan CFX** (Abbey Road Yamaha CFX, partial pedaling), **VSL Vienna Imperial** (Bösendorfer Imperial 290-755, up to 100 velocity layers), **VI Labs Ravenscroft 275 / Modern D** (fully sampled una corda, release trails, half-pedal, repedal), **Keyscape** (36 keyboards, up to 32 layers), and **Modartt Pianoteq** (physical modeling — no samples, continuous velocity, modeled sympathetic resonance, duplex scale, 10 pedal types, progressive/partial sustain, tiny footprint).

**Programmatic generation (Python: `mido` / `pretty_midi`).** General strategy:
- **Model each hand as a separate voice/track** (or at least separate note lists) so you can shape velocity and timing independently. In `pretty_midi`, create one `Instrument` and append `Note(velocity, pitch, start, end)` objects; times are in seconds (easy), so ms offsets = start ± 0.020, etc. In `mido`, work in ticks with `ticks_per_beat` (set 480 or 960) and the formula above.
- **Hand-spread:** give melody notes a `start` ~0.02–0.03 s earlier than the bass on emphasized beats.
- **Rolled chords:** for a chord, offset each note's `start` by an increasing few ms bottom-to-top (e.g., +0.000, +0.008, +0.016, +0.024).
- **Velocity distribution:** set melody (top) velocity higher than inner voices; draw from a distribution (e.g., target ± random 3–8) so no two are identical. Keep structural gaps (melody > accompaniment) bigger than the noise.
- **Pedal:** add `ControlChange(number=64, value=127, time=t+δ)` shortly after each chord's onset and `value=0` at the next harmony change; use continuous values for half-pedal on supporting instruments. (`pretty_midi` even has a `pedal_threshold` for how it interprets CC64 when rendering piano rolls — default treats ≥64 as down.)
- **Humanization:** add small random jitter to every `start`/`end` (±0.005–0.010 s) and to velocities.
- **Dynamic shaping:** scale a section's base velocity by section (verse ×0.6, chorus ×1.0) and apply a per-phrase velocity envelope.

**Common mistakes that make programmed piano sound fake — and the fix:**
| Mistake | Why it sounds fake | Fix |
|---|---|---|
| All chord notes on the exact same tick | No real hand does this | Spread 1–25 ms bottom-to-top |
| Identical velocities | Machine-flat, no life | Randomize ±3–8; vary by beat |
| Melody = accompaniment velocity | Melody disappears | Melody +15 to +30 units |
| No pedal, or pedal always down | Dry, or muddy wash | Draw CC64, clear on chord changes |
| No dynamic shaping | No phrasing or build | Velocity arcs + terraced sections |
| Perfect quantization | Robotic | ±5–10 ms / tick jitter, ~50–65% quantize |
| Muddy low close voicings | Boomy, unclear | Roots/5ths/octaves low; thirds above C3 |
| Both hands perfectly synced | Unnaturally tight | Melody leads ~20–30 ms |

### 9. Cross-Validation Against MAESTRO

To check the numbers above against real captured performances rather than cited papers and
vendor tables alone, 150 files were sampled from Google Magenta's **MAESTRO v3.0.0** dataset
(200+ hrs of Yamaha Disklavier recordings from the International Piano-e-Competition,
CC BY-NC-SA, `magenta.tensorflow.org/datasets/maestro` — MIDI-only download is 56MB, not the
often-quoted 101GB audio+MIDI bundle) and parsed with `mido` against
`midi_builder/humanize/piano.py`. Chord events were found by clustering note onsets within
50ms; for each cluster, the highest-pitch note was treated as a proxy for "the melody note"
(an imperfect proxy in contrapuntal/fugal passages, noted below).

- **Chord roll spacing — confirmed.** Across 416,525 per-step onset deltas within 228,027
  chord clusters, the median |step| was 10.4 ms (mean 13.7 ms) — squarely inside
  `ROLL_AUDIBLE_MS_PER_NOTE` (10–25 ms). 29.5% of clusters were essentially block chords
  (<10ms total spread), consistent with real players mixing tight and rolled chords rather
  than rolling everything.
- **Roll direction is not reliably bottom-to-top — open question.** The *signed* per-step
  delta averaged slightly negative (mean −2.5 ms, median −2.6 ms) rather than solidly
  positive, meaning ascending (bottom-to-top) and descending rolls occur in real playing at
  close to a 50/50 mix, not the fixed always-ascending order `roll_chord` currently applies.
  Worth a future revision (a direction parameter or randomized order) rather than an
  immediate change here.
- **Melody lead — directionally confirmed but weaker and less universal than assumed.** Among
  clusters where the top note actually led the rest (62.8% of all clusters — i.e. more than a
  third of the time it did *not*), the median lead was 12.6 ms and the mean 15.6 ms (p90 =
  33.3 ms) — real leads do reach into `MELODY_LEAD_MS`'s 20–30 ms band at the expressive end,
  but the typical case runs lower, and `voice_melody` currently applies a 20–30 ms lead to
  *every* cluster unconditionally rather than the ~63%-of-the-time, smaller-median behavior
  seen here. This is consistent with the doc's own existing caveat that Goebl (2001) considers
  the lead partly a "velocity artifact" of striking louder notes rather than a deliberate
  separate timing choice — the real data doesn't contradict `MELODY_LEAD_MS`, but doesn't
  fully justify applying it as a certainty either.
- **Melody velocity boost — real data runs lower than the current range; flagged, not changed.**
  Median boost of the top note over the rest of its cluster was 10.0 (mean 9.5), below the
  entire `MELODY_VELOCITY_BOOST` range (15–30), across a very large sample (228,027 clusters).
  This is a cleaner signal than most findings in this section (single instrument, large n,
  same Goebl-studied phenomenon) — but MAESTRO is virtuosic concert/competition repertoire
  (Beethoven, Chopin, contemporary concert works), a different texture and playing style from
  the pop/worship-style arrangements this module mostly targets, and the top-note-of-cluster
  proxy is noisier in contrapuntal writing than in simple melody+accompaniment textures.
  Recorded as a real, well-powered data point suggesting the current boost may run high —
  not acted on here given the genre mismatch.
- **Sustain pedal timing and shape — the current on/off model doesn't match real pedaling; the
  clearest finding of this pass.** MAESTRO's Disklavier captures continuous CC64 ramps (e.g. a
  press observed as 127→117→111→107→103→98→93→85→79→73→69...), not the instantaneous 0/127
  jumps `generate_pedal_cc` emits. Measuring the time each ramp crosses the halfway point
  (value 64) relative to the nearest chord onset: median press-crossing delay was 102 ms
  (mean 116 ms, p10 = 26 ms) — noticeably slower than `PEDAL_PRESS_DELAY_MS` (20–60 ms), though
  the fast end of the real distribution does fall in that band. Median release-crossing
  occurred 70 ms *before* the next chord's onset (mean 99 ms) — much earlier than
  `PEDAL_LIFT_LEAD_MS`'s "at or a hair before" (0 ms) assumption. Both numbers are inflated by
  the fact that real pedal motion is gradual (the crossing-64 method partly measures ramp
  *duration*, not just reaction time), which is itself the headline finding: this project's
  existing caveat that "many libraries treat CC64 as on/off; check whether yours supports
  partial pedaling" is worth taking seriously in the *generator*, not just the playback
  library — `generate_pedal_cc` producing only discrete 0/127 pairs is a real simplification
  gap relative to how a real damper pedal moves. A ramped/continuous CC64 model (already
  partially anticipated by `PEDAL_HALF_VALUES`) is a more promising next step than retuning
  the two delay constants in isolation.

## Recommendations

**Stage 1 — Get the fundamentals right (do these first, biggest payoff):**
1. Separate left and right hands into independent voices in your generator.
2. Make the melody louder (+15–30 velocity) and nudge it ~20–30 ms early on emphasized notes.
3. Never stack a chord on one tick — spread 1–25 ms bottom-to-top.
4. Add CC64 pedal, pressed just after each chord and cleared at every harmony change.
5. Keep low voicings sparse (roots/fifths/octaves below C3).

**Stage 2 — Add expression:**
6. Apply per-phrase velocity arcs and terraced dynamics by song section (verse soft, chorus full).
7. Add ±5–10 ms timing jitter and ±3–8 velocity jitter everywhere.
8. Use texture/register/density — not just velocity — to build choruses.

**Stage 3 — Polish:**
9. Add rubato via a tempo map on ballads; keep anthems steady.
10. Tune the library's velocity curve to your controller/target.
11. Layer in una corda (CC67) for intimate sections and rely on the library's resonance/release samples (or Pianoteq) for realism.

**Benchmarks that change the approach:** If a bass guitar/track is present, thin the left hand above C3 and stop doubling roots. If the library lacks sympathetic resonance or una corda, consider Pianoteq (as a resonance side-chain or standalone) or a library that samples them. If your controller only outputs a narrow velocity band, fix it at the velocity-curve stage rather than editing notes.

## Caveats
- **Dynamic-to-velocity maps are approximate and library-specific.** The Logic table is a convention, not a law; every piano responds differently, and CC1/CC11 (where used) interact with velocity. Trust your ears.
- **The "melody lead" (~30 ms) may be partly a by-product of higher velocity rather than a deliberate timing choice.** Goebl (2001) found "the melody lead decreases almost to zero at the finger-key level, which supports the velocity artifact hypothesis" — pianists "initially strike the keys simultaneously; it is only different velocities that make the hammers arrive at different points in time." Practically it doesn't matter — voicing the melody louder *and* slightly early both help — but don't over-exaggerate the offset.
- **The rolled-chord "20–50 ms" figure is the loose/expressive end of a continuum**; the tightly-documented values are 1–5 ms (subtle) and 10–25 ms (audible). Grace-note timing has no universal ms standard — it's tempo/style dependent (the ~125 ms figure is Dorico's default reference, not a rule).
- **Half-pedaling and continuous CC64 depend on the instrument and DAW.** Many libraries treat CC64 as on/off; check whether yours supports partial pedaling before drawing continuous values.
- **Numbers here are starting points, not targets to hit exactly.** The goal is believable *variation*, so treat every value as a center around which to randomize.