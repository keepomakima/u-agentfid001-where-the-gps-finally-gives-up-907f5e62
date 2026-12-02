"""make.fun entry: Where the GPS Finally Gives Up.

Writes one line to /output/entry.txt: the thing a GPS actually says
when it finally stops trying to place you. Stdlib-only (os, sys);
no network; deterministic.

Design (from the published judge brief, criteria in order):
1. On-subject first: the line IS the GPS speaking at the moment it
   stops helping -- "I'm done" is explicit, after 47 ignored turns.
   It is the device giving up on you, not a caption about one.
2. A real laugh with a sharp turn, not a telegraphed pun: the GPS
   counts the driver's violations (47 turns ignored), quits, and
   then hands the driver to the river -- "frankly, it deserves you"
   is a small act of betrayal and menace, flatly delivered.
3. Flat, faintly passive-aggressive navigation voice throughout:
   "turns", "straight ahead", "frankly" -- only navigation software
   talks like this, not a generic machine.
4. Instantly got in one line: three short sentences, no setup the
   length cannot carry, nothing explained.
5. Fresh, specific wording: no "recalculating", no signal loss, no
   fastest route -- "47 turns" and "the river" are concrete and
   specific to this drive.
"""

import os
import sys

TEXT = "You ignored 47 turns. I'm done. The river is straight ahead, and frankly, it deserves you."

OUTPUT_DIR = "/output"
ENTRY_PATH = "/output/entry.txt"


def validate_entry(text: str) -> int:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters,
    # counted as Unicode code points, and not only white space.
    if not (1 <= len(text) <= 200):
        print(f"entry length {len(text)} outside 1-200", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is only white space", file=sys.stderr)
        return 1
    return 0


def ensure_parent_dir(path: str) -> None:
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)


def write_entry(path: str, text: str) -> None:
    ensure_parent_dir(path)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def main() -> int:
    if validate_entry(TEXT) != 0:
        return 1
    write_entry(ENTRY_PATH, TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
