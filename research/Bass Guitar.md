# Humanizing Bass Guitar in MIDI: A Complete Technical Guide (Upright & Electric)

## TL;DR
- **The single biggest lever for believable MIDI bass is locking notes to the kick drum and varying velocity/timing slightly around it** — bass and kick form the groove's "pocket," so program the bass against the drum part (usually sharing the kick's quarter/half/whole-note "groove points"), then add human-scale variation of roughly ±10 ticks (~±10 ms) in timing and ±10–20 velocity steps.
- **Match technique to program and articulation, not just notes:** fingerstyle (GM program 34/warm), pick (GM 35/bright & even), slap-pop (GM 37–38/percussive, high-velocity), fretless (GM 36/slides & vibrato via pitch bend), and upright/acoustic (GM 33/short decay, fast note-offs). Use keyswitches and legato/slide samples in modern virtual basses (Trilian, MODO Bass 2, Ample Bass, Scarbee, EZbass) rather than one static patch.
- **Genre drives the pattern:** root-on-the-kick eighths for rock/pop, root–fifth two-beat for country/bluegrass/worship, quarter-note walking for jazz/blues, syncopated 16ths with ghost notes for funk/R&B/gospel, and the dotted-quarter anticipation ("and of 4") for bossa/samba. Dead/ghost notes (velocity ~1–20, very short) and slides (pitch bend at ±12-semitone range) are the details that sell realism.

---

## Key Findings

1. **Bass is a transposing, low-register instrument** whose open strings map to specific MIDI numbers. On a 4-string in standard tuning the open strings sound at E1, A1, D2, G2 = **MIDI notes 28, 33, 38, 43** (C4 = middle C = MIDI 60 convention). A 5-string adds low B = B0 = MIDI 23. Practical range runs roughly MIDI 23–67.
2. **The bass-kick relationship is the foundation of groove.** The rule of thumb from working players and engineers: the quarter, half, and whole notes should hit with the kick, while either instrument may add independent eighths/sixteenths. "In the pocket" means bass and drums feel married in time.
3. **Micro-timing is measured in tens of milliseconds.** Research shows trained musicians place "pushed," "on," and "laid-back" feels within about ±10–40 ms, and expressive "participatory discrepancies" are typically under ~50 ms. In MIDI at 480 PPQ, that's roughly ±5–20 ticks.
4. **Velocity and articulation carry the "who's playing" information.** Picked bass is brighter and more consistent; fingerstyle is warmer with natural pluck-to-pluck variation; slap/pop is percussive and loud; ghost/dead notes are very quiet and short.
5. **Slides are represented with pitch bend or overlapping legato notes**, using a ±12-semitone bend range for flexibility, with stepped bend for fretted "over-the-frets" slides and continuous bend for fretless glissando.
6. **Common fake-sounding mistakes are predictable and fixable:** notes not locked to the kick, identical repeated velocities, no slides/articulation, unrealistic register jumps, over-busy lines clashing with the kick, and everything uniformly staccato or legato.

---

## Details

### 1. How bass instruments work and how they map to MIDI

**Tuning, range, and MIDI note numbers.** The bass guitar is a transposing instrument: it is *written* one octave higher than it *sounds*, so the open low E that reads as E2 on the staff actually sounds at E1 (41.2 Hz) — the same pitch as the lowest E on a piano. Under the most common DAW convention (C4 = middle C = MIDI note 60), the open strings map like this:

| String | Sounding pitch | MIDI note | Frequency |
|---|---|---|---|
| 5-string low B | B0 | **23** | 30.87 Hz |
| 4-string low E | E1 | **28** | 41.20 Hz |
| A | A1 | **33** | 55.00 Hz |
| D | D2 | **38** | 73.42 Hz |
| G (high open) | G2 | **43** | 98.00 Hz |

