"""STAND-IN for run_cl133_b1.py in the CL968 supplement 07 local rehearsal only (never sent to a server).
Same command line (PLAN.json PLAN_SHA256) and the same output files the job reads: <output_root>/0.h5,
provenance.jsonl, build_receipt.json (status, modules['unitraj.datasets.base_dataset'], provenance_base_sha256).
Reads the plan's manifest, checks every scene's sha256, unpickles it for metadata.scenario_id, and writes three
synthetic records per scene (centers 'ego', 'a1', 'a2') from make_record() (deterministic from the scene token).
It does not import the writer; the receipt module path is the plan's provenance_base_dataset.path unless the
environment variable STANDIN_IMPORTED_PATH names another file (used to make P2 fail).
"""
import hashlib, json, os, pickle, sys
from pathlib import Path

import h5py
import numpy as np

SLOTS = 15


def sha_file(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def make_record(token, center):
    seed = int(hashlib.sha256(('%s/%s' % (token, center)).encode()).hexdigest()[:8], 16)
    rng = np.random.default_rng(seed)
    slot_ids = [center] + [x for x in ('ego', 'a1', 'a2') if x != center] + [None] * (SLOTS - 3)
    rec = {
        'scenario_id': np.bytes_(token), 'center_objects_id': np.bytes_(center),
        'obj_trajs': rng.normal(size=(SLOTS, 21, 39)).astype(np.float32),
        'obj_trajs_mask': np.ones((SLOTS, 21), dtype=bool),
        'obj_trajs_future_state': rng.normal(size=(SLOTS, 60, 4)).astype(np.float32),
        'obj_trajs_future_mask': np.ones((SLOTS, 60), dtype=bool),
        'map_polylines': rng.normal(size=(8, 5, 4)).astype(np.float32),
        'map_polylines_mask': np.ones((8, 5), dtype=bool),
        'map_polylines_center': rng.normal(size=(8, 3)).astype(np.float32),
        'center_objects_world': rng.normal(size=(10,)).astype(np.float32),
    }
    # a distance tie: polylines 2 and 3 share mask row and center, contents differ
    rec['map_polylines_center'][3] = rec['map_polylines_center'][2]
    # the writer's native ego-pass value at the ego slot, future index 59 (non-ego records)
    if center != 'ego':
        s = slot_ids.index('ego')
        rec['obj_trajs_future_mask'][s, 59] = False
        rec['obj_trajs_future_state'][s, 59, :] = 0
    return rec, slot_ids


def write_h5(output, records):
    """records: list of (token, center, rec, slot_ids) -> 0.h5 + provenance.jsonl"""
    with h5py.File(output / '0.h5', 'w') as f, open(output / 'provenance.jsonl', 'w', encoding='utf-8') as pf:
        for i, (tok, cid, rec, slots) in enumerate(records):
            g = f.create_group('rec_%06d' % i)
            for k, v in rec.items():
                g.create_dataset(k, data=v)
            pf.write(json.dumps({'group_name': 'rec_%06d' % i, 'scenario_id': tok, 'center_objects_id': cid,
                                 'n_valid_slots': 3, 'slot_object_ids': slots}) + '\n')


def main(argv):
    plan_p, plan_sha = argv[1], argv[2]
    if sha_file(plan_p) != plan_sha:
        raise SystemExit('plan SHA mismatch')
    plan = json.loads(Path(plan_p).read_text(encoding='utf-8'))
    out = Path(plan['output_root'])
    if out.exists():
        raise SystemExit('output exists')
    man = json.loads(Path(plan['scene_manifest']['path']).read_text(encoding='utf-8'))
    root = Path(plan['scenario_root'])
    records = []
    for r in man['scenes']:
        p = root / 'scenarios' / r['export_name']
        if sha_file(p) != r['sha256']:
            raise SystemExit('scene SHA mismatch')
        tok = str(pickle.loads(p.read_bytes())['metadata']['scenario_id'])
        for c in ('ego', 'a1', 'a2'):
            rec, slots = make_record(tok, c)
            records.append((tok, c, rec, slots))
    out.mkdir()
    write_h5(out, records)
    imp = os.environ.get('STANDIN_IMPORTED_PATH') or plan['provenance_base_dataset']['path']
    receipt = {'status': 'BUILT', 'standin': True, 'scenes': len(man['scenes']),
               'modules': {'unitraj.datasets.base_dataset': imp},
               'provenance_base_sha256': plan['provenance_base_dataset']['sha256']}
    (out / 'build_receipt.json').write_text(json.dumps(receipt, sort_keys=True), encoding='utf-8')
    print(json.dumps(receipt, sort_keys=True))
    return 0


if __name__ == '__main__':
    raise SystemExit(main(sys.argv))
