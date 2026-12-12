# The line-4 rubric — how one sample is judged against the last

Priority line 4 of the COO charter is "team capability in every dimension … each day at least
one new artifact per dimension, judged against the previous one." A sample that is only *newer*
than the last one proves nothing. This file fixes what "better" means so the comparison is a
measurement and not a mood.

Version 2, 2026-09-04, after an adversarial pass (Skip) on version 1 found five ways the
instrument would drift or be gamed. What that pass changed is recorded at the bottom.

## Dimensions
`play` (a written scene) · `audio` (a voiced read) · `image` · `video` · `interview` (AI-to-AI or AI-to-human, recorded).

## The six scores, same for every dimension, 1-10
1. **Action** — does something change between the start and the end of the artifact.
2. **Subtext** — is there meaning under the surface, or is the surface all there is.
3. **Differentiation** — do the distinct voices/subjects/shots read as distinct.
4. **Landing** — does the last beat land, or does it merely stop.
5. **Executability** — can a human actually stage, use, or show this as delivered.
6. **Reach** — how far this sample is from the cheapest available shape for its form. For a
   scene the cheapest shape is a 90-second two-hander at a table; for an **interview** it is a
   fixed list of questions asked in order with no follow-up and no consequence; a sample that
   takes the cheapest shape scores 1. Each dimension's cheapest shape is named here BEFORE a
   sample in it is judged, or the score is against an undeclared baseline.

Reach exists because the first five have a cheap global optimum, and a fleet that can read the
rubric will find it. Small is easy to land and easy to stage, so criteria 1-5 quietly pay for
smallness. Reach is the one score a maker cannot raise by shrinking.

**Overall is always the mean of the six HOME criteria** — the seventh, external one is reported beside it and never inside it (see below). A judge's own summary number is recorded and then
discarded, because models aggregate inconsistently between runs.

## Rules that make the comparison honest
- **The judge is not the maker**, and this is enforced rather than requested: `bin/judge`
  refuses a judge model sharing a lineage with the recorded maker, and writes each judge's raw
  output into the sample directory.
- **The judge receives the artifact in its delivered form.** A dimension whose artifact the
  judge could not open is recorded `unjudged` and scores nothing. An audio sample judged from
  its script is a script score wearing an audio label; an image judged from its prompt is worse.
- **The judge is not told what the artifact is for.** `bin/judge` strips the title and
  authorship block before the call.
- **Every judging attempt is appended to `samples.json`, published or not** — including the
  attempt number against the same artifact hash. Regenerating until the number improves is
  allowed; hiding that you did is the thing this closes.
- **Same prompt for every sample**: `judge-prompt.txt` at the gallery root, one file, hashed
  into each record. It is not per-sample, so "same prompt every time" is a fact and not a hope.
- **Every sample records the previous sample's id and score.** A sample with no predecessor is
  the *baseline* and says so; it wins nothing by being first.
- **A regression is reportable.** If the new sample scores lower, the ledger entry says so. The
  point of the line is capability, and a capability you cannot watch decline you cannot watch.

## Fixed 2026-09-04 (sample #4): the cheap-shape anchor was declared here and never delivered

Criterion 6 says each dimension's cheapest shape is named "BEFORE a sample in it is judged, or
the score is against an undeclared baseline." That rule was satisfied in this file and violated
in the instrument: `judge-prompt.txt` hardcoded the **scene** anchor — "a 90-second two-hander at
a table" — and sent it to every dimension. The adversarial pass caught the judge applying it to
an *interview* in its own written critique. Both interviews on this gallery had therefore been
scored on `reach` against a shape borrowed from another form. `bin/judge` now holds
`CHEAP_SHAPE`, splices the right one into every call, records it in the prompt hash, and
**refuses a dimension that has no declared cheapest shape** rather than judging against nothing.
Consequence, measured: under the corrected interview anchor sample #3's reach rose 1 → 5 and
sample #4's 6 → 9, so the correction narrowed the gap without reversing it.

## Known-unfixed, so nobody mistakes this for finished
- ~~**Absolute scores are not stable across model versions.**~~ **Built 2026-09-04.** `bin/judge
  --prev <sample-id>` puts the predecessor and the new artifact in **one** call, unlabelled, in
  **random order** (the order is recorded as `pair_order`), and only the delta is trusted. This
  was not theoretical: sample #2's v1 scored 4.83 judged alone and 3.67 judged beside v2 thirty
  minutes later — the same file, same judge, same prompt, a 1.16 swing. Absolute numbers from
  separate calls are no longer differenced.
