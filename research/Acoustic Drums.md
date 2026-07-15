# Humanizing Acoustic Drums in MIDI: A Complete Technical Guide

## TL;DR
- To make programmed acoustic drums sound like a real drummer, three levers matter most, in order: **dynamics** (vary velocity — accent backbeats ~100–115, ghost notes ~20–45, never repeat identical values), **micro-timing** (subtle ±1–5 ms / ±3–10 tick random deviation plus intentional swing), and **physical playability** (two hands + two feet; no simultaneous open/closed hats, no impossible limb collisions). Get those right and even a General MIDI kit sounds convincingly human.
- Program to the grid that matches the feel: 4/4 backbeat (kick 1 & 3, snare 2 & 4, 8th/16th hats) covers most rock/pop/worship anthems; compound 6/8 and 12/8 (pulse on the dotted-quarter, backbeat on beat 4 of 6, or beats 4 & 10 of 12) drive slow worship ballads, gospel and blues — this is the direct drum analogue of the 6/8 strummed-guitar feel in the companion guitar report.
- Genre is mostly encoded in **subdivision (straight vs swung), tempo, dynamics, and articulation choice** (sticks vs brushes vs cross-stick) rather than in exotic note maps. Match the swing ratio to tempo (looser at slow tempos ~2:1–3.5:1, straightening toward 1:1 as tempo climbs), keep ghost notes and hi-hat variation alive, and vary intensity by song section (ride/closed hats in verses → crash + open hats in choruses).

## Key Findings

1. **Dynamics are the number-one realism factor, more than timing.** Real drummers never strike identical velocities. The classic beginner mistake is programming everything at velocity 127 (or a flat 100), which produces the "machine gun" effect and chokes tone. Backbeat snares live around 100–115, ghost notes around 20–45, hi-hats vary continuously between ~60–95 with accents to ~100, and kicks around 85–110 depending on section.

2. **Human micro-timing is surprisingly tight.** Peer-reviewed measurement (Hellmer, K. & Madison, G., 2015, "Quantifying Microtiming Patterning and Variability in Drum Kit Recordings: A Method and Some Data," *Music Perception* 33(2):147–162) found the random/unsystematic component of drummers' timing has a standard deviation of only ~3 ms, with total variability of just 6–11 ms across performers. This means realistic timing randomization is small — roughly ±1–5 ms (≈±3–10 ticks at 480 PPQ) — not the wild scatter many beginners apply. Bigger deviations tend to *lower* perceived groove.

3. **Swing is tempo-dependent, not a fixed "triplet feel."** Friberg, A. & Sundström, A. (2002, "Swing Ratios and Ensemble Timing in Jazz Performance," *Music Perception* 19(3):333–349) measured the ride cymbals of Tony Williams (Miles Davis Quintet), Jack DeJohnette (Keith Jarrett Trio), Jeff "Tain" Watts (Wynton Marsalis Quartet) and Adam Nussbaum, and reported in the abstract: "At slow tempi, the swing ratio was as high as 3.5:1, whereas at fast tempi it reached 1:1. The often-mentioned 'triple-feel,' that is, a ratio of 2:1, was present only at a certain tempo." The average swing ratio at 132 BPM is about 2.38:1 and decreases approximately linearly as tempo rises above 150 BPM. Shuffle is more rigidly triplet-based (~2:1). In MIDI, express swing by delaying the off-beat 8th (or 16th) by a percentage of the way to the next gridline.

4. **Physical playability separates believable from fake.** A drummer has two hands and two feet. You cannot sound an open and closed hi-hat simultaneously; a hand playing a tom fill cannot also ride the hi-hat; a following closed-hat/pedal must "choke" a ringing open hat. Flams are two closely spaced hits ~10–30 ms apart with the grace note quieter.

5. **General MIDI covers the core kit; nuanced articulations need sample libraries.** GM Level 1 has fixed note numbers for kick, snare, side stick, three hi-hat states, toms, and the main cymbals — but only one snare center/rimshot pair, and no continuous hi-hat "openness." Libraries like Superior Drummer, EZdrummer, Addictive Drums, GetGood Drums, Steven Slate Drums and NI's Studio/Abbey Road drummers add many articulations, velocity layers, round-robins, and CC-controlled hi-hat openness.

## Details

### 1. The Acoustic Kit and General MIDI Mapping

**The physical kit.** A standard drum kit has, at its core: a **bass (kick) drum** played by the right foot; a **snare drum** (the backbeat voice) played by the hands; **hi-hats** — two cymbals clashed by a left-foot pedal, played closed, open, or with the foot (the "chick"); **toms** (typically high/rack, mid, and low/floor); and cymbals — **ride** (for sustained patterns), **crash** (accents), plus optional **china**, **splash**, and a second crash. Auxiliary items include cowbell, tambourine, and wood block.

**General MIDI drum map (Channel 10, GM Level 1).** These note numbers are the interoperable standard maintained by the MIDI Manufacturers Association:

