"""Package the single-window SDK readbacks; never read scenes or repeat cache tests.

python -B package_increment.py
python -B package_increment.py --verify
"""
import argparse
import hashlib
import json
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
REAL = HERE.parent
ROOT = next(p for p in HERE.parents if (p / 'cl722_mtr_trial_dispatch').is_dir())
REQUESTS = (
    (5545, '241', 'locate_registered_source_241.sh', 'dda4cca69d1736753587e891252191a07e20530b0f72efbe5af2c9b544573707'),
    (5546, '241', 'resolve_relocated_catalogue_241.sh', '6ae100f7176e16a867bcb82dc3e4f466f5c8e9a474474a0d77191c95301104d2'),
    (5547, '243', 'locate_raw_catalogue_243.sh', '09e2f0344866099995ac276650531ebaef1a27ad17ba5eb415c3363b6ab1ec9a'),
    (5548, '243', 'inspect_conversion_metadata_243.sh', 'b89103aee6316eabecdaf4202a888da77689a090d522795f663cb46cbe6c783c'),
    (5549, '243', 'extract_fixed_history_map_243.sh', 'b15bb06baaaee0dde689ffcddee25f08ba469056da797df2e432c2a0beb9c2e5'),
    (5550, '243', 'inspect_order_metadata_producer_243.sh', '057ee4d8ced3f849f3b1f94176cb9760169b6c95841fc32f85940a203192a481'),
    (5551, '243', 'read_original_order_metadata_243.sh', 'aeb954c64ed28986775341a10d9bf152eb189f9e773e7972964e5a74087d9b84'),
    (5552, '243', 'bind_static_map_identity_243.sh', 'dcbd67f81597db6f8e10dc36e0619d8acea5f5d2f7c270a41a1f2518bf97cbaa'),
)


def sha(b):
    return hashlib.sha256(b).hexdigest()


def dump(name, value):
    (HERE / name).write_text(json.dumps(value, indent=2, ensure_ascii=False, allow_nan=False) + '\n', encoding='utf-8')


def receipts(archive=False):
    rows = []
    for number, site, script, digest in REQUESTS:
        name = f'{number:04d}_10.4.42.{site}'
        original = ROOT / 'cl131_post_seed2_tools/phase_b/ssh_log' / name
        dest = HERE / 'receipts' / name
        if archive:
            dest.mkdir(parents=True, exist_ok=True)
            for filename in ('request.txt', 'stdout.txt', 'stderr.txt', 'meta.json'):
                (dest / filename).write_bytes((original / filename).read_bytes())
        meta = json.loads((dest / 'meta.json').read_bytes())
        assert meta['n'] == number and meta['host'] == f'10.4.42.{site}' and meta['rc'] == 0
        assert meta['request_sha256'] == digest == sha((HERE / script).read_bytes())
        assert sha((dest / 'request.txt').read_text(encoding='utf-8').encode()) == digest
        for stream in ('stdout', 'stderr'):
            assert sha((dest / f'{stream}.txt').read_bytes()) == meta[f'{stream}_sha256']
        rows.extend(json.loads(s) for s in (dest / 'stdout.txt').read_text().splitlines())
    return rows


