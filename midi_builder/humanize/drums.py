"""Acoustic drum-kit humanization params/functions derived from research/Acoustic Drums.md."""

import random

# --- GM drum map (Sec 1) ---
KICK = 36
SNARE = 38
SIDE_STICK = 37
CLOSED_HH = 42
PEDAL_HH = 44
OPEN_HH = 46
RIDE = 51
CRASH_1 = 49
CRASH_2 = 57

# --- Velocity ranges by role, Sec 2 "Velocity shaping" + Sec 6 summary table ---
VELOCITY_RANGES = {
    KICK: (85, 100),          # verse kick 85-100, chorus 100-115 (dynamic_level shifts this)
    SNARE: (100, 115),        # backbeat snare 100-115
    SIDE_STICK: (60, 85),     # cross-stick, folk/country ballad range (Sec 4 "~50-80"), kept audible
    CLOSED_HH: (60, 95),      # closed hi-hat 60-95, accents to 100
    OPEN_HH: (80, 100),       # open hi-hat 80-100
    PEDAL_HH: (50, 75),       # foot "chick", not explicitly ranged; softer than closed hat by convention
    RIDE: (60, 95),           # treated like hats for bow pattern dynamics
    CRASH_1: (110, 120),      # crash accents 110-120
    CRASH_2: (110, 120),
}
GHOST_VELOCITY_RANGE = (20, 45)                # ghost notes 20-45, Sec 2/6
GHOST_VELOCITY_LAYERS = (25, 35, 45)           # layered ghost velocities so repeats aren't identical, Sec 2

HIHAT_16TH_ACCENT_PATTERN = (90, 70, 80, 70)   # repeating 16th-hat accent trick, Sec 2

# Dynamic-level velocity offsets applied on top of base ranges, Sec 5 "three dynamic levels" /
# Sec 3 stage recs (minimal / light groove / full groove terracing)
DYNAMIC_LEVEL_OFFSETS = {
    "pp": -30,   # lay out / minimal
    "p": -18,    # light groove
    "mp": -8,
    "mf": 0,     # baseline = the VELOCITY_RANGES values above
    "f": 10,
    "ff": 18,    # full groove / chorus energy
}

VELOCITY_MACHINE_GUN_JITTER = (5, 12)          # never-identical-repeat variation, Sec 2 "±5-12"

# --- Micro-timing, Sec 2 "Micro-timing" + Sec 6 table (Hellmer & Madison 2015) ---
TIMING_JITTER_SD_MS = 3.0                      # measured random-component SD ~3ms
TIMING_JITTER_MS_BY_INSTRUMENT = {
    KICK: (1.0, 3.0),          # keep anchors tight; small SD, often near-grid
    SNARE: (2.0, 5.0),         # backbeat snare, moderate jitter
    SIDE_STICK: (2.0, 5.0),
    CLOSED_HH: (2.0, 5.0),     # hats "looser" continuous variation but still small per doc
    OPEN_HH: (2.0, 5.0),
    PEDAL_HH: (2.0, 5.0),
    RIDE: (2.0, 5.0),
    CRASH_1: (0.0, 1.0),       # crashes/downbeats kept dead-on grid, Sec 2 "keep anchors tight"
    CRASH_2: (0.0, 1.0),
}
DEFAULT_TIMING_JITTER_MS = (2.0, 5.0)          # fallback ±1-5 ms range, Sec 2/6

# Systematic (intentional, non-random) push/lay-back offsets in ms, Sec 2 "Push vs lay-back"
SYSTEMATIC_OFFSET_MS = {
    CLOSED_HH: -4.0,    # hats nudged ~2-6ms ahead for drive; producers commonly use ~4-6ms
    OPEN_HH: -4.0,
    PEDAL_HH: -4.0,
    RIDE: -4.0,
    SNARE: 8.0,         # snare nudged back ~8ms for laid-back feel (up to 17.4ms per Danielsen et al.)
}
LAID_BACK_SNARE_MAX_MS = 17.4      # Danielsen et al. 2015, instructed laid-back snare delay
KICK_SNARE_UNISON_OFFSET_MS = 2.0  # nudge kick 1-3ms off snare on unison hits, Sec 2

# --- Swing, Sec 2 "Swing quantified" + Sec 6 table ---
SWING_STRAIGHT_FRACTION = 0.5          # 50% = straight, off-beat exactly halfway
SWING_TRIPLET_FRACTION = 0.667         # ~66-67% = true triplet swing (2:1 ratio)
SWING_MPC_MAX_FRACTION = 0.75          # MPC-style swing tops out ~75%, beyond which it's not "swing"
SWING_SUBTLE_FRACTION_RANGE = (0.54, 0.63)  # 54-63% = subtle groove, Sec 6 table
SWING_MIN_SHORT_NOTE_MS = 100.0        # minimum floor on the short off-beat note at fast tempo

