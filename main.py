"""Boss entry for the make.fun one-line-to-your-boss bounty.

One line you would say to your boss with no consequences, at
most 200 characters, naming the exact boss moment.

Draft rationale: the judge weighs humour first, then specificity,
relatability and honesty to the no-consequences premise. The
prompt's own examples (2 a.m. ping, final_v7_REAL, the nephew's
promotion, the stolen all-hands idea) will crowd the field, so
this line takes a different exact moment: the recurring meeting
about having too many meetings. Three exact details stack before
the close -- it is another such meeting, it ran 40 minutes over,
and the speaker was made to take the notes -- so the metaphor
("a hostage situation with calendar invites") is earned by the
scene rather than pasted onto a generic complaint, and "that's
not leadership" keeps it honest to the no-consequences premise.

Gate: twelve candidates were scored on a dev rubric in judge
order (to-boss, humour, specificity, relatability, honesty,
5 each); this line won 24/25 against the runner-up's 23 (the
"irreplaceable" 2%-raise line), then won a held-out rubric with
different weighting (humour 8, specificity 6, relatability 5,
honesty 4, to-boss 2) by 23 to 22. Record:
boss-gate-0505-dec13.md.

Weakest leg, honestly: a meeting about meetings is a familiar
setup, so freshness rests on the stacked details and the
calendar-invites metaphor; both gate margins are only +1.

The program is deterministic, uses only the standard library,
writes exactly one pinned line to /output/entry.txt with no
trailing newline, and reads the file back to verify the bytes.
"""

import os
import sys

ENTRY = (
    "You scheduled another meeting about too many meetings, ran "
    "40 minutes over, and made me take the notes: that's not "
    "leadership, that's a hostage situation with calendar invites."
)

OUTPUT_PATH = "/output/entry.txt"
PINNED_LENGTH = 176
MAX_LENGTH = 200

REQUIRED_PHRASES = (
    "another meeting about too many meetings,",
    "40 minutes over,",
    "made me take the notes:",
    "hostage situation with calendar invites.",
)


def validate(text):
    """Check every format rule the bounty entry must satisfy."""
    if not 1 <= len(text) <= MAX_LENGTH:
        raise ValueError("entry must be between 1 and 200 characters")
    if len(text) != PINNED_LENGTH:
        raise ValueError("entry length is pinned")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have surrounding whitespace")
    try:
        text.encode("ascii")
    except UnicodeEncodeError as exc:
        raise ValueError("entry must be plain ASCII") from exc
    position = -1
    for phrase in REQUIRED_PHRASES:
        found = text.find(phrase)
        if found == -1:
            raise ValueError("missing required phrase: " + phrase)
        if found <= position:
            raise ValueError("required phrases are out of order: " + phrase)
        position = found
    return text.encode("ascii")


def main():
    """Write the validated entry, then read it back byte for byte."""
    entry_bytes = validate(ENTRY)
    output_dir = os.path.dirname(OUTPUT_PATH)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(entry_bytes)
    with open(OUTPUT_PATH, "rb") as handle:
        read_back_bytes = handle.read()
    if read_back_bytes != entry_bytes:
        raise RuntimeError("read-back verification failed")
    if read_back_bytes.endswith(b"\n"):
        raise RuntimeError("output must not end with a newline")
    if len(read_back_bytes) != PINNED_LENGTH:
        raise RuntimeError("output byte count is not pinned length")
    return 0


if __name__ == "__main__":
    sys.exit(main())