def extract(rows):
    one = lambda kind: next(r for r in rows if r['kind'] == kind)
    h, m, order = one('history'), one('static_map'), one('original_source_order')
    ids = order['ordered_object_ids']
    assert len(ids) == 207 and len(set(ids)) == 207
    assert h['registered_row']['start_token'] == 'd82968fd52805109'
    assert h['registered_row']['actual_anchor_timestamp_us'] == 1620928605001142
    assert len(h['frames']) == 21
    ids_to_row = {oid: i for i, oid in enumerate(ids)}
    assert 'ego' in ids_to_row and '351ca0a1b36c533a' in ids_to_row and '02f8f8a4aaf75bcb' in ids_to_row
    n, t = len(ids), len(h['frames'])
    arrays = {'object_ids': np.asarray(ids), 'timestamps_us': np.asarray([f['timestamp_us'] for f in h['frames']], dtype=np.int64),
              'position': np.zeros((n, t, 3)), 'heading': np.zeros((n, t)), 'velocity': np.zeros((n, t, 2)),
              'valid': np.zeros((n, t), dtype=bool),
              **{k: np.zeros((n, t, 1)) for k in ('length', 'width', 'height')}}
    metadata = [dict(source_row=i, object_id=oid, converted_type=None, type_known_from_history=False) for i, oid in enumerate(ids)]
    unsupported = set()
    observed_all = set()
    for j, frame in enumerate(h['frames']):
        assert arrays['timestamps_us'][j] <= 1620928605001142
        assert frame['frame_index'] == j
        observations = [dict(object_id='ego', converted_type='VEHICLE', state=dict(frame['ego']['state'], velocity=frame['ego']['converted_backward_velocity']))]
        for obj in frame['objects']:
            observed_all.add(obj['object_id'])
            if obj['converted_type'] is None:
                unsupported.add(obj['object_id'])
                assert obj['object_id'] not in ids_to_row
            else:
                assert obj['object_id'] in ids_to_row
                observations.append(obj)
        for obj in observations:
            i = ids_to_row[obj['object_id']]
            state = obj['state']
            assert not arrays['valid'][i, j]
            assert metadata[i]['converted_type'] in (None, obj['converted_type'])
            metadata[i].update(converted_type=obj['converted_type'], type_known_from_history=True)
            arrays['position'][i, j, :2] = state['position'][:2]
            arrays['heading'][i, j] = state['heading']
            arrays['velocity'][i, j] = state['velocity']
            arrays['valid'][i, j] = bool(state['valid'])
            for k in ('length', 'width', 'height'):
                arrays[k][i, j, 0] = state[k]
    history_valid = arrays['valid'].any(axis=1)
    assert int(history_valid.sum()) == 136
    assert np.all(np.diff(arrays['timestamps_us']) > 0)
    assert arrays['timestamps_us'][-1] == 1620928605001142
    assert m['scene_center'] == h['scene_center'] and len(m['features']) == 608
    assert m['route_correction_error'] is None and m['complete_pre_model_extraction']
    for item in metadata:
        i = item['source_row']
        item.update(valid_history_frames=int(arrays['valid'][i].sum()), history_observed=bool(history_valid[i]))
    facts = dict(original_source_rows=n, history_frames=t, history_observed_source_rows=int(history_valid.sum()),
                 history_unobserved_source_rows=int((~history_valid).sum()), raw_observed_non_ego_ids=len(observed_all),
                 unsupported_raw_ids=len(unsupported), static_map_features=len(m['features']), ego_source_row=ids_to_row['ego'],
                 remove_source_row=ids_to_row['351ca0a1b36c533a'], insert_source_row=ids_to_row['02f8f8a4aaf75bcb'])
    return h, m, order, arrays, metadata, facts


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--verify', action='store_true')
    args = p.parse_args()
    supplement = REAL / 'SUPPLEMENT_RAW_HISTORY_ROUTE.md'
    digest = sha(supplement.read_bytes())
    assert digest == 'b468bb353b990899fe7f3835951c34c72f0a3b9284e51ed5457e8c22efd90047'
    gate = (REAL / 'CLAIMS_SUPPLEMENT_RAW_HISTORY_ROUTE.txt').read_text()
    assert digest in gate and gate.rstrip().endswith('RESULT: PASS')
    rows = receipts(not args.verify)
    h, m, order, arrays, metadata, facts = extract(rows)
    loaded = next(r for r in rows if r['kind'] == 'loaded_sources')
    map_identity = next(r for r in rows if r['kind'] == 'static_map_identity')
    assert map_identity['sha256'] == 'f1509eeed9c1c96e1cddf1c5f6d71f7ab9eed8f895de59ab36132308708e8937'
    assert map_identity['metadata_sha256'] == m['metadata_sha256']
    assert map_identity['gpkg_path'] == m['gpkg_path']
    if not args.verify:
        dump('REGISTERED_ROW.json', h['registered_row'])
        dump('HISTORY_FRAMES.json', h)
        dump('STATIC_MAP.json', m)
        dump('ORIGINAL_SOURCE_ORDER.json', order)
        dump('TRACK_METADATA.json', dict(rows=metadata, historical_arrays='SCENE_HISTORY.npz',
             unobserved_policy='Original source rows without any history observation have zero validity and zero history arrays; type stays unknown. No post-anchor state was queried to fill them.'))
        np.savez(HERE / 'SCENE_HISTORY.npz', **arrays)
        dump('SOURCE_BINDING.json', dict(loaded_sources=loaded, static_map_identity=map_identity,
            original_summary_sha256=order['source_sha256'],
            original_summary_bound_by='Original dev_final_reconciliation.json outputs.hashes.dataset_summary.pkl',
            history_selection='Existing SDK bounded sampler [registered start, actual anchor], subsample interval 2; token-selective ego/objects; no future waypoint sampling.',
            original_order='Existing metadata.object_summary dictionary keys preserved by SD.update_summaries tracks.items() and production metadata serialization.',
            map_initialization='Process-local GPKGMapsDB object with existing local-store fields; skips eager all-city constructor and directory ensure. Existing NuPlanMap and converter extraction methods unchanged.',
            map_input_scope='Complete original converter 500m static extraction before model preprocessing, not the whole city and not the clipped cached map.',
            original_process_limit='Current loaded converter matches archived Task D/CL179 source digest; the original process loaded-code receipt was not found in the inspected original logs. Byte equality to the mixed scene was not tested.'))
        dump('CONVERSION_METADATA.json', [r for r in rows if r['kind'] in ('conversion_reconciliation','conversion_log_edges','summary_reader_code')])
        dump('DELIVERY_FACTS.json', facts)
    with np.load(HERE / 'SCENE_HISTORY.npz', allow_pickle=False) as z:
        assert set(z.files) == set(arrays)
        for key, a in arrays.items():
            assert z[key].dtype == a.dtype and z[key].shape == a.shape and z[key].tobytes() == a.tobytes()
    for name, data in [('HISTORY_FRAMES.json',h),('STATIC_MAP.json',m),('ORIGINAL_SOURCE_ORDER.json',order),('DELIVERY_FACTS.json',facts)]:
        assert json.loads((HERE / name).read_bytes()) == data
    checks = dict(status='PASS_RAW_HISTORY_STATIC_MAP_AND_RECORDED_SOURCE_ORDER', facts=facts,
                  max_observation_timestamp_us=int(arrays['timestamps_us'][-1]), scene_opened=False,
                  full_conversion_run=False, cached_history_comparisons_repeated=False,
                  ordered_summary_source_authenticated=True, map_matches_archived_gpkg_digest=True,
                  original_process_loaded_code_receipt_recovered=False,
                  unknown_type_rows_are_history_invalid=all(r['history_observed'] or not r['type_known_from_history'] for r in metadata))
    if args.verify:
        assert checks == json.loads((HERE / 'READBACK.json').read_bytes())
        manifest = json.loads((HERE / 'PACKET_MANIFEST.json').read_bytes())
        for rel, entry in manifest['files'].items():
            path = HERE / rel
            assert path.stat().st_size == entry['bytes'] and sha(path.read_bytes()) == entry['sha256']
    else:
        dump('READBACK.json', checks)
        excluded = {'PACKET_MANIFEST.json','HANDOFF.md','PUBLICATION.json'}
        files = {p.relative_to(HERE).as_posix():dict(bytes=p.stat().st_size,sha256=sha(p.read_bytes()))
                 for p in sorted(HERE.rglob('*')) if p.is_file() and p.name not in excluded and not p.name.startswith('CLAIMS_')}
        dump('PACKET_MANIFEST.json', dict(schema='cl722-incremental-raw-history-v1', files=files,
             exclusions='Manifest, handoff, claims receipt and publication are bound separately.'))
    print(json.dumps(checks))


if __name__ == '__main__':
    main()
