# Texas Shuffle: Drum + Bass Groove Pattern

Genre-specific groove reference, not a general instrument humanization doc (see
`research/*.md` for those). This documents the *pattern* — what a Texas shuffle drum kit
and bass actually play — as an optional input to composition; the general-purpose
`midi_builder/humanize/drums.py` and `bass.py` modules still handle the humanization
(timing jitter, velocity dynamics, articulation) on top of whatever pattern is chosen here.
Keep genre pattern knowledge here, not hardcoded into the humanize modules, per
PROJECT_INTENT.md's genre-neutral architecture.

## Origin and reference tempo

The Texas shuffle traces to Ray Price's 1956 "Crazy Arms" — the "Ray Price Beat": a
4/4 shuffle with **kick drum on all four downbeats** (four-on-the-floor), a departure from
the 2/4 honky-tonk feel that dominated country music before it. Stevie Ray Vaughan and
Double Trouble (Chris Layton, drums; Tommy Shannon, bass) are the canonical modern
reference point — "Pride and Joy" (1983) is documented at **126 BPM**, 4/4.

**Tempo across the catalog is wider than one reference point suggests.** "Cold Shot" runs
~109-115 BPM, "Scuttle Buttin'" ~158-162 BPM (per song-tempo databases — treat these as
approximate, not citation-quality sources the way the rest of this doc is). Real SRV-style
shuffles span roughly **109-162 BPM**; 126 BPM (Pride and Joy) is a reasonable single
reference point, not the ceiling or floor of the style.

Note: "Texas shuffle" and "Chicago/double shuffle" are used loosely and inconsistently
across sources — some drummers use the names interchangeably. The specific, most-cited
distinguishing feature of the *Texas* shuffle is the four-on-the-floor kick; the Chicago
shuffle is typically described as more heavily accented on 2 and 4 by both hands together,
without the constant kick underneath.

## Drum pattern

Built on a **triplet subdivision** (3 partials per quarter-note beat), not straight or
swung 8ths — treat each beat as a triplet with the middle partial usually "missed" on the
hi-hat and filled by a ghost note instead:

| Beat | Partial 1 (on the beat) | Partial 2 (middle) | Partial 3 |
|---|---|---|---|
| 1 | kick + hi-hat | ghost snare (quiet) | hi-hat |
| 2 | kick + hi-hat + **snare accent (loud)** | ghost snare (quiet) | hi-hat |
| 3 | kick + hi-hat | ghost snare (quiet) | hi-hat |
| 4 | kick + hi-hat + **snare accent (loud)** | ghost snare (quiet) | hi-hat |

- **Kick: four-on-the-floor**, all four beats — this is the single defining feature of the
  Texas shuffle specifically (not universal to blues shuffles generally). Getting this
  wrong (e.g. kick only on 1 & 3) is the most common way to under-shuffle a Texas feel.
- **Hi-hat**: the classic count is "play one, miss one, play one" per beat — hit the 1st and
  3rd triplet partial, rest on the 2nd.
- **Ghost snare**: fills that missed middle partial — quiet, played from close to the head
  (low stick height), on *every* beat, not just before the backbeat. This is denser than a
  simple "chick before 2 and 4" pattern.
