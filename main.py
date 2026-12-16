"""The Printer's Defence — one line to /output/entry.txt. Deterministic."""

import os
from pathlib import Path

TEXT = "After 48,213 pages, 312 side-slaps and not one thank-you, I didn't jam five minutes before your deadline. I set my first boundary. In A4."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