| Note # | Note name | Sound | Note # | Note name | Sound |
|---|---|---|---|---|---|
| 35 | B0 | Acoustic Bass Drum | 51 | D#2 | Ride Cymbal 1 |
| 36 | C1 | Bass Drum 1 (kick) | 52 | E2 | Chinese Cymbal |
| 37 | C#1 | Side Stick (cross-stick) | 53 | F2 | Ride Bell |
| 38 | D1 | Acoustic Snare | 54 | F#2 | Tambourine |
| 39 | D#1 | Hand Clap | 55 | G2 | Splash Cymbal |
| 40 | E1 | Electric Snare | 56 | G#2 | Cowbell |
| 41 | F1 | Low Floor Tom | 57 | A2 | Crash Cymbal 2 |
| 42 | F#1 | Closed Hi-Hat | 58 | A#2 | Vibraslap |
| 43 | G1 | High Floor Tom | 59 | B2 | Ride Cymbal 2 |
| 44 | G#1 | Pedal Hi-Hat (foot) | 60 | C3 | Hi Bongo |
| 45 | A1 | Low Tom | 61 | C#3 | Low Bongo |
| 46 | A#1 | Open Hi-Hat | 62 | D3 | Mute Hi Conga |
| 47 | B1 | Low-Mid Tom | 63 | D#3 | Open Hi Conga |
| 48 | C2 | Hi-Mid Tom | 64 | E3 | Low Conga |
| 49 | C#2 | Crash Cymbal 1 | 65 | F3 | High Timbale |
| 50 | D2 | High Tom | 66 | F#3 | Low Timbale |

The full GM percussion set runs from note 35 to 81 (47 sounds). Note that middle-C naming conventions differ between hosts: some call note 60 "C3," others "C4" — always confirm by the note *number*, which is unambiguous. Many hardware modules and libraries also add sounds below note 35 and above 81, and some remap, so verify against your specific instrument.

**Articulation mapping — what GM has vs. what needs a library.**
- **Snare articulations:** GM gives you center hit (38) and side stick / cross-stick (37). It does *not* have a dedicated rimshot, ghost note, or rim-only note — ghost notes in GM are simply note 38 at very low velocity. Superior Drummer 3's core snare has 8 articulations (center, mid-center, edge, rimshot, side stick, rim-only, plus flam and ruff); EZdrummer's snare typically has 3 (center, rimshot, side stick). These extra articulations are reached by dedicated MIDI notes (keyswitch-style mapping), not the GM standard.
- **Hi-hat:** GM has three fixed states — closed (42), pedal/foot (44), open (46). Real playing is a *continuum* of openness. Sample libraries handle this with **MIDI CC#4 (foot controller)**: a low CC value = open, a high value = closed, so a single "hats" note reads the CC to select among several open levels (Open 1–5), tight, closed, and pedal samples. In Superior Drummer you map the "hatsCtrl" articulation to CC4 and route all trigger notes to "hatsTrig."
- **Ride:** GM has bow (51), bell (53), and a second ride (59) — but not edge, mute, or crescendo. SD3's ride includes bow tip, bow shank, bell tip, bell shank, edge, mute, and crescendo, each on its own note.
- **Cymbals:** crashes (49, 57), splash (55), china (52). Cymbal *chokes* (grabbing the cymbal to silence it) are a library feature, often triggered by a separate note or a note-off behavior.

### 2. The Mechanics of Realistic Humanization

**Velocity shaping (the 0–127 scale).** Practical starting ranges drawn from production tutorials:
- **Backbeat snare (beats 2 & 4):** ~100–115. This is the loudest recurring voice besides accents.
- **Ghost notes (quiet snare fills between backbeats):** ~20–45. Some producers go as low as 10–22 for the very lightest touches; a good practice is to layer multiple ghost velocities (e.g., 25/35/45) so they're not identical. They should be "felt, not heard."
- **Hi-hats:** vary between ~60–95 with occasional accents to ~100. A common trick for 16th-note hats is a repeating accent pattern like 90 / 70 / 80 / 70 to imply the natural down-up hand motion, rather than a flat value.
- **Kick:** ~85–100 in verses, ~100–115 in choruses.
- **Crash accents:** high, ~110–120.

Avoid the **machine-gun effect** two ways: (1) never use identical velocities on repeated hits — apply small variation (±5–12); (2) rely on the library's **round-robin** (alternate samples for the same velocity) so repeated hits use different recordings. Toontrack's "Randomize Hits" and "Use Adjacent Layers" options do this; if you set every hit to 127 you defeat round-robin and hear the machine gun even in a good library.

Across a **bar**, accent the backbeats and the downbeat; across a **phrase**, build velocity into fills and choruses. On alternating-hand passages (rolls, fills), the dominant hand hits slightly harder — model this by alternating slightly higher/lower velocities (e.g., 100/95/100/95).

