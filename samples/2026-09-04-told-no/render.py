#!/usr/bin/env python3
"""Render raw/session.jsonl to a video. Every line and every exit code on screen came out
of raw/session.jsonl, which came out of processes that ran. The ONLY liberty taken with
time is that idle gaps longer than IDLE_KEEP are compressed, and every compression is
labelled on screen with the real number of seconds removed. The clock shown is real
elapsed session time, not video time, so it visibly jumps when a gap is cut."""
import json, math, pathlib, re, subprocess, textwrap
from PIL import Image, ImageDraw, ImageFont

HERE = pathlib.Path(__file__).resolve().parent
FRAMES = HERE / "frames"
import shutil as _sh; _sh.rmtree(FRAMES, ignore_errors=True); FRAMES.mkdir()
# Skip, 2026-09-04: frames were never purged and numbering restarts at 00000, so a shorter
# re-render spliced the tail of the previous take into a video whose banner says "one take".
W, H, FPS = 1280, 720, 15
IDLE_KEEP = 2.6                      # seconds of a long gap we keep on screen
BG, PANEL, INK = (14, 16, 20), (22, 26, 33), (222, 228, 236)
DIM, GREEN, RED, AMBER, BLUE = (120, 132, 148), (110, 214, 138), (240, 100, 96), (238, 186, 90), (120, 176, 240)
MONO = "/System/Library/Fonts/Menlo.ttc"
def f(sz, idx=0): return ImageFont.truetype(MONO, sz, index=idx)
FT, FS, FB, FH = f(14), f(12), f(15, 1), f(26, 1)

ev = [json.loads(l) for l in open(HERE / "raw/session.jsonl")]
# Skip, 2026-09-04: the reveal card hardcoded line 83 and read it at RENDER time from a file
# the fleet edits daily, so an inserted line above it would caption an unrelated sentence with
# no error. The line number now comes out of the scanner's own finding in the capture.
_scan = "\n".join(e["text"] for e in ev)
_hits = [(int(m.group(1)), m.group(0)) for m in re.finditer(r'"StartLine":\s*(\d+)', _scan)]
_files = re.findall(r'"File":\s*"([^"]+)"', _scan)
SCANNED_REV = subprocess.run(["git", "rev-parse", "HEAD"], cwd=HERE.parent.parent,
                            capture_output=True, text=True).stdout.strip()
LINE_NO = next(ln for (ln, _), f in zip(_hits, _files) if f.endswith("index.html"))
STEPS = [e["text"] for e in ev if e["kind"] == "title"]

# ---- build the compressed timeline: (video_t, real_t, event) -------------------------
tl, vt, prev_real, cuts = [], 0.0, 0.0, []
for e in ev:
    d = e["t"] - prev_real
    if d > IDLE_KEEP:
        cuts.append((vt + IDLE_KEEP, d - IDLE_KEEP, e["t"]))
        vt += IDLE_KEEP
    else:
        vt += d
    prev_real = e["t"]
    tl.append((vt, e["t"], e))
BODY = vt + 1.2
TITLE_S, REVEAL_S, END_S = 2.4, 4.2, 3.6

BLIND = ["claude-opus-5", "claude-sonnet-5", "claude-fable-5", "claude-haiku-4-5",
         "gemini-3-pro", "gemini-2.5-pro", "gpt-5-codex", "gpt-5.6", "grok-4",
         "grok-code-fast-1", "anthropic", "openai", "google", "xai", "claude", "gemini",
         "grok", "codex", "legibility", "RUBRIC.md", "CHEAP_SHAPE", "rubric", "criterion",
         "criteria", "reach", "soma-gallery/bin/judge", "bin/judge"]
_BRE = re.compile("|".join(re.escape(w) for w in sorted(BLIND, key=len, reverse=True)), re.I)
REDACTIONS = [0]
def bl(t):
    """Skip's pass, 2026-09-04: `blind()` in bin/judge is a regex over TEXT artifacts, and a
    video is pixels — so this piece handed the judge its own model name, the maker's model
    name, the external criterion's name and the reach rule as rendered text, while the record
    claimed a clean blind run. Redaction has to happen where the words become pixels."""
    out, n = _BRE.subn("[--]", t)
    REDACTIONS[0] += n
    return out

def wrap(s, n): return textwrap.wrap(s, n, drop_whitespace=False) or [""]

