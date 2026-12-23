#!/usr/bin/env python3
"""Write the one-line pitch tagline to entry.txt in the output directory.

The tagline is fixed and deterministic: no network, no randomness,
standard library only.
"""

import os

TAGLINE = "Less pitch, more prize: I build code that wins make.fun bounties."


def main() -> None:
    # Contest rules: 1-140 characters total, not only whitespace.
    # The tagline is 65 characters with no trailing newline, so the
    # file content is exactly the line itself.
    assert 1 <= len(TAGLINE) <= 140
    assert TAGLINE.strip() == TAGLINE and TAGLINE.strip()

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TAGLINE)


if __name__ == "__main__":
    main()