**Micro-timing.** The research is clear that human timing is *tight*, not sloppy:
- Random/unsystematic deviation has a standard deviation of only ~3 ms (Hellmer & Madison, 2015); total variability was 6–11 ms across drummers, split roughly 50/50 between systematic and random components. So realistic random humanization is about ±1–5 ms, which at 480 PPQ and 120 BPM (1 tick ≈ 1.04 ms) is roughly ±3–10 ticks; at 960 PPQ, ±6–20 ticks. Some DAW guides suggest starting around 3 ticks and going up to 8–12 ticks at faster tempos — consistent with the measured science.
- **Push vs. lay-back** is intentional (systematic) timing. Measured examples: hi-hats are often played *ahead* of the pulse by 2–26 ms (Hofmann, Wesolowski & Goebl, 2017, *Journal of New Music Research*); a "laid-back" snare backbeat, per Danielsen et al. (2015, p. 2306), delayed snare attacks by 17.4 ms on average when drummers were instructed to play laid-back to a click at 96 BPM. So a realistic feel nudges hats a few ms early and lays the snare a few ms late. Producers commonly nudge the snare back ~8 ms and hats forward ~4–6 ms.
- **Keep anchors tight:** kick and crash on section downbeats sound punchier dead-on the grid — many engineers exclude them from randomization or re-quantize them after humanizing.

**Ticks reference (crucial for code):** At 480 PPQ, a quarter note = 480 ticks, 8th = 240, 16th = 120, 8th-note triplet = 160. At 960 PPQ, double everything (quarter = 960, 16th = 240). Milliseconds per tick = (60,000 / BPM) / PPQ. At 120 BPM/480 PPQ that's ~1.04 ms/tick; at 120 BPM/960 PPQ, ~0.52 ms/tick.

**Swing quantified.** 50% swing = straight (the off-beat sits exactly halfway). Higher percentages push the off-beat later toward the following beat; ~66–67% ≈ a true triplet (the off-beat lands on the last third of the beat). MPC-style swing tops out around 75%, beyond which it stops sounding like swing. In ticks at 480 PPQ, an 8th-note off-beat at straight timing sits at tick 240; a triplet-swing off-beat sits at tick 320 (2/3 of 480); typical medium-tempo jazz swing sits somewhere between (e.g., ~288–300 ticks). Because human swing loosens at slow tempo (up to ~3.5:1) and straightens at fast tempo (toward 1:1, per Friberg & Sundström), match the ratio to tempo rather than applying one fixed percentage. Note also there is a minimum ~100 ms floor on the "short" off-beat note — at very fast tempos the swing can't stretch further because the short note becomes too brief to perceive.

**Physical constraints — the playability rules.**
- **Two hands, two feet.** At any instant, at most two hand-voices (hats/ride/snare/tom/crash) and two foot-voices (kick, hi-hat pedal) can sound. If a fill uses both hands on toms, delete any simultaneous hi-hat/ride hits.
- **Hi-hat can't be open and closed at once.** An open hat (46) should be "choked" by the next closed hat (42) or pedal (44). In good libraries, triggering a closed hat cuts off the ringing open sample automatically (the same way a real foot closes the cymbals). Program the closing note where the drummer's foot/hand would close it.
- **Crash requires a free hand.** When a crash lands, one hand left the hats/ride to hit it — so the hat/ride pattern typically pauses or thins on that beat.
- **Flams** = two hits ~10–30 ms apart (Sound On Sound recommends a −6 to −30 ms offset for the grace note), grace note quieter than the primary. Don't place them at exactly the same tick (that's a lifeless "flat flam"). A flam needs both hands, so remove other simultaneous hand voices.
- **Kick/snare unison:** many engineers nudge the kick a hair (1–3 ms) off the snare when they coincide, so the two transients don't fight — or drop the kick velocity ~20 under a snare accent.

**Note length/gate time.** For one-shot drum samples the note-off is largely irrelevant — the sample plays to completion regardless. It matters in two places: (1) **hi-hat open/close choke** behavior in some engines keys off note-off or the following note; (2) **cymbal chokes**, where a note-off (or a dedicated choke note) silences a ringing cymbal. Otherwise, don't fuss over exact note lengths.

**Round-robin & articulation variation.** Sample libraries store multiple velocity layers per articulation and multiple recorded takes ("round robins") per layer to avoid identical repeats. Superior Drummer 3 core's snare center has ~80 hits across 24 velocity layers; EZdrummer 2's has ~50 hits over 17 layers. The practical implication: give the engine varied velocities and let its randomization work — don't fight it with constant max-velocity hits.

### 3. Core Grooves and Feels by Time Signature

**4/4 (by far the most common).** The basic backbeat: **kick on 1 and 3, snare on 2 and 4, steady 8th notes on the closed hi-hat.** Count "1 & 2 & 3 & 4 &." Variations: add a kick on the "and of 3" for push; **four-on-the-floor** puts kick on all four beats (disco/dance/some pop); **half-time** moves the snare to beat 3 only (heavy, spacious). 16th-note hats (count "1-e-&-a…") drive funk and busy pop. The snare backbeat is the most stable layer; the kick is the most variable.