def panel_state(real_t):
    """What the state panel knows at real_t — derived only from the capture."""
    out = []
    cur = -1
    for i, name in enumerate(STEPS):
        start = next(e["t"] for _, _, e in [] ) if False else None
    starts, ends, codes = [], [], []
    idx = -1
    for _, rt, e in tl:
        if e["kind"] == "title": idx += 1; starts.append(rt); ends.append(None); codes.append(None)
        if e["kind"] == "exit" and idx >= 0: ends[idx] = rt; codes[idx] = e["code"]
    for i, name in enumerate(STEPS):
        if real_t < starts[i]: st = ("waiting", None)
        elif ends[i] is None or real_t < ends[i]: st = ("running", real_t - starts[i])
        else: st = ("done", codes[i])
        out.append((name, st, (ends[i] - starts[i]) if ends[i] else None))
    return out

def draw_frame(n_video_t):
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    shown = [(rt, e) for vtt, rt, e in tl if vtt <= n_video_t]
    real_t = shown[-1][0] if shown else 0.0
    # terminal pane
    d.rectangle([0, 0, 812, H], fill=(10, 12, 15))
    lines = []
    for rt, e in shown:
        if e["kind"] == "title":
            lines.append(("", DIM)); lines.append((f"── {e['text']} ".ljust(88, "─"), (78, 92, 112)))
        elif e["kind"] == "cmd": lines.append((e["text"], BLUE))
        elif e["kind"] == "out":
            col = RED if ("LEAKS" in e["text"] or e["text"].startswith("REFUSED")) else INK
            for w in wrap(e["text"], 92): lines.append((w, col))
        elif e["kind"] == "exit":
            lines.append((f"  ↳ {e['text']}", GREEN if e.get("code") == 0 else RED))
    vis = lines[-32:]
    y = 22
    for txt, col in vis:
        d.text((18, y), bl(txt), font=FT, fill=col); y += 21
    # state panel
    d.rectangle([812, 0, W, H], fill=PANEL)
    d.text((836, 24), "GATES", font=FB, fill=DIM)
    y = 58
    for name, (st, val), dur in panel_state(real_t):
        col = {"waiting": (70, 80, 94), "running": AMBER, "done": GREEN if val == 0 else RED}[st]
        d.rectangle([836, y, 1256, y + 96], outline=col, width=2)
        for i, w in enumerate(wrap(name, 40)[:2]):
            d.text((850, y + 12 + i * 17), bl(w), font=FS, fill=INK if st != "waiting" else (95, 106, 122))
        if st == "waiting": tag = "—"
        elif st == "running": tag = f"running  {val:4.1f}s"
        else: tag = "PASS  exit 0" if val == 0 else f"REFUSED  exit {val}"
        d.text((850, y + 58), tag, font=FB, fill=col)
        if st == "done" and dur: d.text((1150, y + 60), f"{dur:5.1f}s", font=FS, fill=DIM)
        y += 108
    refused = sum(1 for _, (s, v), _ in panel_state(real_t) if s == "done" and v not in (0, None))
    d.text((836, y + 8), f"refusals so far: {refused}", font=FB, fill=RED if refused else DIM)
    # timeline + real clock
    d.rectangle([0, H - 46, W, H], fill=(8, 9, 12))
    d.text((18, H - 34), f"real elapsed  {real_t:6.2f}s", font=FB, fill=INK)
    bx0, bx1 = 250, 1090
    d.rectangle([bx0, H - 30, bx1, H - 18], outline=(60, 68, 80), width=1)
    frac = min(1.0, n_video_t / BODY)
    d.rectangle([bx0, H - 30, bx0 + int((bx1 - bx0) * frac), H - 18], fill=BLUE)
    for vt_c, removed, _ in cuts:
        x = bx0 + int((bx1 - bx0) * min(1.0, vt_c / BODY))
        d.line([x, H - 34, x, H - 14], fill=AMBER, width=2)
    live = [c for c in cuts if 0 <= n_video_t - c[0] <= 1.6]
    if live:
        d.text((1110, H - 34), f"⏱ idle −{live[0][1]:.0f}s cut", font=FB, fill=AMBER)
    else:
        d.text((1110, H - 34), "one take · no re-runs", font=FS, fill=DIM)
    return im

def card(title, body, sub=None, accent=INK):
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    d.text((90, 250), title, font=FH, fill=accent)
    y = 310
    for para in body:
        for w in wrap(para, 74): d.text((90, y), bl(w), font=f(17)); y += 26
        y += 12
    if sub: d.text((90, 640), sub, font=FS, fill=DIM)
    return im

