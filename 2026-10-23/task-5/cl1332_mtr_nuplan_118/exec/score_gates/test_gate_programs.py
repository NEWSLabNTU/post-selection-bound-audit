"""Local check on constructed rows: the plain row indexing gives the digests of the accepted editor, and the order rule agrees with the Wayformer gate."""
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
T5 = HERE.parents[2]
D = T5 / 'cl829_mtr_formal_training_entry/exec/label_free_throughput_20261206/nuplan/deploy_4/tree'
sys.path[:0] = [str(HERE), str(D / 'cl131_post_seed2_tools/tools'), str(D / 'label_free_entry/work')]
import editor  # noqa: E402
import gate_evidence_mtr as G  # noqa: E402

rng = np.random.default_rng(5)
bad = 0


def ok(name, c):
    global bad
    bad += not c
    print('PASS' if c else 'FAIL', name)


def window(occ, L):
    n = occ + 1
    def block(k):
        t = rng.normal(size=(k, 21, 39)).astype(np.float32)
        return dict(obj_trajs=t, obj_trajs_mask=np.ones((k, 21), bool), obj_trajs_pos=rng.normal(size=(k, 21, 3)).astype(np.float32), obj_trajs_last_pos=rng.normal(size=(k, 3)).astype(np.float32))
    s0, cand = block(32), block(L)
    r = np.sort(rng.uniform(1, 50, 31 + L))
    s0['obj_trajs'][0, -1, :2] = 0
    for j in range(31):
        s0['obj_trajs'][j + 1, -1, :2] = [r[j], 0]
    for j in range(L):
        cand['obj_trajs'][j, -1, :2] = [0, r[31 + j]]
    for f in s0:
        s0[f][n:] = 0
    ids = ['o%d' % j for j in range(n)] + [None] * (32 - n)
    return s0, cand, ids, ['c%d' % j for j in range(L)]


def wayformer_rule(fields, ids):
    prior, inv, empty = 0., False, False
    for s in range(1, 32):
        if ids[s] is None:
            empty = True
            continue
        if empty:
            return False
        if not fields['obj_trajs_mask'][s, -1]:
            inv = True
            continue
        if inv:
            return False
        d = float(np.linalg.norm(fields['obj_trajs'][s, -1, :2]))
        if d < prior:
            return False
        prior = d
    return True


for occ, L, spoil in ((31, 4, None), (12, 0, None), (0, 0, None), (31, 3, 'invalid'), (31, 3, 'swap')):
    s0, cand, ids, cids = window(occ, L)
    if spoil == 'invalid':
        s0['obj_trajs_mask'][5, -1] = False                          # an invalid anchor before valid ones: a violation
    if spoil == 'swap':
        for f in s0:
            s0[f][[3, 9]] = s0[f][[9, 3]]
    acts = editor.enumerate_actions(ids, cids)
    built = editor.build_actions(s0, cand, acts)
    pool = {f: np.concatenate([s0[f], cand[f], np.zeros((1,) + s0[f].shape[1:], s0[f].dtype)]) for f in G.FIELDS}
    used = np.array([x is not None for x in ids] + [True] * L + [False])
    valid, dist = pool['obj_trajs_mask'][:, -1], np.linalg.norm(pool['obj_trajs'][:, -1, :2], axis=-1).astype(float)
    mine = list(G.rows_for(occ, L))
    ok('keys %d %d' % (occ, L), [(a, b, c) for a, b, c, _ in mine] == acts)
    ok('digests %d %d %s' % (occ, L, spoil), all(G.digest_rows(pool, idx) == editor.tensor_digest(built, j) for j, (_, _, _, idx) in enumerate(mine)))
    rule = [wayformer_rule({f: built[f][j] for f in built}, editor.post_ids(ids, *[acts[j][0], acts[j][1]], cids, acts[j][2])) for j in range(len(acts))]
    own = [G.order_ok(idx, used, valid, dist) for _, _, _, idx in mine]
    ok('order rule %d %d %s violations %d' % (occ, L, spoil, own.count(False)), rule == own and (own.count(False) > 0) == (spoil is not None))
ok('orders', G.orders_for(4)[0] == [4, 3, 2, 1] and all(sorted(o) == [1, 2, 3, 4] for o in G.orders_for(4)))
print('GATE_PROGRAM_TEST', 'PASS' if not bad else 'FAIL %d' % bad)
sys.exit(bool(bad))
