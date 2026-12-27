"""Synthetic only (research 11, 2026-12-22). Builds a fake 241 layout on the PC for the walk of the supplementary
joint reading (owner order ORDER_OWNER_DENSE_T1_JOIN_20261222.md):
r4: r3 run01 stopped on its own canary files colliding with what private() writes (gen04 left as is).
r3 (owner 2026-12-22: the synthetic seed.json must be written by the registered private()): every seed.json
and actions.jsonl/components.npz is written by main_candidate_CL1318.private() itself; joint.json by its encode.
r2 of syn_join_gen.py: seed.json now has the registered writer's layout (main_candidate_CL1318.private(): no
scenes, census with excluded windows, rows/components digests); gen02 wrongly carried scenes rows, which hid the
r1 defect (the live r1 call held at schema, ssh_log #10572).
  <out>/home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1/code/        the exact deployed code bytes (extract_code.py output)
  <out>/home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1/restricted/  joint.json, three seed.json, and canary files that
                                                                 must never be opened (actions.jsonl, components.npz,
                                                                 restricted_summary.json)
The three projection products are made by the deployed projected.seed() itself on synthetic windows (40 per seed),
so their structure is the producer's own. Stand-in, producer side only: menu28.so is a Linux ELF that Windows
cannot load, so ctypes.CDLL returns a numpy routine with the same arguments (Row-major [menu,30,2] against
[queries,30,2], mm). joint.json and the other seed.json fields come from synthetic_sum2.py (fingerprinted F0-29
points, receipts), with the first read's failed projection record. Every field outside the order carries the canary.
usage: syn_join_gen.py <code241 folder> <new out folder>"""
import ctypes
import json
import sys
from pathlib import Path
from unittest.mock import patch

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import synthetic_sum2 as syn                     # noqa: E402  (fake DenseTNT files, CFG, FP, CANARY)

f = syn.f
CANARY = syn.CANARY
CODE = Path(sys.argv[1]).resolve()
OUT = Path(sys.argv[2]).resolve()
BASE = OUT / 'home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1'
PROJ = 'cl436_womd_reader_implementation/k31_cl1027/cl1114_h/projection'
N = 40


def _ade(a, b, c, n, m, threads):
    A = np.frombuffer((ctypes.c_double * (60 * n)).from_address(a), dtype=np.float64).reshape(n, 30, 2)
    B = np.frombuffer((ctypes.c_double * (60 * m)).from_address(b), dtype=np.float64).reshape(m, 30, 2)
    C = np.frombuffer((ctypes.c_double * (n * m)).from_address(c), dtype=np.float64)
    C[:] = (1000.0 * np.linalg.norm(A[None] - B[:, None], axis=-1).sum(-1) / 30.0).ravel()


class Lib:
    def __init__(self, path):
        assert Path(path).name == 'menu28.so'
        self.ade = _ade


def windows(rng, ids):
    scenes, actions, targets, speeds, donors = [], [], [], [], []
    for i, w in enumerate(ids):
        n = int(rng.integers(1, 4))
        L = int(rng.choice([0, 2]))
        y = rng.normal(0, 3, (30, 2)).cumsum(0)
        M6 = y[None] + rng.normal(0, 1.5, (6, 30, 2))
        dele = y[None, None] + rng.normal(0, 1.5, (n, 6, 30, 2))
        rep = y[None, None] + rng.normal(0, 1.5, (n * L, 6, 30, 2))
        kind = np.r_[0, np.ones(n, int), np.full(n * L, 2, int)]
        k0 = int(rng.integers(6))
        top = np.r_[k0, rng.integers(0, 6, len(kind) - 1)].astype(int)
        traj = np.concatenate([M6[None], dele, rep], axis=0)
        d = rng.integers(0, len(ids), 20).astype(np.int64)
        scenes.append(dict(id=w, slots=['ego'] + ['s%d' % j for j in range(n)], outside=['o%d' % j for j in range(L)],
                           top1=top.tolist(), donor_indices=d))
        actions.append(dict(M6=M6, deletion6=dele, replacement6=(lambda r=rep: r), kind=kind, k0=k0,
                            Y=traj[np.arange(len(top)), top]))
        targets.append(y)
        speeds.append(float(rng.uniform(0, 10)))
        donors.append(d)
    return scenes, actions, targets, speeds, donors


def cell(m, extra=None):
    c = dict(n=37, mean=m, ci95=[m - 1, m + 1], median=m / 2, q25=m / 4, q75=m * 2)
    c.update(extra or {})
    return c


def summary_cells(i):
    out = {'alignment_raw_main': cell(0.11 + i), 'alignment_raw_type_VEHICLE': cell(0.21 + i),
           'alignment_raw_history_1': {'n': 3}, 'alignment_abstain_main': cell(0.31 + i),
           'alignment_abstain_U32': cell(0.41 + i, {'median_ci95': CANARY}),
           'alignment_abstain_permutation': {'n': 0},
           'R2': cell(0.51 + i, {'median_ci95': CANARY}), 'R2_above_09': cell(0.61 + i),
           'holdout_R2': {'n': 2}, 'interaction_rms': cell(0.71 + i), 'W': cell(0.81 + i, {'median_ci95': CANARY}),
           'alignment_rawx': CANARY, 'alignment_other_main': CANARY, 'R2x': CANARY, 'label_alignment_raw_x': CANARY}
    return out


