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
    subprocess.run(
        [
            fluidsynth_path(), "-n", "-i", "-q",
            "-r", str(sample_rate),
            "-F", raw_wav,
            soundfont, midi_path,
        ],
        check=True, capture_output=True,
    )

    midi_length = mido.MidiFile(midi_path).length
    duration = midi_length + tail_seconds

    subprocess.run(
        [ffmpeg_path(), "-y", "-i", raw_wav, "-t", str(duration), wav_path],
        check=True, capture_output=True,
    )
    os.remove(raw_wav)
    return wav_path


def wav_to_mp3(wav_path, mp3_path, bitrate="192k"):
    subprocess.run(
        [ffmpeg_path(), "-y", "-i", wav_path, "-codec:a", "libmp3lame", "-b:a", bitrate, mp3_path],
        check=True, capture_output=True,
    )
    return mp3_path


def render_previews(parts, bpm, output_dir, base_name, soundfont=None, keep_wav=False):
    """Render a full-mix MP3 plus one stem MP3 per part in `parts` (same shape as midi_io.write_midi).

    Returns {"mix": path, "stems": {part_name: path}}.
    """
    os.makedirs(output_dir, exist_ok=True)

    mix_midi = os.path.join(output_dir, f"{base_name}.mid")
    write_midi(parts, mix_midi, bpm=bpm)
    mix_wav = os.path.join(output_dir, f"{base_name}.wav")
    mix_mp3 = os.path.join(output_dir, f"{base_name}.mp3")
    render_midi_to_wav(mix_midi, mix_wav, soundfont=soundfont)
    wav_to_mp3(mix_wav, mix_mp3)

    stems = {}
    for part in parts:
        safe_name = part["name"].lower().replace(" ", "_")
        stem_midi = os.path.join(output_dir, f"{base_name}_{safe_name}.mid")
        write_midi([part], stem_midi, bpm=bpm)
        stem_wav = os.path.join(output_dir, f"{base_name}_{safe_name}.wav")
        stem_mp3 = os.path.join(output_dir, f"{base_name}_{safe_name}.mp3")
        render_midi_to_wav(stem_midi, stem_wav, soundfont=soundfont)
        wav_to_mp3(stem_wav, stem_mp3)
        stems[part["name"]] = stem_mp3
        os.remove(stem_midi)
        if not keep_wav:
            os.remove(stem_wav)

    if not keep_wav:
        os.remove(mix_wav)
    os.remove(mix_midi)

    return {"mix": mix_mp3, "stems": stems}
