"""Entry for the make.fun bounty 'One Line to Your Boss You'd Never Send'.

Writes the exact entry line (124 characters, cap is 200) to
/output/entry.txt with no trailing newline, then reads it back and
verifies it byte for byte, including the length cap.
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
    assert not written.endswith("\n"), "entry must not end with a newline"
    assert len(written) <= 200, "entry exceeds the 200-character cap"
    return written


if __name__ == "__main__":
    result = write_entry()
    print("wrote %d characters to %s" % (len(result), OUTPUT_PATH))
