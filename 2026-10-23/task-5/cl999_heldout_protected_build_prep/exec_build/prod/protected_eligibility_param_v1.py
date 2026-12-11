"""Read only the 30 authority mask bits and structural identities from the bound rehearsal H5."""

import base64
import hashlib
import importlib.util
import json
import os
import pickle
import sys
import types
from pathlib import Path

import h5py
import numpy as np

from anchor_keys_v1 import key
from coverage_v1 import compare, complete


def file_sha(path):
    h = hashlib.sha256()
    with path.open('rb') as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


def module(path, sha, name):
    if path == Path('-'):
        raw = base64.b64decode(os.environ.pop(name.upper() + '_SOURCE'), validate=True)
        if hashlib.sha256(raw).hexdigest() != sha:
            raise ValueError(f'{name} digest mismatch')
        loaded = types.ModuleType(name)
        sys.modules[name] = loaded
        exec(compile(raw, name, 'exec'), vars(loaded))
        return loaded
    if file_sha(path) != sha:
        raise ValueError(f'{name} digest mismatch')
    spec = importlib.util.spec_from_file_location(name, path)
    loaded = importlib.util.module_from_spec(spec)
    sys.modules[name] = loaded
    spec.loader.exec_module(loaded)
    return loaded


def text(value):
    return value.decode('utf-8') if isinstance(value, bytes) else str(value)


def read_grid(grid, rows, expected_sha):
    by_scene = {}
    raw_projection = []
    for row in rows:
        anchor_key = key(row['recording_id'], row['actual_anchor_timestamp_us'], grid['converted_sdc_identity'])
        sid = row['start_token']
        if not sid or any(ch not in '0123456789abcdef' for ch in sid) or sid in by_scene:
            raise ValueError('duplicate or malformed source scene identity')
        by_scene[sid] = anchor_key
        raw_projection.append([anchor_key, sid, row['start_timestamp_us']])
    digest = hashlib.sha256(json.dumps(raw_projection, ensure_ascii=False, separators=(',', ':')).encode('utf-8')).hexdigest()
    if digest != expected_sha:
        raise ValueError('rehearsal identity projection differs from the independent enumerator')
    return by_scene


def run(grid_path, source_rows, scene_sums, scene_root, h5_path, eligibility_path, counts_path, expected_identity_sha, output, expected_h5_sha):
    grid = json.loads(grid_path.read_bytes())
    rows = json.loads(source_rows.read_bytes())['rows']
    by_scene = read_grid(grid, rows, expected_identity_sha)
    sums = {name: sha for sha, name in (line.split() for line in scene_sums.read_text(encoding='utf-8').splitlines())}
    e = module(eligibility_path, '0de573016638ddb4315b7961d1611565926fba933c0290946f9846e9f2727945', 'registered_eligibility')
    c = module(counts_path, 'c5a099e586dbe35f20f7b4c1915459c36451b5991524f6dafdec3cd0ad1d23f9', 'registered_counts')
    # expected_h5_sha: required last command-line argument (CL999B supplement 02 item 1; was a fixed rehearsal digest)
    if file_sha(h5_path) != expected_h5_sha:
        raise ValueError('H5 digest differs from the expected digest given on the command line')

    selected = []
    classification = {'mask_checked': 0, 'mask_bits_checked': 0, 'bit_differences': 0, 'partial_excluded': 0,
                      'qualified': 0, 'replaceable': 0, 'source_eligibility_failed': 0}
    observed_keys = []
    scene_masks = {}
    with h5py.File(h5_path, 'r') as bound_h5:
        for group in bound_h5.values():
            center = text(group['center_objects_id'][()])
            if center != grid['converted_sdc_identity']:
                continue
            sid = text(group['scenario_id'][()])
            if sid not in by_scene:
                observed_keys.append(key('unbound-scene', 0, sid))
                continue
            observed_keys.append(by_scene[sid])
            if sid not in scene_masks:
                name = f'scenarios/sd_nuplan_v1.1_{sid}.pkl'
                path = scene_root / name
                if file_sha(path) != sums[name]:
                    raise ValueError('scene bytes differ from the CL968 243 scene receipt')
                with path.open('rb') as handle:
                    scene = pickle.load(handle)
                metadata = scene['metadata']
                valid = np.asarray(scene['tracks'][center]['state']['valid'])
                times = np.asarray(metadata['ts'])
                if (metadata['scenario_id'] != sid or metadata['sdc_id'] != center or valid.shape != (grid['scene_frames'],)
                        or times.shape != valid.shape or not np.isfinite(times).all()
                        or not np.array_equal(np.rint(times * 1_000_000).astype(np.int64),
                                              np.arange(len(times)) * grid['model_interval_us'])):
                    raise ValueError('bound converted scene identity or timing mismatch')
                limit = grid['eligibility_frames']
                result = e.ego_evaluation_eligibility({'metadata': {'sdc_id': center}, 'tracks': {center: {
                    'type': scene['tracks'][center]['type'], 'state': {'valid': valid[:limit]},
                }}}, np.rint(times[:limit] * 1_000_000).astype(np.int64).tolist())
                history, _ = c.history_validity(scene, 0)
                scene_masks[sid] = (result, c.window_counts(history, center)['N'])
            result, number_of_objects = scene_masks[sid]
            width = grid['score_frames']
            dataset = group['center_gt_trajs_mask']
            if dataset.ndim != 1 or dataset.shape[0] < width:
                raise ValueError('invalid authority mask shape')
            writer_bits = np.asarray(dataset[:width])
            source_bits = np.asarray(result['future_scoring_mask'])
            if source_bits.shape != (width,) or not np.isin(writer_bits, (0, 1)).all():
                raise ValueError('expected a 30-bit binary scoring mask')
            classification['mask_checked'] += 1
            classification['mask_bits_checked'] += width
            classification['bit_differences'] += int(np.count_nonzero(source_bits != writer_bits))
            qualified = bool(result['eligible'] and writer_bits.all())
            classification['qualified'] += qualified
            classification['source_eligibility_failed'] += not result['eligible']
            classification['partial_excluded'] += bool(result['eligible'] and not writer_bits.all())
            classification['replaceable'] += bool(qualified and number_of_objects > 14)
            selected.append({'key': by_scene[sid], 'qualified': qualified})
    counts = compare(by_scene.values(), observed_keys)
    print(json.dumps({'coverage': counts, **classification,
                      'expected_mask_checks': len(by_scene), 'expected_mask_bits': len(by_scene) * grid['score_frames'],
                      'expected_bit_differences': 0}, sort_keys=True))
    if not complete(counts) or classification['bit_differences']:
        return 2
    with output.open('x', encoding='utf-8') as handle:
        json.dump(sorted(selected, key=lambda item: item['key'].encode('utf-8')), handle, ensure_ascii=False)
    return 0


if __name__ == '__main__':
    grid, rows, sums, scenes, h5, eligibility, counts, expected, out, expected_h5 = sys.argv[1:]
    raise SystemExit(run(*(Path(x) for x in (grid, rows, sums, scenes, h5, eligibility, counts)), expected, Path(out), expected_h5))
