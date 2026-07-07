"""Humanization functions for fiddle MIDI parts, per research/Fiddle.md."""

import math
import random

# --- Bow attack envelope (Sec 1) ---
ATTACK_TRANSIENT_MS = (10.0, 50.0)  # stick-slip transient decay, higher-freq components
ATTACK_BUILDUP_MS = (38.0, 69.0)  # measured amplitude buildup to steady state (600-900mN bow force)
LEGATO_SWELL_MS = 1000.0  # commercial libraries' documented crescendo-attack for sustained notes

# --- Bow direction accent (Sec 2) ---
DOWNBOW_VELOCITY_BOOST = (5, 15)  # downstrokes: decrescendo tendency, land on accented beats
UPBOW_VELOCITY_CUT = (5, 15)  # upstrokes: crescendo tendency, land on unaccented beats

# --- Named bow patterns (Sec 2, bluegrass/old-time) ---
CHOP_DURATION_MS = (15.0, 40.0)  # percussive near-frog strike, snare-substitute on 2 and 4
CHOP_VELOCITY_RANGE = (70, 100)

# --- Vibrato (Sec 4) ---
VIBRATO_RATE_HZ = (5.7, 6.3)  # measured mean rate, 1st position -> 5th position
VIBRATO_DEPTH_CENTS = (25.0, 50.0)  # pedagogy-cited width; measured range extends to 40-108
VIBRATO_CC = 1  # most common convention (EastWest, VSL); not universal - some libs use CC2/21

# --- Timing (generic, not fiddle-specific unless noted) ---
TIMING_JITTER_MS = (-10.0, 10.0)

# --- Velocity dynamics (matches the ppp..fff scale used across modules) ---
DYNAMIC_VELOCITY_RANGES = {
    "ppp": (1, 20),
    "pp": (20, 35),
    "p": (35, 50),
    "mp": (50, 65),
    "mf": (65, 85),
    "f": (85, 100),
    "ff": (100, 115),
    "fff": (115, 127),
}
VELOCITY_JITTER = (-8, 8)


def _get_rng(rng):
    return rng if rng is not None else random.Random()


def _clamp_velocity(v):
    return max(1, min(127, int(round(v))))


def _clamp_cc(v):
    return max(0, min(127, int(round(v))))


def humanize_timing(notes, bpm, jitter_ms=TIMING_JITTER_MS, rng=None):
    rng = _get_rng(rng)
    out = []
    for n in notes:
        offset = rng.uniform(jitter_ms[0], jitter_ms[1]) / 1000.0
        new = dict(n)
        new["start"] = max(0.0, n["start"] + offset)
        out.append(new)
    return out


def apply_velocity_dynamics(notes, dynamic_level, rng=None, jitter=VELOCITY_JITTER):
    rng = _get_rng(rng)
    lo, hi = DYNAMIC_VELOCITY_RANGES.get(dynamic_level, DYNAMIC_VELOCITY_RANGES["mf"])
    out = []
    for n in notes:
        base = rng.uniform(lo, hi)
        jittered = base + rng.uniform(jitter[0], jitter[1])
        new = dict(n)
        new["velocity"] = _clamp_velocity(jittered)
        out.append(new)
    return out


def apply_bow_accent(notes, start_direction="down", rng=None):
    """Alternates down/up-bow velocity shaping (Sec 2): downbow lands accented (boosted),
    upbow lands unaccented (cut) - mechanical bowing physics, not arbitrary jitter."""
    rng = _get_rng(rng)
    out = [dict(n) for n in notes]
    is_down = start_direction == "down"
    for n in out:
        if is_down:
            boost = rng.uniform(*DOWNBOW_VELOCITY_BOOST)
            n["velocity"] = _clamp_velocity(n["velocity"] + boost)
        else:
            cut = rng.uniform(*UPBOW_VELOCITY_CUT)
            n["velocity"] = _clamp_velocity(n["velocity"] - cut)
        is_down = not is_down
    return out


def generate_vibrato_cc(start_time, duration, bpm, rate_hz=None, depth_cents=None,
                         control=VIBRATO_CC, steps_per_cycle=8, rng=None):
    """Stepped approximation of a sine-wave pitch oscillation (Sec 4), mapped to a CC value
    a sample library crossfades against recorded vibrato depth - not a literal pitch bend."""
    rng = _get_rng(rng)
    if rate_hz is None:
        rate_hz = rng.uniform(*VIBRATO_RATE_HZ)
    if depth_cents is None:
        depth_cents = rng.uniform(*VIBRATO_DEPTH_CENTS)
    cycle_s = 1.0 / rate_hz
    step_s = cycle_s / steps_per_cycle
    events = []
    t = 0.0
    depth_scale = min(1.0, depth_cents / 50.0)  # normalize against the pedagogy-cited ~50c width
    while t <= duration:
        phase = (t / cycle_s) * 2 * math.pi
        value = 64 + int(round(63 * depth_scale * math.sin(phase)))
        events.append({"time": start_time + t, "control": control, "value": _clamp_cc(value)})
        t += step_s
    return events


def add_chop(notes, bpm, position_beat, pitch, velocity_range=CHOP_VELOCITY_RANGE,
             duration_ms=CHOP_DURATION_MS, rng=None):
    """A percussive near-frog bow strike (Sec 2), snare-substitute placed on backbeats."""
    rng = _get_rng(rng)
    beat_seconds = 60.0 / bpm
    start = position_beat * beat_seconds
    duration = rng.uniform(duration_ms[0], duration_ms[1]) / 1000.0
    velocity = _clamp_velocity(rng.uniform(velocity_range[0], velocity_range[1]))
    return list(notes) + [{"pitch": pitch, "start": start, "duration": duration, "velocity": velocity}]


def humanize_fiddle_part(notes, bpm, dynamic_level="mf", start_bow_direction="down", rng=None):
    """Compose velocity dynamics, bow-direction accent, and timing into one pass. Vibrato and
    chops are not auto-generated - call generate_vibrato_cc/add_chop directly at composition
    time (step 3 of skills/build-midi/SKILL.md), since which notes get vibrato or become
    chops is an arrangement decision, not something a generic pass should guess at."""
    rng = _get_rng(rng)
    result = apply_velocity_dynamics(notes, dynamic_level, rng=rng)
    result = apply_bow_accent(result, start_direction=start_bow_direction, rng=rng)
    result = humanize_timing(result, bpm, rng=rng)
    return {"notes": result, "cc": []}


if __name__ == "__main__":
    rng = random.Random(42)
    beat = 60.0 / 120.0

    notes = [
        {"pitch": 69, "start": i * beat, "duration": beat, "velocity": 85}
        for i in range(4)
    ]
    result = humanize_fiddle_part(notes, bpm=120.0, dynamic_level="mf", rng=rng)
    result["notes"] = add_chop(result["notes"], bpm=120.0, position_beat=1.5, pitch=69, rng=rng)

    vibrato = generate_vibrato_cc(0.0, duration=beat, bpm=120.0, rng=rng)

    print("Notes:")
    for n in sorted(result["notes"], key=lambda x: x["start"]):
        print(f"  {n}")
    print(f"Vibrato CC ({len(vibrato)} events):")
    for e in vibrato[:6]:
        print(f"  {e}")

    assert len(result["notes"]) == 5  # 4 melody notes + 1 chop
    values = [e["value"] for e in vibrato]
    assert min(values) < 64 < max(values), "vibrato should oscillate around center (64)"
    print("OK: chop added, vibrato oscillates around center value.")