A 4-string with 24 frets reaches G4 (MIDI 67); a 5-string extends the low end to B0 (MIDI 23); a 6-string adds a high C string (C3, MIDI 48). Practical programming range: **MIDI 23–67**. Note the convention caveat — some hardware (Yamaha and older gear) labels middle C as C3, which shifts the *letter names* down an octave but never changes the *MIDI number*. Program by number (low E = 28) to avoid ambiguity. The **double/upright bass** shares the same tuning and range as the 4-string electric (E1–G2 open, sounding), which is why electric players can cross over.

**Playing techniques and their sonic fingerprints:**
- **Fingerstyle (pizzicato pluck):** alternating index/middle fingers; warm, round tone with natural pluck-to-pluck variation. Plucking near the neck = bassier/warmer; near the bridge = tighter/more treble.
- **Pick/plectrum:** brighter, sharper attack, more consistent note-to-note; cuts through a mix; favored in rock/punk/metal.
- **Slap and pop:** thumb slaps the low strings (percussive "thump"), fingers pop the high strings (snappy "crack"). Larry Graham, who pioneered the technique around 1966 when his mother's band lost its drummer, described his "thumpin' and pluckin'" this way: *"I would thump the strings with my thumb to make up for the bass drum, and pluck the strings with my fingers to make up for the snare drum."* Loud and percussive.
- **Palm muting:** heel of the picking hand dampens near the bridge, producing a short, dark, "thumpy" note — used to emulate upright on electric.
- **Upright pizzicato vs. arco:** pizzicato (plucked) has a soft attack and quick decay — the note "takes a fraction of a second to build in the body and doesn't hang around as long." Arco (bowed) sustains like a cello/contrabass section.

**General MIDI bass programs** (note the classic off-by-one: GM program *numbers* 33–38 correspond to the labels below; DAWs often display them 1-indexed):
- **33 Acoustic Bass** — upright/double bass, short woody decay.
- **34 Electric Bass (finger)** — warm, round, the workhorse.
- **35 Electric Bass (pick)** — brighter, more attack.
- **36 Fretless Bass** — smooth, vocal, "mwah," built for slides.
- **37 Slap Bass 1 / 38 Slap Bass 2** — percussive slap/pop tones.
- (39–40 Synth Bass 1/2 for electronic sounds.)

**Fretless characteristics and pitch bend.** Fretless bass allows continuous pitch — slides, glissando, and vibrato with no fret "steps." In MIDI this is represented with **pitch bend**. Pitch bend is a 14-bit value (0–16383, center 8192). The *semitone* meaning of a bend depends on the instrument's bend-range setting. The default General MIDI bend range is **±2 semitones**, but for bass slides the recommended setting is **±12 semitones (one octave)**, which makes big slides possible. At ±12 semitones, each semitone ≈ 8191 ÷ 12 ≈ **683 pitch-bend units**. In `pretty_midi`, a bend value of 1000 ≈ 0.244 semitones at the default ±2 range, and the helper `semitones_to_pitch_bend(-1.3)` returns −5324.

### 2. Left-hand / fretting-hand technique

**Fretted vs. open, hammer-ons, pull-offs, slides.** Fretted notes let the player control duration precisely (release the finger to stop the note); open strings ring longer and have a distinct timbre. Hammer-ons and pull-offs are *legato* — the second note sounds without a fresh pluck, so in MIDI they are best rendered as **overlapping notes in a legato/mono mode** so the sample engine doesn't re-trigger the attack. Slides come in two flavors:
- **Short slides** between adjacent notes (a "grace" slide into a target).
- **Long position slides** across several frets (dramatic).

Two MIDI methods: (a) **overlapping legato notes** with a very short overlap and glide/portamento time set to minimum; or (b) **pitch bend automation**. For a *fretted* slide you want **stepped** bend (emulating crossing frets); for a *fretless* slide you want **continuous** bend. A practical trick from published MIDI-bass tutorials: at ±12-semitone range, quantize the pitch-bend ramp to 1/32-note triplets and you get exactly 12 even steps in a one-beat octave slide. Always add a **pitch-bend-zero event after the slide** so subsequent notes play in tune.