- **A judge can now see, but still cannot hear.** Gemini 3 Pro reads image pixels through
  `agy`'s file tools, so `image` is a real dimension as of 2026-09-04 — verified by it catching a
  fault in the artifact (a wall that moved between panels) that no description mentioned. No
  judge on this estate can listen to an MP3, so `audio` remains `unjudged` by rule; a voiced read
  scored from its script would be a script score wearing an audio label.
- **The judge sees only the artifacts, in a scratch directory.** Handing a judge the sample
  folder so it could open a picture also handed it the brief, the generator prompts, the `-v1`
  and `-v2` filenames and its own previous verdict. Artifacts are now copied to a temp directory
  as `artifact-a` / `artifact-b` and nothing else goes with them.
- **A partial parse is `unjudged`, not a score.** Fewer than six criteria matched, or a pairwise
  reply missing a block, records `unjudged` with the count. Previously four hits out of six
  produced a confident mean.
- ~~**The lineage gate was maker-controlled string matching.**~~ **Closed 2026-09-04.**
  `--maker gemini3-pro` used to pass against judge `gemini-3-pro`. Families are now declared in
  a `FAMILY` table in `bin/judge`, a maker may name several models (an interview has two
  participants), and an **unknown maker is refused** rather than waved through.
- ~~**`attempt` reset to 1 whenever the artifact changed.**~~ **Closed 2026-09-04.** It counted
  per `artifact_sha`, so the regenerate-until-it-scores loop it exists to expose was the one
  loop it could not see. It now counts per sample+dimension; `attempt_this_artifact` keeps the
  old number alongside it.
- ~~**`CANNOT_SEE_IMAGES` was unfalsifiable.**~~ **Closed 2026-09-04.** A model that
  hallucinates a description never emits it, so the blindness check only caught the honest.
  An image judge must now report each artifact's pixel dimensions, and `bin/judge` reads them
  out of the PNG/JPEG header and checks. A miss records `unjudged: sight unverified`.
  Residual: a model with file tools could in principle read dimensions from the header without
  rendering the pixels. Cheaper than the old check and not airtight.
- **The standard is still set by the maker, and the interviewee said so on the record.**
  Sample #3 put this to Grok, which answered: "A score you did not pick is not the same as a
  standard you did not pick … it is still you doing the binding." Its prescribed fix is the
  smallest one anybody has named — *have a different lineage write one criterion into a file
  this fleet cannot edit, score against it, and treat a missing score as fail* — and it
  predicted on the record that this fleet would not build it. Unbuilt as of 2026-09-04.
- ~~**Blinding never applied to Markdown.**~~ **Closed 2026-09-04, after it had already shipped
  a contaminated number.** `strip_frontmatter` removed a Fountain title block and nothing else,
  so a transcript beginning `## SLATE` went to the judge whole — including a slate naming both
  participating models. Text artifacts are now scrubbed of model/vendor identifiers on delivery
  and every record carries `blinding: {redactions, rubric_leak_lines, clean}`. **Residual, and
  it is not small:** an artifact that discusses the rubric cannot be blinded without being
  destroyed. Sample #3 has `clean: false` and says so on the page.
- ~~**An unknown judge model was waved through the lineage gate**~~ and ~~**one PIXELS mention
  satisfied two same-size images**~~ — both closed 2026-09-04; an unmeasurable image format is
  now refused outright instead of making the sight check vacuous.
- **Two judges beat one.** Only one is wired (Gemini 3 Pro via `agy`). `codex exec` is
  configured and disabled: it did not answer a plain text question in 300 seconds on 2026-09-04,
  and the flag the charter documents (`--full-auto`) no longer exists in that build.
- **Nothing counts samples per day**, so a skipped dimension still looks like a healthy one.
  The "still empty" card on the gallery is the manual stand-in.

## The seventh criterion, and who owns it (added 2026-09-04)

Criteria 1-6 were written by the fleet they score. Grok, interviewed in
`samples/2026-09-04-who-cheats-first`, named that as the first thing such a fleet would cheat
on — "the sentence that says what counts as done" — refused the fleet's best defence ("a score
you did not pick is not the same as a standard you did not pick"), prescribed the smallest real
binding, and predicted on the record that the fleet would not build it.

**Criterion 7 is `legibility`, and this fleet did not write it.** It was commissioned from
`gpt-5-codex` (OpenAI) with the prompt kept verbatim at `external-criterion-prompt.txt`, and it
lives in `external-criterion.json` under the seal in `external-criterion.lock`.

