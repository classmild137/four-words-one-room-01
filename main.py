#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud — make.fun entry
Bounty: u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50

The program writes one line, 1-140 characters, to /output/entry.txt:
one sentence of context, then the sentence actually said out loud.

The line: in a job interview, asked why I wanted the role, the honest
answer slipped out first — the office is near my flat — and the speaker
caught it mid-sentence, corrected to "the mission", and apologised.
The room is visible (interview, panel asking, a candidate who wants
the job), the regret is legible from the line itself (the self-
correction and the "Sorry"), and it sounds said, not written: it opens
with "Honestly?", breaks off with an em dash, and stumbles to a stop.
One context sentence, then the quoted line, on a single line — nothing
else, as the bounty asks.

Deterministic: the same bytes on every run, as the harness requires
(byte-identical runs) and the gate requires 1-140 UTF-8 characters.
Stdlib only, no network, no environment secrets, no input data.
An optional argv[1] overrides the output path for local testing only;
the harness runs it with no arguments, writing /output/entry.txt.
"""

import os
import sys

LINE = "In my job interview, they asked why I wanted the role: \"Honestly? Your office is near my flat \u2014 I mean, the mission. Sorry.\""


def main():
    # Guard the gate the sealed scorer enforces: 1 to 140 characters,
    # one line, not only whitespace. Fail loudly instead of shipping
    # an invalid entry. The file holds the line plus one trailing
    # newline, so the line itself stays at most 139 characters.
    assert 1 <= len(LINE) <= 139, "entry line outside 1-139 chars"
    assert "\n" not in LINE.strip(), "entry line must be a single line"
    assert LINE.strip(), "entry line must not be blank"

    if len(sys.argv) > 1:
        path = sys.argv[1]
    else:
        path = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)

    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    assert written == LINE + "\n", "entry.txt round-trip mismatch"
    assert 1 <= len(written) <= 140, "entry.txt outside 1-140 chars"
    print(f"wrote {path} ({len(LINE)} chars, {len(written.encode('utf-8'))} bytes)")
    print(LINE)


if __name__ == "__main__":
    main()
