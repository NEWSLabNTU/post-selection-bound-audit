"""Local fixture test of fstat_keys_01.py (research 11, 2026-12-26).  Builds two fake first-read roots in a scratch
folder, points the program's ROOTS at them, runs run() and checks: key names printed for NDPNet; no DenseTNT value and
no DenseTNT key-only path on stdout; the DenseTNT restricted file holds its key tree; the row census names the key
missing from some rows; a selection word nested in seed.json is found (and absent ones say no).
usage: python -I -B test_fstat_keys_01.py <program> <scratch>"""
import contextlib
import importlib.util
import io
import json
import os
import shutil
import sys

import numpy as np


def build(root, sentinel, with_choice):
    for s in ('20261006', '20261007', '20261008'):
        d = os.path.join(root, 'restricted', s)
        os.makedirs(d)
        sj = {'gate': {'pass': True, 'point': sentinel}, 'summary': {'W1': {'mean': sentinel}}}
        if with_choice:
            sj['fits'] = {'N6|F0': [{'outer_fold': a, 'chosen': {'inner_U': sentinel, 'lam': 1e-3}} for a in range(5)]}
        with open(os.path.join(d, 'seed.json'), 'w', encoding='utf-8') as f:
            json.dump(sj, f)
        np.savez(os.path.join(d, 'components.npz'), errors=np.full(4, sentinel), W1=np.zeros(4))
        rows = []
        for i in range(4):
            f0 = {'C_eval': sentinel, 'S': 1.0, 'N6': 2.0, 'S_abstain': True, 'N6_abstain': False,
                  'other_totals': {'M1': 1.0, 'C|F0': 1.0}}
            if i % 2:
                del f0['N6_abstain']
            rows.append({'id': 'w%d' % i, 'outside': ['x'] if i < 3 else [], 'F0-29': f0, 'F0-36-weight6': dict(f0)})
        with open(os.path.join(d, 'actions.jsonl'), 'w', encoding='utf-8') as f:
            for r in rows:
                f.write(json.dumps(r) + '\n')
    if 'Dense' in root:
        with open(os.path.join(root, 'restricted', 'joint.json'), 'w', encoding='utf-8') as f:
            json.dump({'dt_only_key': sentinel}, f)
        with open(os.path.join(root, 'restricted', 'restricted_summary.json'), 'w', encoding='utf-8') as f:
            json.dump({'x': sentinel}, f)


def main(argv):
    prog, scratch = os.path.abspath(argv[0]), os.path.abspath(argv[1])
    if os.path.exists(scratch):
        shutil.rmtree(scratch)
    os.makedirs(scratch)
    spec = importlib.util.spec_from_file_location('fk', prog)
    fk = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(fk)
    nd, dt, out = (os.path.join(scratch, x) for x in ('NDP', 'DenseTNT_root', 'out'))
    build(nd, 111.25, True)
    build(dt, 987654.321, False)
    os.makedirs(out)
    fk.ROOTS = {'NDPNet': nd, 'DenseTNT': dt}
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        rc = fk.run(out)
    text = buf.getvalue()
    checks = []
    checks.append(('run returns 0', rc == 0))
    checks.append(('NDPNet key names printed', 'KEY NDPNet.20261006.seed.json.gate.point float' in text))
    checks.append(('no value printed (NDPNet sentinel absent)', '111.25' not in text))
    checks.append(('no DenseTNT value on stdout', '987654' not in text))
    checks.append(('no DenseTNT key path on stdout', 'dt_only_key' not in text and 'KEY DenseTNT' not in text))
    with open(os.path.join(out, 'densetnt', 'fstat_keys_densetnt.txt'), encoding='utf-8') as f:
        dtt = f.read()
    checks.append(('DenseTNT key tree in the restricted file', 'dt_only_key' in dtt and '987654' not in dtt))
    checks.append(('row census names the key missing in some rows',
                   any(l.startswith('ROWSIG NDPNet.20261006.actions.jsonl replaceable=True') and 'F0-29 missing N6_abstain' in l
                       for l in text.splitlines())))
    checks.append(('nested selection words found for NDPNet', 'NDP_WORD inner_U yes' in text and 'NDP_WORD chosen yes' in text))
    checks.append(('absent words say no for DenseTNT (must not be yes)', 'DT_WORD inner_U no' in text and 'DT_WORD chosen no' in text))
    checks.append(('signature comparison printed', 'DT_ROW_SIGNATURES_EQUAL_NDP yes' in text))
    st = fk.selftest()
    checks.append(('program selftest all pass', all(ok for _, ok in st)))
    for name, ok in checks:
        print('PASS' if ok else 'FAIL', name)
    n = sum(ok for _, ok in checks)
    print('ALL PASS %d/%d' % (n, len(checks)) if n == len(checks) else 'FAILED %d/%d' % (len(checks) - n, len(checks)))
    return 0 if n == len(checks) else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
