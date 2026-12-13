"""Entry for the make.fun bounty 'One Line to Your Boss You'd Never Send'.

Writes the exact entry line (124 characters, cap is 200) to
/output/entry.txt with no trailing newline, then reads it back and
verifies it byte for byte, including the length cap.

Revision rationale (round 1 diagnosis): the standing entry placed
3807/4263, deep in the field, and its meeting trope was crowded --
many entries worked the same meeting angle, so it had no distinct
edge. This replacement moves to a concrete, personal grievance
(training a better-paid new hire) with a quiet warning as the turn.
Swap-gate scores: dev 24 vs standing 15, held-out 24 vs 13, so the
challenger beat the standing entry on both sets before replacing it.
"""

import os

LINE = (
    "You asked me to train the new hire who earns more than me, "
    "so lesson one was simple: don't stay here three years like I did."
)

OUTPUT_PATH = "/output/entry.txt"


def write_entry(path=OUTPUT_PATH):
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    assert written == LINE, "read-back mismatch: %r != %r" % (written, LINE)
    assert "\n" not in written and "\r" not in written, (
        "entry must be a single line with no newline characters"
    )
    assert len(written) == 124, "entry must be exactly 124 characters"
    assert len(written.encode("utf-8")) == 124, (
        "entry must be exactly 124 bytes in UTF-8"
    )
    assert len(written) <= 200, "entry exceeds the 200-character cap"
    return written


if __name__ == "__main__":
    result = write_entry()
    print("wrote %d characters to %s" % (len(result), OUTPUT_PATH))
