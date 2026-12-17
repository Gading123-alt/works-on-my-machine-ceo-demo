"""Entry for Works on My Machine: The Funniest One-Line AI Excuse."""

from pathlib import Path
import os

PARTS = [
    "Works on my machine — Priya got the build with PAYMENTS_MOCK=1,",
    "so her demo charged the CEO $0.00,",
    "and he applauded our new free pricing.",
]


def build_line() -> str:
    line = " ".join(PARTS)
    assert 1 <= len(line) <= 280
    return line


def write_entry() -> Path:
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.txt"
    target.write_text(build_line(), encoding="utf-8")
    return target


if __name__ == "__main__":
    written = write_entry()
    assert written.read_text(encoding="utf-8") == build_line()
