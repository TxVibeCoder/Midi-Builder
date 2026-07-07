import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from midi_builder.humanize.piano import humanize_piano_part
from midi_builder.humanize.bass import humanize_bass_part
from midi_builder.humanize.drums import humanize_drum_part, KICK, SNARE, CLOSED_HH
from midi_builder.humanize.guitar import humanize_guitar_part, add_muted_hit
from midi_builder.midi_io import write_midi

BPM = 100.0
beat = 60.0 / BPM
rng = random.Random(42)

left_hand = [
    {"pitch": 36, "start": 0 * beat, "duration": 2 * beat, "velocity": 70},
    {"pitch": 43, "start": 0 * beat, "duration": 2 * beat, "velocity": 70},
    {"pitch": 41, "start": 2 * beat, "duration": 2 * beat, "velocity": 70},
    {"pitch": 48, "start": 2 * beat, "duration": 2 * beat, "velocity": 70},
]
right_hand = [
    {"pitch": 60, "start": 0 * beat, "duration": 2 * beat, "velocity": 75},
    {"pitch": 64, "start": 0 * beat, "duration": 2 * beat, "velocity": 75},
    {"pitch": 67, "start": 0 * beat, "duration": 2 * beat, "velocity": 75},
    {"pitch": 62, "start": 2 * beat, "duration": 2 * beat, "velocity": 75},
    {"pitch": 65, "start": 2 * beat, "duration": 2 * beat, "velocity": 75},
    {"pitch": 69, "start": 2 * beat, "duration": 2 * beat, "velocity": 75},
]
piano_result = humanize_piano_part(left_hand, right_hand, bpm=BPM, dynamic_level="mf", rng=rng)

walking_bass = [
    {"pitch": 28, "start": i * beat, "duration": beat, "velocity": 90}
    for i in range(4)
]
bass_notes = humanize_bass_part(walking_bass, bpm=BPM, dynamic_level="mf", articulation="normal", rng=rng)

drum_pattern = []
for beat_num in range(4):
    t = beat_num * beat
    if beat_num in (0, 2):
        drum_pattern.append({"pitch": KICK, "start": t, "duration": 0.1, "velocity": 100})
    if beat_num in (1, 3):
        drum_pattern.append({"pitch": SNARE, "start": t, "duration": 0.1, "velocity": 105})
    drum_pattern.append({"pitch": CLOSED_HH, "start": t, "duration": 0.05, "velocity": 80})
    drum_pattern.append({"pitch": CLOSED_HH, "start": t + beat / 2.0, "duration": 0.05, "velocity": 70})
drum_notes = humanize_drum_part(drum_pattern, bpm=BPM, dynamic_level="mf", swing_amount=0.2, rng=rng)

chords = [
    {"start": 0.0, "duration": 2 * beat, "notes": [40, 47, 52, 55, 59, 64], "direction": "down", "downbeat": True},
    {"start": 2 * beat, "duration": 2 * beat, "notes": [43, 47, 50, 55, 59, 62], "direction": "down"},
]
guitar_notes = humanize_guitar_part(chords, bpm=BPM, dynamic_level="mf", rng=rng)
guitar_notes = add_muted_hit(guitar_notes, bpm=BPM, position_beat=3.5, pitch_set=[43, 55, 62], rng=rng)

path = write_midi(
    parts=[
        {"name": "Piano", "notes": piano_result["notes"], "cc": piano_result["cc"], "channel": 0, "program": 0},
        {"name": "Bass", "notes": bass_notes, "channel": 1, "program": 33},
        {"name": "Drums", "notes": drum_notes, "channel": 9, "program": 0},
        {"name": "Guitar", "notes": guitar_notes, "channel": 2, "program": 25},
    ],
    path=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "output", "smoke_test.mid"),
    bpm=BPM,
)

print(f"Wrote {path}")

import mido
mid = mido.MidiFile(path)
print(f"Type {mid.type}, {len(mid.tracks)} tracks, ticks_per_beat={mid.ticks_per_beat}")
for track in mid.tracks:
    n_on = sum(1 for m in track if m.type == "note_on")
    n_off = sum(1 for m in track if m.type == "note_off")
    n_cc = sum(1 for m in track if m.type == "control_change")
    print(f"  {track.name!r}: {n_on} note_on, {n_off} note_off, {n_cc} cc")
    assert n_on == n_off, f"note_on/note_off mismatch in {track.name}"

print("OK: note_on/note_off counts match in every track.")
