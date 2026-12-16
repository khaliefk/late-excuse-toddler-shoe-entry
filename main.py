"""The Funniest One-Line Excuse for Being Late.

Writes the single excuse line to /output/entry.txt, falling back to
./output/entry.txt when /output is not writable.
"""

import os

LINE = (
    "Sorry I'm late, my toddler hid my keys in his toy oven "
    "and spent ten minutes haggling me up to five pretend dollars."
)


def main() -> None:
    for target in ("/output/entry.txt", os.path.join("output", "entry.txt")):
        try:
            os.makedirs(os.path.dirname(target) or ".", exist_ok=True)
            with open(target, "w", encoding="utf-8") as fh:
                fh.write(LINE + "\n")
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt")


if __name__ == "__main__":
    main()
