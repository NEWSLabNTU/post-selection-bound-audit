"""Compare MIG rows (run_b1) with a1's GPU1 rows, action by action (reply CL1017-18 section 1 item 2).  CPU, numpy only.
usage: python -B compare_mig_r3.py RUN FORMAL_REF FORMAL_REF_SHA CERT_REF CERT_REF_SHA OUT_JSON   (refs '-' '-' '-' '-': none)
Per pair: the action keys and the input tensor digests must be equal (else the pair is not comparable, exit 4); then
the number of actions whose five outputs (traj, probs, kept_ids, kept_traj, top1) are all bitwise equal, the largest
absolute difference of traj / kept_traj (metres) and probs, and the number of top-1 changes.
Pairs against a1 (GPU1): formal, cert8, cert1 and the strict-determinism stages.  Pairs on the same card: the second
formal pass vs the first, strict determinism on vs off for both ledgers, 1 and 16 processes vs 8.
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


def compare(name, a, b, shared=False):
    """a: rows under test (with act_index); b: reference rows.  shared: compare the actions both have, count the rest."""
    pos = {int(k): j for j, k in enumerate(b['act_index'])}
    idx = [pos.get(int(k)) for k in a['act_index']]
    absent = 0
    if shared and None in idx:
        keep = np.asarray([j for j, k in enumerate(idx) if k is not None], dtype=int)
        absent = len(idx) - len(keep)
        if not len(keep):
            return {'pair': name, 'comparable': False, 'reason': 'no action in common'}
        a = {k: v[keep] for k, v in a.items()}
        idx = [idx[j] for j in keep]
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
    return {'pair': name, 'comparable': True, 'actions': n, 'actions_not_in_reference': absent, 'bitwise_equal_actions': int(eq.sum()), 'per_field_equal': per,
            'max_abs_diff': diff, 'top1_changes': int((a['top1'] != b['top1']).sum()), 'kept_set_changes': kept_set}


def main(argv):
    run, fref, fsha, cref, csha, out = argv
    run = Path(run)
    F = C = None
    if fref != '-':
        got = {fref: sha(fref), cref: sha(cref)}
        if got[fref] != fsha or got[cref] != csha:
            print('REF_SHA_MISMATCH', json.dumps(got))
            return 3
        F, C = ref_rows(load(fref)), ref_rows(load(cref))
    w = run / 'w'
    rows = {}
    for stage, tag in (('formal', 'formal'), ('formal_b', 'formal'), ('cert8', 'certificate'), ('cert1', 'certificate'), ('cert16', 'certificate'),
                       ('formal_det', 'formal'), ('cert8_det', 'certificate')):
        paths = sorted(w.glob('%s_%s_w??.npz' % (stage, tag)))
        if paths:
            rows[stage + '_' + tag] = assemble(paths)
    res = []
    for key, ref, name in (('formal_formal', F, 'formal vs a1 formal_r0000 (GPU1)'),
                           ('cert8_certificate', C, '8-process certificate vs a1 certificate_r0000 (GPU1)'),
                           ('cert1_certificate', C, '1-process certificate vs a1 certificate_r0000 (GPU1)'),
                           ('formal_det_formal', F, 'formal with strict determinism vs a1 formal_r0000 (GPU1)'),
                           ('cert8_det_certificate', C, '8-process certificate with strict determinism vs a1 certificate_r0000 (GPU1)')):
        if key in rows and ref is not None:
            res.append(dict(compare(name, rows[key], ref), rows_under_test=key, against='a1'))
    for key, base, name in (('formal_b_formal', 'formal_formal', 'second formal pass vs first (same card, repeat)'),
                            ('formal_det_formal', 'formal_formal', 'formal: strict determinism on vs off (same card)'),
                            ('cert8_det_certificate', 'cert8_certificate', '8-process certificate: strict determinism on vs off (same card)'),
                            ('cert1_certificate', 'cert8_certificate', '1-process vs 8-process certificate (same card)'),
                            ('cert16_certificate', 'cert8_certificate', '16-process vs 8-process certificate (same card)')):
        if key in rows and base in rows:
            res.append(dict(compare(name, rows[key], rows[base], shared=True), rows_under_test=key, against=base))
    doc = {'formal_ref': fref, 'formal_ref_sha256': fsha, 'certificate_ref': cref, 'certificate_ref_sha256': csha, 'pairs': res}
    Path(out).write_text(json.dumps(doc, indent=1, sort_keys=True), encoding='utf-8')
    for r in res:
        print('CMP ' + json.dumps(r, sort_keys=True))
    bad = [r for r in res if not r['comparable']]
    print('COMPARE pairs=%d not_comparable=%d' % (len(res), len(bad)))
    return 4 if bad else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
