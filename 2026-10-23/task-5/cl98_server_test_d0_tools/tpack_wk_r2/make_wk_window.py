# -*- coding: utf-8 -*-
"""CL v0.98 WK: the B1 window, by the rule of the prompt (B1, first item): numpy.random.Generator(PCG64(20261103)).permutation(38063)[:8192], in that order, not sorted.
The values are positions in the 0007 single-root dataset, the same positions T7's 0-804 list uses.  Written once here and bound by SHA; the server never recomputes it, so a numpy there that draws otherwise cannot change it.
Run: python -B make_wk_window.py [--check]  (--check only compares the file with the rule and writes nothing)"""
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
NAME = 'wk_window_indices.json'
SEED, POPULATION, WINDOW = 20261103, 38063, 8192


def window_bytes():
    import numpy
    values = [int(x) for x in numpy.random.Generator(numpy.random.PCG64(SEED)).permutation(POPULATION)[:WINDOW]]
    return (json.dumps(values, ensure_ascii=False, sort_keys=True, indent=1) + '\n').encode('utf-8'), numpy.__version__


def main(argv):
    data, version = window_bytes()
    values = json.loads(data)
    assert len(values) == WINDOW and len(set(values)) == WINDOW and all(0 <= v < POPULATION for v in values) and values != sorted(values)
    path = HERE / NAME
    if '--check' in argv:
        same = path.is_file() and path.read_bytes() == data
        print(json.dumps({'file': NAME, 'equal_to_rule': same, 'numpy': version, 'sha256': hashlib.sha256(data).hexdigest()}))
        return 0 if same else 1
    if path.exists():
        raise SystemExit('%s exists; it is bound and never rewritten' % path)
    path.write_bytes(data)
    print(json.dumps({'file': NAME, 'numpy': version, 'sha256': hashlib.sha256(data).hexdigest(), 'first': values[:5], 'samples': len(values)}))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