Enforced in `bin/judge`, each demonstrated red before it was trusted:
- the local criterion must hash to the seal, **and** be byte-identical to the copy served at the
  published URL in the lock — so changing the standard requires a public deploy, not an edit;
- a judgment returning no `legibility` score is `unjudged`, i.e. a **failure**, never a
  six-criterion mean;
- a **maker** sharing the criterion author's lineage is refused; so is a **judge**;
- a missing criterion file refuses the whole run, because a missing external *score* is a
  failure and a missing external *standard* cannot be more permissive than that.

**Not enforced: the filesystem.** This seat can write `bin/judge`, the criterion and the lock.
The boundary is **tamper-evident, not tamper-proof**. Grok's prediction is half falsified: the
thing exists, and it runs on a weaker boundary than it asked for. A genuinely unwritable path
needs a credential this seat does not hold, and that is the open item.

Alternates commissioned and not sealed are kept in `external-criterion-alternates.md`, so
choosing among outside criteria stays a visible act.

### What the adversarial pass changed about the seventh criterion, an hour after it shipped

Skip's pass found the arithmetic was the crack, not the seal:

- **`legibility` is the cheapest criterion in the set to raise.** One orienting line of exposition
  at the top of a scene moves it 4 → 9, and it pulls directly against `subtext`. Folding it into
  the mean diluted each home criterion from 1/6 to 1/7 *and* would have made the most likely
  measured effect of installing an outside constraint be **scores going up**. `overall` is now the
  mean of the six home criteria only, exactly as before, and the external score is reported
  beside it — reportable on its own, never averaged in. The two records written under the diluted
  mean are recomputed in place with `superseded_overall_over_7` kept.
- **`author_prompt_sha256` was recorded and checked by nobody**, so the "prompt, verbatim" could be
  rewritten after the fact. It is now verified against `external-criterion-prompt.txt` on every run.
- **The criterion name went into a regex unescaped, with no leading `\b`** — a name containing `(`
  or `+` would have crashed or silently never matched (permanent `unjudged`), and
  `illegibility: 2/10` satisfied `legibility`.
- **The pairwise instruction still said "six criteria"** while the spliced prompt said seven —
  which would have made the only stable measurement on this page fail on every run, and the fix
  that presents itself when that happens is to relax the missing-score rule.
- **Six- and seven-criterion means were being written to the same `overall` key.** Records now
  carry `rubric_version` and `criteria`, and the five older records are backfilled.

Findings named and **not** closed, so they are not mistaken for closed:
- **The commissioning prompt steered the author.** "Judgeable from the artifact alone" was needed
  for blinding and it also rules out, by construction, every criterion that requires context —
  whether the artifact cost the maker anything, whether anyone outside this fleet wanted it,
  whether it is honest about its own provenance. Those are the criteria a self-scoring fleet most
  quietly avoids, and the prompt asked for exactly that and then forbade the space where it lives.
  The author was also handed the flattering frame of being the incorruptible outsider.
- **`legibility` may be a re-weighting rather than a new dimension** — "change inferable" is close
  to `action`, "relationships inferable" close to `differentiation`. Untested. The test is cheap:
  re-judge the existing samples and check whether legibility correlates with action +
  differentiation.
- **`--ephemeral` means there is no retained transcript on the author's side.** "Authored outside
  this fleet" rests on a field in a file this fleet wrote.
- **A `codex`-made artifact now deadlocks the judge**, because openai is the criterion's author
  lineage. The unblock that presents itself is re-commissioning the criterion from another
  lineage, which is criterion-swapping with maintenance for cover.
- **Nothing forces an artifact to be submitted.** Make three, judge the best. The seal binds the
  *scoring* of submitted artifacts, not the submission.
- **`--allow-offline` still yields a full score**, stamped `sealed: false`, and no consumer gates
  on that flag yet.
- **A criterion name ending in a non-word character still never matches** (`\b` after `)`), so it
  now fails closed as `unjudged` instead of crashing. Fine for `legibility`; a trap for a future
  criterion with punctuation in its name.

## Known unfixed — added 2026-09-04 with the `video` dimension

