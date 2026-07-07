"""mido-based Standard MIDI File writer for humanized note/CC data."""

import mido

TICKS_PER_BEAT = 480


def _seconds_to_ticks(seconds, bpm, ticks_per_beat=TICKS_PER_BEAT):
    beats = seconds * (bpm / 60.0)
    return int(round(beats * ticks_per_beat))


def _track_events(notes, cc_events, pitchbend_events, bpm, ticks_per_beat):
    events = []
    for n in notes:
        start_tick = _seconds_to_ticks(n["start"], bpm, ticks_per_beat)
        end_tick = start_tick + max(1, _seconds_to_ticks(n["duration"], bpm, ticks_per_beat))
        events.append((start_tick, 1, mido.Message("note_on", note=n["pitch"], velocity=n["velocity"])))
        events.append((end_tick, 0, mido.Message("note_off", note=n["pitch"], velocity=0)))
    for c in cc_events or []:
        tick = _seconds_to_ticks(c["time"], bpm, ticks_per_beat)
        events.append((tick, 2, mido.Message("control_change", control=c.get("control", 64), value=c["value"])))
    for p in pitchbend_events or []:
        tick = _seconds_to_ticks(p["time"], bpm, ticks_per_beat)
        events.append((tick, 2, mido.Message("pitchwheel", pitch=p["value"])))
    events.sort(key=lambda e: (e[0], e[1]))
    return events


def build_track(name, notes, cc_events=None, pitchbend_events=None, bpm=120.0, channel=0,
                 program=None, ticks_per_beat=TICKS_PER_BEAT):
    track = mido.MidiTrack()
    track.append(mido.MetaMessage("track_name", name=name, time=0))
    if program is not None:
        track.append(mido.Message("program_change", program=program, channel=channel, time=0))

    events = _track_events(notes, cc_events, pitchbend_events, bpm, ticks_per_beat)
    last_tick = 0
    for tick, _, msg in events:
        delta = max(0, tick - last_tick)
        track.append(msg.copy(time=delta, channel=channel))
        last_tick = tick

    track.append(mido.MetaMessage("end_of_track", time=0))
    return track


def write_midi(parts, path, bpm=120.0, ticks_per_beat=TICKS_PER_BEAT):
    """parts: list of {"name": str, "notes": [...], "cc": [...] (optional, each
    {"time", "value", "control"} - "control" defaults to 64, the sustain pedal),
    "pitchbend": [...] (optional, each {"time", "value"} - signed 14-bit, -8192..8191),
    "channel": int, "program": int (optional)}"""
    mid = mido.MidiFile(ticks_per_beat=ticks_per_beat)

    tempo_track = mido.MidiTrack()
    tempo_track.append(mido.MetaMessage("set_tempo", tempo=mido.bpm2tempo(bpm), time=0))
    tempo_track.append(mido.MetaMessage("end_of_track", time=0))
    mid.tracks.append(tempo_track)

    for part in parts:
        track = build_track(
            part["name"],
            part["notes"],
            cc_events=part.get("cc"),
            pitchbend_events=part.get("pitchbend"),
            bpm=bpm,
            channel=part.get("channel", 0),
            program=part.get("program"),
            ticks_per_beat=ticks_per_beat,
        )
        mid.tracks.append(track)

    mid.save(path)
    return path
