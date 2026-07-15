"""Renders MIDI (full mix and per-instrument stems) to WAV/MP3 via FluidSynth + ffmpeg."""

import glob
import os
import shutil
import subprocess

import mido

from midi_builder.midi_io import write_midi

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_SOUNDFONT = os.path.join(PROJECT_ROOT, "assets", "soundfonts", "FluidR3_GM.sf2")

# FluidSynth's Windows build in this project isn't on PATH and its combined short
# flags (e.g. "-ni") aren't parsed correctly ("compiled without getopt support") —
# flags must be passed separately (-n -i, not -ni).
_FLUIDSYNTH_FALLBACKS = [r"C:\ProgramData\chocolatey\bin\fluidsynth.exe"]
_FFMPEG_FALLBACKS = glob.glob(
    os.path.expanduser(r"~\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg*\ffmpeg-*\bin\ffmpeg.exe")
)


def _run(cmd):
    """Run a render tool subprocess, surfacing its stderr if it fails.

    Bare check=True + capture_output=True raises a CalledProcessError whose message is
    just the command line and exit code — the tool's actual error text has been captured
    but never shown. Re-wrap so FluidSynth/ffmpeg failures are diagnosable.
    """
    try:
        return subprocess.run(cmd, check=True, capture_output=True)
    except subprocess.CalledProcessError as e:
        detail = (e.stderr or e.stdout or b"").decode(errors="replace").strip()
        raise RuntimeError(
            f"{os.path.basename(cmd[0])} failed with exit code {e.returncode}: "
            f"{detail or '(no stderr/stdout captured)'}"
        ) from e


def _find_tool(name, fallbacks):
    found = shutil.which(name)
    if found:
        return found
    for candidate in fallbacks:
        if os.path.isfile(candidate):
            return candidate
    raise RuntimeError(f"Could not find '{name}' on PATH or in known install locations: {fallbacks}")


def fluidsynth_path():
    return _find_tool("fluidsynth", _FLUIDSYNTH_FALLBACKS)


def ffmpeg_path():
    return _find_tool("ffmpeg", _FFMPEG_FALLBACKS)


def render_midi_to_wav(midi_path, wav_path, soundfont=None, sample_rate=44100, tail_seconds=2.5):
    """Render a MIDI file to WAV via FluidSynth, trimmed to the MIDI's own length + a short tail."""
    soundfont = soundfont or DEFAULT_SOUNDFONT
    if not os.path.isfile(soundfont):
        raise FileNotFoundError(f"Soundfont not found: {soundfont}")

    raw_wav = wav_path + ".raw.wav"
    _run(
        [
            fluidsynth_path(), "-n", "-i", "-q",
            "-r", str(sample_rate),
            "-F", raw_wav,
            soundfont, midi_path,
        ]
    )

    midi_length = mido.MidiFile(midi_path).length
    duration = midi_length + tail_seconds

    _run([ffmpeg_path(), "-y", "-i", raw_wav, "-t", str(duration), wav_path])
    os.remove(raw_wav)
    return wav_path


def wav_to_mp3(wav_path, mp3_path, bitrate="192k"):
    _run([ffmpeg_path(), "-y", "-i", wav_path, "-codec:a", "libmp3lame", "-b:a", bitrate, mp3_path])
    return mp3_path


def render_previews(parts, bpm, output_dir, base_name, soundfont=None, keep_wav=False, keep_midi=False):
    """Render a full-mix MP3 plus one stem MP3 per part in `parts` (same shape as midi_io.write_midi).

    Returns {"mix": path, "stems": {part_name: path}, "mix_midi": path or None,
    "stems_midi": {part_name: path} or None}. The .mid files are deleted after rendering
    unless keep_midi=True (MP3-only output is the default, per the project's audio-preview
    workflow), same as keep_wav for the intermediate WAVs.
    """
    os.makedirs(output_dir, exist_ok=True)

    mix_midi = os.path.join(output_dir, f"{base_name}.mid")
    write_midi(parts, mix_midi, bpm=bpm)
    mix_wav = os.path.join(output_dir, f"{base_name}.wav")
    mix_mp3 = os.path.join(output_dir, f"{base_name}.mp3")
    render_midi_to_wav(mix_midi, mix_wav, soundfont=soundfont)
    wav_to_mp3(mix_wav, mix_mp3)

    stems = {}
    stems_midi = {}
    for part in parts:
        safe_name = part["name"].lower().replace(" ", "_")
        stem_midi = os.path.join(output_dir, f"{base_name}_{safe_name}.mid")
        write_midi([part], stem_midi, bpm=bpm)
        stem_wav = os.path.join(output_dir, f"{base_name}_{safe_name}.wav")
        stem_mp3 = os.path.join(output_dir, f"{base_name}_{safe_name}.mp3")
        render_midi_to_wav(stem_midi, stem_wav, soundfont=soundfont)
        wav_to_mp3(stem_wav, stem_mp3)
        stems[part["name"]] = stem_mp3
        stems_midi[part["name"]] = stem_midi
        if not keep_midi:
            os.remove(stem_midi)
        if not keep_wav:
            os.remove(stem_wav)

    if not keep_wav:
        os.remove(mix_wav)
    if not keep_midi:
        os.remove(mix_midi)

    return {
        "mix": mix_mp3,
        "stems": stems,
        "mix_midi": mix_midi if keep_midi else None,
        "stems_midi": stems_midi if keep_midi else None,
    }


