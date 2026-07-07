"""End-to-end check of the audio preview pipeline (requires local FluidSynth + soundfont + ffmpeg)."""

import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from midi_builder.humanize.bass import humanize_bass_part
from midi_builder.humanize.drums import CLOSED_HH, KICK, SNARE, humanize_drum_part
from midi_builder.render import render_previews

BPM = 100.0
beat = 60.0 / BPM
rng = random.Random(7)

bass_notes = humanize_bass_part(
    [{"pitch": 28, "start": i * beat, "duration": beat, "velocity": 90} for i in range(4)],
    bpm=BPM, dynamic_level="mf", rng=rng,
)

drum_pattern = []
for beat_num in range(4):
    t = beat_num * beat
    if beat_num in (0, 2):
        drum_pattern.append({"pitch": KICK, "start": t, "duration": 0.1, "velocity": 100})
    if beat_num in (1, 3):
        drum_pattern.append({"pitch": SNARE, "start": t, "duration": 0.1, "velocity": 105})
    drum_pattern.append({"pitch": CLOSED_HH, "start": t, "duration": 0.05, "velocity": 80})
drum_notes = humanize_drum_part(drum_pattern, bpm=BPM, dynamic_level="mf", rng=rng)

parts = [
    {"name": "Bass", "notes": bass_notes, "channel": 1, "program": 33},
    {"name": "Drums", "notes": drum_notes, "channel": 9, "program": 0},
]

output_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "output")
result = render_previews(parts, bpm=BPM, output_dir=output_dir, base_name="render_smoke_test")

assert os.path.isfile(result["mix"]) and os.path.getsize(result["mix"]) > 0, "mix MP3 missing/empty"
for name, path in result["stems"].items():
    assert os.path.isfile(path) and os.path.getsize(path) > 0, f"{name} stem MP3 missing/empty"

print("OK:", result)

os.remove(result["mix"])
for path in result["stems"].values():
    os.remove(path)
