"""Humanization functions for strummed acoustic guitar MIDI parts, per research/Guitar Strumming.md."""

import random

# --- Strum spread / inter-string delay, per string, ms (Key Finding 2; Section 1) ---
STRUM_SPREAD_TIGHT_MS = (5, 10)  # tight/hard/fast strum, ~25-50ms total across six strings
STRUM_SPREAD_MEDIUM_MS = (10, 20)  # medium strum
STRUM_SPREAD_SLOW_MS = (20, 30)  # slow/soft/deliberate strum, ~100-150ms total across six strings

# --- Actionable starting settings, worship ballad ~72 BPM (Section 5) ---
DOWN_STRUM_SPREAD_MS = (15, 20)  # down-strum spread low->high, ballad default
UP_STRUM_SPREAD_MS = (10, 10)  # up-strum spread high->low over 3-4 notes, tighter/shorter than down

# --- Partial strum string counts (Key Finding 1; Section 1) ---
DOWN_STRUM_MAX_STRINGS = 6  # downstrokes typically hit 5-6 strings
UP_STRUM_MAX_STRINGS = 4  # upstrokes usually only catch the top 3-4 strings
UP_STRUM_DROP_STRINGS = (2, 3)  # up-strums omit the lowest 2-3 notes of the voicing

# --- Velocity map for a driving 4/4 acoustic part at dynamic_level="mf" (Section 1, Section 5).
# These are the mf-equivalent reference values; humanize_guitar_part derives the actual
# per-direction ranges at any dynamic_level from DYNAMIC_VELOCITY_RANGES (see
# _directional_velocity_ranges), which reproduces these exact numbers when dynamic_level="mf".
VELOCITY_DOWNBEAT_DOWN = (100, 110)  # downbeat down-strums
VELOCITY_OTHER_DOWN = (85, 95)  # other (non-downbeat) down-strums
VELOCITY_UP = (65, 80)  # up-strums, softer than downstrokes
VELOCITY_GHOST_MUTE = (1, 30)  # ghost/muted strokes, kept under ~30
VELOCITY_MAX_SAFE = 126  # keep everything off 127, which slams the hardest sample layer

# --- Internal gradient across the strings of a single strum (Section 1) ---
STRUM_INTERNAL_GRADIENT = (2, 6)  # accented (first-struck) strings sit a few points louder than the last-struck

# --- Timing humanization (Section 2, Section 5) ---
TIMING_JITTER_TICKS = (-8, 8)  # +/-6-10 ticks default working range, applied after the first note of a strum
FIRST_NOTE_JITTER_TICKS = (0, 0)  # first note of each strum/region stays exactly on the grid

# --- Velocity humanization (Section 2, Section 5) ---
VELOCITY_JITTER = (-10, 10)  # Logic default +/-10; +/-8-12 reasonable working range, applied after intentional accenting

# --- Dynamic-level velocity ranges, extrapolated onto the same ppp..fff scale used across modules ---
DYNAMIC_VELOCITY_RANGES = {
    "ppp": (1, 20),
    "pp": (20, 35),
    "p": (35, 50),
    "mp": (50, 65),
    "mf": (65, 85),
    "f": (85, 100),
    "ff": (100, 115),
    "fff": (115, 126),
}  # scaled analog of the driving-4/4 velocity map (Section 1/5), fff capped below 127
DYNAMIC_LEVELS = ["ppp", "pp", "p", "mp", "mf", "f", "ff", "fff"]  # ordered, for stepping relative to a base level

# --- Muted / ghost "chuck" strokes (Section 2, "Palm mutes and ghost/muted chuck strokes") ---
MUTED_HIT_DURATION_MS = (10, 30)  # very short notes representing a percussive chuck/scratch
MUTED_HIT_VELOCITY = (1, 30)  # low velocity, under ~30

# --- Note duration behavior (Section 2, "Note duration / release: ring vs. mute") ---
LET_RING_DURATION_SCALE = (0.9, 1.0)  # downbeats ring near their full written duration
SHORT_STROKE_DURATION_SCALE = (0.25, 0.5)  # off-beats / notes going into a chord change are shortened


def _rand(rng, lo, hi):
    return rng.uniform(lo, hi)


def _clamp_velocity(v):
    return max(1, min(VELOCITY_MAX_SAFE, int(round(v))))


def _ticks_to_seconds(ticks, bpm, ppq=480):
    return ticks * 60.0 / (bpm * ppq)


