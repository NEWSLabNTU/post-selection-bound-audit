"""Compare MIG rows (run_b1) with a1's GPU1 rows, action by action (reply CL1017-18 section 1 item 2).  CPU, numpy only.
usage: python -B compare_mig.py RUN_B1 FORMAL_REF FORMAL_REF_SHA CERT_REF CERT_REF_SHA OUT_JSON
Per pair: the action keys and the input tensor digests must be equal (else the pair is not comparable, exit 4); then
the number of actions whose five outputs (traj, probs, kept_ids, kept_traj, top1) are all bitwise equal, the largest
absolute difference of traj / kept_traj (metres) and probs, and the number of top-1 changes.
Pairs: formal stage vs formal ref; cert8 (all shares) vs certificate ref; cert1 and det vs the same refs where present;
cert16 vs cert8 (same card, different concurrency).
"""
import hashlib
import json
import sys
from pathlib import Path

import numpy as np

KEYS = ('traj', 'probs', 'kept_ids', 'kept_traj', 'top1')


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def load(p):
    with np.load(p, allow_pickle=False) as z:
        d = {k: z[k] for k in z.files if k in KEYS + ('a_type', 'o_slot', 'i_index', 'act_index')}  # per-action fields only
        side = json.loads(bytes(z['side_json']).decode('utf-8'))
    d['tensor_sha256'] = np.asarray(side['tensor_sha256'])
    return d


def assemble(paths):
    parts = [load(p) for p in paths]
    out = {k: np.concatenate([d[k] for d in parts]) for k in parts[0]}
    order = np.argsort(out['act_index'], kind='stable')
    return {k: v[order] for k, v in out.items()}


def ref_rows(ref):
    n = len(ref['a_type'])
    return dict(ref, act_index=np.arange(n))


def compare(name, a, b):
    """a: rows under test (with act_index); b: reference rows (act_index 0..n-1)."""
    pos = {int(k): j for j, k in enumerate(b['act_index'])}
    idx = [pos.get(int(k)) for k in a['act_index']]
    if None in idx or len(set(idx)) != len(idx):
        return {'pair': name, 'comparable': False, 'reason': 'actions missing or repeated in the reference'}
    b = {k: v[idx] for k, v in b.items()}
    same_key = all(np.array_equal(a[k], b[k]) for k in ('a_type', 'o_slot', 'i_index'))
    same_in = bool(np.array_equal(a['tensor_sha256'], b['tensor_sha256']))
    if not (same_key and same_in):
        return {'pair': name, 'comparable': False, 'reason': 'action keys equal %s, input tensors equal %s' % (same_key, same_in)}
    n = len(a['act_index'])
    eq = np.ones(n, dtype=bool)
    per = {}
    for k in KEYS:
        e = (a[k].reshape(n, -1) == b[k].reshape(n, -1)).all(axis=1)
        per[k + '_equal'] = int(e.sum())
        eq &= e
    diff = {k: float(np.abs(a[k].astype(np.float64) - b[k].astype(np.float64)).max()) for k in ('traj', 'kept_traj', 'probs')}
    kept_set = int((np.sort(a['kept_ids'], axis=1) != np.sort(b['kept_ids'], axis=1)).any(axis=1).sum())
    return {'pair': name, 'comparable': True, 'actions': n, 'bitwise_equal_actions': int(eq.sum()), 'per_field_equal': per,
            'max_abs_diff': diff, 'top1_changes': int((a['top1'] != b['top1']).sum()), 'kept_set_changes': kept_set}


def main(argv):
    run, fref, fsha, cref, csha, out = argv
    run = Path(run)
    got = {fref: sha(fref), cref: sha(cref)}
    if got[fref] != fsha or got[cref] != csha:
        print('REF_SHA_MISMATCH', json.dumps(got))
        return 3
    F, C = ref_rows(load(fref)), ref_rows(load(cref))
    w = run / 'w'
    rows = {}
    for stage, tag in (('formal', 'formal'), ('cert8', 'certificate'), ('cert1', 'certificate'), ('cert16', 'certificate'),
                       ('det', 'formal'), ('det', 'certificate')):
        paths = sorted(w.glob('%s_%s_w??.npz' % (stage, tag)))
        if paths:
            rows[stage + '_' + tag] = assemble(paths)
    res = []
    for key, ref, name in (('formal_formal', F, 'MIG formal vs GPU1 a1 formal_r0000'),
                           ('cert8_certificate', C, 'MIG 8-process certificate vs GPU1 a1 certificate_r0000'),
                           ('cert1_certificate', C, 'MIG 1-process certificate vs GPU1 a1 certificate_r0000'),
                           ('det_formal', F, 'MIG formal, strict determinism, vs GPU1 a1 formal_r0000'),
                           ('det_certificate', C, 'MIG certificate, strict determinism, vs GPU1 a1 certificate_r0000')):
        if key in rows:
            res.append(dict(compare(name, rows[key], ref), rows_under_test=key))
    if 'cert16_certificate' in rows and 'cert8_certificate' in rows:
        c8 = rows['cert8_certificate']
        res.append(dict(compare('MIG 16-process vs MIG 8-process certificate', rows['cert16_certificate'],
                                dict(c8, act_index=c8['act_index'])), rows_under_test='cert16_certificate'))
    doc = {'formal_ref': fref, 'formal_ref_sha256': fsha, 'certificate_ref': cref, 'certificate_ref_sha256': csha, 'pairs': res}
    Path(out).write_text(json.dumps(doc, indent=1, sort_keys=True), encoding='utf-8')
    for r in res:
        print('CMP ' + json.dumps(r, sort_keys=True))
    bad = [r for r in res if not r['comparable']]
    print('COMPARE pairs=%d not_comparable=%d' % (len(res), len(bad)))
    return 4 if bad else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
