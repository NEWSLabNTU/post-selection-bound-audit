"""Allocate the next CL number from directory names. --next only prints the number."""
import argparse
import os
from pathlib import Path
import re
import sys

NUMBER = re.compile(r"^cl(\d+)(?=[^\d]|$)", re.I)
FORBID = re.compile(r"truth|真值|sealed|封存|confirmation|judgement|^cl\d+s_|_s$", re.I)

def numbers(root):
    with os.scandir(root) as entries:
        return {int(m[1]) for entry in entries if (m := NUMBER.match(entry.name))
                and entry.is_dir(follow_symlinks=False)}

def main():
    parser = argparse.ArgumentParser(__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent)
    parser.add_argument("--next", action="store_true")
    parser.add_argument("--number", type=int, help="require the proposed number still to be next")
    parser.add_argument("suffix", nargs="?")
    a = parser.parse_args()
    if a.next and not a.suffix:
        print(max(numbers(a.root), default=0) + 1)
        return
    if a.next or not a.suffix or not re.fullmatch(r"[\w-]+", a.suffix) or FORBID.search(a.suffix):
        sys.exit("P8: invalid or protected folder name")
    lock = a.root / ".new_folder.lock"
    try:
        guard = lock.open("x")
    except FileExistsError:
        sys.exit("P8: allocation in progress")
    try:
        with guard:
            occupied = numbers(a.root)
            number = max(occupied, default=0) + 1
            if a.number is not None and a.number != number:
                sys.exit("P8: proposed number is occupied or no longer next")
            name = f"cl{number}_{a.suffix}"
            if FORBID.search(name):
                sys.exit("P8: protected folder name")
            (a.root / name).mkdir()
            print(number)
    finally:
        lock.unlink()
if __name__ == "__main__":
    main()
