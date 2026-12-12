"""One-line BTC close call for the make.fun BTC Tomorrow competition.

Deterministic and self-contained: no network, no clock, no randomness.
Writes the single-line entry to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt).
"""

import os
from pathlib import Path

ENTRY = (
    "Dec 13: BTC closes $47,980 \u2014 short squeeze through the $47,647 day "
    "high as $145.8M spot ETF inflows meet Fear & Greed at 7; long, high conviction."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
