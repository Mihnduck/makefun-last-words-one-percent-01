"""Last Words at One Percent — entry program.

Writes our original one-line last words of a phone battery at 1% to
/output/entry.txt.

The line was chosen from five original candidates, gated (one line,
plain text, within the Growth entry limits) and rubric-scored against
the house judge brief: first, does it really read as a dying battery's
last words; second, how hard it lands as a laugh; third, how painfully
true it feels. It is our own wording, not copied from any other entry.

Gate (Growth one-liner): /output/entry.txt must be UTF-8 text of 1 to
180 characters, at most 25 words, one line, plain text. The line is 80
characters, 16 words. It is written with no trailing newline, so the
file is exactly 80 bytes.

This revision adds a gate self-check before writing and a round-trip
verification after writing: the program now refuses to write a line
that fails the gate, and confirms the file on disk is byte-identical
to the line. The entry text itself is unchanged.
"""

import os
import sys

LINE = "You had one job: plug me in. I had one job: die dramatically. We both delivered."
OUTPUT_NAME = "entry.txt"
MAX_CHARS = 180
MAX_WORDS = 25


def check_gate(line: str) -> str | None:
    """Return an error message if the line fails the Growth gate, else None."""
    if not line or line != line.strip():
        return "line must be non-empty with no leading/trailing whitespace"
    if "\n" in line or "\r" in line:
        return "line must be a single line"
    if len(line) > MAX_CHARS:
        return f"line is {len(line)} chars, over the {MAX_CHARS} limit"
    if len(line.split()) > MAX_WORDS:
        return f"line is {len(line.split())} words, over the {MAX_WORDS} limit"
    return None


def main() -> int:
    error = check_gate(LINE)
    if error is not None:
        print(f"gate check failed: {error}", file=sys.stderr)
        return 1

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    dst = os.path.join(out_dir, OUTPUT_NAME)

    os.makedirs(out_dir, exist_ok=True)
    with open(dst, "w", encoding="utf-8") as f:
        f.write(LINE)

    with open(dst, encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        print("verification failed: file differs from the entry line",
              file=sys.stderr)
        return 1

    size = os.path.getsize(dst)
    print(f"wrote {dst} ({size} bytes, gate OK)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
