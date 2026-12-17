"""The Pillow's Alibi: One Funny Line.

Writes one funny line (<=160 characters) spoken by a pillow defending
itself for making its owner late, to entry.txt in the output directory.
"""

import os

LINE = (
    "Your Honor, I've absorbed eight hours of your drool without a raise "
    "\u2014 one late morning is just my union-mandated break."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
