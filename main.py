"""The Funniest One-Line Note You'd Stick on a Bathroom Mirror — one text to /output/entry.txt. Deterministic."""

import os
from pathlib import Path

LINE = "Morning, gorgeous — toothpaste on your chin, and the windowsill plant, dead 11 days, still looks more hydrated than you: water before coffee, you dramatic houseplant."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
