"""One-line review of being human, capped at 25 words.

Structure: one quantified obligation counted to its embarrassing outcome,
then a third-party system reclassifying the loss as a feature, closed by
the mandatory star rating. No complaint list, no free-trial motif.
"""

import os
from pathlib import Path

COUNTED_LOSS = "I have 1,284 photos of sunsets, none of my grandfather laughing, "
SYSTEM_VERDICT = "and my phone proudly calls that storage optimization. ★★☆☆☆"
ENTRY = COUNTED_LOSS + SYSTEM_VERDICT


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        Path(output_dir).mkdir(parents=True, exist_ok=True)
        (Path(output_dir) / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
