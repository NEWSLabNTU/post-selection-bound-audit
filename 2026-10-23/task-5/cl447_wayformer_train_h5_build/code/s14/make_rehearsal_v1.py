#!/usr/bin/env python3
"""CL447 supplement 14 (discipline v2, rules 7 and 11): substitute inputs for a full rehearsal, from TRAIN batch 0001.

prepare: copy 60 train scenes of the probe's SHA-verified mirror into a new directory; make their manifest (with CL133's
         path prefix, so CL133's unchanged driver runs on it), mapping, baseline list, targets, cbound rows, and the
         list of slow egos; plans for AutoBot with the exemption (reference), AutoBot without it (old) and Wayformer.
configs: after the two AutoBot builds: the acceptance / tie configs of the substitute pipeline, of a same-model
         self-check, and of a negative case (reference without the exemption) that must fail.
No development, confirmation or sealed file is read.  argv: prepare|configs BINDINGS.json REHEARSAL_DIR
"""
import csv
import gzip
import hashlib
import io
import json
import pickle
import sys
from pathlib import Path

sys.dont_write_bytecode = True
N_SCENES, N_SLOW = 60, 15
BATCH = 'rehearsal-train-0001'


def sha_bytes(b):
    return hashlib.sha256(b).hexdigest()


def put(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, 'xb') as f:
        f.write(data)
    return {'path': str(path), 'sha256': sha_bytes(data)}


def put_json(path, obj):
    return put(path, json.dumps(obj, indent=1, sort_keys=True).encode())


def read_bound(b):
    raw = Path(b['path']).read_bytes()
    if sha_bytes(raw) != b['sha256']:
        raise ValueError('SHA mismatch ' + b['path'])
    return raw


def prepare(B, R):
    S = B['substitute']
    here = lambda p: Path(S['mirror']) / Path(p).relative_to('/mnt/disk1')
    train = json.loads(read_bound(S['train_plan']))['writer']
    moved = lambda b: {'path': str(here(b['path'])), 'sha256': b['sha256']}
    manifest = json.loads(read_bound(moved(train['scene_manifest'])))['scenes']
    mapping = pickle.loads(read_bound(moved(train['dataset_mapping'])))
    tokens = {r['start_token']: r for r in json.loads(read_bound(moved(train['start_tokens'])))['rows']}
    slow, fast = [], []
    for r in manifest:
        raw = read_bound({'path': str(here(r['path'])), 'sha256': r['sha256']})
        s = pickle.loads(raw)
        m = s['metadata']
        o = m['object_summary'][m['sdc_id']]
        if o['type'] != 'VEHICLE' or o['valid_length'] / o['track_length'] < 0.5 or r['scenario_id'] not in tokens:
            continue
        is_slow = float(o['moving_distance']) < 2.0
        if is_slow and len(slow) < N_SLOW:
            slow.append((r, m['sdc_id'], raw))
        elif not is_slow and len(fast) < N_SCENES - N_SLOW:
            fast.append((r, m['sdc_id'], raw))
        if len(slow) == N_SLOW and len(fast) == N_SCENES - N_SLOW:
            break
    if not slow or not fast:
        raise ValueError('substitute needs scenes of both kinds')
    chosen = slow + fast
    root = R / 'scenes'
    prefix = B['manifest_path_prefix']
    rows, sub_map, baseline = [], {}, []
    for r, _, raw in chosen:
        rel = mapping[r['export_name']]
        tail = (Path(rel) / r['export_name']).as_posix()
        put(root / tail, raw)
        sub_map[r['export_name']] = rel
        rows.append(dict(r, path=prefix + tail))
        baseline.append((tail, r['sha256']))
    mb = put(root / 'dataset_mapping.pkl', pickle.dumps(sub_map))
    baseline.append(('dataset_mapping.pkl', mb['sha256']))
    sub = {'scenario_root': str(root), 'n': len(rows), 'n_slow': len(slow), 'dataset_mapping': mb}
    sub['scene_manifest'] = put_json(R / 'inputs/manifest.json', {'batch_id': BATCH, 'scenes': rows})
    sub['baseline'] = put(R / 'inputs/baseline.txt', ''.join('%s  ./%s\n' % (d, p) for p, d in baseline).encode())
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator='\n')
    w.writerow(['recording_id', 'actual_anchor_timestamp_us', 'eligible_vehicle_track_ids_json'])
    for r, sdc, _ in chosen:
        w.writerow([r['recording_id'], r['actual_anchor_timestamp_us'], json.dumps([sdc])])
    sub['targets'] = put(R / 'inputs/targets.csv.gz', gzip.compress(buf.getvalue().encode(), mtime=0))
    sub['cbound'] = put_json(R / 'inputs/cbound.json', {'rows': [tokens[r['scenario_id']] for r, _, _ in chosen]})
    sub['cl75_receipt'] = put_json(R / 'inputs/ego_missing.json', {'dev': {'ego_missing': [
        {'recording_id': r['recording_id'], 'actual_anchor_timestamp_us': r['actual_anchor_timestamp_us']}
        for r, _, _ in slow]}})
    base_old = put(R / 'code_old/base_dataset_provenance.py', read_bound(moved(train['provenance_base_dataset'])))

    def common(name):
        return {'batch_id': BATCH, 'scenario_root': str(root), 'scene_manifest': sub['scene_manifest'],
                'dataset_mapping': mb, 'expected_scene_count': len(rows), 'limit_bytes': 8000000000,
                'output_root': str(R / name / 'h5' / BATCH), 'work_dir': str(R / name / 'work')}
    plans = {}
    for name, base in (('ab_new', B['cl133_plan']['provenance_base_dataset']), ('ab_old', base_old)):
        p = dict(B['cl133_plan'], **common(name))
        p['provenance_base_dataset'] = base
        p['limit_bytes'] = 4000000000
        (R / name / 'h5').mkdir(parents=True)
        plans[name] = put_json(R / name / 'plan.json', p)
    p = dict(B['wf_plan'], **common('pipe'))
    (R / 'pipe/h5').mkdir(parents=True)
    plans['pipe'] = put_json(R / 'pipe/plan.json', p)
    put_json(R / 'substitute.json', {'sub': sub, 'plans': plans})
    print(json.dumps({'scenes': len(rows), 'slow_ego': len(slow)}))