# Tempo-dependent swing ratio anchors (ratio = long:short duration), Friberg & Sundstrom 2002
SWING_RATIO_BY_BPM = (
    (60, 3.5),    # slow tempo, loosest swing, up to 3.5:1
    (132, 2.38),  # measured average at 132 BPM
    (150, 2.0),   # ~triple-feel territory
    (300, 1.0),   # fast tempo, straightens toward 1:1
)

SUBDIVISION_TICKS_480PPQ = {"8th": 240, "16th": 120, "quarter": 480, "8th_triplet": 160}

# --- Ghost notes, Sec 2/5/6 ---
GHOST_NOTE_DEFAULT_DENSITY = 0.4       # probability a given off-16th slot gets a ghost note

# --- Flams, Sec 2 "Physical constraints" ---
FLAM_OFFSET_MS_RANGE = (10.0, 30.0)    # grace note 10-30ms before main hit (SOS: -6 to -30ms)
FLAM_VELOCITY_RATIO = 0.6              # grace note quieter than primary hit

# --- Fills, Sec 5 ---
FILL_CRESCENDO_VELOCITY_RANGE = (90, 120)   # crescendo fill ramp 90 -> 120
SNARE_ROLL_VELOCITY_RANGE = (60, 70)        # rolls rarely played at full force


def _get_rng(rng):
    return rng if rng is not None else random.Random()


def _ms_to_sec(ms):
    return ms / 1000.0


def _swing_ratio_for_bpm(bpm):
    points = SWING_RATIO_BY_BPM
    if bpm <= points[0][0]:
        return points[0][1]
    if bpm >= points[-1][0]:
        return points[-1][1]
    for (b0, r0), (b1, r1) in zip(points, points[1:]):
        if b0 <= bpm <= b1:
            t = (bpm - b0) / (b1 - b0)
            return r0 + t * (r1 - r0)
    return points[-1][1]


def _swing_fraction_for_bpm(bpm, swing_amount):
    """Blend straight (0.5) toward a tempo-appropriate swing fraction, scaled by swing_amount 0-1."""
    ratio = _swing_ratio_for_bpm(bpm)
    # ratio r means long:short = r:1 over a beat split in two -> long fraction = r/(r+1)
    full_fraction = ratio / (ratio + 1.0)
    full_fraction = min(full_fraction, SWING_MPC_MAX_FRACTION)
    return SWING_STRAIGHT_FRACTION + swing_amount * (full_fraction - SWING_STRAIGHT_FRACTION)


def apply_swing(notes, bpm, swing_amount=0.0, subdivision="8th"):
    """Delay off-beat subdivision hits toward the tempo-matched swing ratio (Sec 2)."""
    sec_per_beat = 60.0 / bpm
    ticks = SUBDIVISION_TICKS_480PPQ.get(subdivision, SUBDIVISION_TICKS_480PPQ["8th"])
    sub_sec = sec_per_beat * (ticks / 480.0)
    fraction = _swing_fraction_for_bpm(bpm, swing_amount)
    min_short_sec = _ms_to_sec(SWING_MIN_SHORT_NOTE_MS)

    result = []
    for note in notes:
        new_note = dict(note)
        grid_pos = note["start"] / sub_sec
        nearest_pair_start = round(grid_pos / 2.0) * 2 * sub_sec
        offset_in_pair = note["start"] - nearest_pair_start
        is_offbeat = abs(offset_in_pair - sub_sec) < (sub_sec * 0.25)
        if is_offbeat:
            delayed_start = nearest_pair_start + 2 * sub_sec * fraction
            short_note_dur = 2 * sub_sec * (1.0 - fraction)
            if short_note_dur < min_short_sec:
                delayed_start = nearest_pair_start + (2 * sub_sec - min_short_sec)
            new_note["start"] = delayed_start
        result.append(new_note)
    return result


def humanize_timing(notes, bpm, jitter_ms_by_instrument=None, rng=None):
    """Apply small per-note Gaussian timing jitter plus systematic push/lay-back offsets (Sec 2)."""
    rng = _get_rng(rng)
    jitter_map = dict(TIMING_JITTER_MS_BY_INSTRUMENT)
    if jitter_ms_by_instrument:
        jitter_map.update(jitter_ms_by_instrument)

    result = []
    for note in notes:
        new_note = dict(note)
        lo, hi = jitter_map.get(note["pitch"], DEFAULT_TIMING_JITTER_MS)
        sd_ms = (lo + hi) / 2.0 if lo != hi else lo
        jitter_ms = rng.gauss(0.0, sd_ms) if sd_ms > 0 else 0.0
        jitter_ms = max(-hi, min(hi, jitter_ms))
        systematic_ms = SYSTEMATIC_OFFSET_MS.get(note["pitch"], 0.0)
        new_note["start"] = max(0.0, note["start"] + _ms_to_sec(jitter_ms + systematic_ms))
        result.append(new_note)
    return result