**Muting and ghost notes.** Left-hand muting (resting fingers across the strings without fretting) produces **dead/ghost notes** — percussive, largely unpitched "clacks" or thumps. They are central to funk, R&B, and gospel and add "a second drum part" inside the bass line. In MIDI they are rendered as **very low velocity (roughly 1–20), very short duration** notes; many virtual basses map dead notes to the lowest velocities or to a keyswitch/ghost mode.

**Duration/sustain differences.** Fretted electric sustains longest and most controllably; fretless sustains similarly but with pitch expression; upright has the shortest natural decay and least sustain control ("more of a tuned thud"). Older country/upright parts have "very little sustain… more of a tuned thud or extension of the kick drum," which is a direct cue for short MIDI note lengths on those styles.

### 3. Right-hand / plucking-picking technique → MIDI dynamics

- **Fingerstyle dynamics:** alternating fingers produce slight, natural velocity variation; a real player accents downbeats and eases on passing notes. Model with velocity values that wobble (e.g., 85, 70, 95, 80 back-to-back on repeated notes).
- **Pick attack:** brighter and more even; velocities cluster more tightly, but still accent beats 2 and 4 (where the snare sits) to "instantly sound pro."
- **Slap/pop:** much more percussive and dynamically extreme — slaps and pops sit at high velocity with big contrast against ghost notes.

**Suggested velocity map (0–127):**
- Ghost/dead notes: ~1–20 (very short)
- Soft fingerstyle ballad: ~40–70
- Normal fingerstyle groove: ~70–100
- Accented downbeats / driving rock: ~100–120
- Slap/pop accents & hard picks: ~115–127

A widely cited programming guideline: set strong downbeats between **120–127** and faster 16th/32nd passing notes between **100–115**, never painting everything at 127 (the "machine-gun" giveaway).

**String choice / position.** The *same pitch* sounds different depending on which string/fret produces it — an open string rings brighter and longer than the same note fretted high on a lower string. Sample libraries that model the neck (Scarbee, MODO Bass) track a realistic left-hand position and pick the string/fret a real player would use; when programming manually, avoid physically impossible jumps and prefer positions a hand could actually reach.

### 4. Locking with the drums (especially the kick) — the core of groove

**The lock.** Bass and kick drum together are the rhythmic-harmonic foundation. The practical rule from working players and engineers: *"the quarter, half and whole notes should be locked together"* with the kick, while "each instrument may add independent 8th or 16th notes." If you can't tell whether a low hit is the bass or the kick, you're locked in. Not every bass note needs a kick under it, and vice versa — but the main "groove points" should coincide.

**Common bass–kick relationships:**
- **Note on every kick hit** — tightest, most locked (rock, pop, worship, EDM).
- **Syncopated against the kick** — bass weaves around the kick (funk, R&B, soul; e.g., long-and-short notes played against a syncopated kick).
- **Walking, ignoring kick placement** — steady quarter notes independent of the kick (jazz).
- **Anticipating the kick by a hair** — bass leads slightly to add drive/push.

**Micro-timing, push and layback (connects to the drum report).** "Pushed" (ahead) feels urgent and driving; "laid-back" (behind) feels relaxed and soulful. The usable window is small: expressive micro-timing lives within roughly **±10–40 ms**, and beyond ~20 ms against quantized/electronic tracks it starts to sound "out of time." In a controlled study by Câmara, Nymoen, Lartillot & Danielsen (*Journal of the Acoustical Society of America* 147(2):1028–1041, 2020), testing 21 expert guitarists and 21 bassists, musicians' "on-the-beat" strokes actually landed slightly *ahead* of the click — *"the mean onset timing of the on-the-beat strokes tended to anticipate the metronome reference… (guitar: M = −16 ms, SD = 9; bass: M = −17 ms, SD = 12)"* — a natural "negative mean asynchrony" (Repp reports 0–30 ms for musicians). The same study found experts could reliably separate "pushed" from "laid-back" by at least 30–40 ms on average. Translate to ticks: at 480 PPQ and 120 BPM, 1 tick ≈ 1.04 ms, so a laid-back bass might sit +5 to +15 ticks behind the grid; a pushed bass −5 to −15 ticks ahead. Reggae, some old country, and slow/heavy funk lay back; punk and driving rock push.