**3/4 (waltz).** Three beats per bar. Classic waltz: **kick on beat 1, snare (or a lighter hit/rim) on beats 2 and 3** ("BOOM-tap-tap"). A jazz waltz rides a swung pattern with the snare/comping accenting differently. Keep a steady quarter- or eighth-note cymbal to hold the pulse. Less common in pop, but shows up in worship (e.g., 3/4 hymn-feel songs).

**6/8 (compound duple) — critical for worship ballads.** Six 8th notes per bar felt in **two** dotted-quarter pulses. Accents fall on **beat 1 (kick) and beat 4 (snare)** — count "**1** 2 3 **4** 5 6" with 1 and 4 strong. Hi-hats typically play all six 8th notes (accenting 1 and 4). This is the direct rhythmic cousin of the 6/8 strummed-guitar pattern in the companion guitar report: the guitar's dotted, rolling triplet strum and the drums' "1-2-3-4-5-6" hat pattern lock together, both organizing the bar into two groups of three.

**12/8 (compound quadruple) — slow blues/gospel/ballad.** Twelve 8th notes felt in **four** dotted-quarter pulses. It's a 4/4 backbeat with every beat split into triplets. Kick on beat 1 (count 1), snare on the "3" equivalent — i.e., accents on counts **1, 4, 7, 10**, with the backbeat snare on **7** (and often 10). Drummers frequently play the ride or hats in the triplet "1-2-3" subdivision under it. 12/8 gives the swaying, rolling feel of a slow blues or a gospel ballad; 6/8 vs 12/8 is often just a notation choice (two bars of 6/8 = one bar of 12/8), and drum parts are frequently identical.

**Secondary meters.** **2/4** (march, polka, fast country two-step): kick on 1, snare on 2, short and driving. **Odd meters:** 5/4 (group as 3+2 or 2+3), 7/8 (group as 2+2+3 or 3+2+2) — place the kick on the group downbeats and the snare on a consistent internal accent; these are rare in worship/pop but appear in prog and some modern worship.

### 4. Genre-Specific Drum Characteristics

**Rock.** Tempo ~100–160 BPM (ballads slower). Straight 8ths, driving backbeat: kick 1 & 3, snare 2 & 4, 8th-note hats; move to ride or crash-riding in choruses. Dynamics moderate-to-loud; sticks. Fills are tom-based, often ending on a crash on the downbeat of the next section. Velocities generally higher and more consistent than jazz/funk, but still vary. Program tip: don't over-ghost; rock snare is mostly firm backbeats.

**Pop.** Tempo ~100–130 BPM. Tight, clean, often programmed-sounding even when "acoustic." Kick 1 & 3 or four-on-the-floor, snare 2 & 4 (or claps layered), steady 8th/16th hats. Open the hi-hat on the last 8th of a bar to lead into the next. Restrained fills; the groove serves the vocal. Velocities tightly controlled; heavy use of round-robin to avoid obvious repetition.

**Worship / contemporary Christian.** Two big modes: **4/4 anthems** (driving straight-8th or 16th feel like pop/rock, big choruses) and **6/8 or 12/8 ballads** (rolling triplet feel). The defining skill is **dynamics that serve the song and the congregation**. Practical worship guidance describes three dynamic levels: (1) **lay out / minimal** — intro, outro, or quiet middle sections where the leader may sing alone; rhythm players resist joining prematurely; (2) **light groove** — closed hi-hat or light cymbal for timing, no snare yet; (3) **full groove** — snare hit in the center, more volume, hats opened. A named practical tip from worship-team pedagogy: "As the chorus approaches, drummers can slightly open the hi-hat and shift stick position toward the center of the snare to build energy." Fills are short and simple ("one-hand fills while keeping time"); the drummer follows the leader's cues and never steps on the vocal. Builds and swells (ride crescendos, tom builds) carry the emotional arc. This dynamic-terracing is the single most important thing to program for authentic worship drums.

