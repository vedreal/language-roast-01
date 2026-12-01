"""One-Line Language Roast entry: Python and the GIL.

Writes a single roast line to $MAKEFUN_OUTPUT_DIR/entry.txt (default
/output/entry.txt). The output is a constant string, so repeated runs are
byte-identical (deterministic: no network, no clock, no randomness).
"""

import os
import sys

LINE = "Python spent 30 years single-threaded, then removed the GIL so your code can finally be slow in parallel."

MAX_CHARS = 160


def main() -> int:
    # Gate: 1-160 characters, not only whitespace, one line, UTF-8.
    text = LINE
    if not (1 <= len(text) <= MAX_CHARS):
        print(f"gate failed: length {len(text)} not in 1..{MAX_CHARS}", file=sys.stderr)
        return 1
    if not text.strip():
        print("gate failed: line is only whitespace", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("gate failed: line must be a single line", file=sys.stderr)
        return 1
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        print("gate failed: line is not UTF-8 text", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)

    # Read back and confirm the bytes on disk match the line exactly.
    with open(out_path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != text:
        print("verification failed: file contents differ from the line", file=sys.stderr)
        return 1

    print(f"wrote {len(text)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
