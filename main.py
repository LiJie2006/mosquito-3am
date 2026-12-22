"""3 a.m., lights out, and one very optimistic mosquito.

Short entry, short program: print the line, save the line, done.
"""

import os

ENTRY = "You turned off the lights, so I assumed the buffet was finally open."


def main():
    # Print first; the optional file copy follows after.
    print(ENTRY)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir is None:
        return
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
        f.write("\n")


if __name__ == "__main__":
    main()
