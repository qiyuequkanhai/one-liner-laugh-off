#!/usr/bin/env python3
"""One-Liner Laugh-Off entry.

Writes one clean one-line joke to /output/entry.txt (or to the directory
named by MAKEFUN_OUTPUT_DIR when the harness sets it).

The joke: an original one-liner built on a single misdirection. The setup
promises a romantic "tall, dark stranger" from a horoscope; the punch
reveals the stranger is the speaker's own shadow, and the punch word --
"shadow" -- lands last. Clean enough for a family dinner, tight, and it
reads aloud in one breath.

Pure standard library, no network, no randomness, no timestamps:
the same run always writes the same bytes.
"""

import os

JOKE = (
    "My horoscope promised a tall, dark stranger, "
    "so I have started crossing the street to avoid my own shadow."
)


def main() -> None:
    text = JOKE.strip()
    assert 1 <= len(text) <= 140, f"joke is {len(text)} chars, must be 1-140"
    assert text.strip(), "joke must not be only whitespace"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)

    # The harness reads /output/entry.txt; if MAKEFUN_OUTPUT_DIR points
    # elsewhere, make sure the canonical path has it too.
    if os.path.abspath(out_dir) != "/output":
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
            f.write(text)


if __name__ == "__main__":
    main()
