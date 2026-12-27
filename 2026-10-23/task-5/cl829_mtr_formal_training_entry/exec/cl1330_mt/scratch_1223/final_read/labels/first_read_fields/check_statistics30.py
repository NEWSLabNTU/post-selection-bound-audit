"""Acceptance of the private aggregate: are the 19 shared fields there for all three seeds, each with its six
quantities? Prints names and counts, never a value. Usage: check_statistics30.py MTR_F_STATISTICS_PRIVATE.json
Exit 0: complete. 1: a seed, a field or a quantity is absent. 2: present, but some cell has four or fewer windows
and holds its count only (named below, for a decision; it is not counted as complete)."""
import json
import sys
from pathlib import Path

import fields30


def verdict(path):
    path = Path(path)
    if not path.is_file():
        return 1, [('every seed', 'the file is not there')], []
    try:
        absent, held = fields30.missing(json.loads(path.read_bytes()))
    except Exception as e:
        return 1, [('every seed', 'not readable: ' + type(e).__name__)], []
    return 1 if absent else 2 if held else 0, absent, held


if __name__ == '__main__':
    code, absent, held = verdict(sys.argv[1])
    print('fields expected: %d seeds x %d fields x %d quantities' % (
        len(fields30.SEEDS), len(fields30.KEYS), len(fields30.QUANTITIES)))
    for title, rows in (('absent', absent), ('count only', held)):
        print(title, len(rows))
        for r in rows[:60]:
            print('   ', *r)
    print('RESULT:', ('COMPLETE', 'NOT ACCEPTED', 'PRESENT WITH SMALL CELLS')[code])
    sys.exit(code)
