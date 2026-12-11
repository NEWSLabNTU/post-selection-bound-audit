"""CL999A: field-by-field comparison of the CL965 rehearsal package and the apply_heldout.py package (read-only).

usage: python -I -B compare_packages.py OLD_PRIVATE NEW_PRIVATE
Prints one JSON line per compared file (differing field paths, with short values only for short strings and
scalars, never array contents), the expected-difference verdict and a mutation self-test. Exit 0 only when every
difference is on the expected list and the self-test detects its planted change.
"""
import copy
import json
import sys
from pathlib import Path

import numpy as np

SYSTEMS = ('20261006', '20261007', '20261008')
# Differences that follow from the driver's design, each with its source (see REPORT_CL999A).
EXPECTED = {
    'common.npz': {('codes',): 'code table is the driver-staged module set, not the CL965 code list',
                   ('eligibility',): 'eligibility now comes from the protected safe keys and receipt'},
    **{f'displacement/{s}.json': {('code_digests',): 'same code table passed to prelabel.seal_prelabel'} for s in SYSTEMS},
    'displacement/sha256.json': {(): 'digests of the three JSON files, which carry the code table'},
    'package.json': {('artifacts',): 'npz files embed zip timestamps and the code table',
                     ('staged_utc',): 'staging time'},
}
NOT_COMPARED = {'verification.json': 'CL965 acceptance evidence; the driver writes driver_evidence.json instead',
                'one_recording_per_day/': 'synthetic arm of the CL965 entry, not part of the held-out driver',
                'read.trace': 'syscall trace of each run'}


def short(value):
    if isinstance(value, (bool, int, float)) or value is None:
        return value
    if isinstance(value, str) and len(value) <= 80:
        return value
    return f'<{type(value).__name__}>'


def walk(a, b, arrays_a, arrays_b, path, out):
    if isinstance(a, dict) and set(a) == {'array'} and isinstance(b, dict) and set(b) == {'array'}:
        x, y = arrays_a[a['array']], arrays_b[b['array']]
        if x.dtype != y.dtype or x.shape != y.shape or x.tobytes() != y.tobytes():
            n = int(np.sum(x != y)) if x.shape == y.shape and x.dtype == y.dtype else None
            out.append({'path': path, 'kind': 'array', 'dtype': [str(x.dtype), str(y.dtype)],
                        'shape': [list(x.shape), list(y.shape)], 'elements_differing': n})
        return
    if type(a) is not type(b):
        out.append({'path': path, 'kind': 'type', 'old': type(a).__name__, 'new': type(b).__name__})
        return
    if isinstance(a, dict):
        if set(a) != set(b):
            out.append({'path': path, 'kind': 'keys', 'only_old': sorted(set(a) - set(b)), 'only_new': sorted(set(b) - set(a))})
        for k in sorted(set(a) & set(b)):
            walk(a[k], b[k], arrays_a, arrays_b, path + (k,), out)
        return
    if isinstance(a, list):
        if len(a) != len(b):
            out.append({'path': path, 'kind': 'length', 'old': len(a), 'new': len(b)})
            return
        for i, (x, y) in enumerate(zip(a, b)):
            walk(x, y, arrays_a, arrays_b, path + (i,), out)
        return
    if a != b:
        out.append({'path': path, 'kind': 'value', 'old': short(a), 'new': short(b)})


def load_npz(path):
    with np.load(path, allow_pickle=False) as package:
        arrays = {k: package[k] for k in package.files if k != 'metadata'}
        meta = json.loads(package['metadata'].tobytes())
    return meta, arrays


def compare_file(old_root, new_root, rel):
    if rel.endswith('.npz'):
        (ma, aa), (mb, ab) = load_npz(old_root / rel), load_npz(new_root / rel)
    else:
        ma, mb = json.loads((old_root / rel).read_bytes()), json.loads((new_root / rel).read_bytes())
        aa = ab = {}
    out = []
    walk(ma, mb, aa, ab, (), out)
    return out


def top(path):
    return path[:1] if path else ()


def verdict(rel, diffs):
    allowed = EXPECTED.get(rel, {})
    unexpected = [d for d in diffs if top(d['path']) not in allowed and () not in allowed]
    return unexpected


def self_test(new_root):
    meta, arrays = load_npz(new_root / 'system_20261006.npz')
    ref = meta['actions']['N6']['score']['array']
    mutated = dict(arrays)
    mutated[ref] = arrays[ref].copy()
    flat = mutated[ref].reshape(-1)
    flat[np.flatnonzero(np.isfinite(flat))[0]] += 1.0
    out = []
    walk(meta, copy.deepcopy(meta), arrays, mutated, (), out)
    return {'planted': 'one finite element of actions.N6.score in system_20261006', 'detected': len(out),
            'paths': [list(d['path']) for d in out]}


def main(old_root, new_root):
    sys.stdout.reconfigure(errors='backslashreplace')
    files = ['common.npz', *(f'system_{s}.npz' for s in SYSTEMS), *(f'displacement/{s}.json' for s in SYSTEMS),
             'displacement/sha256.json', 'package.json']
    unexpected_total = 0
    for rel in files:
        diffs = compare_file(old_root, new_root, rel)
        unexpected = verdict(rel, diffs)
        unexpected_total += len(unexpected)
        print(json.dumps({'file': rel, 'differences': len(diffs), 'unexpected': len(unexpected),
                          'differing_paths': [{**d, 'path': list(d['path'])} for d in diffs[:40]],
                          'expected_reasons': {'/'.join(map(str, k)) or '(whole file)': v
                                               for k, v in EXPECTED.get(rel, {}).items()}},
                         ensure_ascii=False, default=str))
    print(json.dumps({'not_compared': NOT_COMPARED}, ensure_ascii=False))
    test = self_test(new_root)
    print(json.dumps({'self_test': test}, ensure_ascii=False))
    ok = unexpected_total == 0 and test['detected'] >= 1
    print('COMPARE', 'PASS' if ok else f'FAIL unexpected={unexpected_total} self_test={test["detected"]}')
    return 0 if ok else 1


if __name__ == '__main__':
    raise SystemExit(main(Path(sys.argv[1]), Path(sys.argv[2])))
