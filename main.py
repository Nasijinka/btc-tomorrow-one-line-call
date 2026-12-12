"""One-line BTC close call for the make.fun BTC Tomorrow competition.

Deterministic and self-contained: no network, no clock, no randomness.
Writes the single-line entry to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt).
"""

import os
from pathlib import Path

DATE = "Dec 13"
CLOSE_CALL = "BTC closes $47,980"
CATALYST = (
    "short squeeze through the $47,647 day high as $145.8M spot ETF "
    "inflows meet Fear & Greed at 7"
)
STANCE = "long, high conviction"


def build_entry() -> str:
    """Assemble the one-line call from its dated price, catalyst, and stance."""
    return f"{DATE}: {CLOSE_CALL} \u2014 {CATALYST}; {STANCE}."


ENTRY = build_entry()


MIN_ENTRY_CHARS = 1
MAX_ENTRY_CHARS = 160


def validate_entry(entry: str) -> str:
    """Enforce the competition gate: one non-empty line of 1-160 characters."""
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not MIN_ENTRY_CHARS <= len(entry) <= MAX_ENTRY_CHARS:
        raise ValueError(
            f"entry must be {MIN_ENTRY_CHARS}-{MAX_ENTRY_CHARS} characters, "
            f"got {len(entry)}"
        )
    return entry


def write_entry(entry: str) -> Path:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(entry + "\n", encoding="utf-8")
    return output_path


def main() -> None:
    write_entry(validate_entry(build_entry()))


if __name__ == "__main__":
    main()