def main():
    # The stand-in stays active for the whole run: load_core() imports cl485_core -> cl240_core lazily.
    with patch.object(ctypes, 'CDLL', Lib):
        body()


MAIN = 'cl436_womd_reader_implementation/k31_cl1027/cl1257_main'
SCENE_FIELDS = ('id index fold slots outside winner U32 lexical actions top1 mode_ade minADE6 action_ade abstain '
                'alignment donor_indices F0-29 F0-36-weight6').split()


def body():
    # r3: every seed.json is written by the registered writer itself, main_candidate_CL1318.private(out, p, parts),
    # from a product with exactly the keys scoring() returns plus binding and scope (as execute() adds them);
    # the receipts in joint.json are private()'s own return values; joint.json is written with the registered encode.
    sys.path.insert(0, str(CODE / MAIN))
    import main_candidate_CL1318 as m
    import projected
    assert Path(m.__file__).resolve() == CODE / MAIN / 'main_candidate_CL1318.py'
    assert Path(projected.__file__).resolve() == CODE / PROJ / 'projected.py'
    C = projected.C
    rng = np.random.default_rng(20261222)
    ids = ['syn_%03d' % i for i in range(N)]
    blobs = dict(syn.BLOBS)
    J = 'restricted/joint.json'
    j = json.loads(blobs[J])
    seeds = [str(s) for s in C.SEEDS]
    census = []
    for k, w in enumerate(ids):
        if k % 7 == 3:
            census.append(['syn_x%02d' % k, False])
        census.append([w, True])
    out = BASE / 'restricted'
    out.mkdir(parents=True)
    receipts = {}
    for i, s in enumerate(seeds):
        doc = json.loads(blobs.pop('restricted/%s/seed.json' % s))
        for x in ('actions.jsonl', 'components.npz'):          # r4: private() writes these itself
            blobs.pop('restricted/%s/%s' % (s, x), None)
        scenes, actions, targets, speeds, donors = windows(rng, ids)
        donor_sha = C.donor_sequence_sha256(ids, donors)
        proj = projected.seed('DenseTNT', int(s), scenes, actions, targets, speeds, donor_sha=donor_sha)
        assert proj['status'] == 'complete', proj.get('failure')
        rows = []
        for k, (w, sc) in enumerate(zip(ids, scenes)):
            row = {x: CANARY for x in SCENE_FIELDS}
            row.update(id=w, index=k, slots=sc['slots'], outside=sc['outside'],
                       donor_indices=[int(x) for x in sc['donor_indices']])
            rows.append(row)
        summary = dict(doc['summary'])
        summary.update(summary_cells(i))
        p = dict(model='DenseTNT', seed=int(s), census=[list(x) for x in census], scenes=rows, summary=summary,
                 gate=doc['gate'], placebos=CANARY, donor_sha=donor_sha, projection=proj, controls=CANARY,
                 profiles=CANARY, checked=len(ids), W3_status='pending', ordered_ids_sha256=C.ids_digest(ids),
                 fold_sha='8d' * 32, bootstrap=dict(seed=20261115, shape=[20000, N], sha='5a' * 32),
                 pwADE='unavailable', probability_F1='unavailable', binding=doc['binding'], scope=doc['scope'])
        parts = {'synthetic_only': np.zeros((3, 4))}
        receipts[s] = m.private(out, p, parts)
    j['receipts'] = receipts
    j['extension']['projection'] = dict(analysis='projection_sign_S6', site_index=6, status='failed',
                                        failure=dict(stage='reading', category='unexpected_FileNotFoundError'))
    blobs[J] = m.encode(j)
    for rel, b in blobs.items():
        q = BASE / rel
        q.parent.mkdir(parents=True, exist_ok=True)
        with open(q, 'xb') as w:
            w.write(b)
    for q in sorted(CODE.rglob('*')):
        if q.is_file():
            t = BASE / 'code' / q.relative_to(CODE)
            t.parent.mkdir(parents=True, exist_ok=True)
            with open(t, 'xb') as w:
                w.write(q.read_bytes())
    print('synthetic layout', BASE)
    print('seeds', seeds, 'windows', N, 'census entries', len(census), 'seed.json by registered private();',
          'projection status complete x3; joint first-read record failed/reading')
    for q in sorted(BASE.joinpath('restricted').rglob('*')):
        if q.is_file():
            b = q.read_bytes()
            print(q.relative_to(BASE).as_posix(), len(b), f.sha(b))
    for s in seeds:
        keys = sorted(json.loads((out / s / 'seed.json').read_bytes()))
        print(s, 'seed.json keys', keys)


main()
