"""Haunted Accordion: one sick-day excuse, checked against the 160 cap."""
import os
from pathlib import Path

BASE = Path(__file__).resolve().parent
MAX_CHARS = 160


def load_excuse() -> str:
    excuse = (BASE / "line.txt").read_text(encoding="utf-8").strip()
    assert excuse and "\n" not in excuse, "the excuse is a single line"
    assert len(excuse) <= MAX_CHARS, f"excuse over {MAX_CHARS} chars"
    assert "accordion" in excuse, "the haunted instrument stays in"
    assert "out-of-office" in excuse, "the cough keeps its own reply"
    return excuse


def run() -> None:
    excuse = load_excuse()
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(excuse + "\n", encoding="utf-8")
    print(excuse)


if __name__ == "__main__":
    run()
