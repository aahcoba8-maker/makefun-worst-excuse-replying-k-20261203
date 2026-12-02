"""The worst excuse for replying 'k' to a three-paragraph message.

Writes one funny one-line excuse to /output/entry.txt for the make.fun
bounty "The Worst Excuse for Replying k to a Three-Paragraph Message".

The line: a reader collapses paragraph by paragraph — standing, sitting,
flat on the floor — and the single letter k is all that is left of them.
"""

import os

LINE = (
    "Paragraph one had me standing, paragraph two had me sitting, "
    "and by paragraph three I was flat on the floor — "
    "'k' is the sound my soul makes now."
)


def main() -> None:
    # The gate allows 1–280 characters; fail loudly instead of shipping
    # an entry the scorer would refuse.
    if not 1 <= len(LINE) <= 280 or not LINE.strip():
        raise ValueError("entry line must be 1-280 non-blank characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.dirname(
        os.path.abspath(__file__)
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
