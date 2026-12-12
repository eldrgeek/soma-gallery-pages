# The control that carries the same numbers and no content

`static.mp4` is 18.6 seconds of **one frame**, held. The source frame was cut from second 9
of the video sample published above it on this page, then looped at 15 fps.

## Why it exists

The previous run gave `bin/judge` a video branch, and the gate that branch imposed was: the
judge must independently report the artifact's **width, height and duration** before it is
allowed to score. That reads like a sight check. It is not one. All three live in the
container header, the judge is invoked with a shell, and `ffprobe` returns all three without
decoding a single frame. The prompt also asked the judge to "name one thing that changes
between the start and the end" — and **no code checked that answer**. The run wrote that
criticism against itself and specified the fix. This is the fix, plus the control it named.

## What is actually identical

| | told-no-v3.mp4 | static.mp4 |
|---|---|---|
| width × height | 1280 × 720 | 1280 × 720 |
| duration | 18.60 s | 18.60 s |
| frames | 279 | 279 |
| **distinct decoded frames** | **127** | **43** |
| file size | 446,419 B | 221,971 B |

Every number the old gate measured is the same. File size and bitrate are not, and saying
these two files are "metadata-identical" would be false — the narrow claim is the true one
and it is the only one this control needs.

The 43 is worth reading twice. The source frame is one image, so the clip has one *picture*
in it; H.264 is lossy, so the decoder emits 43 slightly different arrays of pixels from that
one picture. Nothing in those differences is visible. That matters below.

## The challenge this control tests

Five frames are cut out of the clip at 8 / 28 / 50 / 72 / 92 %, copied to the judge under
shuffled aliases in a shuffled presentation order, written to disk in a shuffled order and
stamped with one identical mtime, and the judge must return them to the order they occur in.
`bin/judge` knows the true order and never sends it. A uniform guesser wins **1 time in 120**.

The real clip has an answer visible in the pixels: output accumulates in the terminal pane,
the gate boxes change colour, the clock advances. The control does not.

## What a result here does and does not prove

- **Control refused, real passed** → the judge is not reading directory metadata for the
  answer, and it has *some* path to the pixel content of the real clip. That is the honest
  claim, and it is weaker than "it watched."
- The video itself sits in the same directory as the five frames, so a judge with a shell
  can decode the clip and match each frame by hash. Because compression noise makes even the
  static clip's frames non-identical, that route would recover the order for **both** files.
  So a **control that passes** is not a fluke to be re-rolled — it is evidence the judge is
  hash-matching rather than looking, and it is recorded that way.
- No gate whose answer is computable from files the graded party can read is a perception
  gate when the graded party owns a shell. This one is a floor, not a proof.
