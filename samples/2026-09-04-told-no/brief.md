# Told No — brief

**Dimension:** video (the last of line 4's five with nothing in it).
**Form:** a documentary cut of a real terminal session, not a generated clip and not a
slideshow with a voice over it. Four commands were run against this estate on 2026-09-04;
each one is a place where the machine is permitted to stop itself. `raw/session.jsonl` holds
every line of output and the wall-clock offset at which it arrived.

**Why no generated video:** every text-to-video provider reachable from this machine bills
per second, and spending money is Mike-gated by the COO charter. Three consecutive line-4
runs recorded "video needs a generator with credits" as the reason the dimension stayed
empty. It did not need one.

**Honesty of the pacing:** the renderer replays the captured gaps. Idle longer than 2.6s is
compressed and labelled on screen with the number of seconds removed, and the clock in the
lower left is *real* session elapsed, so it visibly jumps at every cut. The 50.6-second wait
is the estate's secret scanner actually taking 50.6 seconds.

**What happened that nobody staged:** the second command scans this very directory, and it
refuses. `soma-gallery/index.html` line 83 — the published card for the previous sample —
quotes the AWS canary key that `secret-gate selftest` plants in order to prove the gate works,
and that page is live on the public web.

**And the correction that cost this piece its first ending.** The first cut said the gallery
"can no longer be pushed." That is false and was checked before publishing:
`git check-ignore -v soma-gallery` in `~/Projects` returns `.gitignore:1:/*`, and
`soma-gallery` has no git remote of its own. No push gate has ever looked at this directory.
The scan in the video is a hand-aimed `secret-gate path` run, not a gate that fires on its
own — which is a worse finding than the one it replaced, and it is now the ending.
