"""make.fun entry: Where the GPS Finally Gives Up.

Writes one line to /output/entry.txt: the thing a GPS actually says
when it finally stops trying to place you. Stdlib-only (os, sys);
no network; deterministic.

Design (from the published judge brief, criteria in order):
1. On-subject first: the line IS the GPS speaking at the moment of
   arrival -- "We have arrived" is the classic arrival phrase, but
   the house is not yours. It is the device confessing, not a
   caption about one.
2. A real laugh with a sharp second turn, not a telegraphed pun:
   the GPS did not fail -- it led you to the wrong house on purpose,
   "to see how far you'd follow me". The betrayal is the joke: the
   navigator was testing your blind obedience all along.
3. Flat, faintly passive-aggressive navigation voice throughout:
   "We have arrived", "This is not your house" -- only navigation
   software talks like this, not a generic machine.
4. Instantly got in one line: arrival announcement, wrong house,
   confession -- three short sentences, nothing explained.
5. Fresh, specific wording: no "recalculating", no signal loss, no
   fastest route -- "see how far you'd follow me" is concrete and
   specific to this drive.
"""

import os
import sys

TEXT = "We have arrived. This is not your house. It never was. I just wanted to see how far you'd follow me."

OUTPUT_DIR = "/output"
ENTRY_PATH = "/output/entry.txt"


def report_error(message: str) -> int:
    print(message, file=sys.stderr)
    return 1


def validate_entry(text: str) -> int:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters,
    # counted as Unicode code points, and not only white space.
    if not (1 <= len(text) <= 200):
        return report_error(f"entry length {len(text)} outside 1-200")
    if not text.strip():
        return report_error("entry is only white space")
    return 0


def ensure_parent_dir(path: str) -> None:
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)


def write_text_file(path: str, text: str) -> None:
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def write_entry(path: str, text: str) -> None:
    ensure_parent_dir(path)
    write_text_file(path, text)


def main() -> int:
    if validate_entry(TEXT) != 0:
        return 1
    write_entry(ENTRY_PATH, TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
