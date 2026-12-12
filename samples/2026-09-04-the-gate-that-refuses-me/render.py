#!/usr/bin/env python3
"""Render the recorded AI-to-AI interview: one ElevenLabs voice per participant.

The transcript is the artifact of record (a judge can read it; no judge on this estate can
listen). This renders the same transcript to a stage read so a human can hear the exchange.
Adapted from samples/2026-09-04-ringer-list/render.py."""
import json, subprocess, pathlib, urllib.request

HERE = pathlib.Path(__file__).parent
AUD = HERE / "audio"; AUD.mkdir(exist_ok=True)
KEY = subprocess.check_output(
    ["bash","-c","grep '^ELEVENLABS_API_KEY=' ~/Projects/playmaker/.env | cut -d= -f2"]).decode().strip()

VOICES = {
    "SLATE":       "JBFqnCBsd6RMkjVDRZzb",   # George   — the on-record slate only
    "INTERVIEWER": "Xb7hH8MSUJpSbSDYk0k2",   # Alice    — Claude Opus 5, the questions
    "GROK":        "nPczCjzI2devNBz1zQrb",   # Brian    — Grok, the answers
}
SETTINGS = {
    "SLATE":       {"stability":0.60,"similarity_boost":0.75,"style":0.10},
    "INTERVIEWER": {"stability":0.45,"similarity_boost":0.80,"style":0.35},
    "GROK":        {"stability":0.40,"similarity_boost":0.80,"style":0.45},
}

def parse(path):
    """transcript.md: '## SPEAKER' heads a turn; body paragraphs are that speaker's."""
    seq, sp, buf = [], None, []
    def flush():
        nonlocal buf
        if sp and buf: seq.append((sp, " ".join(buf).strip()))
        buf = []
    for raw in path.read_text().splitlines():
        s = raw.strip()
        if s.startswith("## "):
            flush(); sp = s[3:].strip().upper(); continue
        if s.startswith("#") or s.startswith("_") or s.startswith("|") or s.startswith("-"):
            continue
        if not s: flush(); continue
        if sp: buf.append(s)
    flush()
    return [(a, b) for a, b in seq if b and a in VOICES]

def tts(voice_id, text, out, settings):
    req = urllib.request.Request(
        f"https://api.elevenlabs.io/v1/text-to-speech/{voice_id}?output_format=mp3_44100_128",
        data=json.dumps({"text": text, "model_id": "eleven_turbo_v2_5",
                         "voice_settings": settings}).encode(),
        headers={"xi-api-key": KEY, "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=120) as r:
        out.write_bytes(r.read())

def main():
    seq = parse(HERE / "transcript.md")
    print(f"{len(seq)} segments, {sum(len(t) for _, t in seq)} characters")
    parts = []
    for i, (sp, text) in enumerate(seq):
        f = AUD / f"{i:02d}-{sp.lower()}.mp3"
        if not f.exists(): tts(VOICES[sp], text, f, SETTINGS[sp])
        print(f"  {i:02d} {sp:12s} {text[:60]}")
        parts.append(f)
        gap = AUD / ("gap-turn.mp3" if sp != "SLATE" else "gap-slate.mp3")
        if not gap.exists():
            dur = "0.45" if "turn" in gap.name else "0.8"
            subprocess.run(["ffmpeg","-y","-f","lavfi","-i","anullsrc=r=44100:cl=mono",
                            "-t",dur,"-q:a","4",str(gap)], check=True, capture_output=True)
        parts.append(gap)
    (AUD/"concat.txt").write_text("\n".join(f"file '{p.name}'" for p in parts))
    subprocess.run(["ffmpeg","-y","-f","concat","-safe","0","-i","concat.txt",
                    "-c:a","libmp3lame","-b:a","128k","../the-gate-that-refuses-me.mp3"],
                   cwd=AUD, check=True, capture_output=True)
    print("wrote the-gate-that-refuses-me.mp3")

main()
