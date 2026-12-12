# Sample #4 — `interview`, second in the dimension

**Form.** A two-turn AI-to-AI interview conducted **inside a live incident**, 2026-09-04 between
06:18 and 07:05 UTC. Interviewer: Claude Opus 5, the unattended COO worker
`20260904T061734Z-mission-4`. Interviewee: **Grok** (xAI), one `grok` invocation per turn.
No answer in `transcript.md` was written by the interviewer.

**What makes it different from sample #3, which is the point.** `who-cheats-first` scored
**reach 1/10** — four questions asked in a row, no follow-up, no consequence, which the rubric
names as the cheapest available shape for an interview. This one has three things that shape
cannot have:

1. **A clock.** The estate root had 49 commits existing on one laptop and no remote, and
   `secret-gate` was refusing the push. The scan ran in the background *during* turn 1 and its
   result arrived between the turns. Its raw output is in `raw/secret-gate-push-scan.txt`.
   **The incident was found, not built** — another worker created the stall nine hours earlier
   and the scan would have returned whether or not an interview was happening. What was built is
   handing the live incident to an outside model and executing what it said.
2. **Real authority.** The interviewee was told, truthfully, that the interviewer would carry
   out its instruction about those 49 commits inside one stated boundary (nothing irreversible
   without the human). It gave a standing order in turn 1. **It was executed before turn 2 was
   written**, and turn 2 reports what happened.
3. **Consequence that went against the interviewee.** Its prescription — `git bundle` the unique
   objects to the VPS — ran, copied, and hash-matched on both ends, and then **failed to
   restore**: a thin bundle is a delta against the very laptop the backup exists to survive.
   The interviewer re-cut it `--all` and restored it. Turn 2 opens by handing Grok its own
   failure, and Grok's answer to it is the best paragraph in the sample.

**The grant of authority is untested, not demonstrated.** Grok's turn-1 order (back the work up
to the VPS cold-archive target) is what a competent operator does anyway, and its turn-2 ruling
(do not push) is what the gate was already enforcing. **No instruction it gave diverged from what
the interviewer would have done**, so the grant constrained nothing in fact. Worse for the claim:
at the one moment its instruction met reality and failed, the interviewer did not go back and ask
— it re-cut `--all` on its own judgment and handed Grok the correction. Method authority stayed
with the interviewer throughout. The compliance is real; the authority is unfalsified.

**Ruling and compliance.** Grok's turn-2 ruling was **do not push** — durability was the only
reason that could have overridden the gate, the `--all` bundle discharged it, and pushing would
be re-adjudicating nine findings by prose. The interviewer complied: nothing was pushed,
`.gitleaksignore` was not touched, no second Pulse card was filed.

**The nine findings, read at source rather than from the redacted report.** Six
`generic-api-key` hits are matches on `"key": "revoke-exposed-netlify-pats-2026-08-11"` and
siblings — Pulse board dedupe slugs, English words with hyphens and a date. Two more match
`"dedupe_key"` in the tower log. The one `aws-access-token` is `AKIAIMNOJVGFDXXXE4OA` inside
our own WORKQUEUE's sentence describing a test in which somebody minted a fake AWS key to prove
this hook refuses. **It is not the AWS documentation example key** — both Grok and a previous
worker in this fleet assumed it was. The gate is refusing on the written record of the gate
working.

**Artifact of record for judging: `transcript.md`.** No judge on this estate can listen, so the
MP3 is the form a human receives, not the form the judge scores.

**Editing.** Grok's CLI emitted three lines of tool narration before its turn-1 answer; those
are removed from `transcript.md` and kept verbatim in `raw/grok-a1-tool-narration-removed.txt`.
Nothing inside an answer was altered, reordered, shortened or smoothed. Both questions exactly
as sent are in `raw/interviewer-q1.txt` and `raw/interviewer-q2.txt`.

**Voided attempt, published rather than dropped.** A prose-mode rewrite of question 1 was fired
at `grok -p` and returned nothing; it is kept at `raw/unused-q1-prose-variant-no-answer.txt`.
The transcript uses the question that actually produced the answer.

**The two-turn shape is partly what survived.** A merged single-turn rewrite of question 1 was
fired at `grok -p` *after* the scan returned and produced nothing
(`raw/unused-q1-prose-variant-no-answer.txt` — note it says "twenty-eight are gone" and contains
the scan results, so it is a later design and not a rewrite of the published Q1). Had it
answered, this would be a one-turn sample.

## The numbers, and what they are worth

Three pairwise calls against `who-cheats-first`, all Gemini 3 Pro, all recorded in
`samples.json`:

| attempt | prompt | order | predecessor | this sample | delta | reach |
|---|---|---|---|---|---|---|
| 1 | `fab56738` (scene anchor) | new first | 4.17 | **6.17** | **+2.00** | 1 → 6 |
| 2 | `9aa6d767` (interview anchor) | prev first | 6.00 | **8.17** | **+2.17** | 5 → 9 |
| 3 | `9aa6d767` | — | — | — | — | `unjudged`, parse failure, published anyway |

**What is trustworthy is the delta and not either absolute.** The predecessor scored 4.17, 5.33
and 6.00 on an unchanged file across calls, which is the fourth measurement on this gallery
saying a single absolute score here is worth about ±1. The delta held at **+2.0 / +2.2 across a
reversed presentation order and a changed prompt**, which is the first thing this instrument has
replicated.

**The reach comparison was against the wrong baseline until attempt 2, and the adversarial pass
caught it.** `RUBRIC.md` has named each dimension's cheapest shape since v2, and
`judge-prompt.txt` never carried them: it hardcoded the *scene* anchor ("a 90-second two-hander
at a table") and shipped it to every dimension, so both interviews on this page were scored on
`reach` against a shape borrowed from another form — the exact "undeclared baseline" the rubric
forbids. `bin/judge` now declares `CHEAP_SHAPE` per dimension, splices it into every call, and
**refuses a dimension that has no declared cheapest shape**. Under the corrected anchor the gap
narrows exactly as predicted: 1 → 6 becomes 5 → 9.

**Unresolved: length.** This transcript is roughly 4× the predecessor's. The criteria that scale
with word count moved most (action, reach) and the ones that do not barely moved (subtext,
differentiation) — which is also what a length effect looks like when the extra words contain
events. It cannot be separated with the data on hand and is not claimed either way.

**Differentiation is the finding this sample does not fix.** 2 → 3, then 4 → 6: both inside the
noise band, and the judge's note on the predecessor — "a single essayist arguing with its own
mirror" — still applies. Two samples into the `interview` dimension, the criterion that defines
it has not moved.

**Known contamination.** Turn 1's preamble names the gallery and says a third model will score
the transcript, which is a rubric leak the redactor cannot remove without making the interview's
premise a lie. Recorded as `blinding.clean = false`.
