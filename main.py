#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Wi-Fi.

Writes a single original one-line roast of my own Wi-Fi network to
entry.txt in the output directory (MAKEFUN_OUTPUT_DIR, or /output).

Gate: the file must be UTF-8 text of 1 to 180 characters, not only
whitespace, and a single line.
"""

import os
import sys

ENTRY = "My Wi-Fi has five bars and the backbone of a jellyfish \u2014 full signal, zero courage, and it faints the moment I join a video call."

MAX_CHARS = 180


def main() -> int:
    text = ENTRY.strip()
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(
            f"entry is {len(text)} chars, must be 1-{MAX_CHARS}"
        )
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    # Only chmod the file we created, never the output directory itself.
    os.chmod(path, 0o644)
    # Post-write guard: re-read the file and re-check the gate, so a
    # bad write can never slip through silently.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != text or not 1 <= len(written) <= MAX_CHARS:
        raise SystemExit("written entry failed the 1-180 char gate")
    print(f"wrote {len(text)} chars ({len(text.encode('utf-8'))} bytes) to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