def _clip_events(events, time_key, section_name, start, end):
    """Select events belonging to one section and shift them to start at 0.

    Prefers an explicit per-event `"section"` tag (stamped by the composer — see
    skills/build-midi/SKILL.md step 3) over time-window matching: humanize timing jitter can
    nudge a note that's nominally right on a bar-line boundary a few ms to either side, which
    would otherwise land it in the wrong section's file after a pure time-window split.
    Falls back to the time window for events with no tag (e.g. hand-built parts, CC/pitchbend
    streams that were never tagged).
    """
    out = []
    for e in events:
        tag = e.get("section")
        matches = (tag == section_name) if tag is not None else (start <= e[time_key] < end)
        if matches:
            out.append({**e, time_key: e[time_key] - start})
    return out


def _clip_part_to_section(part, section_name, start, end):
    """Return a copy of `part` containing only one section's events, time-shifted to start at 0."""
    return {
        "name": part["name"],
        "channel": part.get("channel", 0),
        "program": part.get("program"),
        "notes": _clip_events(part.get("notes", []), "start", section_name, start, end),
        "cc": _clip_events(part.get("cc", []), "time", section_name, start, end),
        "pitchbend": _clip_events(part.get("pitchbend", []), "time", section_name, start, end),
    }


def render_track(parts, bpm, output_root, track_name, sections=None, soundfont=None):
    """Standard structured output for a generated track (see skills/build-midi/SKILL.md step 6).

    Lays out `output_root/track_name/` for easy DAW import (Title Case throughout — pass
    `track_name` and each part's `"name"` already Title Cased, e.g. "Drums"/"Electric Piano";
    section names are title-cased automatically since composers tend to use snake_case tags
    like "groove_a" internally):
        <track_name>.mid                            full arrangement, all instruments
        <track_name>.mp3                             full mix demo
        stems/<track_name> - <part>.mid              full-song per-instrument MIDI
        stems/<track_name> - <part>.mp3              full-song per-instrument demo
        sections/<NN> - <Section Name> - <part>.mid  that section's notes only, re-zeroed to
            start at 0 (so dropping it into a DAW timeline starts the clip at bar 1) — flat
            file naming (not a subfolder per section) so the whole sections/ folder is a
            single flat list a DAW's media browser can sort/scan at once. An instrument
            silent in a given section is simply omitted, not written empty.

    `sections`, if given, is a list of {"name": str, "start": seconds, "end": seconds} in
    chronological order (start inclusive, end exclusive) — `name` can be snake_case (e.g.
    "groove_a"); it's title-cased for display in the section filename automatically. Omit
    `sections` to skip the sections/ folder. For an exact split, stamp each note dict with a
    matching `"section": "<name>"` key (the same raw value used in the `sections` list, not
    the title-cased display form) before handing it to `render_track` (see SKILL.md step 3) —
    otherwise a note nominally right on a bar-line boundary can drift a few ms to either side
    after humanize timing jitter and land in the wrong section's file under the plain
    time-window fallback.

    Returns {"dir", "mix_mid", "mix_mp3", "stems": {name: {"mid", "mp3"}},
             "sections": {section_name: {part_name: path}}}.
    """
    track_dir = os.path.join(output_root, track_name)
    os.makedirs(track_dir, exist_ok=True)

    mix_mid = os.path.join(track_dir, f"{track_name}.mid")
    write_midi(parts, mix_mid, bpm=bpm)
    mix_wav = os.path.join(track_dir, f"{track_name}.wav")
    mix_mp3 = os.path.join(track_dir, f"{track_name}.mp3")
    render_midi_to_wav(mix_mid, mix_wav, soundfont=soundfont)
    wav_to_mp3(mix_wav, mix_mp3)
    os.remove(mix_wav)

    stems_dir = os.path.join(track_dir, "stems")
    os.makedirs(stems_dir, exist_ok=True)
    stems = {}
    for part in parts:
        stem_mid = os.path.join(stems_dir, f"{track_name} - {part['name']}.mid")
        write_midi([part], stem_mid, bpm=bpm)
        stem_wav = os.path.join(stems_dir, f"{track_name} - {part['name']}.wav")
        stem_mp3 = os.path.join(stems_dir, f"{track_name} - {part['name']}.mp3")
        render_midi_to_wav(stem_mid, stem_wav, soundfont=soundfont)
        wav_to_mp3(stem_wav, stem_mp3)
        os.remove(stem_wav)
        stems[part["name"]] = {"mid": stem_mid, "mp3": stem_mp3}

    sections_out = {}
    if sections:
        sections_dir = os.path.join(track_dir, "sections")
        os.makedirs(sections_dir, exist_ok=True)
        for idx, section in enumerate(sections, start=1):
            section_title = section["name"].replace("_", " ").title()
            section_files = {}
            for part in parts:
                clipped = _clip_part_to_section(part, section["name"], section["start"], section["end"])
                if not clipped["notes"]:
                    continue  # instrument silent in this section (e.g. bass dropped for a break)
                path = os.path.join(sections_dir, f"{idx:02d} - {section_title} - {part['name']}.mid")
                write_midi([clipped], path, bpm=bpm)
                section_files[part["name"]] = path
            sections_out[section["name"]] = section_files

    return {
        "dir": track_dir,
        "mix_mid": mix_mid,
        "mix_mp3": mix_mp3,
        "stems": stems,
        "sections": sections_out,
    }
