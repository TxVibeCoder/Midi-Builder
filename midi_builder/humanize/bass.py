"""Humanization functions for bass guitar MIDI parts, per research/Bass Guitar.md."""

import random

# --- Timing (Sec 4/6, "Micro-timing, push and layback", "Timing humanization") ---
TIMING_JITTER_MS_DEFAULT = (-10.0, 10.0)  # +/-10 ticks @480 PPQ ~= +/-10 ms; "even just +/-10 ticks can add subtle life"
TIMING_WINDOW_MS = (-40.0, 40.0)  # expressive push/layback range: "within roughly +/-10-40 ms"
TIMING_ELECTRONIC_MAX_MS = 20.0  # against quantized/electronic tracks, stay <=20 ms
TIMING_LIVE_MAX_MS = 40.0  # with all-live feel, can stretch to +/-40 ms
LAID_BACK_TICKS = (5, 15)  # laid-back bass sits +5 to +15 ticks behind grid (480 PPQ, 120 BPM)
PUSHED_TICKS = (-15, -5)  # pushed bass sits -5 to -15 ticks ahead of grid
NEGATIVE_MEAN_ASYNC_BASS_MS = -17.0  # Camara et al. 2020: bass "on-the-beat" mean onset M=-17ms, SD=12

# --- Velocity (Sec 3/5/6, "Suggested velocity map", "Velocity humanization") ---
VELOCITY_RANGES = {
    "ghost": (1, 20),  # ghost/dead notes
    "ballad": (40, 70),  # soft fingerstyle ballad
    "mp": (40, 70),
    "mf": (70, 100),  # normal fingerstyle groove
    "f": (100, 120),  # accented downbeats / driving rock
    "ff": (115, 127),  # slap/pop accents & hard picks
}
VELOCITY_WOBBLE = (10, 20)  # wobble within a band, e.g. +/-10-20 around a center
VELOCITY_ACCENT_BOOST = 10  # bump downbeats/accented beats by roughly +10
VELOCITY_DOWNBEAT_MAX = 127  # strong downbeats between 120-127
VELOCITY_DOWNBEAT_MIN = 120
VELOCITY_PASSING_MAX = 115  # faster 16th/32nd passing notes between 100-115
VELOCITY_PASSING_MIN = 100

# --- Note length (Sec 2/6, "Note length/legato vs staccato", tick reference) ---
NOTE_LENGTH_FRACTION = {
    "staccato": (0.10, 0.40),  # staccato/dead ~= 10-40% of the beat
    "normal": (0.60, 0.90),  # normal ~= 60-90% of the beat
    "legato": (1.00, 1.15),  # legato >= 100% (overlapping into the next note)
}
NOTE_LENGTH_TICKS_EXAMPLE = (280, 420)  # "trim some notes to ~280 ticks and let others ring to ~420 ticks" @480 PPQ
PPQ_REFERENCE = 480  # tick reference used throughout the doc

# --- Ghost notes (Sec 2/6, "Muting and ghost notes", "Ghost and dead notes") ---
GHOST_VELOCITY_RANGE = (1, 20)  # velocity ~1-20
GHOST_DURATION_FRACTION = (0.05, 0.15)  # "very short duration", modeled as fraction of the beat
GHOST_DENSITY_DEFAULT = 0.25  # probability of inserting a ghost note in a given gap; genre/style dependent
GHOST_BEAT_OFFSET_FRACTION = (0.5, 0.75)  # placed on the "e" or "a" of the beat, just before/after a main note

# --- Slides / hammer-ons / pull-offs (Sec 2/6/8, "Slides are represented with...") ---
SLIDE_BEND_RANGE_SEMITONES = 12  # recommended bend range for bass slides is +/-12 semitones
SLIDE_BEND_UNITS_PER_SEMITONE = 683  # 8191 / 12 ~= 683 pitch-bend units per semitone
SLIDE_DURATION_MS = (80.0, 150.0)  # short expressive slide takes roughly 80-150 ms
LEGATO_OVERLAP_MS = (10.0, 40.0)  # "very short overlap" for legato hammer-on/pull-off/slide notes, glide time minimal
GM_BEND_RANGE_DEFAULT_SEMITONES = 2  # default GM bend range is +/-2 semitones (contrast with the 12 above)


def _get_rng(rng):
    return rng if rng is not None else random.Random()


def _beat_seconds(bpm):
    return 60.0 / bpm


def humanize_timing(notes, bpm, jitter_ms=TIMING_JITTER_MS_DEFAULT, pocket_offset_ms=0.0, rng=None):
    """Apply per-note random jitter plus a constant pocket (push/layback) offset."""
    rng = _get_rng(rng)
    lo, hi = jitter_ms
    out = []
    for n in notes:
        offset_s = (rng.uniform(lo, hi) + pocket_offset_ms) / 1000.0
        new = dict(n)
        new["start"] = max(0.0, n["start"] + offset_s)
        out.append(new)
    return out


def apply_velocity_dynamics(notes, dynamic_level, accent_beats=None, rng=None):
    """Map a dynamic level name to a velocity range with micro-randomization, boosting accent beats."""
    rng = _get_rng(rng)
    lo, hi = VELOCITY_RANGES.get(dynamic_level, VELOCITY_RANGES["mf"])
    wobble_lo, wobble_hi = VELOCITY_WOBBLE
    accent_beats = accent_beats or set()
    out = []
    for i, n in enumerate(notes):
        center = rng.randint(lo, hi)
        wobble = rng.randint(-wobble_lo, wobble_hi)
        vel = center + wobble
        if i in accent_beats:
            vel += VELOCITY_ACCENT_BOOST
        vel = max(1, min(127, vel))
        new = dict(n)
        new["velocity"] = vel
        out.append(new)
    return out


