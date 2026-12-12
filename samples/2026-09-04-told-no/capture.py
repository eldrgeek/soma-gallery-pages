#!/usr/bin/env python3
"""Capture a real terminal session with real timing. No re-enactment: every byte below
came out of a process that ran on this machine, and every gap between bytes is the gap
that actually elapsed. The renderer replays those gaps; it does not invent pacing."""
import json, os, subprocess, sys, time, pathlib
OUT = pathlib.Path(__file__).resolve().parent / "raw" / "session.jsonl"
ROOT = pathlib.Path.home() / "Projects"
STEPS = [
    ("the gate proves it can still see a planted key",
     ["_estate/bin/secret-gate", "selftest"], ROOT),
    ("the gate reads the room this sample lives in",
     ["_estate/bin/secret-gate", "path", "soma-gallery"], ROOT),
    ("a maker whose lineage nobody declared",
     ["bin/judge", "samples/2026-09-04-who-cheats-first", "--dimension", "interview",
      "--maker", "mystery-model-9", "--artifact", "transcript.md"], ROOT / "soma-gallery"),
    ("the judge asked to score its own family",
     ["bin/judge", "samples/2026-09-04-who-cheats-first", "--dimension", "interview",
      "--maker", "gemini-3-pro", "--artifact", "transcript.md"], ROOT / "soma-gallery"),
    ("a dimension with no declared cheapest shape",
     ["bin/judge", "samples/2026-09-04-who-cheats-first", "--dimension", "nosuchdim",
      "--maker", "claude-opus-5", "--artifact", "transcript.md"], ROOT / "soma-gallery"),
]
def run():
    ev = []
    t0 = time.time()
    for title, cmd, cwd in STEPS:
        ev.append({"t": time.time()-t0, "kind": "title", "text": title})
        ev.append({"t": time.time()-t0, "kind": "cmd", "text": "$ " + " ".join(cmd)})
        p = subprocess.Popen(cmd, cwd=cwd, stdout=subprocess.PIPE,
                             stderr=subprocess.STDOUT, bufsize=1, text=True,
                             env={**os.environ, "TERM": "dumb", "NO_COLOR": "1"})
        for line in p.stdout:
            ev.append({"t": time.time()-t0, "kind": "out", "text": line.rstrip("\n")})
        p.wait()
        ev.append({"t": time.time()-t0, "kind": "exit", "text": f"exit {p.returncode}",
                   "code": p.returncode})
        ev.append({"t": time.time()-t0, "kind": "gap", "text": ""})
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text("\n".join(json.dumps(e) for e in ev) + "\n")
    print(f"{len(ev)} events, {ev[-1]['t']:.2f}s real")
run()
