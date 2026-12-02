#!/usr/bin/env python3
"""Write the funniest one-line excuse for replying 'k' to a
three-paragraph message to entry.txt.

The excuse is a fixed, hand-written line. The program is fully
deterministic: two runs on the same data produce byte-identical output.
"""

import os

EXCUSE = (
    "I read all three paragraphs twice, drafted a reply so beautiful "
    "it made me tear up, then my phone died at 1% and its final "
    "words were 'k'."
)


def main() -> None:
    # The gate requires 1 to 280 characters, not only whitespace.
    if not (1 <= len(EXCUSE) <= 280) or not EXCUSE.strip():
        raise SystemExit("excuse fails the 1-280 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
