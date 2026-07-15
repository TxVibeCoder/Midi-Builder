"""Tests for render.py's pure section-split helpers (_clip_events / _clip_part_to_section).

No FluidSynth/ffmpeg/soundfont needed — only mido (for the final write_midi round-trip).
"""

import copy
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from midi_builder.midi_io import write_midi
from midi_builder.render import _clip_events, _clip_part_to_section

EPS = 1e-9

# --- 1. Untagged events: time-window fallback, start inclusive / end exclusive ---

notes = [
    {"pitch": 60, "start": 0.0, "duration": 0.5, "velocity": 80},
    {"pitch": 62, "start": 1.9, "duration": 0.5, "velocity": 80},
    {"pitch": 64, "start": 2.0, "duration": 0.5, "velocity": 80},  # exactly on the boundary
    {"pitch": 65, "start": 3.5, "duration": 0.5, "velocity": 80},
]
notes_before = copy.deepcopy(notes)

verse = _clip_events(notes, "start", "verse", 0.0, 2.0)
chorus = _clip_events(notes, "start", "chorus", 2.0, 4.0)

assert [n["pitch"] for n in verse] == [60, 62], f"verse got {[n['pitch'] for n in verse]}"
assert [n["pitch"] for n in chorus] == [64, 65], "boundary note (start == end) must fall in the NEXT section"

# Re-zeroed to the section start:
assert abs(verse[0]["start"] - 0.0) < EPS
assert abs(verse[1]["start"] - 1.9) < EPS
assert abs(chorus[0]["start"] - 0.0) < EPS
assert abs(chorus[1]["start"] - 1.5) < EPS

# Non-time fields carried over intact:
assert chorus[0]["duration"] == 0.5 and chorus[0]["velocity"] == 80

# Inputs are copied, never mutated:
assert notes == notes_before, "_clip_events must not mutate its input events"
chorus[0]["velocity"] = 1
assert notes[2]["velocity"] == 80, "clipped events must be copies, not aliases"

print("OK: untagged time-window split (inclusive start, exclusive end, re-zeroed, no mutation).")

# --- 2. Section tags beat the time window (the humanize-jitter case) ---

tagged = [
    # Nominally the chorus downbeat at 2.0, jittered a hair EARLY by humanize:
    {"pitch": 64, "start": 1.997, "duration": 0.5, "velocity": 90, "section": "chorus"},
    # Nominally the last verse note, jittered a hair LATE past the bar line:
    {"pitch": 62, "start": 2.004, "duration": 0.5, "velocity": 90, "section": "verse"},
]

verse = _clip_events(tagged, "start", "verse", 0.0, 2.0)
chorus = _clip_events(tagged, "start", "chorus", 2.0, 4.0)

assert [n["pitch"] for n in verse] == [62], "verse-tagged note must stay in verse despite drifting past the boundary"
assert [n["pitch"] for n in chorus] == [64], "chorus-tagged note must stay in chorus despite drifting before the boundary"
# Shift is relative to the owning section's start (jitter preserved, even if slightly negative):
assert abs(verse[0]["start"] - 2.004) < EPS
assert abs(chorus[0]["start"] - (1.997 - 2.0)) < EPS

# A tagged event never matches a section with a different name, even inside its window:
bridge_tagged = [{"pitch": 41, "start": 0.6, "duration": 0.2, "velocity": 70, "section": "bridge"}]
assert _clip_events(bridge_tagged, "start", "verse", 0.0, 2.0) == [], "tag mismatch must exclude despite time window"

print("OK: explicit section tags override the time window.")

# --- 3. Partition property: contiguous sections split untagged events exactly once ---

song = [{"pitch": 50 + i, "start": i * 0.25, "duration": 0.2, "velocity": 75} for i in range(32)]  # 0.0 .. 7.75s
sections = [("intro", 0.0, 2.0), ("verse", 2.0, 5.0), ("chorus", 5.0, 8.0)]
clips = [_clip_events(song, "start", name, s, e) for name, s, e in sections]

assert sum(len(c) for c in clips) == len(song), "gap-free sections must partition the song (no loss)"
seen = [n["pitch"] for c in clips for n in c]
assert len(seen) == len(set(seen)), "no event may land in two sections (no duplication)"

print("OK: contiguous sections partition every event exactly once.")

# --- 4. _clip_part_to_section: notes/cc/pitchbend clipped with the right time keys ---

part = {
    "name": "Steel",
    "channel": 3,
    "program": 25,
    "notes": [
        {"pitch": 52, "start": 0.5, "duration": 1.0, "velocity": 70},
        {"pitch": 55, "start": 2.5, "duration": 1.0, "velocity": 70, "section": "chorus"},
    ],
    "cc": [
        {"time": 0.5, "value": 40},
        {"time": 2.5, "value": 80},  # untagged -> falls to time window
    ],
    "pitchbend": [
        {"time": 1.0, "value": 2000},
        {"time": 3.0, "value": -1500},
    ],
}
part_before = copy.deepcopy(part)

clipped = _clip_part_to_section(part, "chorus", 2.0, 4.0)

assert clipped["name"] == "Steel" and clipped["channel"] == 3 and clipped["program"] == 25
assert [n["pitch"] for n in clipped["notes"]] == [55]
assert abs(clipped["notes"][0]["start"] - 0.5) < EPS
assert [c["value"] for c in clipped["cc"]] == [80]
assert abs(clipped["cc"][0]["time"] - 0.5) < EPS, "cc events must be clipped on their 'time' key"
assert [p["value"] for p in clipped["pitchbend"]] == [-1500]
assert abs(clipped["pitchbend"][0]["time"] - 1.0) < EPS, "pitchbend events must be clipped on their 'time' key"
assert part == part_before, "_clip_part_to_section must not mutate the input part"

# Minimal part: missing cc/pitchbend/channel/program get safe defaults:
bare = {"name": "Bass", "notes": [{"pitch": 28, "start": 2.2, "duration": 0.4, "velocity": 90}]}
bare_clipped = _clip_part_to_section(bare, "chorus", 2.0, 4.0)
assert bare_clipped["channel"] == 0 and bare_clipped["program"] is None
assert bare_clipped["cc"] == [] and bare_clipped["pitchbend"] == []
assert abs(bare_clipped["notes"][0]["start"] - 0.2) < EPS

# An instrument silent in the section clips to no notes (render_track omits its file):
assert _clip_part_to_section(bare, "intro", 0.0, 2.0)["notes"] == []

print("OK: _clip_part_to_section clips notes/cc/pitchbend and preserves part metadata.")

# --- 5. Clipped output feeds write_midi cleanly (leftover 'section' keys are harmless) ---

path = write_midi(
    parts=[clipped],
    path=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "output", "section_split_test.mid"),
    bpm=100.0,
)

import mido

mid = mido.MidiFile(path)
steel_track = mid.tracks[1]  # track 0 is the tempo track
n_on = sum(1 for m in steel_track if m.type == "note_on")
n_off = sum(1 for m in steel_track if m.type == "note_off")
n_cc = sum(1 for m in steel_track if m.type == "control_change")
n_pb = sum(1 for m in steel_track if m.type == "pitchwheel")
assert (n_on, n_off, n_cc, n_pb) == (1, 1, 1, 1), f"unexpected event counts: {(n_on, n_off, n_cc, n_pb)}"

print(f"OK: clipped part round-trips through write_midi ({path}).")
print("All section-split tests passed.")
