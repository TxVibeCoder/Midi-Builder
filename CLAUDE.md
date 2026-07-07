# MIDI Builder

Turns a short plain-language musical idea into a structurally complete, humanized
MIDI draft. See [PROJECT_INTENT.md](PROJECT_INTENT.md) for the full rationale — the
short version: this is a personal, compounding skills library, not a polished product.
Genre-agnostic by design; humanization is per-instrument, not a generic "add randomness"
pass.

## Layout

- `research/` — source-of-truth research docs (one per instrument), each a deep dive
  into that instrument's real-world timing/velocity/articulation behavior with citations.
  These are read by humans and by whoever writes/updates `midi_builder/humanize/*`; the
  code is the derived artifact, the research doc is the derived-from.
- `midi_builder/humanize/` — Python modules, one per instrument, implementing the
  concrete numeric parameters from the matching research doc (timing jitter ranges,
  velocity curves, articulation rules) as callable functions. Prefer code here over
  prompt instructions whenever the underlying data is already known — see Working
  Philosophy in PROJECT_INTENT.md.
- `skills/` — Claude Code skills. One `humanize-<instrument>` skill per instrument
  (thin wrapper: when to reach for it, how to call the matching `midi_builder` module)
  plus `build-midi`, the orchestrator skill that goes idea → arrangement → MIDI file.
- `output/` — generated `.mid` files (gitignored; scratch, not source of truth).

## Conventions

- Every humanization function takes and returns plain data (note dicts / lists), no
  hidden state, no genre assumptions baked in — genre/feel is always a parameter, never
  a branch hardcoded into a function.
- New instruments follow the same pattern: `research/<Instrument>.md` (research) →
  `midi_builder/humanize/<instrument>.py` (parameters as code) → `skills/humanize-<instrument>/SKILL.md`
  (wrapper skill).
- When a generated draft sounds wrong, fix the *skill file*, not just the one-off output —
  this project's whole value is compounding quality across sessions (see Working
  Philosophy in PROJECT_INTENT.md). Prefer correcting the numeric params in
  `midi_builder/humanize/*.py` (and noting why in the matching research doc) over
  patching a single generation script.
- Uses [mido](https://mido.readthedocs.io/) for MIDI I/O.

## Repo sanitation policy

- `git config core.hooksPath` is set to `.githooks` for this repo. `.githooks/pre-commit`
  blocks any commit that stages a file matching a secrets pattern (`.env`, `.pem`, `.key`,
  `*credentials*.json`, `*secret*`), contains a secret-like string in its diff (AWS keys,
  private-key headers, Slack/OpenAI-style tokens, generic `api_key = "..."` assignments),
  or exceeds 5 MB (generated MIDI/audio belongs in `output/`, which is gitignored, not in
  history).
- If a fresh clone or another machine loses the hook, re-run `git config core.hooksPath .githooks`.
- `.gitignore` excludes secrets, venvs, caches, OS/editor cruft, and generated audio/MIDI
  under `output/`. `.gitattributes` forces LF line endings for text and marks MIDI/audio/image
  files as binary so git never tries to diff or normalize them.
- Never commit with `--no-verify` to bypass the hook without asking first — if it's a false
  positive, fix the pattern or confirm with the user before overriding it.

## Instruments covered so far

Piano, bass guitar, acoustic guitar (strumming), acoustic drums. More to come — see
Core Goal 4 in PROJECT_INTENT.md (strings, brass, woodwinds, synths, vocals, ...).
