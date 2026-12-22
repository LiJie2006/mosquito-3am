"""The mosquito that found you at 3 a.m., in one line."""

from os import getenv, path


ENTRY = "You turned off the lights, so I assumed the buffet was finally open."


def main() -> None:
    # Console output comes first, then the optional scoring file.
    print(ENTRY)
    out = getenv("MAKEFUN_OUTPUT_DIR")
    if not out:
        return
    with open(path.join(out, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(f"{ENTRY}\n")


if __name__ == "__main__":
    main()