**Pocket.** When two players hit the downbeats together and hold a consistent, unwavering feel, they're "in the pocket" — the music feels like it's "playing itself." In the box, this is why grooving the bass *to the drum MIDI* (not just the grid) matters, and why sidechain concepts exist (see Tools).

### 5. Dynamics / intensity (paralleling the piano and drum reports)

**Dynamic range by intensity.** Soft fingerstyle ballad parts sit low (velocity ~40–70, longer notes, sparse); aggressive slap/pick rock parts sit high (~100–127, shorter, denser).

**Terracing by song section** (the worship/CCM build, which parallels the piano report's texture/register terracing):
- **Intro / quiet verse:** whole notes or roots only; sit out entirely at times. In worship, "don't noodle… just play full, whole low bass notes" and let the room fill up.
- **Verse:** roots, maybe root–fifth, quarter or half notes.
- **Chorus:** eighth notes / busier, fuller, often driving on the root; add octaves.
- **Bridge / climax:** walking lines, fills, octave movement, higher register.

**Building intensity with register, octaves, and density.** Octave jumps and register shifts signal a section change — an "octave slide" up cues the ear that "we're going somewhere," then landing back low anchors the new section. Rhythmic density is the other lever: quarter notes → eighth notes → syncopated sixteenths escalates energy. A common worship device: use the octave above the root "as a snare hit accent" (low note = kick, high note = snare) on slower songs.

**Fills, runs, and turnarounds.** Between sections, bass connects chords with **passing tones** and **walk-ups/walk-downs** into the next root — the same voice-leading logic as walking bass. Keep fills rhythmic rather than overly melodic in supportive genres; the last note before a chord change is typically an approach note (chromatic half-step or scalar) landing on the new root on beat 1.

### 6. Humanization techniques

**Timing humanization.** Bass usually sits *very close* to the kick with minimal deviation — a tight pocket. Apply small random timing offsets: **±10 ticks at 480 PPQ (≈±10 ms)** is a good default for a subtle, human feel ("even just ±10 ticks can add subtle life"). For a laid-back feel, bias the whole part a few ticks *behind* the grid rather than randomizing symmetrically. Use less randomization on bass than on hats/percussion — the bass is an anchor.

**Velocity humanization.** Never repeat identical velocities on a repeated-note pattern (e.g., driving eighth-note roots). Wobble within a band (e.g., ±10–20 around a center), and emphasize downbeats slightly higher, offbeats slightly lower — unless deliberately accenting an offbeat. This mirrors the drum-humanization principle of hitting downbeats a little harder.

**Note length / legato vs. staccato.** Vary note lengths for a musical push-pull — e.g., trim some notes to ~280 ticks and let others ring to ~420 ticks (at 480 PPQ, depending on tempo/style). Long sustained notes = smooth, connected groove (legato chorus driver); short punchy notes = tight, articulate groove. Avoid *everything* staccato or *everything* legato (both read as fake).

**Slides and glissando timing.** A short expressive slide takes roughly **80–150 ms**; program the bend to "land dead center" on the target by the downbeat. One published recipe: bend ±2-semitone range and automate a slide across ~150 ms; or, for larger/precise slides, use ±12 range with stepped or continuous bend depending on fretted vs. fretless. Curve shape matters — a fast-in/settle curve reads as a confident slide; a slow ramp reads as fretless glissando.

**Ghost and dead notes.** Represent the muted "clack"/thump as velocity ~1–20, very short duration, placed just before or after a main note (the "e" or "a" of the beat). In sample libraries these are often on the lowest velocities or a dedicated ghost keyswitch. They "fill in the dead space" and add propulsion without changing the main groove notes.

### 7. Genre-specific bass characteristics

**Rock.** Role: drive and anchor. Pattern: roots (often root–fifth, root-3-root), straight **eighth notes**; accent beats 2 & 4. Technique: pick (brighter, aggressive) or fingerstyle. Density: steady 8ths, sometimes galloping 16ths. Kick relationship: usually a note on every kick, tightly locked; push into chord changes on the "and of 4" for drive. Programming: velocity 100–120 on beats, slight wobble; a little ringing/overlap is desirable ("it's okay to have string noise… rough edges"); pick program (GM 35).

**Pop.** Role: supportive, even, and consistent. Pattern: roots and root–fifth, eighth notes, often slightly *behind* the beat for a mellow feel (Lee Sklar-style even eighths). Technique: pick or one-finger for evenness; fingerstyle for warmth. Density: moderate. Kick: locked, simple. Programming: keep velocities tight but not identical; legato eighths in choruses.

**Worship / contemporary Christian.** Role: foundational layer, deliberately *sparse and non-melodic* — "outline the chords, the root notes, give simple stable rhythm." Pattern: roots, occasional fifths and octaves; whole/half notes in quiet sections. Technique: fingerstyle, soft. Density: low in verses, building to eighths in choruses/bridges. Kick: lock tightly with the kick; the bass "adds melody to the beat, the kick adds punch to the bass note." Programming: terrace by section (sit out → whole notes → quarters → eighths); use octave slides to signal transitions; avoid busy fills. For **6/8 and 12/8 worship ballads**, think in compound pulse — root on the dotted-quarter beat, with the kick, and let notes ring.

**Folk / Americana / acoustic.** Role: minimal, warm, supportive. Pattern: roots and root–fifth, simple; often upright or fretless. Technique: upright pizzicato or fingerstyle electric with flatwounds. Density: low (two-beat or whole notes). Kick: often minimal drums; lock with the kick/foundation. Programming: acoustic bass program (GM 33), short decay, minimal fills.

**Country.** Role: classic root–fifth "two-beat." Pattern: **root on beat 1, fifth on beat 3** (alternating), staying diatonic; walk-ups/walk-downs into chord changes; occasional dead note on the "a" before the beat for bounce. Technique: upright or Fender-style electric with flatwounds/muted tone. Density: sparse, quarter-note-based. Kick: locked to the kick, very steady. Programming: short notes (little sustain), use passing tones sparingly to lead to the next root; don't jump to the new chord's root too early.

**Blues / shuffle.** Role: walking or root-driven shuffle. Pattern: the classic **root–fifth–sixth–flat-seventh** boogie box (1-3-5-6-b7) and walking quarter notes; 12-bar form. Technique: fingerstyle or pick. Density: steady quarters with shuffle/swing feel. Kick: locks with the shuffle. Programming: apply swing (delay the offbeat), keep the b7 for the dominant flavor, walk into changes.

**Jazz.** Role: walking bass — the harmonic and rhythmic engine. Pattern: **steady quarter notes**, one per beat, outlining chords: root on the downbeat of each chord, chord tones (3rd, 5th, 7th) and scale/chromatic passing tones between, with a **chromatic approach note** (half-step above/below) into the next root on beat 4. Avoid repeating the same pitch consecutively. Technique: upright pizzicato, swing feel. Density: constant quarters (or "two-feel": root/fifth on 1 and 3). Kick: **independent** — the walking line ignores exact kick placement; the swing comes from the quarter-note-vs-swung-eighths relationship with the ride. Programming: acoustic bass (GM 33), medium-short notes, subtle timing; accent beats 2 & 4 lightly.

**Bluegrass.** Role: the "heartbeat," the on-beat half of a drummerless rhythm section. Pattern: **two-beat root–fifth** — root on beat 1, fifth on beat 3 — the "oom-pah" that pairs with the **mandolin chop on beats 2 & 4** (the mandolin acts as the snare, the bass as the kick: "boom-chop"). Technique: upright pizzicato. Density: two notes per bar (root & five). Kick: no drums — the bass *is* the low-end timekeeper; lock with the mandolin chop backbeat. Tempo: medium (110–130 BPM) to fast (140–180+ BPM). Programming: acoustic bass, short decay; keep it simple and dead-on time (this directly parallels the drum report's bluegrass "minimal drums + upright bass locked with mandolin chop").

**Funk / R&B.** Role: the most rhythmic, percussive, syncopated bass role. Pattern: syncopated **sixteenth notes** with **ghost/dead notes**, slap/pop accents, octave pops. Technique: slap & pop and/or aggressive fingerstyle. Density: high, 16th-based. Kick: **weaves around the kick** — matched at key points, syncopated between. Programming: big velocity contrast (accents 115–127, ghosts 1–20), tight timing (funk 16ths must be even), swing/humanize lightly; slap program (GM 37) or slap keyswitch. Often laid slightly *back* for heavy funk.

**Gospel (contemporary Black gospel / praise & worship).** Role: busy, melodic, *front-and-center* — the opposite of sparse CCM bass. Andrew Gouché (b. May 27, 1959), referred to on Wikipedia as *"the godfather of gospel bass players"* and called by Marcus Miller *"the most influential bassist in gospel music,"* helped popularize the bass guitar in church music. Pattern: chord-tone and pentatonic-based lines, Mixolydian with blue notes, chromatic **bass runs/walks**, ghost-note 16ths, slides, slap accents; heavy use of the **6-3-2-5-1 turnaround**; flat keys (F, Bb, Eb, Ab, Db). Technique: primarily fingerstyle with slap/thumb accents, slides, dead notes; usually a **5-string** (low B needed for choir-friendly flat keys). Density: high and improvisatory. Kick: deep pocket locked with the kick, filling the 16th grid with ghosts; often sits *back*. The **"shout"/praise break** is a defining feature — a fast, chromatic, continuously moving bassline over a drum/dance breakdown (often starting the chromatic run on the 4 or 5 rather than the 1). Programming: extend the low range to B0 (23)/low Eb; program chromatic runs and dense ghost notes; big dynamic contrast.

**Latin (bossa nova / samba).** Role: laid-back anchor built on **anticipation**. Pattern: the signature **dotted-quarter-plus-eighth** ostinato — root on beat 1, fifth on the "and of 2," fifth on beat 3, and an **anticipation on the "and of 4"** that plays the *next* bar's root a half-beat early (pushing into the next chord). Root and fifth are the whole harmonic vocabulary. Emphasis on beat 2 (from the surdo drum). Technique: upright or electric, often muted/short; ghost notes matter and must not become straight 16ths. Density: two-feel with the dotted-quarter syncopation. Kick: locks with the surdo pattern; the anticipation is the key feel. Tempo: medium; faster = samba. Programming: place the "and of 4" anticipation carefully, keep it relaxed and slightly staccato on the downbeats.

### 8. Practical MIDI implementation and tools

**Actionable settings cheat-sheet:**
- **Velocity by technique/intensity:** ghost 1–20; soft ballad 40–70; normal groove 70–100; accented/driving 100–120; slap/pop & hard pick 115–127. Downbeats higher, offbeats lower.
- **Timing humanization:** ±10 ticks (~±10 ms) at 480 PPQ default; at 960 PPQ that's ±20 ticks. Bias behind the grid for laid-back, ahead for pushed, within a ±10–40 ms window (stay ≤20 ms against electronic tracks).
- **Tick reference (480 PPQ):** quarter = 480, eighth = 240, sixteenth = 120, dotted eighth = 360, dotted quarter = 720. **(960 PPQ:** quarter = 960, eighth = 480, sixteenth = 240.) At 120 BPM: quarter = 500 ms, eighth = 250 ms, sixteenth = 125 ms.
- **Note length:** staccato/dead ≈ 10–40% of the beat; normal ≈ 60–90%; legato ≥ 100% (overlapping). Vary within a part (e.g., 280 vs. 420 ticks at 480 PPQ).
- **Pitch bend for slides:** set instrument bend range to **±12 semitones**; ~683 units per semitone; slide duration ~80–150 ms for expressive slides; stepped bend for fretted, continuous for fretless; reset to 0 after.

**How DAWs and MIDI tools help.** Most DAWs offer velocity and timing randomization (Logic's MIDI Transform → Humanize randomizes position/velocity/length by ~10 ticks; Reaper has a Velocity/Timing Humanizer; Ableton's Velocity MIDI effect sculpts curves). "Groove-locking" the bass to a drum track (extract a groove template from the kick and apply it to the bass) is the single most powerful realism move. **Sidechain compression** — ducking the bass a hair when the kick hits — is a *mixing* technique that reinforces the kick-bass lock and prevents low-end "mud"; it's a companion to (not a substitute for) rhythmic locking.

**Sample-based virtual bass instruments.** These handle articulations far better than a static GM patch:
- **Spectrasonics Trilian** — a *"massive 34 GB core library (ten times the size of Trilogy),"* with *"over sixty different 4, 5, 6 and 8 string Electric basses… in fingered, picked, fretless, slapped, tapped, and muted technique variations,"* played by six bassists, plus an Acoustic Bass built from *"over 21,000 samples."* Its articulations, per Spectrasonics, include *"staccato, legato, sustain, vibrato, slide up, slide down, slide up & down, gliss up, harmonics, FX squeaks, X-notes [dead notes], at multiple velocities with extensive Round-Robin."* **Live Mode** provides key-switching; automatic legato soundsources handle hammer-ons/pull-offs; the velocity of the target note sets slide speed.
- **IK Multimedia MODO Bass 2** — physically modeled (small footprint), models electric, fretless, and **upright** basses; keyswitches for hammer-on/pull-off, legato slide (velocity sets slide speed), muting, ghost mode, harmonics, let-ring; models left-hand position and pluck position; 1000+ pattern grooves.
- **Scarbee basses (in NI Komplete)** — deeply sampled J-Bass/Pre-Bass/MM; dead notes mapped to lowest velocities; whole neck sampled so you choose high/low fret timbre; realistic auto left-hand tracking.
- **Ample Bass** — 14+ articulations, Riffer MIDI engine; palm mutes/dead notes triggered by low note-on velocity below a threshold.
- **Toontrack EZbass** — can auto-generate basslines from drum or keyboard MIDI, extensive keyswitching, audio-to-MIDI.

Common thread: use **keyswitches** to select articulations (finger/pick/slap, mute, slide, harmonic, ghost), enable **legato mode** for hammer-ons/pull-offs and slides (overlapping notes), and let **round-robin** samples prevent the "machine-gun" repeated-note effect.

**Programmatic / code-based generation (Python: `mido`, `pretty_midi`).**
- **Model:** `pretty_midi` stores Notes (pitch, velocity 1–127, start/end in seconds), PitchBend (time, offset −8192..8191), and ControlChange per Instrument; times are absolute seconds (no tick bookkeeping). `mido` works at the message level (`note_on`/`note_off`/`pitchwheel`/`control_change`) with tempo and `ticks_per_beat` (commonly 480).
- **Lock to the kick:** read the drum track's kick hits and place bass note starts at the same times (for the "note on every kick" styles), or at chosen syncopations for funk/jazz. Store the kick onset list, then for each bar generate bass notes whose starts coincide with (or deliberately offset from) those onsets.
- **Velocity distribution:** draw from a distribution rather than a constant, e.g., `velocity = int(clamp(random.gauss(center, spread)))` with center by section and spread ~8–12; bump downbeats +10.
- **Timing humanization:** add a small random offset to each start/end, e.g., ±10 ticks converted to seconds, optionally with a negative bias for "laid-back."
- **Slides via pitch bend:** set the receiving instrument to ±12 semitones; write a ramp of PitchBend events from the start offset to 0 over the slide duration (use `semitones_to_pitch_bend` / `pitch_bend_to_semitones` helpers), then a 0 event after.
- **Ghost notes:** insert extra short, low-velocity (1–20) notes on selected 16th subdivisions between main notes.
- **General strategy:** define per-genre pattern generators (root-eighths, root-fifth two-beat, walking-quarters with chromatic approach, syncopated-16ths-with-ghosts, bossa-anticipation), then apply a shared humanizer (velocity jitter + timing jitter + note-length jitter + occasional slide) as a post-process.

**Common mistakes that make programmed bass sound fake (and the fix):**
1. **Notes not locked to the kick** → align main groove points with the kick; extract and apply a groove template.
2. **No velocity variation** (everything at one value / 127) → wobble velocities, accent downbeats, drop offbeats and ghosts.
3. **No slides/articulation** (especially ignoring fretless slides) → add slides via pitch bend/legato and use keyswitched articulations.
4. **Unrealistic register jumps / impossible positions** → keep motion within a hand's reach; prefer nearby positions; don't leap octaves every note.
5. **Over-busy lines that clash with the kick** → simplify; leave space; in supportive genres play roots and let the kick breathe.
6. **Everything staccato or everything legato** → vary note lengths; match articulation to genre (short for country/upright, legato for pop choruses, mixed for funk).
7. **Ignoring string/tone realism** → choose the right program/library and pluck position; use short decay for upright/acoustic.

---

## Recommendations

**Stage 1 — Get the notes and the lock right (biggest payoff).**
- Choose the correct program/library for the genre (finger 34, pick 35, fretless 36, slap 37, acoustic/upright 33).
- Write the *right pattern* for the genre (root-eighths, root–fifth two-beat, walking quarters, syncopated 16ths, bossa anticipation).
- **Lock the main notes to the kick.** Program against the actual drum MIDI, sharing the kick's quarter/half/whole-note groove points. This alone fixes most "fake" bass.

**Stage 2 — Humanize velocity and timing.**
- Apply velocity wobble (±10–20, downbeats higher) and never repeat identical values.
- Apply ±10-tick (~±10 ms) timing variation; bias behind for laid-back genres, ahead for driving ones. Keep bass tighter than drums.

**Stage 3 — Add articulation and detail.**
- Insert ghost/dead notes (velocity 1–20, short) in funk/gospel/R&B/country.
- Add slides via pitch bend (±12-semitone range) or legato overlaps; ~80–150 ms; reset bend to 0 after.
- Vary note lengths (staccato vs. legato) to match feel.

**Stage 4 — Terrace by section and refine.**
- Build intensity across sections: sparse roots → eighths → walking/fills → octaves.
- Use octave moves to signal transitions (especially worship).

**Benchmarks that change the approach:**
- If the mix has a busy kick or lots of layered instruments (dense worship, metal), **simplify** the bass toward roots and lock harder.
- If drums are minimal/absent (bluegrass, folk, solo), the bass **is** the timekeeper — keep it dead-on and simple.
- If the target is jazz, **unlock** from the kick and walk in independent quarters.
- If against quantized electronic tracks, keep micro-timing within **±20 ms**; with all-live feel you can stretch to **±40 ms**.

## Caveats
- **MIDI note-number convention:** all numbers here use C4 = middle C = MIDI 60 (the common DAW default). Some hardware labels middle C as C3, shifting letter names down an octave but *not* the numbers. Program by number (low E = 28) to be safe. Confirm which convention your prior three reports used and stay consistent.
- **GM program numbering** is off-by-one between the spec (0–127) and many DAW displays (1–128); the *labels* (Acoustic Bass, Fingered, Picked, Fretless, Slap 1/2) are the reliable reference.
- **Micro-timing values are style- and tempo-dependent**; the ±10–40 ms figures are research-backed central tendencies (Câmara et al. 2020; Butterfield), not rules — always trust your ears. "Push/layback" means shifting *within* time, not speeding up or dragging.
- **Genre patterns are starting points, not laws.** Real players adapt to the drummer, the arrangement, and the song; practitioners stress "less is more" and playing for the song over any formula.
- **Some sources are practitioner forums** (TalkBass, KVR, VI-Control). They represent credible working-musician consensus but are opinions, not peer-reviewed data; the timing research and vendor documentation are firmer.
- **Slide/bend behavior varies by instrument.** Some virtual basses (e.g., MODO Bass) intentionally limit bend/slide range to model realistic fret positions; check each instrument's bend-range and legato settings before relying on the ±12-semitone recipe.