"""The 3 A.M. mosquito speaks.

A single line, printed on run; set MAKEFUN_OUTPUT_DIR and the line
is also written to entry.txt inside that directory.
"""

from pathlib import Path
import os

ENTRY = "You turned off the lights, so I assumed the buffet was finally open."


def deliver(line=ENTRY):
    print(line)
    # When an output folder is provided, entry.txt lands inside it.
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    if raw.strip():
        destination = Path(raw) / "entry.txt"
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(f"{line}\n", encoding="utf-8")


if __name__ == "__main__":
    deliver()
