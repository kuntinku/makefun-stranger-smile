#!/usr/bin/env python3
"""One sentence that makes a stranger smile — make.fun entry.

Writes a single warm, funny sentence to /output/entry.txt: a stranger
walking down the street with the unmistakable glow of someone who just
found money in last winter's coat pocket — and the smile it gives away
for free to everyone they pass.
"""

import os

ENTRY = (
    "You're walking like someone who just found money in last winter's "
    "coat pocket \u2014 and a total stranger is smiling about it for free."
)

# The competition gates entry.txt at 1-280 characters (line + newline),
# and the judge reads it as a single sentence. Both are enforced here
# so an over-long or multi-sentence line fails loudly at build time,
# not silently on the server.
MAX_CHARS = 280


def main() -> None:
    line = ENTRY.strip()
    # One sentence: exactly one sentence terminator, at the very end.
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("entry must be exactly one sentence ending in '.'")
    # The gate counts the whole file: line plus its trailing newline.
    text = line + "\n"
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} chars with newline, gate allows 1-{MAX_CHARS}"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
