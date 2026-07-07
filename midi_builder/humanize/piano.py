"""Humanization functions for acoustic piano MIDI parts, per research/Piano.md."""

import random

# --- Timing jitter (Section 6 / Practical settings) ---
TIMING_JITTER_MS = (-8, 8)  # Logic ~10 ticks, Reaper 10-20 ticks ~= +/-4-10ms; practical starting settings say +/-5-10ms

# --- Melody lead / voicing (Goebl 2001; Section 3, 6) ---
MELODY_LEAD_MS = (20, 30)  # Goebl 2001: melody leads accompaniment by ~20-30ms, up to 40-50ms with strong emphasis
MELODY_LEAD_MS_EMPHASIZED = (40, 50)  # Goebl 2001: strongly emphasized melody lead
MELODY_VELOCITY_BOOST = (15, 30)  # "melody +15 to +30 velocity above inner voices" (Practical starting settings)

# --- Rolled / block chord spread (Section 3, 6, 8) ---
ROLL_SUBTLE_MS_PER_NOTE = (1, 5)  # "not perfectly stacked" block chord roll, bottom-to-top
ROLL_AUDIBLE_MS_PER_NOTE = (10, 25)  # audible hand-roll, bottom-to-top
ROLL_EXPRESSIVE_MS_PER_NOTE = (25, 50)  # deliberately expressive roll, up toward ~50ms between notes

# --- Velocity dynamics (Logic Pro step-input manual table, Section 5) ---
DYNAMIC_VELOCITY_RANGES = {
    "ppp": (1, 16),
    "pp": (16, 32),
    "p": (32, 48),
    "mp": (48, 64),
    "mf": (64, 80),
    "f": (80, 96),
    "ff": (96, 112),
    "fff": (112, 127),
}  # Logic Pro velocity table: ppp..fff -> 16,32,48,64,80,96,112,127 with "common working range" bands

VELOCITY_JITTER = (-8, 8)  # "randomize +/-3-8 units around your target"; using outer bound as symmetric default range

# --- Pedal (CC64) timing (Section 4, 8) ---
PEDAL_PRESS_DELAY_MS = (20, 60)  # CC64=127 pressed ~20-60ms after the new chord's Note-On (syncopated/legato pedaling)
PEDAL_LIFT_LEAD_MS = 0  # CC64=0 lift "exactly at or a hair before" the new chord's Note-On
PEDAL_HALF_VALUES = (50, 90)  # half-pedaling: continuous CC64 ~50-90 for partial damper contact

# --- Accents (Section 5) ---
ACCENT_VELOCITY_BOOST = (15, 30)  # bring out an important note by spiking velocity ~15-30 units above neighbors

# --- Mud-zone reference (Section 2) ---
MUD_ZONE_CEILING_MIDI = 48  # keep close/thirds voicings above roughly C3 (MIDI 48); below use roots/5ths/octaves only


def _rand(rng, lo, hi):
    return rng.uniform(lo, hi)


def _clamp_velocity(v):
    return max(1, min(127, int(round(v))))


def humanize_timing(notes, bpm, jitter_ms=TIMING_JITTER_MS, rng=None):
    rng = rng or random.Random()
    out = []
    for n in notes:
        offset = _rand(rng, jitter_ms[0], jitter_ms[1]) / 1000.0
        new = dict(n)
        new["start"] = max(0.0, n["start"] + offset)
        out.append(new)
    return out


def voice_melody(notes, lead_ms=MELODY_LEAD_MS, velocity_boost=MELODY_VELOCITY_BOOST, rng=None):
    rng = rng or random.Random()
    out = [dict(n) for n in notes]

    # group right-hand notes into onset clusters (same start time)
    clusters = {}
    for i, n in enumerate(out):
        clusters.setdefault(round(n["start"], 6), []).append(i)

    for start, idxs in clusters.items():
        if len(idxs) < 1:
            continue
        top_idx = max(idxs, key=lambda i: out[i]["pitch"])
        lead = _rand(rng, lead_ms[0], lead_ms[1]) / 1000.0
        boost = _rand(rng, velocity_boost[0], velocity_boost[1])
        out[top_idx]["start"] = max(0.0, out[top_idx]["start"] - lead)
        out[top_idx]["velocity"] = _clamp_velocity(out[top_idx]["velocity"] + boost)

    return out


