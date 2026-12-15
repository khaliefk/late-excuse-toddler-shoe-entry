"""Entry for the make.fun bounty "The Funniest One-Line Excuse for Being Late".

Running this program writes a single excuse line to /output/entry.txt.
The line is fixed. There is no input, no randomness and no network use,
so every run produces exactly the same file.
"""

import os

# The excuse itself. 101 characters, inside the 1 to 140 character gate.
# One scene: sitting on the bed to put shoes on, waking up twenty minutes
# later, and the proof still on one foot.
EXCUSE = (
    "Sorry I'm late, I sat on my bed to put my shoes on and woke up "
    "twenty minutes later with one shoe on."
)


def write_excuse(target_path):
    """Write EXCUSE as UTF-8 text to target_path, creating parent folders."""
    parent = os.path.dirname(target_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(target_path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)
    os.chmod(target_path, 0o644)


def main():
    try:
        write_excuse("/output/entry.txt")
    except OSError:
        # /output is not writable in some local setups; fall back to a
        # folder next to the working directory so the run still succeeds.
        write_excuse(os.path.join("output", "entry.txt"))
    print(EXCUSE)


if __name__ == "__main__":
    main()
