"""One-line entry for the make.fun bounty: The Mosquito That Found You at 3 A.M.: One Line."""

import os
from pathlib import Path

ENTRY = (
    "You turned off the lights, so I assumed the buffet was finally open."
)


def save_copy(output_dir: str) -> None:
    folder = Path(output_dir)
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


def main() -> None:
    # Print the entry, and also save it when an output directory is provided.
    print(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        save_copy(output_dir)


if __name__ == "__main__":
    main()