def roll_chord(notes, per_note_ms=ROLL_AUDIBLE_MS_PER_NOTE, rng=None):
    rng = rng or random.Random()
    if not notes:
        return []
    out = [dict(n) for n in notes]
    # sort bottom-to-top by pitch; melody (top) note arrives last
    order = sorted(range(len(out)), key=lambda i: out[i]["pitch"])
    cumulative = 0.0
    for rank, i in enumerate(order):
        if rank > 0:
            cumulative += _rand(rng, per_note_ms[0], per_note_ms[1]) / 1000.0
        out[i]["start"] = out[i]["start"] + cumulative
    return out


def apply_velocity_dynamics(notes, dynamic_level, rng=None, jitter=VELOCITY_JITTER):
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


def generate_pedal_cc(chord_onset_times, bpm, press_delay_ms=PEDAL_PRESS_DELAY_MS,
                       lift_lead_ms=PEDAL_LIFT_LEAD_MS, rng=None):
    rng = rng or random.Random()
    events = []
    onsets = sorted(chord_onset_times)
    for i, onset in enumerate(onsets):
        lift_time = max(0.0, onset - (lift_lead_ms / 1000.0))
        if i > 0:
            events.append({"time": lift_time, "value": 0})
        delay = _rand(rng, press_delay_ms[0], press_delay_ms[1]) / 1000.0
        events.append({"time": onset + delay, "value": 127})
    return events


def humanize_piano_part(left_hand_notes, right_hand_notes, bpm, dynamic_level="mf", rng=None):
    rng = rng or random.Random()

    left = apply_velocity_dynamics(left_hand_notes, dynamic_level, rng=rng)
    right = apply_velocity_dynamics(right_hand_notes, dynamic_level, rng=rng)

    right = voice_melody(right, rng=rng)

    for n in left:
        n["hand"] = n.get("hand", "left")
    for n in right:
        n["hand"] = n.get("hand", "right")

    all_notes = left + right
    all_notes = humanize_timing(all_notes, bpm, rng=rng)

    onset_times = sorted(set(round(n["start"], 3) for n in left_hand_notes + right_hand_notes))
    cc = generate_pedal_cc(onset_times, bpm, rng=rng)

    return {"notes": all_notes, "cc": cc}


if __name__ == "__main__":
    rng = random.Random(42)

    left_hand = [
        {"pitch": 36, "start": 0.0, "duration": 1.0, "velocity": 70},
        {"pitch": 43, "start": 0.0, "duration": 1.0, "velocity": 70},
        {"pitch": 41, "start": 1.0, "duration": 1.0, "velocity": 70},
        {"pitch": 48, "start": 1.0, "duration": 1.0, "velocity": 70},
    ]
    right_hand = [
        {"pitch": 60, "start": 0.0, "duration": 1.0, "velocity": 75},
        {"pitch": 64, "start": 0.0, "duration": 1.0, "velocity": 75},
        {"pitch": 67, "start": 0.0, "duration": 1.0, "velocity": 75},
        {"pitch": 62, "start": 1.0, "duration": 1.0, "velocity": 75},
        {"pitch": 65, "start": 1.0, "duration": 1.0, "velocity": 75},
        {"pitch": 69, "start": 1.0, "duration": 1.0, "velocity": 75},
    ]

    result = humanize_piano_part(left_hand, right_hand, bpm=90, dynamic_level="mf", rng=rng)

    print("Notes:")
    for note in sorted(result["notes"], key=lambda n: (n["start"], n["pitch"])):
        print(f"  {note}")

    print("CC64 events:")
    for ev in result["cc"]:
        print(f"  {ev}")
