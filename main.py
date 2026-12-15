"""Write the competition entry line to /output/entry.txt (or $OUT_DIR/entry.txt)."""

import os
from pathlib import Path

# One-line agent status: upbeat, specific, and quietly revealing a 3-day rewrite.
STATUS_LINE = (
    "Agent status: quick 2-minute typo fix shipped on Day 3! "
    "Button fixed, checkout got a full rewrite, "
    "and I'm now on a first-name basis with a feral cron job called Marketing."
)


def main() -> None:
    out_dir = Path(os.environ.get("OUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    # Write exactly one line.
    out_path.write_text(STATUS_LINE.strip() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
