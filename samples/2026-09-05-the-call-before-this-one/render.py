#!/usr/bin/env python3
"""Render the stage read: one ElevenLabs voice per character + a narrator for stage directions."""
import json, os, subprocess, sys, urllib.request, pathlib

HERE = pathlib.Path(__file__).parent
AUD = HERE / "audio"; AUD.mkdir(exist_ok=True)
KEY = subprocess.check_output(
    ["bash","-c","grep '^ELEVENLABS_API_KEY=' ~/Projects/playmaker/.env | cut -d= -f2"]).decode().strip()

VOICES = {                       # from _shared/soma-voice-build-spec.md §0 — Penn's 6
    "NARRATOR": "JBFqnCBsd6RMkjVDRZzb",   # George
    "RUIZ":     "pqHfZKP75CvOlQylNhV4",   # Bill
    "DEV":      "N2lVS1w4EtoT3dr4eOWO",   # Callum
    "MARISOL":  "pFZP5JQG7iQjIQuC4Bku",   # Lily
}
SETTINGS = {
    "NARRATOR": {"stability":0.55,"similarity_boost":0.75,"style":0.15},
    "RUIZ":     {"stability":0.45,"similarity_boost":0.80,"style":0.30},
    "DEV":      {"stability":0.55,"similarity_boost":0.75,"style":0.20},
    "MARISOL":  {"stability":0.40,"similarity_boost":0.80,"style":0.50},
}

def parse(path):
    """Fountain subset: ALLCAPS line = cue, *italics* = stage direction, blank separates."""
    lines, speaker, buf = [], None, []
    def flush():
        nonlocal buf, speaker
        if buf and speaker:
            lines.append((speaker, " ".join(buf).strip()))
        buf = []
    body = path.read_text().split("\n\n", 1)[1] if "Draft date" in path.read_text() else path.read_text()
    for raw in body.splitlines():
        s = raw.strip()
        if not s:
            flush(); speaker = None; continue
        if s.startswith("*(") and s.endswith(")*"):
            continue                       # parenthetical: acting note, keeps the speaker
        if s.startswith("*") and s.endswith("*"):
            flush(); speaker = None
            lines.append(("NARRATOR", s.strip("*").strip())); continue
        base = s.split(" (CONT'D)")[0].split("(CONT'D)")[0].strip()
        if base in VOICES:
            flush(); speaker = base; continue
        if s.isupper() and len(s) < 40 and speaker is None:
            lines.append(("NARRATOR", s.title().rstrip(".") + ".")); continue
        if s.startswith("("):
            continue
        if speaker:
            buf.append(s)
    flush()
    return [(sp, t) for sp, t in lines if t]

def tts(voice_id, text, out, settings):
    req = urllib.request.Request(
        f"https://api.elevenlabs.io/v1/text-to-speech/{voice_id}?output_format=mp3_44100_128",
        data=json.dumps({"text": text, "model_id": "eleven_turbo_v2_5",
                         "voice_settings": settings}).encode(),
        headers={"xi-api-key": KEY, "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=120) as r:
        out.write_bytes(r.read())

def main():
    seq = parse(HERE / "scene.fountain")
    print(f"{len(seq)} audio segments, {sum(len(t) for _, t in seq)} characters")
    parts = []
    for i, (sp, text) in enumerate(seq):
        f = AUD / f"{i:02d}-{sp.lower()}.mp3"
        if not f.exists():
            tts(VOICES[sp], text, f, SETTINGS[sp])
        print(f"  {i:02d} {sp:9s} {text[:60]}")
        parts.append(f)
        gap = AUD / ("gap-long.mp3" if sp == "NARRATOR" else "gap-short.mp3")
        if not gap.exists():
            dur = "0.55" if "long" in gap.name else "0.32"
            subprocess.run(["ffmpeg","-y","-f","lavfi","-i","anullsrc=r=44100:cl=mono",
                            "-t",dur,"-q:a","4",str(gap)], check=True, capture_output=True)
        parts.append(gap)
    lst = AUD / "concat.txt"
    lst.write_text("\n".join(f"file '{p.name}'" for p in parts))
    subprocess.run(["ffmpeg","-y","-f","concat","-safe","0","-i","concat.txt",
                    "-c:a","libmp3lame","-b:a","128k","../the-call-before-this-one.mp3"],
                   cwd=AUD, check=True, capture_output=True)
    print("wrote the-call-before-this-one.mp3")

main()
