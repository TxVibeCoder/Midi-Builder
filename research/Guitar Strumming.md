# Humanizing Strummed Acoustic Guitar in MIDI: How Real Strumming Works and How to Recreate It

## TL;DR
- **Real strumming is a rolled chord, not a block chord**: a downstroke sounds strings low-to-high, an upstroke sounds high-to-low, each string offset by roughly 5–30 ms depending on how hard and fast the stroke is. Recreate this in MIDI by staggering note start-times per string (≈3–18 ticks at 480 PPQ, ≈6–35 ticks at 960 PPQ at ballad tempos), shaping velocities so downbeats and downstrokes are louder, and leaving deliberate space rather than strumming relentlessly.
- **Humanization is disciplined randomization, not chaos**: keep timing jitter to about ±6–10 ticks and velocity variation to about ±10 on the 0–127 scale, always anchor the first note of each strum on the grid, use short low-velocity muted "chuck" strokes between chords, and never repeat identical velocities or copy-paste identical bars.
- **Serve the song**: in slow worship/ballad feels (often 6/8 or 12/8), phrase strumming around the vocal — thin out during sung lines, open up in instrumental gaps, and build density and dynamics from intro→verse→chorus. The single biggest realism win is thinking like a guitarist (partial strums, guitar voicings, constant strum-hand motion) rather than like a keyboard player entering block chords.

## Key Findings

1. **Direction and string order are physical facts you must encode.** A downstroke moves from the thickest (low E) string toward the thinnest (high e); an upstroke reverses it. Downstrokes typically hit 5–6 strings; upstrokes usually catch only the top 3–4. In MIDI this means note start-times ascend in pitch for downs and descend for ups, and up-strums simply omit the lowest 2–3 notes.

2. **"Strum spread" (inter-string delay) is the core realism parameter.** Tight/hard/fast strums use roughly 5–10 ms per string (about 25–50 ms total across six strings); slow/soft/deliberate strums use roughly 20–30 ms per string (about 100–150 ms total). Harder (higher-velocity) strums are tighter/faster; softer strums are wider.

3. **Velocity should be shaped, not flat or fully random.** Accent downbeats, make upstrokes softer than downstrokes, and give the notes within a single strum a slight internal gradient. A natural range with about ±10 variation reads as human; identical repeated velocities read as robotic ("machine-gun effect").

4. **Space is the secret to slow songs.** Real players keep the strum hand moving continuously but only contact the strings on chosen beats; rests, muted "chuck" strokes, and let-ring choices create breathing room. Relentless constant strumming is a dead giveaway of programming.

5. **Purpose-built virtual instruments already model all of this**; understanding the parameters (strum time, humanize, accent via pitch-wheel, keyswitched patterns, muted-strum keys) lets you either use them well or reproduce their behavior in code.

## Details

### 1. The Mechanics of Real Strumming, Translated to MIDI

**Down vs. up, and which strings sound first.** The two motions are simple and physical: "A downstroke moves the pick or fingers from the thickest string toward the thinnest string. An upstroke moves in the opposite direction, from the thinnest string upward toward the thickest." A downstroke therefore sounds the low E first and the high e last; an upstroke sounds the high e first and the low E last. In the piano roll this is literally the order in which you stagger the note-on times: for a downstroke the lowest-pitched note starts first and each higher note is delayed a little more; for an upstroke the highest note starts first and each lower note is delayed.

**Partial strums create realism.** Guitar teachers are unanimous that you do not hit all six strings on the way up: "a natural upstroke will usually only strike the 2 or 3 highest strings," and "downstrokes can hit all six strings; upstrokes usually only need the top three or four." So a realistic MIDI bar alternates full 5–6-note down-strums with 3–4-note up-strums. Dropping the bottom one-to-three notes on up-strokes (and on quick in-between strokes) is one of the most convincing single moves you can make. It also mirrors how real chord voicings work — a first-position E-minor chord spans six strings but repeats pitches (three E's, two B's), so you should place those actual doubled notes rather than a tidy keyboard triad.

