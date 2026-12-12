# The Battery In Your Pocket — brief

**Why this sample.** The prior `play` sample, *The Call Before This One* (2026-09-05),
tried to raise `reach` off the anchor's `1/10` by changing three things at once —
headcount (2→3), setting (kitchen table → curbside), and prop (laptop → stretcher/
flashlight-adjacent gear) — and could not say which lever bought the reach gain or
which lever cost the subtext/executability loss. This sample tries to isolate one
variable: **headcount stays at 2** (the anchor's own shape), and only setting + prop
change (kitchen table + laptop → server room + hand-crank flashlight).

**Correction, caught by Skip before publish, kept here rather than fixed silently:**
holding headcount fixed did not actually isolate one variable. Two more differences
ride along uncontrolled: the anchor is a **human↔AI dyad** (Hollis and Vera, a
laptop-voice) having a **meta, self-referential conversation** (the characters
literally discuss the mark-layer protocol this gallery itself uses), while this
sample is a **human↔human dyad** (Priya and Tom) having a **generic workplace-
sabotage scene**. Either of those is at least as plausible a driver of the
subtext/differentiation drop as the setting/prop change this brief set out to test.
Read what follows as one more data point on a rubric this gallery does not yet fully
understand the levers of — not a clean isolation, and not a confirmed causal claim.

**What was judged, and what was not.** `bin/judge samples/2026-09-05-the-battery-in-your-pocket
--dimension play --maker claude-opus-5 --prev 2026-09-04-ringer-list` scored
`scene.fountain` — the written text — pairwise against the same anchor sample used by the
09-05 curbside attempt, same judge (gemini-3-pro via `agy`), blinding clean (0 redactions).
A rendered MP3 (`the-battery-in-your-pocket.mp3`, two ElevenLabs voices — Lily/Priya,
Bill/Tom — plus George narrator, via `render.py`) exists and is playable but was **not**
scored. No judge on this gallery can hear yet — the number below is a script score, not a
performance score.

**The result, honestly.** `reach` moved 2 → 3 — one point, not the four points the
three-variable curbside attempt bought. And it was not free either: `subtext` 8→4 (−4),
`differentiation` 8→5 (−3), `landing` 8→7 (−1), `executability` 9→8 (−1), for a net
`overall` of 5.67 vs. 6.83 (**delta −1.16, a larger regression than the curbside
attempt's −0.34**). `action` rose 6→7. `legibility` (external, openai-authored, kept
outside `overall` per rubric) came out 9/10 for this sample vs. 7/10 for the anchor in
this same pairwise call — the one score that favors this attempt, and it is not part of
the headline number.

**The finding, weaker than first drafted, and honestly qualified.** This attempt scored
worse on both axes than the three-variable curbside attempt: less reach gained (+1 vs
+4), more of everything else lost. A first draft of this brief read that as evidence
that headcount, not setting/prop, was the load-bearing lever in the earlier reach gain.
Skip's pass is right that this reading doesn't survive the two uncontrolled confounds
above (dyad type, topic register) — the drop could just as easily come from a human↔human
workplace scene being flatter than a human↔AI protocol conversation, independent of
setting or headcount at all. N is 2, one judge call each, no repeat trials: not enough
to rank levers. The judge's cited weak line — Tom's blunt, expository description of the
layoff batch — is a craft miss in this draft, and it counts against the score as
delivered regardless of cause.

**Fair claim:** this is a second data point that reach and subtext/executability trade
off in this rubric, and that this particular setting/prop change bought less reach than
the earlier headcount+setting+prop change did — a correlation, not a ranked-lever
finding. A real next step, not yet run: hold the anchor's own human↔AI dyad and
meta-register fixed, and vary only setting/prop, to actually isolate that one variable
next time.