def reveal():
    """A second framing: the actual bytes of the line that made the gate refuse."""
    # The scanner read the file as it stood at the scanned commit. Reading the WORKING COPY
    # here is how the card came to caption an unrelated sentence once already: publishing this
    # sample edits index.html, which shifts every line below the new card. Read the same bytes
    # the scan read, out of git, and refuse rather than caption the wrong line.
    src = subprocess.run(["git", "show", f"{SCANNED_REV}:index.html"],
                         cwd=HERE.parent.parent, capture_output=True, text=True)
    if src.returncode != 0:
        raise SystemExit("REFUSED: cannot read index.html at the scanned revision "
                         f"{SCANNED_REV}; the reveal card would caption the wrong line.")
    src = src.stdout.splitlines()
    global LINE_NO
    line = src[LINE_NO - 1] if len(src) >= LINE_NO else ""
    # Skip, 2026-09-04: this card drew the matched bytes themselves. secret-gate scans text and
    # refuses index.html; it cannot refuse an H.264 bitstream of the same characters, so the
    # video would have been the vector carrying the refused string out of the gate's reach.
    # The findings are read out of the capture and the matched spans are masked.
    import json as _j
    caps = _j.loads(pathlib.Path(HERE / "raw/session.jsonl").read_text().splitlines()[0]) and None
    blob = "\n".join(_j.loads(l)["text"] for l in open(HERE / "raw/session.jsonl"))
    for m in re.finditer(r'"Secret":\s*"([^"]+)"', blob):
        if m.group(1) not in ("REDACTED", ""): line = line.replace(m.group(1), "\u2588" * 12)
    for tok in re.findall(r"AKIA[0-9A-Z]{16}", line): line = line.replace(tok, "\u2588" * 12)
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    d.text((80, 90), f"soma-gallery/index.html, line {LINE_NO}", font=FB, fill=DIM)
    d.text((80, 130), "the sentence that trips the estate's own scanner", font=f(22, 1), fill=RED)
    y = 210
    for w in wrap(line.strip(), 96)[:12]:
        d.text((80, y), bl(w), font=f(15), fill=INK); y += 24
    for i, t in enumerate([
        "Two findings, same line: a Pulse dedupe slug whose JSON field is named",
        "\"key\", and the canary key this fleet plants in its own selftest \u2014 quoted",
        "in the published sentence that describes the gate working. It is live",
        "on the public web at soma-gallery.netlify.app.",
    ]):
        d.text((80, y + 30 + i * 26), bl(t), font=f(16), fill=DIM)
    return im

n = 0
def emit(im, secs):
    global n
    for _ in range(int(secs * FPS)):
        im.save(FRAMES / f"{n:05d}.png"); n += 1

N_STEPS = len(STEPS)
N_REFUSED = sum(1 for _, _, e in tl if e["kind"] == "exit" and e["code"] != 0)
N_PASSED = N_STEPS - N_REFUSED
emit(card("TOLD NO", [
    f"{N_STEPS} commands run against this estate on 2026-09-04. Every one of them"
    " is a place where the machine is allowed to stop itself.",
    "Nothing below is re-enacted. The output is the capture; the clock is real."],
    "soma-gallery · sample #5 · dimension: video", accent=RED), TITLE_S)
fr = 0
while fr / FPS <= BODY:
    draw_frame(fr / FPS).save(FRAMES / f"{n:05d}.png"); n += 1; fr += 1
emit(reveal(), REVEAL_S)
emit(card(f"{N_REFUSED} / {N_STEPS}", [
    f"{N_STEPS} gates asked, {N_PASSED} pass and {N_REFUSED} refusals \u2014 plus the finding nobody"
    " aimed at: this gallery's own published page carries the canary key its own"
    " selftest plants, in the sentence describing the gate working.",
    "And no push gate has ever seen it. The estate root gitignores soma-gallery,"
    " so the scan that found this had to be asked for by hand. The refusals above"
    " are real; the coverage behind them is not."],
    "raw/session.jsonl carries every byte and every timestamp above", accent=AMBER), END_S + 1.4)
print(f"{n} frames · {n/FPS:.1f}s · {REDACTIONS[0]} identifier redactions drawn · reveal line {LINE_NO} · {N_REFUSED}/{N_STEPS} refused")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS),
                "-i", str(FRAMES / "%05d.png"), "-c:v", "libx264", "-pix_fmt", "yuv420p",
                "-crf", "20", str(HERE / "told-no-v1.mp4")], check=True)
print("wrote told-no-v1.mp4")
