"""Acceptance of the private aggregate. Supersedes check_statistics30.py (kept). For all three seeds: every name
of the whole table (TABLE_NAMES31.txt), the 19 shared fields each with its six quantities, no value beside a count
of four or fewer; and beside the tables what the joint step returned. Prints names and counts, never a value.
Usage: check_statistics31.py MTR_F_STATISTICS_PRIVATE.json
Exit 0: complete. 1: a seed, a field or a quantity is absent. 2: present, but some cell has four or fewer windows
and holds its count only (named below, for a decision; it is not counted as complete)."""
import json
import sys
from pathlib import Path

import fields31

NAMES = tuple((Path(__file__).resolve().parent / 'TABLE_NAMES31.txt').read_text('utf-8').split())


def verdict(path):
    path = Path(path)
    if not path.is_file():
        return 1, [('every seed', 'the file is not there')], []
    try:
        absent, held = fields31.missing(json.loads(path.read_bytes()), NAMES)
    except Exception as e:
        return 1, [('every seed', 'not readable: ' + type(e).__name__)], []
    return 1 if absent else 2 if held else 0, absent, held


if __name__ == '__main__':
    code, absent, held = verdict(sys.argv[1])
    print('expected: %d seeds x %d names, %d of them with %d quantities' % (
        len(fields31.SEEDS), len(NAMES), len(fields31.KEYS), len(fields31.QUANTITIES)))
    for title, rows in (('absent', absent), ('count only', held)):
        print(title, len(rows))
        for r in rows[:60]:
            print('   ', *r)
    print('RESULT:', ('COMPLETE', 'NOT ACCEPTED', 'PRESENT WITH SMALL CELLS')[code])
    sys.exit(code)