def apply_note_lengths(notes, bpm, articulation="normal", rng=None):
    """Scale note durations to a fraction of the gap to the next note (not a fixed beat),
    so this works for any subdivision density — quarter-note walking bass, 8th-note shuffle
    patterns, or a sparse half-time line all articulate correctly instead of overlapping."""
    rng = _get_rng(rng)
    lo, hi = NOTE_LENGTH_FRACTION.get(articulation, NOTE_LENGTH_FRACTION["normal"])
    beat_s = _beat_seconds(bpm)

    order = sorted(range(len(notes)), key=lambda i: notes[i]["start"])
    gaps = {}
    for rank, i in enumerate(order):
        if rank + 1 < len(order):
            gap = notes[order[rank + 1]]["start"] - notes[i]["start"]
            gaps[i] = gap if gap > 0 else beat_s
        else:
            gaps[i] = beat_s  # last note: no next onset to measure against, fall back to a beat

    out = []
    for i, n in enumerate(notes):
        fraction = rng.uniform(lo, hi)
        new = dict(n)
        new["duration"] = gaps[i] * fraction
        out.append(new)
    return out


def add_ghost_notes(notes, bpm, density=GHOST_DENSITY_DEFAULT, velocity_range=GHOST_VELOCITY_RANGE, rng=None):
    """Insert low-velocity ghost/dead notes in the gaps between consecutive main notes."""
    rng = _get_rng(rng)
    beat_s = _beat_seconds(bpm)
    dur_lo, dur_hi = GHOST_DURATION_FRACTION
    off_lo, off_hi = GHOST_BEAT_OFFSET_FRACTION
    vel_lo, vel_hi = velocity_range
    out = []
    for i, n in enumerate(notes):
        out.append(dict(n))
        if i == len(notes) - 1:
            continue
        nxt = notes[i + 1]
        gap = nxt["start"] - (n["start"] + n["duration"])
        if gap <= 0:
            continue
        if rng.random() < density:
            ghost_start = n["start"] + n["duration"] + gap * rng.uniform(off_lo, off_hi)
            ghost_start = min(ghost_start, nxt["start"] - 0.01)
            ghost_dur = beat_s * rng.uniform(dur_lo, dur_hi)
            out.append({
                "pitch": n["pitch"],
                "start": max(0.0, ghost_start),
                "duration": ghost_dur,
                "velocity": rng.randint(vel_lo, vel_hi),
            })
    out.sort(key=lambda x: x["start"])
    return out


def apply_slide_or_hammer(notes, technique, rng=None):
    """Adjust timing between adjacent note pairs to emulate slide/hammer-on/pull-off legato transitions.

    `technique` is one of "slide", "hammer_on", "pull_off". All are rendered as overlapping
    legato notes with a very short overlap, per the doc's "overlapping legato notes" method.
    """
    rng = _get_rng(rng)
    if len(notes) < 2:
        return [dict(n) for n in notes]
    overlap_lo, overlap_hi = LEGATO_OVERLAP_MS
    out = [dict(n) for n in notes]
    for i in range(len(out) - 1):
        cur = out[i]
        nxt = out[i + 1]
        overlap_s = rng.uniform(overlap_lo, overlap_hi) / 1000.0
        # extend current note's end to overlap the next note's start (no gap / slight overlap)
        min_duration = (nxt["start"] + overlap_s) - cur["start"]
        cur["duration"] = max(cur["duration"], min_duration)
    return out


def humanize_bass_part(notes, bpm, dynamic_level="mf", articulation="normal", rng=None):
    """Compose timing, velocity, note-length, and ghost-note humanization into one pass."""
    rng = _get_rng(rng)
    result = apply_velocity_dynamics(notes, dynamic_level, rng=rng)
    result = apply_note_lengths(result, bpm, articulation=articulation, rng=rng)
    result = add_ghost_notes(result, bpm, rng=rng)
    result = humanize_timing(result, bpm, rng=rng)
    return result


if __name__ == "__main__":
    beat = 60.0 / 100.0  # 100 BPM
    walking_bass = [
        {"pitch": 28, "start": 0 * beat, "duration": beat, "velocity": 90},
        {"pitch": 31, "start": 1 * beat, "duration": beat, "velocity": 90},
        {"pitch": 33, "start": 2 * beat, "duration": beat, "velocity": 90},
        {"pitch": 35, "start": 3 * beat, "duration": beat, "velocity": 90},
    ]
    result = humanize_bass_part(walking_bass, bpm=100.0, dynamic_level="mf", articulation="normal", rng=random.Random(42))
    print("Quarter-note walking bass:")
    for note in result:
        print(f"  {note}")

    eighth = beat / 2.0
    shuffle_bass = [
        {"pitch": 28, "start": i * eighth, "duration": eighth, "velocity": 90}
        for i in range(8)
    ]
    shuffle_result = apply_note_lengths(shuffle_bass, bpm=100.0, articulation="normal", rng=random.Random(42))
    print("\n8th-note shuffle bass (checking no overlap):")
    for i, note in enumerate(shuffle_result):
        print(f"  {note}")
        if i + 1 < len(shuffle_result):
            gap_end = note["start"] + note["duration"]
            next_start = shuffle_result[i + 1]["start"]
            assert gap_end <= next_start, f"note {i} overlaps note {i + 1}: ends {gap_end}, next starts {next_start}"
    print("OK: no overlap between consecutive 8th-note-spaced notes.")