**Strum spread / roll — the numbers.** The delay between adjacent strings within one strum is variously called strum spread, strum time, strum offset, or roll. Concrete guidance: with a 10 ms per-string setting, "a full six-string chord takes 50 ms total to complete (5 intervals between 6 strings). Higher values (20–30 ms) produce more pronounced, deliberate strums. Lower values (5–10 ms) create tight, fast strums." So:
- **Tight/hard/fast strum:** ~5–10 ms per string (~25–50 ms total for six strings).
- **Medium strum:** ~10–20 ms per string.
- **Slow/soft/deliberate strum:** ~20–30 ms per string (~100–150 ms total).

**Spread in ticks.** MIDI stores timing in ticks; the conversion is *ticks per millisecond = (PPQ × BPM) ÷ 60000*. At 480 PPQ, that's 0.576 ticks/ms at 72 BPM and 0.96 ticks/ms at 120 BPM; at 960 PPQ it's 1.152 ticks/ms at 72 BPM and 1.92 ticks/ms at 120 BPM. Worked per-string offsets:

| Per-string delay | 480 PPQ @72 BPM | 480 PPQ @120 BPM | 960 PPQ @72 BPM | 960 PPQ @120 BPM |
|---|---|---|---|---|
| 5 ms (tight) | ~3 ticks | ~5 ticks | ~6 ticks | ~10 ticks |
| 10 ms | ~6 ticks | ~10 ticks | ~12 ticks | ~19 ticks |
| 20 ms | ~12 ticks | ~19 ticks | ~23 ticks | ~38 ticks |
| 30 ms (slow) | ~17 ticks | ~29 ticks | ~35 ticks | ~58 ticks |

A useful sanity check: at 480 PPQ and 120 BPM, one tick ≈ 1.04 ms, so a 10 ms strum ≈ 10 ticks; at a 72 BPM ballad, one tick ≈ 1.74 ms, so that same 10 ms is only ~6 ticks. (Note the tick value of a fixed *musical* subdivision never changes — an eighth note is always 240 ticks at 480 PPQ — but a fixed *millisecond* delay maps to fewer ticks as tempo drops.)

**Down vs. up and soft vs. hard.** Two refinements make spread realistic. First, higher velocity should shorten the spread: hard, fast strokes are tighter, soft slow strokes are wider — this is the direction implemented in commercial engines and in the guitar-strummer patent literature, which models the inter-string delay as a small percentage (~2.2%) of the total strum-cycle period and shortens it as the gesture speeds up. Second, real strums are not perfectly even across the stroke — a down-strum often accelerates slightly, finishing a touch faster than it began — so a subtle non-linear (accelerating) spread beats a metronomic one. Because up-strums hit fewer strings, their total spread is naturally shorter than a full down-strum's even at the same per-string rate.

**Velocity across a strum and across a bar.** Two layers of dynamics matter. *Within* a strum, the strings shouldn't all be identical — "guitar strings don't all sound at identical volume when strummed; the pick hits some strings harder." A gentle internal gradient (e.g., the accented low strings a few points louder on a down-strum) plus small per-note randomization does the job. *Across* the bar, humans "hit downbeats a little harder and offbeats a little softer," and upstrokes should sit below downstrokes. Practical velocity map for a driving 4/4 acoustic part: downbeat down-strums ~100–110, other down-strums ~85–95, up-strums ~65–80, ghost/muted strokes under ~30. Keep everything off 127 (which slams the hardest sample layer and sounds brittle), and vary values so no two adjacent strokes are identical.

### 2. Humanization Techniques

**Timing humanization — how much.** The goal is life without sloppiness. Logic Pro's default Humanize randomizes position, velocity, and length by 10 units; on Logic's 960-PPQ grid, ±10 ticks ≈ ±5 ms at 120 BPM and ≈ ±9 ms at 72 BPM. Editors who want subtlety often pull position and length randomization down to about ±6 ticks because "10 always feels a little too much." A hard rule for strummed parts: **keep the first note of each strum/region exactly on the grid and randomize only the notes after it** — otherwise the chord's downbeat drifts and the groove smears. You can also apply *systematic* micro-timing (pushing slightly ahead for urgency, laying back a few ms behind the beat for a relaxed feel) on top of the random jitter.