- **Backbeat snare**: accented/loud on beats 2 and 4, coinciding with the kick and hi-hat's
  first partial (hi-hat keeps going underneath the backbeat, it doesn't stop).
- Chris Layton's playing on "Pride and Joy" specifically is often described as unhurried/
  natural-sounding despite being rhythmically tight — restraint plus ghost-note control,
  not a hard-driving or rushed feel.

## Bass pattern

- **Quarter-note pulse, not busy 8th-note boogie.** Tommy Shannon's hallmark is described
  as an "unyielding quarter note feel" — one note per beat as the backbone, not a
  continuous 8th-note alternation (that busier pattern is more generic/Chicago boogie-bass
  territory). This quarter-note pulse, sitting under the busier triplet-subdivided drums
  and guitar, is what reads as "laid back" / relatively "half-time" against the groove —
  even though it's technically on every beat, not literally every other beat.
- **Chord tones: root, 5th, and flatted 7th** as the core vocabulary for a Texas shuffle
  specifically (as opposed to the root-3rd-5th-6th "boogie" pattern, which is a different,
  more major-blues-flavored convention). The classic generic blues-shuffle vocabulary more
  broadly is root-3rd-5th-6th-b7, with alternation between the 5th and 6th being the
  "shuffle" hallmark of that pattern — both vocabularies are legitimate, but lean toward
  root-5th-b7 for a specifically Texas/SRV-flavored line.
- **Articulation**: dead/muted notes and hammer-ons, particularly on the "backside of the
  beat" (the upbeat/offbeat gaps between the quarter-note pulses) — not full 8th-note
  chord tones, but texture/push between the main hits. Maps to `add_ghost_notes` (dead
  notes in the gaps) and `apply_slide_or_hammer` (hammer-on legato) in `bass.py`.
- Walking/passing tones show up especially at chord-change transitions (approaching the
  next bar's root chromatically or diatonically), not as continuous scalar walking through
  every beat.

## Guitar (rhythm) — newly verified, extends beyond drums/bass

SRV's rhythm guitar technique is built on percussive muted "rakes" (an upstroke raked across
muted strings, landing on the "a" of the triplet, played slightly behind the beat for push)
contrasted hard against accented fretted chord hits — one lesson source describes his rhythm
playing as full of "constant thumb-over-the-neck bass notes, muted ghost strokes and
percussive accents." The dynamic *contrast* between near-silent ghost rakes and loud accents
is the documented principle. Specific MIDI velocity numbers (e.g. "ghost rakes at 20-45,
accents at 95-120") are **not attested anywhere** — they're a plausible implementation
choice for translating the qualitative contrast into MIDI, not a sourced fact. If used, treat
them as your own calibration decision, not a citation.

## Applying this in code

Compose the note data directly (triplet-grid drum hits, quarter-note bass pulses using
R-5-b7) as plain note dicts, then run them through the existing humanize modules for
timing/velocity/articulation — do not hardcode this pattern into `drums.py`/`bass.py`
themselves, it's a swappable groove choice, not a general instrument behavior. See
`midi_builder/humanize/drums.py`'s `apply_swing`/`humanize_timing`/`apply_velocity_dynamics`
and `bass.py`'s `apply_velocity_dynamics`/`add_ghost_notes`/`apply_slide_or_hammer`.

## Sources

- [Ray Price — Country Music Hall of Fame](https://www.countrymusichalloffame.org/hall-of-fame/ray-price)
- [The Creation of Ray Price's "Texas Shuffle"](https://www.ubisoft.com/en-us/game/rocksmith/plus/news-updates/5ftNl2C23a07l76E6asVZI/the-creation-of-ray-prices-texas-shuffle)
- [Ray Price, 87, Popularized 4/4 Shuffle Beat — CBS Sacramento](https://www.cbsnews.com/sacramento/news/ray-price-87-popularized-44-shuffle-beat-popular-on-honky-tonk-jukeboxes/)
- [Style guide: The 4/4 and 2/4 shuffles — Professor Honky Tonk](https://professorhonkytonk.wordpress.com/style-guide-the-4-4-and-2-4-shuffles/)
- [Show me the differences between Chicago and Texas shuffles — Drum Forum](https://www.drumforum.org/threads/show-me-in-youtube-the-differences-between-chicago-and-texas-shuffles.139343/)
- [TEXAS SHUFFLE de-mystified — Drum Forum](https://www.drumforum.org/threads/texas-shuffle-de-mystified.875/)
- [Bass Players To Know: Tommy Shannon — No Treble](https://www.notreble.com/buzz/2017/03/24/bass-players-to-know-tommy-shannon/)
- [Tommy Shannon and Chris Layton shaped Stevie Ray Vaughan's Texas Flood — Guitar World](https://www.guitarworld.com/artists/bassists/tommy-shannon-stevie-ray-vaughan-pride-and-joy)
- [BASS LINES BY JAIME VAZQUEZ: TOMMY SHANNON'S STYLE! — Bass Musician Magazine](https://bassmusicianmagazine.com/2012/11/bass-lines-by-jaime-vazquez-tommy-shannons-style/)
- [How To Play A Texas Shuffle In E on Bass — No Treble](https://www.notreble.com/buzz/2023/10/25/how-to-play-a-texas-shuffle-in-e/)
- [Root, Fifth, and Flat Seventh — StudyBass](https://www.studybass.com/lessons/common-bass-patterns/root-fifth-flat-seventh/)
- [Applying Root, 5th, Flat 7th and 8 to the Blues — StudyBass](https://www.studybass.com/lessons/blues-bass/applying-root-5-flat-7-8-to-the-blues/)
- [Blues Shuffle Groove Exercises with Ghost Notes — Drumology](https://drumologytutorials.com/drum-tutorials/p/blues-shuffle-fatbacks-with-ghost-notes-bwsas)
- [Lesson: Ghost Notes Style and Placement — DRUM! Magazine](https://drummagazine.com/lesson-ghost-note-style-and-placement/)
- [12 Shuffle Drum Grooves — beat-note.app](https://beat-note.app/blog/genre/technique/2024/08/14/shuffle-drum-grooves/)
- [Blackstar Amplification — Stevie Ray Vaughan Style Raking](https://blackstaramps.com/lessons/stevie-ray-vaughan-style-raking/)
- Song-tempo databases (SongBPM, GetSongBPM) for the Cold Shot / Scuttle Buttin' tempo range — approximate, not primary sources
