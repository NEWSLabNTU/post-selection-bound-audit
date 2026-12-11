"""CL999A field comparison, version 02 (new file; compare_packages.py is kept and its output stands).

Why a second version: compare_packages.py follows only arrays that the metadata references and prints no leaf count,
so an extra or missing unreferenced array, or a renamed array, would not be reported. This version keeps the same
EXPECTED table and verdict (imported unchanged from compare_packages.py) and adds, per file:
  - the full set of array names in each npz must be equal, and every array (referenced or not) is compared by
    dtype, shape and bytes;
  - counts of metadata leaves compared, array references followed, arrays compared and array elements compared,
    on each side, so the coverage can be reconciled with the files.
usage: python -I -B compare_packages_02.py OLD_PRIVATE NEW_PRIVATE   (prints only; writes nothing)
"""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import compare_packages as base  # noqa: E402  (same directory, staged by digest)


def leaves(value, counts):
    if isinstance(value, dict) and set(value) == {'array'}:
        counts['array_refs'] += 1
    elif isinstance(value, dict):
        for v in value.values():
            leaves(v, counts)
    elif isinstance(value, list):
        for v in value:
            leaves(v, counts)
    else:
        counts['scalar_leaves'] += 1


def compare_npz(old, new):
    with np.load(old, allow_pickle=False) as a, np.load(new, allow_pickle=False) as b:
        names_a, names_b = set(a.files), set(b.files)
        diffs = []
        if names_a != names_b:
            diffs.append({'kind': 'array_names', 'only_old': sorted(names_a - names_b), 'only_new': sorted(names_b - names_a)})
        elements = 0
        for name in sorted(names_a & names_b):
            x, y = a[name], b[name]
            elements += int(x.size)
            if x.dtype != y.dtype or x.shape != y.shape or x.tobytes() != y.tobytes():
                diffs.append({'kind': 'array', 'name': name, 'dtype': [str(x.dtype), str(y.dtype)],
                              'shape': [list(x.shape), list(y.shape)]})
        return diffs, {'arrays_old': len(names_a), 'arrays_new': len(names_b),
                       'arrays_compared': len(names_a & names_b), 'elements_compared': elements}


def main(old_root, new_root):
    sys.stdout.reconfigure(errors='backslashreplace')
    old_root, new_root = Path(old_root), Path(new_root)
    files = ['common.npz', *(f'system_{s}.npz' for s in base.SYSTEMS), *(f'displacement/{s}.json' for s in base.SYSTEMS),
             'displacement/sha256.json', 'package.json']
    unexpected_total = 0
    for rel in files:
        diffs = base.compare_file(old_root, new_root, rel)
        unexpected = base.verdict(rel, diffs)
        row = {'file': rel, 'metadata_differences': len(diffs), 'unexpected': len(unexpected),
               'unexpected_paths': [list(d['path']) for d in unexpected]}
        if rel.endswith('.npz'):
            ma, _ = base.load_npz(old_root / rel)
            mb, _ = base.load_npz(new_root / rel)
            ca, cb = {'scalar_leaves': 0, 'array_refs': 0}, {'scalar_leaves': 0, 'array_refs': 0}
            leaves(ma, ca)
            leaves(mb, cb)
            array_diffs, coverage = compare_npz(old_root / rel, new_root / rel)
            # 'metadata' is a byte array holding the JSON; it differs exactly when the metadata differs.
            array_unexpected = [d for d in array_diffs
                                if not (d['kind'] == 'array' and d['name'] == 'metadata' and diffs)]
            unexpected_total += len(array_unexpected)
            row.update({'leaves_old': ca, 'leaves_new': cb, **coverage, 'array_differences': array_diffs,
                        'array_unexpected': len(array_unexpected)})
        else:
            ma = json.loads((old_root / rel).read_bytes())
            mb = json.loads((new_root / rel).read_bytes())
            ca, cb = {'scalar_leaves': 0, 'array_refs': 0}, {'scalar_leaves': 0, 'array_refs': 0}
            leaves(ma, ca)
            leaves(mb, cb)
            row.update({'leaves_old': ca, 'leaves_new': cb})
        unexpected_total += len(unexpected)
        print(json.dumps(row, ensure_ascii=False, default=str))
    print('COMPARE02', 'PASS' if unexpected_total == 0 else f'FAIL unexpected={unexpected_total}')
    return 0 if unexpected_total == 0 else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1], sys.argv[2]))