**Velocity humanization.** Logic's default varies velocity by ±10 on the 0–127 scale; ±10–15 is a reasonable working range. But avoid pure randomization — shape intentionally (downbeats up, offbeats down) and then add small random variation on top. The cardinal sin is a column of identical velocities; even sample-based libraries with round-robin need velocity movement to avoid audibly retriggering the same sample.

**Note duration / release: ring vs. mute.** How long strummed notes are held is a huge tonal lever. Let-ring (long, overlapping notes) gives a full, sustained ballad sound where each chord blooms; staccato/short notes give a tight, percussive, rhythmic feel. Real players constantly mix these — e.g., let a downbeat ring while chopping the off-beats short — and they mute the previous chord as the hand lifts to change chords. In MIDI, vary note lengths per stroke rather than using one fixed length, and shorten notes into chord changes so voicings don't bleed into each other.

**Palm mutes and ghost/muted "chuck" strokes.** Between sounded chords, guitarists keep the hand moving and often brush muted strings to make a percussive "chuck" (also called a scratch or, loosely, a palm mute). This is the rhythmic engine of many strum patterns. Represent it in MIDI as **very short notes (roughly 10–30 ms / a small number of ticks) at low velocity (under ~30)**, ideally using the instrument's dedicated muted/dead-note articulation if it has one; some libraries switch to a muted sample via velocity or keyswitch, and a common trick is an EQ cut around 100–300 Hz to emulate the muted timbre. These ghost strokes fall on the "e" and "a" of the beat (the hand's up-passes) and are what separate a lively strum from a stiff one.

**Round-robin and sample-variation concerns.** Sample-based guitars retrigger the same recording if you feed identical notes with identical velocity; libraries fight this with round-robin (alternating samples). Your job is to give them varied input: don't repeat the exact same pitch, velocity, and timing. Because a guitar repeats pitches on different strings (the same B can be an open B string or fretted on the G string, with different timbre), choosing guitar-idiomatic voicings and doubled notes — rather than clean keyboard triads — both feeds round-robin variety and sounds inherently more guitaristic.

### 3. Strumming Patterns and Time Signatures

**How patterns are notated.** Patterns are written as a row of D (downstroke) and U (upstroke) symbols (sometimes ↓/↑) aligned to a count. In 4/4 the count is "1 & 2 & 3 & 4 &" (eight eighth-note slots); a dash or blank means a rest where "the hand keeps moving — you just miss the strings." Accents are marked with `>` over the loud strokes. The golden rule every teacher repeats: **the strumming hand never stops moving** — down on the beats, up on the "&s" — and rests are simply passes that miss the strings. This is exactly why a rest is not "silence you draw as nothing" but a place where the hand's motion is preserved and the *next* stroke lands correctly.

**Common 4/4 patterns.** The most common acoustic/pop/worship pattern is **D – D U – U D U** — often called the **"island strum"** (D DU UDU). It is listed among "the most commonly used guitar strumming patterns across pop, folk, rock, and acoustic music," and appears "in an enormous number of acoustic and singer-songwriter tracks." Simpler foundations include all-downstroke quarters (D D D D) and straight driving eighths (D U D U D U D U). On the grid, downstrokes land on beats and the "e"/downbeat sub-pulses, upstrokes on the "&"/"a" up-pulses. When you sequence these, put down-strums (full, louder, wider spread, low-to-high) on the beats and up-strums (partial, softer, tighter, high-to-low) on the "&s."

