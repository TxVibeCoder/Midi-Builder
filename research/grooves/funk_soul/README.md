# Funk & Soul Groove Research

Five docs — James Brown, Sly and the Family Stone, Parliament-Funkadelic, Motown, and
Stax/Southern soul — researched from scratch (6 parallel agents, no secondhand dump to
verify this time, same as the rock batch). See `research/grooves/README.md` for the
citation standard this follows.

## Where funk actually sits: neither swing-ratio nor "just straight"

The rock batch (`research/grooves/rock/README.md`) found rock's rhythm is straight
subdivision + backbeat, with swing ratio simply not applying. Funk turns out to be a third,
distinct category — not swing-ratio-driven like blues/country, but not *just* straight
backbeat like rock either. The real academic source here is Anne Danielsen's **Presence and
Pleasure: The Funk Grooves of James Brown and Parliament** (Wesleyan University Press, 2006 —
peer-reviewed, won the 2007 Irving Lowens Award), which analyzes funk groove through five
categories: pulse, beat subdivision, **syncopation**, counter-rhythm, and microrhythm. Funk's
foundation is a **straight 16th-note grid** (typically the hi-hat), with syncopated
kick/snare placement and ghost notes doing the genre-defining rhythmic work — not a swing
percentage. Where "funk swing" is discussed at all in production contexts, it's an optional
16th-note-shuffle technique layered onto that straight grid, not a structural default the way
triplet swing is for blues.

**Practical implication**: like the rock docs, don't assign a swing percentage to any style
below — `apply_swing(notes, bpm, swing_amount=0.0)` is the right default. Unlike the rock
docs, syncopation and ghost-note placement (not just backbeat accent) are the genuinely
central, sourced technical concern, and `midi_builder/humanize/drums.py`'s existing
`add_ghost_notes`/`GHOST_NOTE_DEFAULT_DENSITY` machinery is directly relevant here in a way
it wasn't for any rock subgenre.

## Ghost-note density: a real gap, not a hidden fact

No source found gives a numeric ghost-note density or velocity ratio specific to funk, and —
important — **no source compares ghost-note density between James Brown/Stubblefield-style
and Bootsy Collins/P-Funk-style playing**. This is a genuine gap in the literature, not
something to paper over with an invented number. Where the docs below suggest JB-style is
tighter/more clipped and P-Funk is looser/more syncopated-bass-forward, that's tagged
Reasonable synthesis (a defensible read of each artist's *other* documented characteristics),
not a sourced density comparison. `drums.py`'s `GHOST_NOTE_DEFAULT_DENSITY = 0.4` is a
reasonable starting point for any style in this batch; adjust by ear per song, not per a
citable number.

## "The pocket": a real, distinct concept from swing ratio

Multiple sources converge on "the pocket" as tight *inter-musician* timing agreement (drummer
and bassist locking together), explicitly associated with funk as the genre where
pocket-playing is most central. This is real and citable as a concept — but the specific
"5ms is the perceptible threshold between musicians" figure repeated in some production
sources has no primary study behind it and should be treated as an unsourced heuristic if
used.

## Docs in this directory

- `james_brown.md` — Clyde Stubblefield, Jabo Starks, "on the one"; the "Funky Drummer"
  break specifically
- `sly_and_the_family_stone.md` — Larry Graham (see the slap-bass origin nuance below),
  Greg Errico, early drum-machine/live-drum blending
- `parliament_funkadelic.md` — Bootsy Collins (looser, effects-laden, post-JB), George
  Clinton's "the one" extension, jam-oriented arrangements
- `motown.md` — James Jamerson, Benny Benjamin, the Funk Brothers house band
- `stax_southern_soul.md` — Al Jackson Jr. ("the Human Metronome"), Duck Dunn, Booker T &
  the M.G.'s

## A caught nuance worth flagging up front: "Larry Graham invented slap bass"

This extremely commonly repeated claim needed real qualification. Graham's own account (Guitar
World, No Treble, Bass Musician Magazine interviews) is genuine and specific: he developed
thumb-thump/finger-pluck technique on **electric** bass around 1967-68, out of necessity (no
drummer). But percussive slap technique on the *upright* (double) bass predates this by
decades — documented in early-20th-century New Orleans jazz (Bill Johnson, Pops Foster,
Chester Zardis), used to project the instrument before amplification. The defensible claim is
narrower than the popular one: **Graham brought thumb-slap technique to the electric bass
specifically**, not slap technique in absolute terms. See `sly_and_the_family_stone.md`.
