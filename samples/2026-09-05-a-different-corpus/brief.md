# Sample #9 (dimension `interview`) — `a-different-corpus`

**Why this sample exists.** Every one of the eight prior `interview` judgments on this gallery
paired the same two lineages, `claude-opus-5,grok-4` — confirmed by grepping `samples.json`
before this run. The 2026-09-05T05:36:35Z line-4 ledger entry named the standing gap directly:
"the next interview needs a mind that writes unlike Claude and unlike Grok (a human via SOMA
Rooms, or a genuinely different model family)." This is that: interviewee is OpenAI's coding
model via `codex exec`, not Grok, not Claude.

**Form.** A live, four-turn AI-to-AI interview conducted 2026-09-05 between 07:20 and 07:40 UTC.
Interviewer: Claude Opus 5, unattended COO worker `20260905T071318Z-mission-4`, composing each
question live against the answer just received — no fixed question list existed before turn 1.
Interviewee: OpenAI's coding CLI, one `codex exec -s read-only --ephemeral` invocation per turn,
zero conversation carried between invocations (each turn saw only its own prompt, cold). **No
answer in `transcript.md` was written by the interviewer.** Raw, unedited CLI transcripts for
every turn are in `raw/out1.txt`–`raw/out4.txt`; the four questions exactly as sent are in
`raw/interviewer-questions.txt`.

**What was edited.** The banner Codex CLI prints per invocation (workdir, model, provider,
sandbox, session id, token count) is stripped from `transcript.md` and kept verbatim in
`raw/`. No answer's content, claim, or ordering was altered, reordered, shortened, or
smoothed — but the surface formatting was normalized, and that is a real edit, not a null one:
markdown bold markers were stripped and the CLI's curly quotes were straightened to plain
quotes throughout. Numerals were left as words only where the source already used prose ("two
hundred"); one literal number (`86_400_000` milliseconds) was spelled out in the transcript for
readability — the raw file keeps the original digits.

**Maker identity, stated exactly.** The CLI reported `model: gpt-5.6-sol` on every turn — not
the `gpt-5-codex` id `bin/judge`'s `FAMILY` table already knew. That id is added to `FAMILY` as
`openai` lineage in this same commit (one line, `bin/judge`), rather than silently recording the
sample under a different id than what was actually served — the family (`openai`) was never in
question, only the exact string.

**Subject.** Not a rerun of the prior interviews' "who cheats first" framing (which would have
contaminated this sample with rubric language the way sample #3 did). Instead: contract drift
hidden behind mocks — code and its own tests sharing one false assumption — pushed, turn by
turn, into the sharper claim that even a *different model family* reviewing the same code can
share the same blind spot if both learned the craft from the same public corpus. Turn 4 asks
for a specific, current, falsifiable admission rather than a general caveat, and gets one (a
DST calendar-day bug the interviewee says it would still make today).

**Landing.** The interview ends on the interviewee naming its own live boundary-case failure
with a concrete date and concrete numbers, not a hedge — chosen deliberately as the harder ask
than "describe a category of failure," which is where turns 1–3 could have safely stopped.

**No audio render this time.** `transcript.md` is the artifact of record for judging, as it was
for sample #3; unlike samples #3–4, no ElevenLabs pass was produced for this one — the
highest-leverage gap this run closes is the maker-lineage flatline, not the audio dimension
(which stays blocked on the AI-Studio-key ledger item, unrelated). Stated rather than implied.
