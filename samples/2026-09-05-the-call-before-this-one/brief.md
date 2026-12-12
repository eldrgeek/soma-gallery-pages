# The Call Before This One — brief

**Why this sample.** The gallery's only prior `play` sample, *The Ringer List*
(2026-09-04), scored `reach: 1/10` — it landed exactly on `RUBRIC.md`'s declared cheap
shape for the dimension: "a 90-second two-hander at a table with one reversal and a
physical prop." This sample tests one variable: does `reach` move if the scene keeps
the cheap shape's bones (one reversal, physical props) but changes headcount (three
voices, not two) and setting (a curbside at 2 a.m., not a kitchen table)?

**What was judged, and what was not.** `bin/judge samples/2026-09-05-the-call-before-this-one
--dimension play --maker claude-opus-5 --prev 2026-09-04-ringer-list` scored
`scene.fountain` — the written text — pairwise against the prior scene, same call, same
judge (gemini-3-pro via `agy`), blinding clean (0 redactions needed). **The rendered
MP3 (`the-call-before-this-one.mp3`, three ElevenLabs voices via `render.py`) exists
and is playable but was not scored.** No judge on this gallery can hear yet (see
`RUBRIC.md`'s audio section) — the number below is a script score, not a performance
score, and should not be read as one.

**The result, honestly.** `reach` moved 1 → 5 — the intended variable, and it moved.
It was not free: `subtext` 6→4, `landing` 8→6, `executability` 10→8, for a net
`overall` of 6.33 vs. 6.67 (**delta −0.34**, a regression, reported not suppressed).
The judge's own stated weakest line for this scene — Marisol saying her fear aloud
("Whether I'm the one who's scared, not him") — is an unrelated subtext-writing miss,
not a cost of the reach change itself, but it landed in the same draft so it counts
against this attempt's overall as scored. `legibility` (the external, openai-authored
criterion, kept outside `overall` by rubric) rose 8→9.

**Fair claim:** reach is responsive to setting/cast changes and moved 4 points; it
did not clear the constraint, a judge still called it half-cheap at 5/10, and the
move cost more than it gained on this attempt. Not a clean win — a real, honestly
priced trade.
