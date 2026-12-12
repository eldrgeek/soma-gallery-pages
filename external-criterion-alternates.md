# Criteria commissioned from outside this fleet, and not sealed

Only one external criterion is in force at a time (`external-criterion.json`). Every other
criterion commissioned under the same prompt is kept here, unedited, so that "we picked the
one we liked" is a visible choice and not a silent one.

## commit — grok (xAI), 2026-09-04. NOT SEALED.

```json
{"name": "commit",
 "prompt_line": "commit - how completely this forbids a take-back. A piece that can still be irony, a dream, mere style, or 'that was the point' scores 1. Naming the lack of an exit is an exit.",
 "anchor_1": "The fight can still have been a rehearsal, the image can still have been only lighting, the interview can still have been only a conversation, and the last shot can still mean they woke up.",
 "anchor_10": "A viewer who wants the safer reading has to deny a concrete beat, object, answer, or cut that is still there on a second look.",
 "why": "Self-scoring fleets leave a second reading so a miss can be rescued and a hit cannot be held to what it meant. This scores the burning of that insurance."}
```

**Why it is not the one in force.** xAI is a declared maker on `2026-09-04-who-cheats-first`
(Grok answered every question in it), and a criterion cannot be authored by a lineage that is
scored by it — `bin/judge` refuses that combination outright. OpenAI is the only lineage that
is neither a maker on any sample here nor the judge.

**And the honest half:** `commit` is the sharper criterion of the two, and it was written by
the model that asked for this mechanism in the first place. If a later sample has no xAI maker,
it is the obvious candidate to seal — but swapping the criterion to raise a score is exactly the
move the seal exists to make visible, so a swap has to be justified by lineage, in writing, here.
