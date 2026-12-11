#!/usr/bin/env python3
"""Synthetic tests of compare_products_v1.py (run before the real comparison; writes only under a fresh scratch dir).
argv: <compare_products_v1.py> <new scratch dir>"""
import hashlib
import json
import pickle
import subprocess
import sys
from pathlib import Path

import h5py
import numpy as np


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def make(d, change=None):
    d.mkdir()
    names = ['b_sample-0-%d' % i for i in range(3)]
    fl, lines = {}, []
    with h5py.File(d / '0.h5', 'w') as f:
        for i, n in enumerate(names):
            if change == 'missing_group' and i == 2:
                continue
            x = np.array([[0.0, 1.5, np.nan], [4.0, 5.0, 6.0]], dtype='<f4') + i
            if change == 'one_ulp' and i == 1:
                x[1, 2] = np.nextafter(x[1, 2], np.float32(100))
            if change == 'signed_zero' and i == 0:
                x[0, 0] = -0.0
            if change == 'nan_payload' and i == 0:
                x.view('<u4')[0, 2] += 1
            if change == 'row_order' and i == 1:
                x = x[::-1].copy()
            if change == 'dtype' and i == 1:
                x = x.astype('<f8')
            if change == 'shape' and i == 1:
                x = x.reshape(3, 2)
            g = f.create_group(n)
            g.create_dataset('x', data=x, chunks=True if change == 'layout_only' else None)
            if not (change == 'missing_key' and i == 0):
                g.create_dataset('scenario_id', data='X' if change == 'string' and i == 0 else 's%d' % i)
            if change == 'attr' and i == 0:
                g.attrs['a'] = 1
            fl[n] = {'h5_path': '/same/0.h5', 'k': np.array([1.0, 2.0, 3.0 + (change == 'file_list_value' and i == 0)])}
            lines.append(json.dumps({'group_name': n, 'slot_object_ids': ['b', 'a'] if change == 'prov' and i == 0 else ['a', 'b']}))
    if change == 'file_list_order':
        fl = dict(reversed(list(fl.items())))
    (d / 'file_list.pkl').write_bytes(pickle.dumps(fl))
    (d / 'provenance.jsonl').write_text('\n'.join(lines) + '\n')
    (d / 'full_sample.json').write_text('{}' if change != 'sample' else '{"x":1}')
    (d / 'identities.json').write_text('[]')


def main(argv):
    script, root = argv[1], Path(argv[2])
    root.mkdir()
    make(root / 'ref')
    rec = root / 'receipt.json'
    rec.write_text(json.dumps({'status': 'PASS', 'writer': {'h5': {'sha256': sha(root / 'ref/0.h5')}},
                               'file_sha256': {n: sha(root / 'ref' / n) for n in ('file_list.pkl', 'provenance.jsonl')}}))
    bad = ['one_ulp', 'signed_zero', 'nan_payload', 'row_order', 'dtype', 'shape', 'missing_key', 'missing_group', 'string',
           'attr', 'file_list_value', 'file_list_order', 'prov', 'sample']
    cases = [(None, 0), ('layout_only', 0)] + [(c, 1) for c in bad]
    before, failed = sha(script), 0
    for change, want in cases:
        name = change or 'identical'
        make(root / name, change)
        out = root / (name + '.out.json')
        p = subprocess.run([sys.executable, '-B', script, str(root / 'ref'), str(root / name), str(rec), str(out)],
                           capture_output=True, text=True)
        ok = p.returncode == want
        if ok and change == 'one_ulp':
            ok = json.loads(out.read_text())['H_h5']['per_dataset']['x']['max_ulp'] == 1
        if ok and change == 'row_order':
            ok = json.loads(out.read_text())['H_h5']['per_dataset']['x']['records_same_rows_other_order'] == 1
        failed += not ok
        print('%-18s want rc=%d got rc=%d %s %s' % (name, want, p.returncode, 'OK' if ok else 'BAD', p.stdout.strip()[:120]))
    (root / 'bad_receipt.json').write_text(json.dumps({'status': 'PASS', 'writer': {'h5': {'sha256': '0' * 64}},
                                                       'file_sha256': {n: '0' * 64 for n in ('file_list.pkl', 'provenance.jsonl')}}))
    p = subprocess.run([sys.executable, '-B', script, str(root / 'ref'), str(root / 'identical'), str(root / 'bad_receipt.json'),
                        str(root / 'bad_receipt.out.json')], capture_output=True, text=True)
    failed += p.returncode != 2
    print('reference_mismatch want rc=2 got rc=%d' % p.returncode)
    failed += sha(script) != before
    print('cases=%d failed=%d script_sha256=%s' % (len(cases) + 1, failed, before))
    return 1 if failed else 0


if __name__ == '__main__':
    raise SystemExit(main(sys.argv))
