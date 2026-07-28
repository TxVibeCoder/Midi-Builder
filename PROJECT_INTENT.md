# MIDI Builder — Project Intent

## Purpose

This project exists to take a musical idea — expressed in plain language, e.g. "a laid-back shuffle groove" or "driving, aggressive electronic beat" — and turn it into a rough-draft MIDI file that already sounds musically convincing, not robotic or mechanical. The system should improve over time: every session spent generating and refining output should feed back into the skills library, so future drafts get closer to "good" on the first pass.

This is not meant to be a polished, user-facing product. It's a working Claude Code directory — a personal toolkit — for going from idea to a usable MIDI sketch quickly, with quality that keeps compounding as the skill files mature.

## Background / Why This Exists

I recently built two full multi-track MIDI arrangements by hand with Claude's help — including per-instrument humanization and a full mixing pipeline via ffmpeg. That process required a lot of ad hoc research into how to humanize MIDI for piano, bass guitar, acoustic guitar, and drums (timing deltas, velocity curves, note-length behavior, etc.).

That research shouldn't be one-off. It should become a durable, reusable skills library that any future MIDI work — in this project or in other tools like Forge (my in-progress DAW) — can draw on.

I make a wide range of music, so this project should stay genre-agnostic. Nothing here should be tuned or biased toward one style — the skills should describe general musical/technical principles (timing behavior, velocity behavior, groove mechanics) that can be applied across any genre I decide to work in on a given day.

## Core Goals

1. **Idea → Draft, fast.** Give the system a short musical description and get back a MIDI file that's arrangement-complete: right instruments, right structure, right feel — not just correct notes.
2. **Sound human, not sequenced.** Every instrument track should carry appropriate humanization — timing, velocity, articulation — tuned to that specific instrument's real-world playing behavior, not a generic "add some randomness" pass.
3. **Compounding quality.** Each session's output and feedback should refine the skill files themselves. The goal is that MIDI output quality trends upward the more this project gets used, not that every session starts from a blank slate.
4. **Expand beyond the four instruments already researched.** Piano, bass guitar, acoustic guitar, and drums are the starting point. The library should grow to cover a wide range of instruments — strings, brass, woodwinds, synths, vocals, and more — as needed, without assuming any particular genre.
5. **Groove awareness, not genre lock-in.** The system should be structured so different grooves and feels (straight time, swing/shuffle, polyrhythm, syncopated, four-on-the-floor, etc.) are all first-class citizens, selectable per-session rather than baked into the architecture.

## Secondary Idea: 2D Control Surface for Feel

Inspired by GarageBand's "Smart Drummer" — instead of separate sliders for volume and complexity, a single 2D pad where position maps to a blend of loudness and complexity (bottom-left = quiet/simple, top-right = loud/complex, etc.), with the two axes interpolated rather than toggled independently. This is a stretch goal, not a v1 requirement, but the skills architecture should keep this kind of parametric control in mind rather than boxing itself into fixed presets.

## Relationship to Other Projects

- **Not a replacement for Forge** (the sibling `..\FORGE` directory). Forge is being built for
  live, real-time control (EDM-style, controller-driven performance) — a different problem
  from generating arrangement drafts. MIDI Builder is about composition and drafting; Forge
  is about live playback and control.
- **Feeds Forge and other tools.** Humanization skills and generated MIDI drafts from this
  project should be usable as raw material inside Forge or other audio tools, not siloed.
- **Standalone from the MOOG Project** (the sibling `..\MOOG Project` directory), which houses
  SynthStack, MP3 Press, ClipKit, and Board Builder, and from John (stem separator). Those
  remain isolated, single-purpose projects. This project doesn't need to integrate with them
  directly — if MIDI Builder ever needs MP3 rendering, that's handled locally (see
  `output`/audio-rendering notes in CLAUDE.md), not by reaching into MP3 Press.

## What "Done" Looks Like for a Session

Given a short prompt describing a musical idea, the system should produce:
- A structurally complete MIDI file (intro/verse/chorus/etc. as appropriate, not just a loop)
- Multiple instrument tracks appropriate to the idea, each humanized per that instrument's skill file
- Output that's good enough to use as a real working draft — something to build on, not something to throw away

## Working Philosophy

- Prefer **code-based skills** (Python functions with concrete, tested parameters) over purely prompt-based instructions where the underlying data is already known — e.g., specific timing/velocity values from humanization research. Prompt-based reasoning is still appropriate for higher-level decisions like arrangement structure or stylistic phrasing choices.
- Treat this as an **iterative research project**, not a one-shot build. Skill files should be living documents that get corrected and sharpened based on what actually sounds right when played back.
- Ground truth matters more than theory — when in doubt, generate, listen, and adjust the skill file based on what's actually wrong, rather than speculating about what might be wrong.
- Keep everything genre-neutral by design. Any genre-specific knowledge (e.g., a particular groove style) should live as an optional, swappable input to the skills — not hardcoded into them.
