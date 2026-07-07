"""Humanization functions for pedal steel guitar MIDI parts, per research/Pedal Steel.md."""

import random

# --- Copedent reference (E9 tuning, string 10/lowest -> string 1/highest; Sec 3) ---
# B2 D3 E3 F#3 G#3 B3 E4 G#4 D#4 F#4 - note strings 8-7-6 (G#4 D#4 F#4) aren't in strict
# pitch order, a real, intentional quirk of the tuning for chord-fingering convenience.
E9_TUNING = [47, 50, 52, 54, 56, 59, 64, 68, 63, 66]
PEDAL_A_STRINGS = (5, 10)  # raises a whole step: B->C# (indices below use 1-based string #)
PEDAL_B_STRINGS = (3, 6)  # raises a half step: G#->A
PEDAL_C_STRINGS = (4, 5)  # raises a whole step each: E->F#, B->C#

# --- Pitch bend (Sec 4) ---
BEND_RANGE_SEMITONES = 2  # E9 copedent is predominantly whole-step changes; inferred default,
# not directly sourced - verify against the actual rendering soundfont if it matters
PITCHWHEEL_MAX = 8191  # signed 14-bit range is -8192..8191
GLIDE_DURATION_MS = (150.0, 400.0)  # no source quantifies this (Sec 4/5) - design heuristic

# --- Volume swell (Sec 2) ---
SWELL_DURATION_MS = (300.0, 1200.0)  # no source quantifies this - design heuristic, longer
# for a ballad swell, shorter for a rhythmic fill
SWELL_STEPS = 12  # number of CC ramp steps to approximate a smooth swell

# --- Timing (Sec 5) ---
TIMING_JITTER_MS = (-10.0, 10.0)  # generic jitter, not steel-specific
BEHIND_BEAT_MS = (10.0, 30.0)  # borrowed generic micro-timing threshold (No Treble: ~10ms
# imperceptible, ~20ms+ noticeable) - not a pedal-steel-specific citation, a design anchor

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


def _clamp_pitchwheel(v):
    return max(-8192, min(8191, int(round(v))))


def humanize_timing(notes, bpm, jitter_ms=TIMING_JITTER_MS, pocket_offset_ms=0.0, rng=None):
    """Per-note jitter plus a constant pocket offset; use pocket_offset_ms > 0 for the
    documented (but unquantified) behind-the-beat feel - see BEHIND_BEAT_MS."""
    rng = _get_rng(rng)
    out = []
    for n in notes:
        offset = (rng.uniform(jitter_ms[0], jitter_ms[1]) + pocket_offset_ms) / 1000.0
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


def generate_volume_swell_cc(start_time, bpm, swell_ms=None, control=11, target_value=100,
                              steps=SWELL_STEPS, rng=None):
    """A real swell is picked at full force with volume near zero, then raised afterward
    (Sec 2) - emits a CC ramp starting at the note's own start time, not before it."""
    rng = _get_rng(rng)
    if swell_ms is None:
        swell_ms = SWELL_DURATION_MS
    duration_s = rng.uniform(swell_ms[0], swell_ms[1]) / 1000.0
    events = []
    for i in range(steps + 1):
        frac = i / steps
        value = int(round(frac * target_value))
        events.append({"time": start_time + frac * duration_s, "control": control, "value": value})
    return events


def generate_pitch_glide(start_time, bpm, semitones, from_semitones=0.0,
                          bend_range_semitones=BEND_RANGE_SEMITONES, glide_ms=None, steps=8, rng=None):
    """A pedal/lever change glides pitch continuously while the string rings (Sec 1) - emits
    pitchwheel events ramping from the bend value for `from_semitones` to the bend value for
    `semitones`, holding a single note rather than retriggering. Both are ABSOLUTE bend
    amounts from the note's written pitch (not deltas from each other) - e.g. a pedal press
    then release is `generate_pitch_glide(t1, bpm, semitones=2)` followed by
    `generate_pitch_glide(t2, bpm, semitones=0, from_semitones=2)`. Getting `from_semitones`
    wrong produces an audible jump-then-glide instead of a single smooth motion - verified by
    rendering through FluidSynth and pitch-tracking the output, see tests/render_smoke_test.py
    for the general pattern."""
    rng = _get_rng(rng)
    if glide_ms is None:
        glide_ms = GLIDE_DURATION_MS
    duration_s = rng.uniform(glide_ms[0], glide_ms[1]) / 1000.0
    start_val = _clamp_pitchwheel((from_semitones / bend_range_semitones) * PITCHWHEEL_MAX)
    target_val = _clamp_pitchwheel((semitones / bend_range_semitones) * PITCHWHEEL_MAX)
    events = []
    for i in range(steps + 1):
        frac = i / steps
        value = int(round(start_val + frac * (target_val - start_val)))
        events.append({"time": start_time + frac * duration_s, "value": _clamp_pitchwheel(value)})
    return events


def humanize_pedal_steel_part(notes, bpm, dynamic_level="mf", pocket_offset_ms=0.0, rng=None):
    """Compose velocity dynamics and timing into one pass. Swells and glides are not
    auto-generated here - call generate_volume_swell_cc/generate_pitch_glide directly per
    note at composition time (step 3 of skills/build-midi/SKILL.md), since which notes swell
    or glide is an arrangement decision, not something a generic pass should guess at."""
    rng = _get_rng(rng)
    result = apply_velocity_dynamics(notes, dynamic_level, rng=rng)
    result = humanize_timing(result, bpm, pocket_offset_ms=pocket_offset_ms, rng=rng)
    return {"notes": result, "cc": [], "pitchbend": []}


if __name__ == "__main__":
    rng = random.Random(42)
    beat = 60.0 / 72.0  # 72 BPM ballad

    notes = [
        {"pitch": 68, "start": 0.0, "duration": beat * 2, "velocity": 90},
        {"pitch": 71, "start": beat * 2, "duration": beat * 2, "velocity": 85},
    ]
    result = humanize_pedal_steel_part(notes, bpm=72.0, dynamic_level="mf",
                                        pocket_offset_ms=15.0, rng=rng)

    swell = generate_volume_swell_cc(result["notes"][0]["start"], bpm=72.0, rng=rng)
    press = generate_pitch_glide(result["notes"][1]["start"], bpm=72.0, semitones=2, rng=rng)
    # a real pedal press-then-release: the release must start FROM the pressed state
    # (from_semitones=2), not from center, or it jumps before gliding - see the docstring.
    release = generate_pitch_glide(result["notes"][1]["start"] + beat, bpm=72.0,
                                    semitones=0, from_semitones=2, rng=rng)

    print("Notes:")
    for n in result["notes"]:
        print(f"  {n}")
    print("Swell CC:")
    for e in swell:
        print(f"  {e}")
    print("Pitch glide (press):")
    for e in press:
        print(f"  {e}")
    print("Pitch glide (release):")
    for e in release:
        print(f"  {e}")

    assert swell[0]["value"] == 0 and swell[-1]["value"] == 100
    assert press[0]["value"] == 0 and press[-1]["value"] == PITCHWHEEL_MAX
    assert release[0]["value"] == PITCHWHEEL_MAX and release[-1]["value"] == 0
    print("OK: swell ramps 0->target; press glides 0->full bend; release glides back down"
          " from the press's end value (not from center), so chaining them is one smooth motion.")
