"""Write the 3026 museum placard to the output directory.

Reads entry.txt next to this script, validates the house gate
(UTF-8, 1-280 characters, single line, not only whitespace), and
writes it byte-identical to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). Stdlib only.
"""

import os
import sys

MAX_CHARS = 280


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.txt")
    with open(src, "rb") as f:
        raw = f.read()
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError:
        print("entry.txt is not valid UTF-8", file=sys.stderr)
        return 1
    if not (1 <= len(text) <= MAX_CHARS):
        print(f"entry.txt must be 1-{MAX_CHARS} characters, got {len(text)}",
              file=sys.stderr)
        return 1
    if text.strip() == "":
        print("entry.txt must not be only whitespace", file=sys.stderr)
        return 1
    if text != text.strip():
        print("entry.txt must not have leading or trailing whitespace", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry.txt must be a single line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "wb") as f:
        f.write(raw)
    return 0


if __name__ == "__main__":
    sys.exit(main())
