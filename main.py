"""Write one short excuse for being late to /output/entry.txt."""

import os
import stat

LINE = (
    "Sorry I'm late, I sat on my bed to put my shoes on and woke up "
    "twenty minutes later with one shoe on."
)


def write_entry(path: str) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


def main() -> None:
    try:
        write_entry("/output/entry.txt")
    except OSError:
        write_entry(os.path.join("output", "entry.txt"))
    print(LINE)


if __name__ == "__main__":
    main()
