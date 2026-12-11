"""CL173 test 1 comparison: original CL162 synthetic table vs. the table assembled from reverse -> convert -> assemble.

Per array: file bytes identical?  For D / Gdel per metric: entries bitwise equal to the original, entries bitwise equal
to the exact round-trip expectation J(S0) - (J(S0) - d) of the reverse step, max |assembled - original|.
Also opens the assembled table with the frozen v1.0 open_label_table (CL162_CODE on sys.path).
Usage: python -B -m cl173.test1_compare ORIGINAL ASSEMBLED FEATURES OUT_JSON
"""
import json
import os
import sys

import numpy as np

from .common import ARRAYS, sha256_file
from .convert import read_csv_dicts


def main(argv=None):
    orig, asm, feat, out = (argv or sys.argv[1:])[:4]
    from cl162 import labels as LB10
    o = LB10.open_label_table(orig, feat)
    a = LB10.open_label_table(asm, feat)
    ev = read_csv_dicts(os.path.join(feat, 'eval_windows.csv'))
    wi = read_csv_dicts(os.path.join(feat, 'windows_index.csv'))
    e_of_w = {int(r['widx']): e for e, r in enumerate(ev) if int(r['widx']) >= 0}
    ew = np.array([e_of_w[w] for w in np.repeat(np.arange(len(wi)), [int(r['n_rows']) for r in wi])])
    eg = np.array([e_of_w[w] for w in np.repeat(np.arange(len(wi)), 14)])
    res = {'v10_open_label_table_assembled': 'accepted', 'files': {}, 'metrics': {}}
    for n in ARRAYS:
        res['files'][n] = {'original_sha256': sha256_file(os.path.join(orig, n + '.npy')),
                           'assembled_sha256': sha256_file(os.path.join(asm, n + '.npy'))}
        res['files'][n]['bytewise_identical'] = res['files'][n]['original_sha256'] == res['files'][n]['assembled_sha256']
    for n, ix in (('D', ew), ('Gdel', eg)):
        for m, name in enumerate(('top1', 'pw', 'min6')):
            ov, av = o[n][:, m], a[n][:, m]
            exp = np.stack([o['JS0'][s, m][ix] - (o['JS0'][s, m][ix] - ov[s]) for s in range(3)])
            res['metrics']['%s_%s' % (n, name)] = {
                'entries': int(ov.size), 'equal_to_original': int(np.sum(av == ov)),
                'equal_to_roundtrip_expectation': int(np.sum(av == exp)),
                'max_abs_diff_to_original_mm': float(np.max(np.abs(av - ov)))}
    res['JS0_equal'] = bool(np.array_equal(o['JS0'], a['JS0']))
    res['switch_equal'] = bool(np.array_equal(o['switch'], a['switch']))
    hdr_o, hdr_a = o['header'], a['header']
    res['header_common_keys_equal'] = {k: hdr_o.get(k) == hdr_a.get(k)
                                       for k in ('format', 'synthetic', 'synthetic_marker', 'systems', 'metrics', 'binding')}
    with open(out, 'w', encoding='utf-8') as f:
        json.dump(res, f, indent=1, sort_keys=True)
    print(json.dumps(res, sort_keys=True))
    return 0


if __name__ == '__main__':
    sys.exit(main())