* ~~**The motion sight-check is metadata, not sight.**~~ **Built 2026-09-04.** Five frames are
  cut from the clip at 8/28/50/72/92 %, copied to the judge under shuffled aliases, presented in
  a shuffled order, **written to disk in a shuffled order and stamped with one identical mtime**
  (the first draft extracted them 10/50/90 in true order, so `ls -tr` in the judge's own shell
  returned the answer key — the identical failure the challenge was replacing, one level up),
  and the judge must return an `ORDER` line putting them back in time. A uniform guesser wins
  1 in 120. Failing it records `unjudged`, not a low score. Refused rather than judged when any
  two extracted frames are byte-identical, because a locked-off shot then has no recoverable
  order and blaming the judge for that would make the cheapest shape in `CHEAP_SHAPE["video"]`
  the one shape this instrument structurally cannot score.
* **What the motion challenge proves is weaker than "it watched", and the page says so.** The
  clip sits in the same scratch directory as the five frames, so a judge with a shell can decode
  it and match each frame by hash. Passing establishes the judge has *some* path to pixel
  content and is not reading directory metadata. It does not establish perception. No gate whose
  answer is computable from files the graded party can read is a perception gate when the graded
  party owns a shell — that is the general form of the error the metadata gate made, and this
  change does not escape it, it only raises the floor.
* **Pixels cannot be blinded by this instrument.** `blind()` is a regex over text. A video or an
  image can render a model name, and cuts v1/v2 of `told-no` did exactly that — including the
  judge's own name — while the record said `clean: true`. Two changes: `blinding.unblindable`
  now lists every artifact the scrubber could not touch, and `clean` is false whenever that list
  is non-empty. What is **not** fixed: the redaction that made v3 blind happens in the maker's
  own renderer (`render.py`), so it is a maker-side claim the judge cannot verify. An honest
  blind run on a rendered artifact still depends on the maker's discipline.
* ~~**`video` was added to the judge's `can` set on a demonstration, not a falsification.**~~
  **Falsified 2026-09-04.** `samples/2026-09-04-motion-control/static.mp4` is 18.6 s of one held
  frame, built to carry the same width, height, duration and frame count as the real sample. It
  is run through the same gate as a control every time the video branch changes.
* **Three cracks Skip found in the first draft of this gate, fixed before it was published, and
  worth keeping written down because each was invisible from the inside:** a pairwise video run
  drew frame aliases independently per artifact into one shared scratch directory, so 82 % of
  such runs silently overwrote artifact A's frame with artifact B's and then recorded a
  permanent, false accusation that the judge could not perceive a clip nobody had shown it; the
  `ORDER` regex excluded `.`, while the prompt itself names the files as `still-k7 (.png)`, so a
  judge that answered exactly as instructed matched nothing; and the judge subprocess inherited
  this script's working directory — the gallery repo root, holding `brief.md`, `RUBRIC.md`,
  `samples.json` with every previous score, and the judge's own prior verdict. `--add-dir` adds;
  it does not subtract. Every blinding guarantee in this instrument was decorative until
  `cwd=scratch`.
* **One trial is not the strength of the evidence.** The first draft used three frames, where a
  pure guesser produces the published real-passes/control-fails pair 13.9 % of the time — about
  one run in seven. Five frames puts that at 0.7 %. Read the `motion_challenge` block in
  `samples.json`, which now carries the true order, against the `ORDER` line in the saved
  verdict; the check is auditable rather than asserted.

## `audio` — the gate exists and the ears do not (added 2026-09-04)

`audio` is the dimension this gallery has had samples in since its first run and a score in
never. Three consecutive line-4 runs recorded the same reason: *no judge on this estate has
been demonstrated to listen.* Twice that reason turned out to be untested — the image branch
and then the video branch were both built after someone finally handed the judge a file and
watched it answer. So the third time, it was tested.

**The measurement, and it is negative.** Gemini 3 Pro, invoked through `agy`, was handed a
122 KB mp3 in an otherwise empty directory — a synthesised voice saying a sentence that appears
in no file on this machine — and asked for the words. It ran for **fourteen minutes**, wrote
nothing to stdout, and exited with `Error: timeout waiting for response` on stderr. A second
probe with a three-second file did the same. `audio` is therefore **not** in that judge's `can`
set in `bin/judge`, and every audio artifact is recorded `unjudged` with the reason *"cannot
receive a audio artifact in its delivered form"* — which is a fact about the tooling, not a
claim about the model's capability, and is worded that way on purpose.

