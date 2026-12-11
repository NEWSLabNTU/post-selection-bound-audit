#!/usr/bin/env python3
"""CL447 supplement 14, acceptance item 4 (preparation of the R4 map-order control, label-free).

For every record of a built H5: the native map selection key (base_dataset.py lines 784-787, exactly as CL447
supplement 12 recomputed it and checked against the native argsort's arguments) of each stored row, and the groups of
rows whose keys are exactly equal.  Written per record: record key, group size, row positions, plus two flags needed by
the later permutation (padding: the rows have no valid point, key 1e10; identical_rows: reversing them changes nothing).

Reads only map_polylines, map_polylines_mask, scenario_id, center_objects_id.  No key value and no coordinate is written.
CHECK: the keys of every record are non-decreasing over the stored rows (the native argsort order); otherwise exit 1.
LIMIT: only the stored rows are visible; a tie between the last stored row and a polyline that was not selected cannot be
seen here, so the records in which all stored rows hold a point are counted (cutoff_not_visible).
argv: CONFIG.json CONFIG_SHA256 OUT_DIR
"""
import collections
import gzip
import hashlib
import json
import sys
from pathlib import Path

import numpy as np

sys.dont_write_bytecode = True
INVALID = 1e10


def sha_file(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for blk in iter(lambda: f.read(1 << 20), b''):
            h.update(blk)
    return h.hexdigest()


def map_keys(polylines, mask, offset):
    xy = polylines[:, :, 0:2].astype(np.float32) - np.reshape(offset, (1, 1, 2))
    m = mask.astype(np.int32)
    d = np.linalg.norm(xy, axis=-1).sum(-1) / np.clip(m.sum(axis=-1).astype(float), a_min=1.0, a_max=None)
    d[m.sum(-1) == 0] = INVALID
    return d


def tie_groups(keys, polylines, mask):
    """(non_decreasing, groups) of one record."""
    if bool((keys[1:] < keys[:-1]).any()):
        return False, []
    groups, start, n = [], 0, len(keys)
    for i in range(1, n + 1):
        if i == n or keys[i] != keys[start]:
            if i - start > 1:
                rows = list(range(start, i))
                first_row, first_mask = polylines[start].tobytes(), mask[start].tobytes()
                groups.append({'size': i - start, 'rows': rows, 'padding': bool(keys[start] == INVALID),
                               'identical_rows': all(polylines[j].tobytes() == first_row and mask[j].tobytes() == first_mask
                                                     for j in rows[1:])})
            start = i
    return True, groups


def text(v):
    return v.decode() if isinstance(v, bytes) else str(v)


def main(argv):
    cfg_path, cfg_sha, out = argv[1], argv[2], Path(argv[3])
    if sha_file(cfg_path) != cfg_sha:
        print('config SHA mismatch', flush=True)
        return 2
    cfg = json.loads(Path(cfg_path).read_text(encoding='utf-8'))
    out.mkdir(parents=False, exist_ok=False)
    if sha_file(cfg['read_config']['path']) != cfg['read_config']['sha256']:
        print('read config SHA mismatch', flush=True)
        return 2
    offset = json.loads(Path(cfg['read_config']['path']).read_text())['center_offset_of_map']
    built = json.loads(Path(cfg['receipt']).read_bytes())
    if built.get('status') != 'BUILT' or built.get('plan_sha256') != cfg['plan_sha256']:
        print('build receipt is not BUILT under the bound plan', flush=True)
        return 2
    import h5py
    n = collections.Counter(records=0, not_ascending=0)
    sizes = collections.Counter()
    with h5py.File(built['h5']['path'], 'r') as f, open(out / 'map_ties.jsonl.gz', 'xb') as raw, \
            gzip.GzipFile(filename='', mode='wb', fileobj=raw, mtime=0) as z:
        for name in f.keys():
            g = f[name]
            p, m = g['map_polylines'][()], g['map_polylines_mask'][()]
            keys = map_keys(p, m, offset)
            n['records'] += 1
            ok, groups = tie_groups(keys, p, m)
            if not ok:
                n['not_ascending'] += 1
                continue
            n['cutoff_not_visible'] += bool(keys[-1] != INVALID)
            if not groups:
                continue
            finite = [x for x in groups if not x['padding']]
            changing = [x for x in finite if not x['identical_rows']]
            n['records_with_any_tie'] += 1
            n['records_with_finite_tie'] += bool(finite)
            n['records_where_reversal_changes_rows'] += bool(changing)
            n['finite_groups'] += len(finite)
            n['finite_groups_identical_rows'] += len(finite) - len(changing)
            n['finite_groups_changing'] += len(changing)
            n['padding_groups'] += len(groups) - len(finite)
            n['padding_groups_not_identical'] += sum(not x['identical_rows'] for x in groups if x['padding'])
            for x in finite:
                sizes[x['size']] += 1
            z.write((json.dumps({'group_name': name, 'scenario_id': text(g['scenario_id'][()]),
                                 'center_objects_id': text(g['center_objects_id'][()]), 'tie_groups': groups},
                                sort_keys=True) + '\n').encode())
    status = 'STOP' if n['not_ascending'] or n['records'] != cfg['expected_records'] else 'CHECKS_PASS'
    summary = {'schema': 'cl447-s14-map-ties-v1', 'script_sha256': sha_file(__file__), 'status': status,
               'config_sha256': cfg_sha, 'h5_sha256_per_receipt': built['h5']['sha256'], 'counts': dict(n),
               'finite_group_sizes': {str(k): v for k, v in sorted(sizes.items())},
               'map_ties_sha256': sha_file(out / 'map_ties.jsonl.gz')}
    with open(out / 'summary.json', 'x') as h:
        json.dump(summary, h, indent=1, sort_keys=True)
    print(json.dumps({'status': status, 'records': n['records'], 'not_ascending': n['not_ascending']}), flush=True)
    return 0 if status == 'CHECKS_PASS' else 1


if __name__ == '__main__':
    raise SystemExit(main(sys.argv))