def configs(B, R):
    doc = json.loads((R / 'substitute.json').read_text())
    sub, plans = doc['sub'], doc['plans']
    built = {n: json.loads((R / n / 'h5' / BATCH / 'build_receipt.json').read_text()) for n in ('ab_new', 'ab_old')}
    if any(b['status'] != 'BUILT' for b in built.values()):
        raise ValueError('substitute AutoBot build is not BUILT')
    keys = {n: {(d['scenario_id'], d['center_objects_id'])
                for d in map(json.loads, read_bound(b['provenance_jsonl']).decode().splitlines())}
            for n, b in built.items()}
    expect = {'records': len(keys['ab_new']), 'added': sub['n_slow'], 'ego': sub['n']}
    dirs = {n: str(R / n / 'h5' / BATCH) for n in ('ab_new', 'ab_old', 'pipe')}
    shared = {'xcheck': B['xcheck'], 'old_provenance': built['ab_old']['provenance_jsonl'],
              'scene_manifest': sub['scene_manifest'], 'manifest_path_prefix': B['manifest_path_prefix'],
              'scenario_root': sub['scenario_root'], 'targets': sub['targets'], 'cbound': sub['cbound'],
              'cl75_receipt': sub['cl75_receipt'], 'expect': expect}

    def accept(mode, new, ref):
        return dict(shared, mode=mode,
                    new={'dir': dirs[new], 'receipt': dirs[new] + '/build_receipt.json', 'plan_sha256': plans[new]['sha256']},
                    ref={'h5': built[ref]['h5'], 'provenance': built[ref]['provenance_jsonl']})

    def ties(new, config):
        return {'receipt': dirs[new] + '/build_receipt.json', 'plan_sha256': plans[new]['sha256'], 'read_config': config,
                'expected_records': expect['records']}
    put_json(R / 'pipe/accept.json', accept('rehearsal', 'pipe', 'ab_new'))
    put_json(R / 'pipe/ties.json', ties('pipe', B['wf_plan']['read_config']))
    put_json(R / 'pipe/inputs.json', {
        'scenario_root': sub['scenario_root'], 'baseline': sub['baseline'], 'scene_manifest': sub['scene_manifest'],
        'manifest_path_prefix': B['manifest_path_prefix'], 'expected_scene_count': sub['n'],
        'bound_files': {k: sub[k] for k in ('dataset_mapping', 'targets', 'cbound', 'cl75_receipt')}})
    put_json(R / 'self/accept.json', accept('rehearsal-selfcheck', 'ab_new', 'ab_new'))
    put_json(R / 'self/ties.json', ties('ab_new', B['cl133_plan']['read_config']))
    put_json(R / 'negative/accept.json', accept('rehearsal-negative', 'pipe', 'ab_old'))
    print(json.dumps({'expect': expect}))


if __name__ == '__main__':
    bindings = json.loads(Path(sys.argv[2]).read_text())
    {'prepare': prepare, 'configs': configs}[sys.argv[1]](bindings, Path(sys.argv[3]))