def apply_velocity_dynamics(notes, dynamic_level="mf", accent_map=None, rng=None):
    """Apply per-instrument velocity ranges with jitter, scaled by dynamic_level (Sec 2/5/6)."""
    rng = _get_rng(rng)
    accent_map = accent_map or {}
    offset = DYNAMIC_LEVEL_OFFSETS.get(dynamic_level, 0)

    result = []
    for i, note in enumerate(notes):
        new_note = dict(note)
        lo, hi = VELOCITY_RANGES.get(note["pitch"], (60, 100))
        base = rng.uniform(lo, hi) + offset
        jitter = rng.uniform(*VELOCITY_MACHINE_GUN_JITTER) * rng.choice((-1, 1))
        velocity = base + jitter
        if accent_map.get(i) or accent_map.get(note.get("start")):
            velocity += 15
        new_note["velocity"] = int(max(1, min(127, round(velocity))))
        result.append(new_note)
    return result


def add_ghost_notes(notes, bpm, density=GHOST_NOTE_DEFAULT_DENSITY,
                     velocity_range=GHOST_VELOCITY_RANGE, rng=None, snare_pitch=SNARE):
    """Insert quiet snare ghost notes on off-16th slots between existing snare hits (Sec 2/5/6)."""
    rng = _get_rng(rng)
    sec_per_beat = 60.0 / bpm
    sixteenth = sec_per_beat / 4.0

    snare_starts = sorted(n["start"] for n in notes if n["pitch"] == snare_pitch)
    if len(snare_starts) < 2:
        result = list(notes)
    else:
        result = list(notes)
        occupied = {round(n["start"], 6) for n in notes}
        for a, b in zip(snare_starts, snare_starts[1:]):
            slot = a + sixteenth
            while slot < b - (sixteenth * 0.5):
                if rng.random() < density and round(slot, 6) not in occupied:
                    velocity = rng.choice(GHOST_VELOCITY_LAYERS)
                    velocity += rng.randint(-4, 4)
                    velocity = max(velocity_range[0], min(velocity_range[1], velocity))
                    result.append({
                        "pitch": snare_pitch,
                        "start": slot,
                        "duration": min(n["duration"] for n in notes if n["pitch"] == snare_pitch) or 0.05,
                        "velocity": int(velocity),
                    })
                    occupied.add(round(slot, 6))
                slot += sixteenth
    return sorted(result, key=lambda n: n["start"])


def apply_flam(notes, target_pitch, flam_offset_ms=FLAM_OFFSET_MS_RANGE,
                flam_velocity_ratio=FLAM_VELOCITY_RATIO, rng=None):
    """Turn matching hits into flams: a quieter grace note 10-30ms before the main hit (Sec 2)."""
    rng = _get_rng(rng)
    result = []
    for note in notes:
        if note["pitch"] != target_pitch:
            result.append(dict(note))
            continue
        offset_ms = rng.uniform(*flam_offset_ms)
        grace_start = max(0.0, note["start"] - _ms_to_sec(offset_ms))
        grace_velocity = max(1, min(127, int(round(note["velocity"] * flam_velocity_ratio))))
        result.append({
            "pitch": note["pitch"],
            "start": grace_start,
            "duration": note["duration"],
            "velocity": grace_velocity,
        })
        result.append(dict(note))
    return sorted(result, key=lambda n: n["start"])


def humanize_drum_part(notes, bpm, dynamic_level="mf", swing_amount=0.0, rng=None):
    """Compose swing, ghost notes, velocity dynamics and timing jitter into one call."""
    rng = _get_rng(rng)
    out = apply_swing(notes, bpm, swing_amount=swing_amount)
    out = apply_velocity_dynamics(out, dynamic_level=dynamic_level, rng=rng)
    out = add_ghost_notes(out, bpm, rng=rng)
    out = humanize_timing(out, bpm, rng=rng)
    return sorted(out, key=lambda n: n["start"])


if __name__ == "__main__":
    bpm = 100.0
    beat = 60.0 / bpm
    pattern = []
    for beat_num in range(4):
        t = beat_num * beat
        if beat_num in (0, 2):
            pattern.append({"pitch": KICK, "start": t, "duration": 0.1, "velocity": 100})
        if beat_num in (1, 3):
            pattern.append({"pitch": SNARE, "start": t, "duration": 0.1, "velocity": 105})
        pattern.append({"pitch": CLOSED_HH, "start": t, "duration": 0.05, "velocity": 80})
        pattern.append({"pitch": CLOSED_HH, "start": t + beat / 2.0, "duration": 0.05, "velocity": 70})

    humanized = humanize_drum_part(pattern, bpm, dynamic_level="mf", swing_amount=0.4)
    for note in humanized:
        print(note)