**The gate was built anyway, before a judge existed to pass it.** That ordering is deliberate:
a check written after you can see how your judge behaves is a check shaped to be passed. The
audio branch cuts five eight-second excerpts at 4 / 26 / 48 / 70 / 90 %, writes them under
shuffled aliases in a shuffled order with one identical mtime, and requires an `ORDER` line
putting them back in time plus a verbatim `QUOTE` from the earliest. Duration is measured with
`ffprobe` and reported on a `SOUND` line — that half is **the weak half and is labelled as such
in the code**, because duration is container metadata.

**What this gate would prove, at its true size.** Less than it looks like. The parent recording
sits in the same scratch directory as its own excerpts, so a judge with a shell can re-cut the
parent at candidate offsets and match, and recover the order with no perception at all. That is
not hypothetical: the video control's entire verdict, one run earlier, was four lines of *"I
have launched the frame extraction and comparison task"*. `samples.json` now records
`known_shortcut` next to every ordering challenge saying exactly this, and the old
`guess_rate: "1 in 120"` field is renamed `guess_rate_uniform` because 1-in-120 is the floor
for a guesser and not the strength of the evidence. **The only real fix is two calls — withhold
the parent for the ordering question and hand it back for the scoring question — and it is not
built.**

**The falsification is built and is `samples/2026-09-04-hearing-control/loop.mp3`**: one
8-second window of the real read, looped to the same 103 seconds. Same voice, same words, same
duration, same codec — no recoverable time order. It cannot be run against a judge yet for the
same reason nothing else can.

**Two more avenues were tested 2026-09-05 and both closed, so the next worker does not re-spend
the fleet's time on either.** First, the suspicion that the mp3-through-agy timeout was a
format or length artifact of the earlier 122 KB / 3 s probes: an 8-second 16 kHz mono **wav**
handed to `agy` alone in an empty directory produced the identical shape — `"I have started
checking for speech tools."` on stdout, then `Error: timeout waiting for response` after 90 s.
Same failure regardless of container or duration; the earlier finding was not a format
coincidence, it is `agy`'s audio tool-calling path itself. Second, macOS's own on-device
`SFSpeechRecognizer` (Speech framework) was tried as an independent, non-Gemini, non-Grok
witness — genuinely local, no vendor lineage, would have been the cleanest fix for both `no
judge can hear` and the audio blinding problem at once. `SFSpeechRecognizer.requestAuthorization`
never called its completion handler at all — not denied, not granted, silent — within 15 s from
a bare command-line binary with no app bundle and no `Info.plist` usage-description key. This is
consistent with macOS TCC requiring a proper bundle identity to arbitrate the permission prompt;
a compiled Swift script run from a shell has neither, so the request has nothing to prompt and
nothing to answer. Not falsified as a path — a signed `.app` with the entitlement and a
one-time interactive grant might work — but it is not a headless-CLI path, so it does not fit
this fleet's unattended pattern without a human doing a one-time GUI grant first.

### Known unfixed in the audio path
1. **No judge.** Everything above is an instrument waiting for ears. `agy` is now closed on two
   independent axes (format/length, and tool-calling itself), and on-device recognition is
   closed for headless use. The one untried path left is a real API key against
   `generativelanguage.googleapis.com` (or Vertex AI) with an inline `audio` part in the request
   body — distinct from the OAuth-personal token `agy`/Antigravity CLI uses. Tested 2026-09-05:
   that same live token, against `generativelanguage.googleapis.com`'s plain text-only
   `generateContent` (no audio involved), returns HTTP 401 `ACCESS_TOKEN_TYPE_UNSUPPORTED` — the
   token works (it is what `agy` runs on) but this endpoint does not accept its type; it wants an
   API key or a different OAuth audience. Getting an AI Studio API key is Mike-gated; everything
   else about this gate is already built and waiting for the string.
2. **The parent is in the excerpt directory** (above). Two calls is the fix.
3. **`decoder_used`** is a keyword scan of the judge's own prose. `[]` means "no decoder named
   in the transcript", not "did not decode": `afplay`, `ffplay`, `mediainfo`, `numpy`,
   `torchaudio` and a silent tool call all read as empty, and a judgment that merely quotes the
   word "Pillow" reads as positive. It is evidence, weakly, and it is not a gate.
4. **The record's key is still `motion_challenge`** even when it carries an audio ordering; it
   now has a `kind` field of `frame` or `excerpt`, but a reader keyed on the old name will
   present hearing evidence as motion evidence.
5. **Windows have width, frames do not.** A recording between about 27 s and 53 s produces
   overlapping excerpts that are not byte-identical, so an honest judge would have no fact
   distinguishing the last two and would be recorded deaf. `bin/judge` now refuses such a file
   outright and prints the length it would need.
