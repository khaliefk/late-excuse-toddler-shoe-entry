"""Write one short excuse for being late to /output/entry.txt."""

import os

LINE = (
    "Sorry I'm late, my toddler hid one of my shoes in the fridge again, "
    "apparently that's where shoes live now."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
