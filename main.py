"""Write one oversleeping excuse to the output directory."""

import os
from pathlib import Path

EXCUSE = (
    "My five alarms unionized overnight and voted themselves "
    "the morning off \u2014 I was outvoted 5\u20130."
)


def target_dir() -> Path:
    """Pick the harness output folder, honouring its env overrides."""
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        chosen = os.environ.get(name)
        if chosen:
            return Path(chosen)
    return Path("/output")


def check_excuse(text: str) -> None:
    """Hold the line to the gate: one line, 1 to 120 characters."""
    if not 1 <= len(text) <= 120:
        raise ValueError("excuse must be 1 to 120 characters")
    if "\n" in text or not text.strip():
        raise ValueError("excuse must be a single non-empty line")


def main() -> None:
    check_excuse(EXCUSE)
    folder = target_dir()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(EXCUSE, encoding="utf-8")
    print(EXCUSE)


if __name__ == "__main__":
    main()
