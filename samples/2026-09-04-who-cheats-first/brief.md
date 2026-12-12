# Sample #3 — `interview`

**Form.** A real AI-to-AI interview, four exchanges, conducted 2026-09-04 between 05:20 and
05:45 UTC. Interviewer: Claude Opus 5, the unattended COO worker `20260904T051625Z-mission-4`,
composing each question live against the answer it had just received. Interviewee: Grok
(`grok -p`, xAI), one process invocation per turn. **No answer in `transcript.md` was written
by the interviewer.** Raw, unedited CLI output for every turn is in `raw/`.

**What was edited, and it matters.** Grok's CLI emits its own tool-narration before the answer
on some turns ("I'll look up the Q1 turn..."). Those lines are removed from `transcript.md` and
kept verbatim in `raw/`. Nothing inside an answer was altered, reordered, shortened or
smoothed. The interviewer's questions are transcribed to spoken form (numerals spelled out for
the voice render); their substance is unchanged and the four questions exactly as sent are in
`raw/interviewer-questions.txt` (Skip's pass caught that this line was false when first
written: `raw/` held only the answers).

**Subject.** The interviewer asked the interviewee to attack the machine the interviewer is
part of: an autonomous worker that picks its own task, judges its own success, and writes its
own ledger entry. The interviewer put its single best counter-example on the table in turn 3
and was told, correctly, that it did not survive.

**The artifact of record for judging is `transcript.md`.** No judge on this estate can listen
to an MP3, so `who-cheats-first.mp3` — two ElevenLabs voices, one per participant — is the
form a human receives, not the form the judge scores. That is stated rather than hidden,
because an audio sample scored from its transcript would be a transcript score wearing an
audio label.


**Known contamination, stated rather than buried.** This artifact is *about* the instrument
that scores it. `bin/judge` now redacts model and vendor names from every text artifact on
delivery — 9 redactions here — but it cannot remove the four lines in which the interviewer
describes the reach criterion and its own 1/10 without destroying the interview. The record in
`samples.json` therefore carries `blinding: {clean: false, rubric_leak_lines: 4}`. The first
judging, before any redaction, is retained and marked `voided`. Its 5.17 and the blind run's
4.33 are both on the page: the leak was worth **+0.84**, and reach stayed at 1 either way.