**Compound time — 6/8 and 12/8 in depth.** Compound meters divide each beat into three rather than two, giving the rolling triplet "sway" heard in ballads, doo-wop, gospel, and much slow worship. In **6/8** you count "1 2 3 4 5 6" but *feel* two main pulses, accenting **beats 1 and 4** — i.e., two dotted-quarter-note beats per bar, each split into three eighths. In **12/8** there are twelve eighths grouped into **four** dotted-quarter pulses, accented on **1, 4, 7, and 10** — essentially a 4/4 backbeat with every beat split into triplets. The direct relationship: **a 12/8 bar is exactly two 6/8 bars joined**; 6/8 has two dotted-quarter beats, 12/8 has four. The simplest 6/8 strum is a downstroke on each of the six eighths with an accent on 1 and 4; a common musical variant adds upstrokes (e.g., accent the dotted-quarter pulses and fill with lighter down/up strokes), and a classic ballad figure emphasizes beats 1 and 4 while ghosting the in-between eighths. In MIDI, the key is that the subdivision is triplet-based: at 480 PPQ a dotted-quarter pulse is 720 ticks and each of its three eighths is 240 ticks; at 960 PPQ they're 1440 and 480 ticks. Set the DAW's meter to 6/8 or 12/8 (don't try to fake it on a 4/4 grid) so the metronome and grid land on the triplet subdivisions.

**Placing rests and breaths.** In slow songs, space is structural. Leave whole beats un-struck, let chords ring across a full dotted-quarter, and use a single muted stroke or open-string brush to mark time instead of a full chord. A useful mindset from worship playing: spacious strumming with fewer strokes per chord is not a limitation — it leaves room for the vocal and the rest of the band, and it's what makes a part feel intentional rather than busy.

**Triplet feel / swing in ticks.** For a swung eighth feel, delay the off-beat "&" so the beat divides long-short (a triplet feel) rather than evenly. At 480 PPQ, instead of the off-beat at 240 ticks (straight), place it near 320 ticks (two-thirds of the way, a triplet-eighth position); at 960 PPQ that's 640 instead of 480. Compound 6/8 and 12/8 already bake this triplet lilt into the meter, which is why they feel "swung" without extra effort.

### 4. Strumming Alongside Lyrics and Melody (Phrasing)

The governing principle is **accompaniment serves the song**. As worship-guitar teachers put it, great players "know WHERE to place a line; they play for the song, not for themselves," and the rhythm guitarist's whole job is "the right chords, at the right time, in the right rhythm, at the right tempo."

**Phrase around the vocal.** Just as a soloist emulates a singer and must "leave space, just like in speech, so the listener can understand," a rhythm part should breathe with the lyric. Practical tactics: thin out or soften the strum *under* a sustained or important sung phrase so the voice sits on top; become more active in the gaps *between* vocal phrases (a small fill, an extra up-strum, an open-string run); and let the guitarist's pauses line up with the singer's breath points. Lyric phrasing literally tells you where to pause and where to accent — mark the vocal's breaths and downbeats and let the strum answer them.

**Build by section.** Give each section a different density and dynamic. A typical arc: **intro** sparse (single sustained chords, arpeggios, or half-time strums, lower velocities); **verse** gentle and spacious to support the lyric; **pre-chorus** a small crescendo and slight density increase (swell into the chorus); **chorus** the fullest, loudest, most rhythmically active strumming (wider full down-strums, higher velocities); **bridge** often pulled back down to create contrast before the final lift. In MIDI, execute this with velocity scaling per section, more/fewer strokes per bar, more let-ring in quiet sections and more percussive muting in busy ones, and a genuine dynamic swell (rising velocities and/or a volume/CC ramp) into each chorus.

### 5. Practical MIDI Implementation and Tools

**Actionable starting settings (worship ballad, ~72 BPM, 480 PPQ):**
- **Down-strum spread:** ~15–20 ms low→high = ~9–12 ticks total across the notes (offset each successive higher note by ~3–4 ticks).
- **Up-strum spread:** ~10 ms high→low over 3–4 notes = ~6 ticks, tighter and shorter, omit the lowest 2–3 strings.
- **Velocities:** downbeat downs 100–110; other downs 85–95; ups 65–80; muted/ghost strokes <30.
- **Timing humanize:** ±6–10 ticks on every note *except* the first note of each chord/strum, which stays on the grid.
- **Velocity humanize:** ±8–12, applied after intentional accenting.
- **Note length:** vary per stroke; let downbeats ring, shorten off-beats and notes going into chord changes.
- **Faster/harder songs:** tighten spread toward 5–10 ms; louder overall; more full down-strums.

**How DAWs and tools implement strumming.** Most DAWs offer strum/arpeggiate and humanize functions. Logic Pro's Scripter includes a Guitar Strummer preset that takes a block chord and "mimics the displacement of the start of the individual notes as if strings were struck sequentially," with controls for strum direction, velocity range, and inter-string time. Logic's MIDI Transform > Humanize randomizes position/velocity/length (default 10). Hardware/controllers (Novation Launchkey's strum mode via the mod strip, some Arturia Keysteps) and MIDI effects can strum held chords in real time; arpeggiators set to millisecond spacing (e.g., 10–60 ms) with a single repeat can approximate a strum.

**Sample-based virtual guitars (described generally):**
- **Native Instruments Session Guitarist – Strummed Acoustic / Strummed Acoustic 2:** pattern-based Kontakt instruments. You hold a chord in a "blue" key range and trigger one of many pre-recorded strum patterns via keyswitches (patterns on red keys C1–G1, "endings" on yellow keys, "pickups"/body-thumps and slides on green keys). Strummed Acoustic 1 ships 102 patterns, all "performed live by professional studio guitarist Floryan Kœrber." Strummed Acoustic 2 adds a 12-string Guild F-412 (51 patterns) and a Martin O-17 6-string (112 patterns) — roughly 160+ patterns total — "performed live by professional studio guitarists Floryan Kœrber, Viktor Derksen and Andreas Dombert." Playback stays locked to host tempo with no time-stretching; per NI, "the patterns in this library can be played at any tempo between ca. 60-65bpm and up to 180bpm and even above." Dynamics/accents are controlled with the **pitch-wheel** (not input velocity, which only affects endings/pickups). An "Open String" key reproduces the sound of the left hand releasing strings during a chord change — a beautiful realism touch. Best practice: **trigger chord/pattern changes slightly before the beat** so the engine can add fret noise and transition smoothly, and enable "Chase Events." You can also send CC#111 to offset the transport in 80-tick steps (80 ticks = a 32nd-note triplet, implying its internal grid = 960 PPQ).
- **MusicLab RealGuitar / RealStrat:** sample-modeled instruments that reproduce authentic guitar chord voicings automatically — MusicLab's "patented technology provides accurate reproduction of guitar chord voicing automatically for 30 chord types in all existing inversions, extensions and alterations" — with a large rhythm-pattern library (RealGuitar 6 advertises "a huge rhythm library consisting of 1250 patterns") and an "Advanced Humanize" engine that varies samples, timing, and strum aspects. The keyboard is split into a Main zone (fret the chord) and Repeat zones (strum): white repeat keys alternate up/down full strums, black keys play muted versions. A "Time/Speed" control sets slow-strum speed, and slow strums can be triggered by velocity thresholds. Patterns can be dragged out as MIDI to your DAW track.
- **Ample Guitar:** a Strummer panel where **Strum Time** is defined verbatim as "the time interval between the start of the first sub-note and the start of the last sub-note within a chord" (max 1000 ms; "Each" mode = per-string interval, "All" mode = total spread), with three dedicated humanization controls — **Humanization Time** ("Applies random change to total strum time"), **Humanization Separation** ("Alters the timing of chord notes without affecting total strum time"), and **Humanization Velocity** ("Randomly assigns variations in note velocities"). Crucially, velocity is mapped to spread: per the manual, "the higher the velocity, the shorter the strum time." The engine "provides 14 strum notes, and 28 ways to play when combined with different velocity" — full down, partial down, up, choke, and muted "chug" strokes each on their own key — plus **Body Resonance** ("simulates open strum") and **Mute Depth** ("simulates mute strum") controls. IK Multimedia's MODO Guitar and others expose comparable strum-speed/humanize parameters.
The common thread across all of them: the "engine" that sounds most human is one where **you** perform the strum rhythm (real-time, un-quantized) rather than relying on a fixed preset pattern.

**Programmatic / code-based generation.** For a software builder, `mido` (low-level MIDI messages/files) and `pretty_midi` (higher-level, times in seconds, `Note(start, end, pitch, velocity)`) are the standard Python libraries. General algorithm for a humanized strum:
1. **Represent the chord as guitar strings**, not a triad — list the actual MIDI pitches of the voicing low-to-high (include doubled octaves).
2. **Offset note start-times per string.** For a downstroke, add an increasing delay as you go up the list: `start_i = beat_time + i * spread`; for an upstroke, reverse the order (highest string first) and omit the lowest 2–3 pitches. Convert your chosen ms spread to ticks with `ticks = round(ms * PPQ * BPM / 60000)`, or set times directly in seconds in `pretty_midi`.
3. **Scale spread with intended velocity/tempo** — smaller spread for louder/faster strokes.
4. **Velocity distribution** — assign a base velocity per stroke type (down/up/ghost), add an internal gradient across the strings, then add bounded random jitter (e.g., `velocity += random.randint(-10, 10)`), clamped to ~40–115.
5. **Timing humanization** — add `random.randint(-8, 8)` ticks to every note *except the first of each strum*, which you pin to the grid.
6. **Note lengths** — vary per stroke and shorten notes into chord changes; model muted strokes as very short (~10–30 ms) low-velocity notes.
Open-source references confirm this is the standard approach: the `chords2midi` tool exposes a `--humanize` flag described as "the amount to 'humanize' (strum) a chord, in ticks," and mido tutorials add a per-note `pause()` and random velocity offset to make block chords "sound much more organic." Fixed 480 PPQ and explicit `set_tempo` (microseconds per beat = 60,000,000 ÷ BPM) are the usual file settings.

**Common mistakes that make programmed guitar sound fake — and the fixes:**
- **Block chords (all notes at once)** → add strum spread; this is the number-one tell.
- **Keyboard voicings/impossible chords** (e.g., a six-note Em stacked in one octave, or chords no two hands could fret) → use real guitar voicings with doubled/omitted notes; cap simultaneous notes at six.
- **Full six strings on every up-strum** → drop the low strings on ups and on quick strokes.
- **Flat or identical velocities** ("machine-gun effect") → shape and randomize dynamics.
- **Everything let-ringing or everything staccato** → mix note lengths; mute into chord changes.
- **Perfect quantization** → apply gentle timing humanization (but keep chord downbeats on-grid).
- **Relentless constant strumming with no rests** → build in space, ghost strokes, and section dynamics.
- **Thinking like a keyboardist, not a guitarist** → the deepest fix; study real multitracks and mirror how a player would actually execute the part. If a passage still sounds synthetic despite effort, consider leaning into the sound (effects, a distinct part) rather than chasing an unconvincing imitation — or use a purpose-built library where a real guitarist's performance is already sampled.

### 6. Cross-Validation Against Real Performance Data (GuitarSet)

To check the strum-spread numbers above against a real recorded corpus rather than vendor
documentation alone, **GuitarSet** (Xi et al. 2018, 360 excerpts / 6 guitarists, real unquantized
per-string onset timing, CC BY 4.0) was pulled via its Hugging Face mirror
(`huggingface.co/datasets/jhartquist/guitarset` — the original Zenodo host was unreachable from
this network) and its 180 "comp" (accompaniment/strumming) excerpts were parsed for chord-strum
events: clusters of 3–6 simultaneous note onsets within 250 ms, sorted low→high by string.

- **The general TIGHT/MEDIUM/SLOW banding is confirmed.** Across 6,748 real strum events, the
  median per-string onset step was 8.0 ms and the median total low→high spread was 21.0 ms — both
  landing inside `STRUM_SPREAD_TIGHT_MS` (5–10 ms/string). 80% of all real strums fell in the
  "tight" total-spread band (≤50 ms); only 12.7% were "slow" (100–200 ms). Direction also checked
  out: 60.4% of steps ran low→high (down-strum-like) vs. 33.5% high→low (up-strum-like).
- **Open question, not yet acted on: the ballad-specific default may run too loose.** Restricting
  to just the ballad-tempo excerpts (68–85 BPM, matching the `DOWN_STRUM_SPREAD_MS` "worship
  ballad ~72 BPM" calibration) still produced a tight real result — median per-string step 5.8 ms,
  median total spread 23.9 ms (n=635) — noticeably tighter than the current 15–20 ms/string ballad
  default. **Two confounds keep this from being an actionable correction on its own:** (1)
  GuitarSet is captured on an electric guitar via hexaphonic pickup (see its `audio_hex_*`
  columns), not acoustic — thinner strings/lower action plausibly make tight, consistent strums
  easier than on acoustic; (2) its "comp" tracks are session-musician exercises over a backing
  track, not necessarily the deliberate, spacious phrasing a worship ballad calls for. Recorded
  here as a real data point worth another look (e.g. against an acoustic-specific corpus, if one
  is ever found) rather than a basis to change `DOWN_STRUM_SPREAD_MS` now.
- **Velocity remains unvalidated by this pass.** GuitarSet's annotations carry no velocity/dynamics
  data (confirmed absent from its schema), so none of the velocity contours in `guitar.py`
  (`VELOCITY_DOWNBEAT_DOWN`, `STRUM_INTERNAL_GRADIENT`, etc.) could be checked against it.

## Recommendations

**Stage 1 — Get the mechanics right (do this first).**
1. Enter chords as guitar voicings (low-to-high, with doubled notes), not keyboard triads.
2. Apply strum spread: full 5–6-note down-strums low→high, partial 3–4-note up-strums high→low. Start at ~15–20 ms/string for slow ballads, ~5–10 ms for faster/harder parts. Convert to ticks with your PPQ/BPM.
3. Anchor the first note of every strum on the grid before doing anything else.

**Stage 2 — Shape dynamics and articulation.**
4. Set base velocities by role (downbeat downs loudest, ups softer, ghosts <30) and add an internal per-string gradient.
5. Add muted "chuck" strokes (10–30 ms, velocity <30) on the hand's up-passes to drive the groove.
6. Vary note lengths; let downbeats ring, shorten off-beats and cut notes into chord changes.

**Stage 3 — Humanize with discipline.**
7. Randomize timing ±6–10 ticks (not the chord's first note) and velocity ±8–12 on top of intentional accents.
8. Ensure no two adjacent strokes share identical velocity; don't copy-paste identical bars.

**Stage 4 — Arrange for the song.**
9. Pick the pattern/meter that fits (island strum D DU UDU for driving 4/4; accent 1 & 4 in 6/8; 1,4,7,10 in 12/8, set the DAW meter accordingly).
10. Phrase around the vocal (thin under sung lines, open up in gaps) and escalate density/velocity intro→verse→chorus with a real swell into each chorus.

**Benchmarks that change the plan:** if the part still sounds "MIDI," check in order — are notes simultaneous (fix spread), are velocities flat (fix dynamics), is timing dead-on-grid (add jitter), is it strumming non-stop (add space)? If after all that it's still unconvincing (common for exposed solo acoustic parts), switch to a dedicated sampled library (NI Strummed Acoustic, MusicLab RealGuitar, Ample Guitar) where you perform the strum rhythm live, or record a real guitar.

## Caveats
- **Vendor vs. universal numbers.** The crisp ms figures (5–10 ms tight, 20–30 ms slow) come largely from one commercial strum device's documentation and production tutorials; they're an excellent representative range and match how the major engines behave, but there is no single industry "standard" value — trust your ears and the specific instrument.
- **Velocity-controls-dynamics exceptions.** In several sampled libraries (notably NI Strummed Acoustic), input velocity does *not* set strum loudness — the pitch-wheel does — so generic "raise the velocity" advice won't apply; read each instrument's manual. Conversely, in Ample Guitar velocity *does* drive both loudness and strum-time, in opposite directions (louder = tighter).
- **PPQ varies by DAW.** 480 and 960 PPQ are the common values (Logic and NI's engine use 960), but some tools default lower (older FL Studio at 96); always confirm your project's resolution before converting ms to ticks.
- **Patent/technical sourcing.** The velocity-to-spread relationship and the "delay ≈ 2.2% of strum period" model come from guitar-strummer patent literature (US Patent 7,420,114, "Method for producing real-time rhythm guitar performance with keyboard") and are engineering implementations, not perceptual laws; treat them as informed starting points.
- **Realism has limits.** Experienced engineers widely note that fully convincing solo strummed guitar is among the hardest things to program because it requires "thinking like a guitar player"; for exposed parts, a real player or a well-performed sampled library will usually beat hand-programmed MIDI.