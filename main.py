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
"""

import os

LINE = "You had one job: plug me in. I had one job: die dramatically. We both delivered."
OUTPUT_NAME = "entry.txt"


def main() -> int:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    dst = os.path.join(out_dir, OUTPUT_NAME)

    os.makedirs(out_dir, exist_ok=True)
    with open(dst, "w", encoding="utf-8") as f:
        f.write(LINE)

    size = os.path.getsize(dst)
    print(f"wrote {dst} ({size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
