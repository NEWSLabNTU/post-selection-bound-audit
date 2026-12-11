"""STAND-IN for run_cl133_b1.py in the CL968 supplement 08 local rehearsal only (never sent to a server).
Self-contained (the job launches the driver under env -i): records as the supplement 07 stand-in (standin_driver.py,
make_record / write_h5 copied), plus the receipt fields s08_p1check.py reads (scenes, scene_reads_verified, entry /
cl61 entry / writer digests, modules, provenance_base_sha256, plan_sha256, pid, h5 binding) and the other files of a real
output dir (writer_identity.json, native.log, file_list.pkl).
Every scene is SHA-checked against the plan's manifest before it is unpickled; a mismatch stops the build (rc 1).
If the file PERTURB_B exists next to the scenario root and the output dir is named h5_b, one record (first scene,
center 'a1') gets object slots 1 and 2 swapped in obj_trajs, obj_trajs_mask and provenance slot_object_ids: a stand-in
for the distance-tie reordering seen in supplement 07, so the job's field comparison has something to find.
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
    rec['map_polylines_center'][3] = rec['map_polylines_center'][2]
    if center != 'ego':
        s = slot_ids.index('ego')
        rec['obj_trajs_future_mask'][s, 59] = False
        rec['obj_trajs_future_state'][s, 59, :] = 0
    return rec, slot_ids


def write_h5(output, records):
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
    perturb = out.name == 'h5_b' and (root.parent / 'PERTURB_B').exists()
    records, verified = [], 0
    for r in man['scenes']:
        p = root / 'scenarios' / r['export_name']
        if sha_file(p) != r['sha256']:
            raise SystemExit('scene SHA mismatch')
        verified += 1
        tok = str(pickle.loads(p.read_bytes())['metadata']['scenario_id'])
        for c in ('ego', 'a1', 'a2'):
            rec, slots = make_record(tok, c)
            if perturb and r is man['scenes'][0] and c == 'a1':
                for k in ('obj_trajs', 'obj_trajs_mask'):
                    v = rec[k].copy(); v[[1, 2]] = v[[2, 1]]; rec[k] = v
                slots = list(slots); slots[1], slots[2] = slots[2], slots[1]
            records.append((tok, c, rec, slots))
    out.mkdir()
    write_h5(out, records)
    me = sha_file(__file__)
    (out / 'writer_identity.json').write_text(json.dumps({'entry_sha256': me, 'standin': True}, sort_keys=True))
    (out / 'native.log').write_text('stand-in native log\n')
    (out / 'file_list.pkl').write_bytes(pickle.dumps({'0.h5': len(records)}, protocol=pickle.HIGHEST_PROTOCOL))
    receipt = {'status': 'BUILT', 'standin': True, 'scenes': len(man['scenes']), 'scene_reads_verified': verified,
               'entry_sha256': me, 'cl61_entry_sha256': 'standin', 'writer_sha256': 'standin', 'plan_sha256': plan_sha,
               'pid': os.getpid(), 'modules': {'unitraj.datasets.base_dataset': plan['provenance_base_dataset']['path']},
               'provenance_base_sha256': plan['provenance_base_dataset']['sha256'],
               'h5': {'sha256': sha_file(out / '0.h5')}}
    (out / 'build_receipt.json').write_text(json.dumps(receipt, sort_keys=True), encoding='utf-8')
    print(json.dumps(receipt, sort_keys=True))
    return 0


if __name__ == '__main__':
    raise SystemExit(main(sys.argv))
