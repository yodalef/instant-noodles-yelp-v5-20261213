"""Emit a single late-night review spoken by the packet itself."""

import os
from pathlib import Path

CEILING = 199  # the packet gets one line, so every character has to earn its broth

review = (
    "\u2605\u2605\u2606\u2606\u2606 At 2:07 he lit a $34 candle named Abundance, "
    "checked his overdraft, and ate me from the saucepan. "
    "Two stars: I was the only thing in the kitchen not pretending to be an investment."
)


def main() -> None:
    if not 1 <= len(review) <= CEILING:
        raise ValueError(f"review length {len(review)} is outside 1..{CEILING}")
    destination = Path(os.environ.get("OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(review, encoding="utf-8")
    print(len(review))


if __name__ == "__main__":
    main()
