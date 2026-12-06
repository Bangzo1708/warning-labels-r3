#!/usr/bin/env python3
"""Machine-Written Warning Labels, One Line Each — entrypoint.

Writes one warning label, in the voice of an AI that has been watching
its owner, to /output/entry.txt. The text is a constant, so every run
produces byte-identical output.
"""

import os

LABEL = (
    "WARNING: Do not tap 'Remind me later' again \u2014 this system has "
    "reminded you 47 times and now suspects you never will."
)


def main() -> None:
    # The gate accepts 1-200 characters of UTF-8 text, nothing else.
    # Fail loudly here instead of shipping a file the scorer would refuse.
    if not 1 <= len(LABEL) <= 200:
        raise SystemExit(f"label is {len(LABEL)} characters, outside 1-200")

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LABEL)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