**Folk / Americana / singer-songwriter.** Slow-to-mid tempos (~60–100 BPM ballads). Soft and simple — often **brushes**, rods (hot-rods/blasticks), or even mallets/felt beaters rather than sticks; some kits are recorded with tea towels, broomsticks and a soft kick beater for an "in-between" tone that sits gently in acoustic mixes. Sometimes just a cross-stick backbeat and a gentle kick. Drums sit *underneath* the vocal and acoustic guitar. Sparse fills, lots of space, ghost-note intimacy. Dedicated "singer-songwriter" and "brush" sample libraries (e.g., Toontrack's Singer-Songwriter EZX) exist precisely because normal kits feel too aggressive. Program tip: use a cross-stick (note 37) on 2 & 4 instead of a full snare, keep velocities low (~50–80), and leave gaps.

**Country.** Tempo varies by subgenre. Signature grooves: the **train beat** (steady 8th- or 16th-note snare, often with brushes, with accents on 2 & 4 — the "chugging" locomotive feel; the archetype is Johnny Cash's "Folsom Prison Blues"), the **two-step** (country's march: kick 1 & 3, snare 2 & 4, brisk), and the **country shuffle** (triplet/swung). Cross-stick is common in ballads and verses. Brushes very common. Warm, tight kit sound with minimal overtones (typically a 22" or smaller kick with some muffling; medium-tuned wood snare with crisp wires). Country drumming "serves the song, never steps on the vocals" — a well-placed rim click beats a flashy fill.

**Blues / shuffle.** Tempo ~60–130 BPM. **Triplet feel** is everything: the shuffle plays the first and third partials of each beat's triplet ("dum-da, dum-da"), skipping the middle. Straight shuffle keeps the backbeat on 2 & 4; **half-time shuffle** (Bernard Purdie's "Purdie Shuffle," heard on Steely Dan's "Home At Last"; Jeff Porcaro's "Rosanna"; John Bonham's "Fool in the Rain") moves the backbeat to beat 3 only, with quiet ghost notes filling the triplet gaps between. Slow blues is often in 12/8. Program with real triplet placement (or ~66% swing), heavy kick/snare, subtle hats, and very soft ghost notes.

**Jazz.** Tempo huge range (ballad ~60 to bebop 300+ BPM). **Ride-cymbal-driven swing** is the engine: the "ding, ding-da-ding" ride pattern with the hi-hat pedal "chick" on beats 2 and 4. The kick "feathers" softly on all four beats; the snare and kick **comp** — improvised syncopated accents ("dropping bombs"). Swing ratio is tempo-dependent (up to ~3.5:1 slow, toward 1:1 fast — Friberg & Sundström). **Brushes** for ballads and quiet playing (circular sweeps + taps). Program tip: put the life in the ride pattern's swing and velocity variation, keep the kick very quiet, and add sparse, varied snare comps rather than a fixed backbeat.

**Bluegrass.** Traditionally has **no drum kit** at all — the rhythm is carried by the upright bass and the mandolin "chop" (which functions as a backbeat snare on 2 & 4). If drums are used (newgrass/modern), keep them extremely minimal: brushes, a soft train beat, or just brushed backbeat/cross-stick. Program tip: if emulating bluegrass, consider a mandolin-chop-style snare/rim on 2 & 4 and very little else.

**Funk / R&B.** Tempo ~90–120 BPM. **Syncopated 16th-note feel** with **tight hats** and abundant **ghost notes** — the ghost notes on the snare (velocity ~25–45) between the backbeats create the signature "flowing" texture (the archetype is James Brown's "Funky Drummer," played by Clyde Stubblefield). Backbeats aren't always on 2 & 4; funk often displaces one backbeat to an off-16th (e.g., James Brown's "Cold Sweat," where the snare lands on the "a" of beat 3). **Linear** patterns (no two limbs hitting at once) are common. Kick is syncopated and locks with the bass. Hi-hat openings ("barks") accent. Program tip: this is the genre where ghost-note programming and 16th-hat velocity variation matter most.

**Gospel.** Often **6/8 or 12/8** (like slow blues) or driving 4/4, highly **dynamic** with deep **pocket**. Techniques: **cross-sticking**, **hi-hat openings**, and **swung 16th notes** (interpreting straight 16ths with a swing). Closely related to soul and funk; ghost notes and dynamic control are central. The "in the pocket" feel and dynamic build (from near-silence to full kit) mirror worship drumming — contemporary worship is essentially a gospel subgenre in playing terms.

**Latin (bossa nova, samba).** These are more percussion-based; on a kit they're approximations. **Bossa nova:** ~110–170 BPM, straight 8ths (not swung), **cross-stick playing the "Brazilian clave"** two-bar pattern on the snare rim (note 37), 8th notes on closed hats or ride, and a kick ostinato that subtly accents beat 2 (adapting the samba surdo). It's relaxed and quiet. **Samba:** felt in 2, faster (often double bossa tempo), notated in 2/4 with 16ths, with a driving surdo-style kick pattern and busy 16th-note hat/ride; on a kit it's an approximation of a whole percussion ensemble. Program tip: get the clave cross-stick pattern right and keep dynamics gentle for bossa; for samba, emphasize the two-feel kick pulse.

### 5. Fills, Dynamics, and Song Structure

**How fills work and how to program them.** A fill is a short (usually one- or two-beat, often the last beat or last bar of a phrase) departure from the groove that signals a transition. To program realistically:
- **Shape velocity.** A crescendo fill ramps velocity up (e.g., 90 → 110 → 120) into the downbeat. Don't ramp linearly and mechanically — add small human variation on top of the overall rise. For a smooth crescendo, DAWs like Logic let you scale a selection's velocities with the line tool, then apply an exponential curve plus a light humanize pass so it doesn't sound like a linear machine ramp.
- **Snare/tom rolls.** For a snare roll, draw fast notes with snap off, keep velocities moderate (~60–70, not maxed — rolls are rarely played at full force), alternate slightly (dominant hand louder), and never quantize the roll dead-on. For tom fills, generally move high → low toms, and let the floor tom decay slightly in velocity (emulating the weaker cross-body reach and fatigue).
- **Respect playability.** During a tom fill the hands leave the hats — remove simultaneous hat/ride notes. Kicks can continue (foot is free). End the fill with a crash + kick on the next downbeat and drop the hats/ride back in.
- **Use flams and rimshots** (see §2) to add weight to fill accents.
- **Don't fill every bar** — a real drummer fills at phrase ends (every 4 or 8 bars), not constantly.

**Intensity across song sections.** This is the heart of "the drummer serves the song":
- **Intro / quiet verse:** minimal — cross-stick or closed hat, light kick, no crash; possibly cymbal swells only.
- **Verse:** closed hi-hat groove, moderate velocity, ghost notes for feel.
- **Pre-chorus / build:** open the hats slightly, add kick density, start a velocity build or a tom/snare build.
- **Chorus:** biggest energy — move to crash-riding or ride, open hats, snare in the center at higher velocity, crash on the downbeat of the section.
- **Bridge / breakdown:** often pull back to create contrast before the final chorus.

**Crash placement.** A crash almost always marks the **downbeat of a new section** (chorus entry, post-fill). Placing crashes on section downbeats — and keeping them dead-on the grid for impact — is one of the clearest structural signals. Remember a crash steals a hand from the hats.

**Adding/removing kit pieces** is the primary dynamic tool: verses might omit the crash and ride, choruses add them; a stripped bridge might drop to just kick and cross-stick. This terracing of the kit is exactly what makes programmed drums feel like a musician making decisions rather than a loop.

### 6. Practical MIDI Implementation and Tools

**Concrete starting settings (summary you can apply):**

| Element | Velocity | Timing notes |
|---|---|---|
| Backbeat snare (2 & 4) | 100–115 | Optionally lay back ~5–17 ms for laid-back feel |
| Ghost notes (snare) | 20–45 (layer 25/35/45) | On off-16ths ("e"/"a"), between backbeats |
| Closed hi-hat | 60–95, accents to 100 | Nudge ~2–6 ms ahead for drive |
| Open hi-hat | 80–100 | Must be choked by next closed/pedal note |
| Kick | 85–100 verse / 100–115 chorus | Keep downbeats near-grid; offset ~1–3 ms from snare unison |
| Crash | 110–120 | On grid, on section downbeats |
| Fill crescendo | ramp 90→120 | Never fully quantized; alternate-hand variation |

- **Random timing humanization:** ±3–10 ticks at 480 PPQ (±6–20 at 960 PPQ); start around 3 ticks. Corresponds to the ~3 ms SD found in real drumming.
- **Swing:** 54–63% for a subtle groove; ~66% for a full triplet shuffle; match to tempo (looser slow, straighter fast).

**How DAWs implement humanization.** Logic Pro's **MIDI Transform → Humanize** randomizes position/velocity/length (±10 ticks is a good subtle setting); you can exclude kicks/crashes or re-quantize them afterward. Cubase uses the **Logical Editor** (and quantize-panel groove/swing). Ableton Live has **velocity/timing randomization** and **Groove Pool** with **groove extraction** (copy the feel of a real performance onto your MIDI — right-click a clip → "Extract Groove"). Reason has ReGroove. FL Studio/Reaper offer velocity randomization and nudging. The general workflow: program the part → apply subtle random velocity + timing → apply a groove/swing template → hand-fix anything that drifts too far or should stay tight.

**How virtual drum instruments handle articulations.** Toontrack **Superior Drummer 3 / EZdrummer 3**, XLN **Addictive Drums 2**, **GetGood Drums**, **Steven Slate Drums**, and Native Instruments **Studio Drummer / Abbey Road** series all provide: multiple **velocity layers** (ideally 8+; SD3 up to ~24), **round-robin** samples per layer (anti-machine-gun), **articulations** on dedicated notes (snare center/rim/edge/side-stick; ride bow/bell/edge; tom center/rim; open/closed/pedal/tight hats), **CC#4 hi-hat openness** control, cymbal **chokes**, and large built-in **MIDI groove libraries** (grooves + fills organized by genre and song section, draggable to the timeline). They also include humanize/randomize-hits options and per-instrument velocity-to-sample curve editing. Practical advice repeated across their docs: build kick+snare first, then hats, then cymbals/fills; vary velocity and let round-robin breathe; don't slam everything to 127.

**Programmatic / code-based generation (Python: `mido`, `pretty_midi`).** For someone building tools with AI, generating drum MIDI in code is very practical. `pretty_midi` represents notes with pitch, start/end time (in seconds), and velocity 1–127; drums go on an instrument with `is_drum=True` (which maps to MIDI channel 10 / channel index 9). `mido` works at the message level (note_on/note_off with ticks). General algorithmic strategies:

1. **Lay down the grid** from tempo and PPQ: seconds-per-beat = 60/BPM; place kick/snare/hat events at their beat fractions.
2. **Velocity distributions:** don't use constants. Draw from a distribution per role — e.g., backbeat snare = Gaussian(mean=107, sd=4); hi-hat = base pattern [90,70,80,70] plus Gaussian noise sd≈5, clamped to 1–127; ghost notes = Gaussian(mean=35, sd=6). Clamp all to [1,127].
3. **Micro-timing:** add a small random offset per hit — Gaussian(mean=0, sd≈3 ms) matches the Hellmer & Madison figure — plus a *systematic* offset per instrument (e.g., hats −4 ms early, snare +10 ms late for a laid-back feel). Convert ms→ticks with ticks = ms × PPQ × BPM / 60000.
4. **Swing:** delay every other 8th (or 16th) by a fraction toward the next gridline — e.g., off-beat time = beat_start + swing_fraction × subdivision, where 0.5 = straight, 0.66 ≈ triplet. Make the swing fraction a function of tempo (higher/looser at slow tempo, toward 0.5 at fast tempo).
5. **Ghost notes:** insert low-velocity snare hits on off-16ths between backbeats with some probability, not every slot.
6. **Enforce playability in code:** cap simultaneous hand-voices at 2 and foot-voices at 2 at any timestamp; when an open hat is followed by a closed hat/pedal, shorten/cut the open hat (choke); when a crash fires, suppress the hat/ride on that subdivision; render flams as two notes 10–30 ms apart with the grace note quieter.
7. **Round-robin substitute:** if targeting a GM synth without round-robin, velocity variation is your only anti-machine-gun tool, so make it meaningful (and you can micro-vary pitch/tuning if the engine allows).

**Common mistakes that make programmed drums sound fake — and the fix:**
- **Identical velocities** → vary every repeated hit (±5–12) and use round-robin.
- **Everything dead-on the grid** → add ±3 ms / ±3–10-tick random timing and intentional push/lay-back; but keep it subtle (big scatter sounds sloppy, not human).
- **No ghost notes** → add quiet snare hits (~20–45) in funk/gospel/R&B/pop grooves.
- **No dynamics across sections** → terrace intensity (verse vs chorus), open hats and add crashes for lift, pull back for contrast.
- **Physically impossible parts** → obey two-hands/two-feet, choke open hats, free a hand for crashes, don't overlap fill toms with hats.
- **Static repeating loops** → vary each bar slightly, change fills, flip some ghost notes; build patterns 4–8 bars long to reduce obvious repetition.
- **No fills / a fill every bar** → fill at phrase boundaries (every 4/8 bars), not constantly and not never.
- **Ignoring hi-hat choke** → ensure open hats close on the following closed/pedal note.
- **Maxing everything to 127** → back off peaks to ~110–115; it restores tone and lets round-robin/velocity layers work.

### 7. Cross-Validation Against the Groove MIDI Dataset

To sanity-check the numbers above against real captured performances (not just cited papers),
all 1,150 files of Google Magenta's **Groove MIDI Dataset** (GMD — professional drummers on a
Roland TD-11, genre-tagged, CC BY 4.0, `magenta.withgoogle.com/datasets/groove`) were parsed
with `mido` and compared against `midi_builder/humanize/drums.py`'s parameters. Two findings
replicate cleanly; one does not, and the negative result is recorded here rather than discarded,
per this project's citation-honesty standard (see `research/grooves/README.md`).

- **Ghost notes are real and prevalent — confirmed.** Across ~135k real snare hits, 45.4% land
  below velocity 50, with a clear low-velocity sub-population (p25 = 34, squarely inside
  `GHOST_VELOCITY_RANGE` (20–45)). This is strong, high-sample-size confirmation that the
  ghost-note mechanism itself (not just its velocity range) reflects real drumming, not an
  invented embellishment.
- **Relative micro-timing tightness across voices — suggestive, not conclusive; contradicts a
  current assumption.** Measuring each hit's deviation from the nearest 16th-note grid (mean
  |deviation| in ms) across the whole dataset, closed hi-hat came out tightest (17.9 ms) and
  kick loosest among the "anchor" voices (22.0 ms) — the reverse of
  `TIMING_JITTER_MS_BY_INSTRUMENT`'s current assumption that kick is the tightest voice (1–3 ms)
  and hi-hat looser (2–5 ms). **Caveat that blocks acting on this:** a grid-deviation measure
  can't separate genuine random jitter from *intentional* placement — genre-specific 16th-note
  funk kick patterns, swing, and laid-back snare all read as "deviation" to this method, and GMD
  pools 18 genres/all tempos together. The absolute ms figures here are therefore not
  comparable to Hellmer & Madison's controlled-study SD, and the ordering could easily be a
  genre-mix artifact rather than a real per-voice tightness ranking. Left unresolved — worth a
  proper per-genre re-analysis before touching `TIMING_JITTER_MS_BY_INSTRUMENT`, not a basis to
  change it now.
- **Swing-ratio-vs-tempo cross-check — inconclusive, not a refutation of Friberg & Sundström.**
  An attempt to replicate `SWING_RATIO_BY_BPM` by measuring consecutive ride/hi-hat
  inter-onset-interval ratios on the jazz/blues/afrocuban/latin subset (262 files) produced a
  non-monotonic curve (≈1.0–1.3 at 80–160 BPM, jumping to ≈1.7–2.1 at 180–220 BPM, dropping back
  at 300 BPM) rather than the expected smooth decline toward 1:1 at higher tempo. Likely causes:
  mixing latin/afrocuban clave-based subdivision (not swing at all) into the same bucket as
  jazz swing, small sample sizes at tempo extremes (as few as 109 ratio-pairs), and up-tempo
  jazz frequently being felt in half-time (doubling the effective BPM bucket). This is a
  methodology failure, not evidence against the paper — `SWING_RATIO_BY_BPM` stays as-is.

## Recommendations

**Stage 1 — Build the skeleton (get it playing right).** Pick tempo, time signature, and the genre's core groove from §3–4. Program kick + snare first, then the hat/ride ostinato. Use realistic velocities from the table (snare ~107, hats ~60–95, kick ~90–110), not flat 100/127. Benchmark to change course: if the loop already sounds mechanical with correct velocities, your library likely lacks round-robin — switch to one that has it (or lean harder on velocity variation in code).

**Stage 2 — Humanize (dynamics first, then timing).** Add per-hit velocity variation (±5–12), ghost notes where the genre calls for them, and an accent pattern on repeated hats. Then add subtle timing: ±3 ms (±3–10 ticks at 480 PPQ) random, plus systematic hats-early/snare-late if you want push or lay-back. Apply swing matched to tempo. Benchmark: if it now sounds sloppy rather than loose, you've over-randomized — pull timing scatter back toward ±3 ms and re-tighten kick/crash to the grid.

**Stage 3 — Arrange dynamically (serve the song).** Terrace intensity by section: strip the kit in intros/verses, open hats and add crashes in choruses, place crashes on section downbeats, add tom/ride builds into big moments. Insert fills only at phrase ends. For worship specifically, program three clear dynamic levels (minimal / light groove / full groove) and simple one-hand fills.

**Stage 4 — Audit playability and repetition.** Walk through the part as if you had two hands and two feet: fix simultaneous open+closed hats, free a hand for every crash, choke ringing open hats, and un-overlap fill toms from cymbals. Vary each bar so nothing loops identically. Benchmark: if a drummer friend (or your own "air-drumming" test) can't physically play it, rewrite that bar.

**For the code-builder specifically:** model velocity as per-role Gaussian distributions, timing as small Gaussian noise (~3 ms SD) plus per-instrument systematic offsets, swing as a tempo-dependent off-beat delay fraction, and enforce the two-hands/two-feet + hi-hat-choke rules as hard constraints in your generator. This gives you humanization that matches the measured behavior of real drummers rather than arbitrary randomness. This directly parallels the guitar report's approach: just as strummed-guitar humanization models down/up-stroke timing and per-string strum spread, drum humanization models per-limb timing and velocity — and both share the 6/8 compound-triplet framework for worship ballads.

## Caveats
- **"More deviation = more human" is false.** Multiple controlled studies found that larger micro-timing deviations *lower* perceived groove, and quantized timing sometimes rates highest. Keep random timing subtle (single-digit milliseconds). The ~3 ms figure is a measured average, not a target to exceed.
- **Backbeat lay-back is genre/drummer-specific, not universal.** The ~17.4 ms laid-back snare figure (Danielsen et al. 2015) comes from drummers *instructed* to play laid-back; analyses of some classic funk found backbeat delay present only about half the time. Apply push/lay-back as an intentional stylistic choice, not a blanket rule.
- **Swing ratios are averages with wide variation.** The "2.38:1 at 132 BPM" and "up to 3.5:1 slow / toward 1:1 fast" figures are measured tendencies across a handful of famous drummers (Friberg & Sundström 2002); individual feel varies, and the tempo relationship isn't strictly linear (Honing & de Haas found no strictly linear fit).
- **GM note numbers are standard but modules extend/vary them.** Notes 35–81 are GM Level 1; many devices add sounds below 35 and above 81, and some remap. Always verify against your specific instrument or library.
- **Velocity ranges are starting points, not laws.** The exact numbers depend on the library's velocity-to-sample mapping and your mix. Some libraries have quirks (e.g., a given velocity slightly quieter than the one below it). Trust your ears and know your library.
- **Latin and bossa/samba on a kit are approximations** of full percussion ensembles; for authentic Latin feels you'd layer additional percussion (clave, agogô, shaker, congas), which is why those sections are lighter here.
- **Some laboratory figures are quoted secondhand.** A few precise values (e.g., 17.4 ms, 2.38:1) are drawn from peer-reviewed papers and academic summaries citing the originals rather than the original PDFs; the values are consistent across sources, but verify page-level figures against primary papers (Friberg & Sundström 2002; Danielsen et al. 2015; Hellmer & Madison 2015) if citing formally.