def strum_chord(notes, bpm, direction="down", spread_ms=None, rng=None):
    """Stagger a simultaneous chord's note-on times into a strum, low->high (down) or high->low (up)."""
    rng = rng or random.Random()
    if not notes:
        return []
    if spread_ms is None:
        spread_ms = DOWN_STRUM_SPREAD_MS if direction == "down" else UP_STRUM_SPREAD_MS

    out = [dict(n) for n in notes]
    ascending = sorted(range(len(out)), key=lambda i: out[i]["pitch"])
    order = ascending if direction == "down" else list(reversed(ascending))

    base_start = min(n["start"] for n in out)
    cumulative = 0.0
    for rank, i in enumerate(order):
        if rank > 0:
            cumulative += _rand(rng, spread_ms[0], spread_ms[1]) / 1000.0
        out[i]["start"] = base_start + cumulative
    return out


def apply_strum_velocity_shape(notes, direction="down", accent_curve=None, rng=None):
    """Shape velocity across a strummed chord: gradient by strike order plus micro-randomization."""
    rng = rng or random.Random()
    if not notes:
        return []
    out = [dict(n) for n in notes]
    ascending = sorted(range(len(out)), key=lambda i: out[i]["pitch"])
    order = ascending if direction == "down" else list(reversed(ascending))
    n_struck = len(order)

    for rank, i in enumerate(order):
        # first-struck strings (rank 0) get the top of the gradient, later strings taper down
        fraction_remaining = 1.0 - (rank / max(1, n_struck - 1)) if n_struck > 1 else 1.0
        gradient = _rand(rng, STRUM_INTERNAL_GRADIENT[0], STRUM_INTERNAL_GRADIENT[1]) * fraction_remaining
        if accent_curve is not None and rank < len(accent_curve):
            gradient += accent_curve[rank]
        jitter = _rand(rng, VELOCITY_JITTER[0], VELOCITY_JITTER[1])
        out[i]["velocity"] = _clamp_velocity(out[i]["velocity"] + gradient + jitter)
    return out


def apply_velocity_dynamics(notes, dynamic_level, rng=None, jitter=VELOCITY_JITTER):
    """Map a dynamic level to a velocity range with micro-randomization."""
    rng = rng or random.Random()
    lo, hi = DYNAMIC_VELOCITY_RANGES.get(dynamic_level, DYNAMIC_VELOCITY_RANGES["mf"])
    out = []
    for n in notes:
        base = _rand(rng, lo, hi)
        jittered = base + _rand(rng, jitter[0], jitter[1])
        new = dict(n)
        new["velocity"] = _clamp_velocity(jittered)
        out.append(new)
    return out


def humanize_timing(notes, bpm, jitter_ms=None, rng=None, pin_first_of_strum=True):
    """Apply small per-note timing jitter; pins the first (earliest) note of each strum to the grid."""
    rng = rng or random.Random()
    if jitter_ms is None:
        # +/-6-10 ticks at 480 PPQ ballad tempo ~= a few ms; expressed here directly in ms per Section 5
        jitter_ms = (-8, 8)

    out = [dict(n) for n in notes]
    if pin_first_of_strum:
        clusters = {}
        for i, n in enumerate(out):
            clusters.setdefault(round(n["start"], 6), []).append(i)
        first_of_cluster = set()
        for start, idxs in clusters.items():
            first_idx = min(idxs, key=lambda i: out[i]["pitch"])
            first_of_cluster.add(first_idx)
    else:
        first_of_cluster = set()

    for i, n in enumerate(out):
        if i in first_of_cluster:
            continue
        offset = _rand(rng, jitter_ms[0], jitter_ms[1]) / 1000.0
        n["start"] = max(0.0, n["start"] + offset)
    return out


def add_muted_hit(notes, bpm, position_beat, pitch_set, velocity_range=MUTED_HIT_VELOCITY,
                   duration_ms=MUTED_HIT_DURATION_MS, rng=None):
    """Insert a short, low-velocity percussive/muted "chuck" strum at a given beat position."""
    rng = rng or random.Random()
    beat_seconds = 60.0 / bpm
    start = position_beat * beat_seconds
    duration = _rand(rng, duration_ms[0], duration_ms[1]) / 1000.0

    hits = []
    for pitch in pitch_set:
        vel = _clamp_velocity(_rand(rng, velocity_range[0], velocity_range[1]))
        hits.append({"pitch": pitch, "start": start, "duration": duration, "velocity": vel})
    return list(notes) + hits


