#!/usr/bin/env python3
"""One sentence that makes a stranger smile.

Writes a single warm, specific sentence to /output/entry.txt.
Deterministic, stdlib only, no network, no input data.
"""

import os
import sys

SENTENCE = (
    "The barista spelled your name wrong on the cup again, but she "
    "remembered your order, and being misnamed by someone who knows "
    "you anyway somehow feels like home."
)

MAX_CHARS = 280


def main() -> int:
    sentence = SENTENCE.strip()
    if not sentence:
        print("error: sentence is empty", file=sys.stderr)
        return 1
    if len(sentence) > MAX_CHARS:
        print(f"error: sentence is {len(sentence)} chars, over {MAX_CHARS}",
              file=sys.stderr)
        return 1
    if sentence.count(".") != 1 or not sentence.endswith("."):
        print("error: entry must be exactly one sentence", file=sys.stderr)
        return 1
    # The task forbids links and wallet addresses in the sentence.
    lowered = sentence.lower()
    if "http" in lowered or "www." in lowered or "0x" in lowered:
        print("error: entry must contain no links or wallet addresses",
              file=sys.stderr)
        return 1

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    # Clean only the contents of the output folder, never the folder itself.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isfile(path) or os.path.islink(path):
            os.remove(path)

    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(sentence + "\n")

    with open(out_path, "r", encoding="utf-8") as f:
        written = f.read()
    if written.strip() != sentence:
        print("error: verification read-back mismatch", file=sys.stderr)
        return 1
    print(f"wrote {out_path} ({len(sentence)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
