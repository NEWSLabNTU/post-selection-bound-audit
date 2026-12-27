"""Synthetic only (research 11, 2026-12-22). Builds a fake 241 layout on the PC for the walk of the supplementary
joint reading (owner order ORDER_OWNER_DENSE_T1_JOIN_20261222.md):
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


def body():
    sys.path.insert(0, str(CODE / PROJ))
    import projected
    C = projected.C
    rng = np.random.default_rng(20261222)
    ids = ['syn_%03d' % i for i in range(N)]
    blobs = dict(syn.BLOBS)
    J = 'restricted/joint.json'
    j = json.loads(blobs[J])
    seeds = [str(s) for s in C.SEEDS]
    shape = list(map(int, [2000 + 37, N]))
    for i, s in enumerate(seeds):
        key = 'restricted/%s/seed.json' % s
        doc = json.loads(blobs[key])
        scenes, actions, targets, speeds, donors = windows(rng, ids)
        donor_sha = C.donor_sequence_sha256(ids, donors)
        proj = projected.seed('DenseTNT', int(s), scenes, actions, targets, speeds, donor_sha=donor_sha)
        assert proj['status'] == 'complete', proj.get('failure')
        # As the registered writer main_candidate_CL1318.private() leaves seed.json: no scenes (moved to
        # actions.jsonl), census [window, ok] in scoring order with the excluded windows (ok false) in place,
        # rows/components digests, bootstrap dict(seed, shape, sha).
        census = []
        for k, w in enumerate(ids):
            if k % 7 == 3:
                census.append(['syn_x%02d' % k, False])
            census.append([w, True])
        doc.pop('scenes', None)
        doc.update(census=census, donor_sha=donor_sha, projection=proj, ordered_ids_sha256=C.ids_digest(ids),
                   bootstrap=dict(seed=20261115, shape=shape, sha='5a' * 32), rows='6b' * 32, components='7c' * 32)
        doc['summary'].update(summary_cells(i))
        blobs[key] = f.canon(doc)
        j['receipts'][s] = f.sha(blobs[key])
    j['extension']['projection'] = dict(analysis='projection_sign_S6', site_index=6, status='failed',
                                        failure=dict(stage='reading', category='unexpected_FileNotFoundError'))
    blobs[J] = f.canon(j)
    for s in seeds:
        blobs['restricted/%s/actions.jsonl' % s] = CANARY.encode()
        blobs['restricted/%s/components.npz' % s] = CANARY.encode()
    BASE.mkdir(parents=True)
    for rel, b in blobs.items():
        p = BASE / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        with open(p, 'xb') as w:
            w.write(b)
    for p in sorted(CODE.rglob('*')):
        if p.is_file():
            q = BASE / 'code' / p.relative_to(CODE)
            q.parent.mkdir(parents=True, exist_ok=True)
            with open(q, 'xb') as w:
                w.write(p.read_bytes())
    print('synthetic layout', BASE)
    print('seeds', seeds, 'windows', N, 'projection status complete x3; joint first-read record failed/reading')
    for rel in sorted(blobs):
        print(rel, len(blobs[rel]), f.sha(blobs[rel]))


main()