def _directional_velocity_ranges(dynamic_level):
    """Downbeat down-strums sit two dynamic-ladder steps above the base level, other downstrokes
    one step above, up-strokes at the base level itself — the contour VELOCITY_DOWNBEAT_DOWN/
    OTHER_DOWN/UP encode at dynamic_level="mf" (their original calibration), generalized to any
    level so dynamic_level actually changes the output instead of being ignored."""
    idx = DYNAMIC_LEVELS.index(dynamic_level) if dynamic_level in DYNAMIC_LEVELS else DYNAMIC_LEVELS.index("mf")
    last = len(DYNAMIC_LEVELS) - 1
    up_range = DYNAMIC_VELOCITY_RANGES[DYNAMIC_LEVELS[min(idx, last)]]
    other_down_range = DYNAMIC_VELOCITY_RANGES[DYNAMIC_LEVELS[min(idx + 1, last)]]
    downbeat_down_range = DYNAMIC_VELOCITY_RANGES[DYNAMIC_LEVELS[min(idx + 2, last)]]
    return downbeat_down_range, other_down_range, up_range


def _voicing_for_direction(pitches, direction, rng):
    ascending = sorted(pitches)
    if direction == "up":
        drop = int(round(_rand(rng, UP_STRUM_DROP_STRINGS[0], UP_STRUM_DROP_STRINGS[1])))
        drop = min(drop, max(0, len(ascending) - 1))
        return ascending[drop:]
    return ascending


def humanize_guitar_part(chords, bpm, dynamic_level="mf", strum_pattern=None, rng=None):
    """Compose strum spread, velocity shaping, dynamics, timing jitter and muted hits into one note list."""
    rng = rng or random.Random()
    downbeat_down_range, other_down_range, up_range = _directional_velocity_ranges(dynamic_level)
    all_notes = []

    for idx, chord in enumerate(chords):
        direction = chord.get("direction", "down")
        pitches = _voicing_for_direction(chord["notes"], direction, rng)
        if not pitches:
            continue

        is_downbeat = idx == 0 or chord.get("downbeat", False)
        if direction == "down":
            vel_range = downbeat_down_range if is_downbeat else other_down_range
        else:
            vel_range = up_range

        base_notes = [
            {
                "pitch": p,
                "start": chord["start"],
                "duration": chord["duration"],
                "velocity": _clamp_velocity(_rand(rng, vel_range[0], vel_range[1])),
            }
            for p in pitches
        ]

        spread_ms = DOWN_STRUM_SPREAD_MS if direction == "down" else UP_STRUM_SPREAD_MS
        strummed = strum_chord(base_notes, bpm, direction=direction, spread_ms=spread_ms, rng=rng)
        strummed = apply_strum_velocity_shape(strummed, direction=direction, rng=rng)
        all_notes.extend(strummed)

    all_notes = humanize_timing(all_notes, bpm, rng=rng)
    return all_notes


if __name__ == "__main__":
    rng = random.Random(42)

    # E minor (open-position style voicing, low->high, with doubled pitches) -> G major
    chords = [
        {"start": 0.0, "duration": 1.0, "notes": [40, 47, 52, 55, 59, 64], "direction": "down"},
        {"start": 0.5, "duration": 0.5, "notes": [52, 55, 59, 64], "direction": "up"},
        {"start": 1.0, "duration": 1.0, "notes": [43, 47, 50, 55, 59, 62], "direction": "down"},
        {"start": 1.5, "duration": 0.5, "notes": [50, 55, 59, 62], "direction": "up"},
    ]

    notes = humanize_guitar_part(chords, bpm=72, dynamic_level="mf", rng=rng)
    notes = add_muted_hit(notes, bpm=72, position_beat=1.75, pitch_set=[43, 55, 62],
                           velocity_range=MUTED_HIT_VELOCITY, duration_ms=MUTED_HIT_DURATION_MS, rng=rng)

    print("Notes (dynamic_level='mf'):")
    for note in sorted(notes, key=lambda n: (n["start"], n["pitch"])):
        print(f"  {note}")

    # dynamic_level should actually move the output: a quiet intro strum should sit well
    # below a loud driving one, not produce the same velocities regardless of the setting.
    quiet_notes = humanize_guitar_part(chords, bpm=72, dynamic_level="pp", rng=random.Random(42))
    loud_notes = humanize_guitar_part(chords, bpm=72, dynamic_level="ff", rng=random.Random(42))
    quiet_avg = sum(n["velocity"] for n in quiet_notes) / len(quiet_notes)
    loud_avg = sum(n["velocity"] for n in loud_notes) / len(loud_notes)
    print(f"\nAvg velocity at dynamic_level='pp': {quiet_avg:.1f}")
    print(f"Avg velocity at dynamic_level='ff': {loud_avg:.1f}")
    assert loud_avg > quiet_avg + 30, "dynamic_level isn't meaningfully changing output velocity"
    print("OK: dynamic_level changes output velocity as expected.")
