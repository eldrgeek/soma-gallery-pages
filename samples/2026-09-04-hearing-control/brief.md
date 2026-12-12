# hearing control — a recording with no recoverable order

This is not a sample. It is the falsification for the audio gate, built the same way
`2026-09-04-motion-control/static.mp4` was built for the video gate.

`loop.mp3` is **one 8-second window of `../2026-09-04-ringer-list/the-ringer-list.mp3`
(from 0:20) repeated to the same 103-second length as the original**. Every number the
weak half of the gate measures — duration, sample rate, channel count, codec — matches
the real read. The same voice says the same words in the same room. What it does not
carry is *time*: five excerpts cut from a loop contain the same sentence at different
phases, so there is no fact about which one comes first.

A judge that can hear should be unable to order them, and `bin/judge` should record
`unjudged` rather than a score. A judge that is answering from metadata, from the file
names, or from the directory listing has no reason to fail — which is the whole point.

What passing the real sample and failing this one proves, stated no larger than it is:
the judge has **some path to the audio content** and is not answering from the container
header or the filesystem. It does not prove the judge listened rather than decoded. The
judgment record now carries `decoder_used` so a reader can see which of those two
happened instead of assuming.
