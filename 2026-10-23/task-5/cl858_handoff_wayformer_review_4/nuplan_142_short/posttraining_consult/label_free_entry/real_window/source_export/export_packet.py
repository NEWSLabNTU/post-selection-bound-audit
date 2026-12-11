"""Export the bound existing history cache; never open a remote scene or H5.

Run from any directory: python -B export_packet.py
Verify existing packet: python -B export_packet.py --verify
SSH calls are separate, archived read-only metadata requests, not replayed here.
"""
import argparse
import hashlib
import json
from pathlib import Path
import sys

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / 'cl722_mtr_trial_dispatch').is_dir())
REAL = HERE.parent
RUN = REAL / 'run_01'
WINDOW = '298784bfb6b5a050c0b127107902a38ff2ffe2903c09db4e63932dc2cc01aaac'
DISPATCH_SHA = 'b0f224f37ce8e9ddad324650e31153363326f96aab8f6a9f273f427fdf67f2b3'
INDEX_SHA = '7f5ba0c4f391312b862e34e53a885e9d707e7a82efe6b1038bde8a2619ebd90d'
SHARD_SHA = '32f59e41c9833adb48ed9a21e098b3215cae2ada6f7aa3ab2461011cdb0fe00a'
FIELDS = ('obj_trajs', 'obj_trajs_mask', 'obj_trajs_pos', 'obj_trajs_last_pos')
REQUESTS = (
    (5542, 'resolve_locator_241.sh', '82d3f5a0f036f58bc9a63370bc395fd4f7add097b29c6d629215923c08929149'),
    (5543, 'inspect_selective_catalogue_241.sh', '854609ca70068d745b014ea2971bc667f02e1abe8ad32c66a460883bdf8e2545'),
    (5544, 'inspect_projection_locators_241.sh', 'e27c1f970245c52933f63076cbbc7c7b277dad38052304244f1b697abb3388c2'),
)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def dump(name, value):
    (HERE / name).write_text(json.dumps(value, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')


def load_receipts(archive):
    rows = []
    for number, request, digest in REQUESTS:
        original = ROOT / 'cl131_post_seed2_tools/phase_b/ssh_log' / f'{number:04d}_10.4.42.241'
        dest = HERE / 'receipts' / original.name
        if archive:
            dest.mkdir(parents=True, exist_ok=True)
            for name in ('request.txt', 'stdout.txt', 'stderr.txt', 'meta.json'):
                (dest / name).write_bytes((original / name).read_bytes())
        meta = json.loads((dest / 'meta.json').read_bytes())
        assert meta['rc'] == 0 and meta['host'] == '10.4.42.241'
        assert meta['n'] == number and meta['request_sha256'] == digest
        assert sha((HERE / request).read_bytes()) == digest
        normalized = (dest / 'request.txt').read_text(encoding='utf-8').encode()
        assert sha(normalized) == digest
        for field in ('stdout', 'stderr'):
            assert sha((dest / (field + '.txt')).read_bytes()) == meta[field + '_sha256']
        rows.extend(json.loads(line) for line in (dest / 'stdout.txt').read_text().splitlines())
    return rows


def source():
    assert sha((REAL / 'DISPATCH_SOURCE_AND_LEDGER.md').read_bytes()) == DISPATCH_SHA
    gate = (REAL / 'CLAIMS_DISPATCH_SOURCE_AND_LEDGER_3.txt').read_text()
    assert DISPATCH_SHA in gate and 'RESULT: PASS' in gate
    assert sha((RUN / 'SOURCE_INDEX.json').read_bytes()) == INDEX_SHA
    raw = (RUN / 'SOURCE.npz').read_bytes()
    assert sha(raw) == SHARD_SHA
    idx = json.loads((RUN / 'SOURCE_INDEX.json').read_bytes())
    row, = [r for r in idx['windows'] if r['window_id'] == WINDOW]
    assert row['shard_sha256'] == SHARD_SHA
    assert row['key'] == dict(recording_id='2021.05.13.17.53.42_veh-35', anchor_us=1620928605001142, center_id='ego')
    assert row['slot_ids'][1] == '351ca0a1b36c533a'
    assert row['candidate_ids'][0] == '02f8f8a4aaf75bcb'
    with np.load(RUN / 'SOURCE.npz', allow_pickle=False) as z:
        keys = {p + f for p in ('s0_', 'cand_') for f in FIELDS}
        keys |= {'map_polylines', 'map_polylines_mask', 'track_index_to_predict'}
        assert set(z.files) == keys
        arrays = {k: z[k] for k in z.files}
        assert arrays['s0_obj_trajs'].shape == (32, 21, 39)
        assert arrays['cand_obj_trajs'].shape == (104, 21, 39)
    return idx, row, raw, arrays


def export():
    idx, row, raw, arrays = source()
    evidence = load_receipts(True)
    by = lambda kind: [r for r in evidence if r['kind'] == kind]
    bound = json.loads((ROOT / 'cl788_wayformer_ledger_stage_b/PRODUCTION_BINDINGS_CL788.json').read_bytes())['dev']
    manifest, = by('manifest_locator')
    assert manifest['sha256'] == bound['scene_manifest']['sha256']
    selected, = by('selected_window')
    assert selected['matches'] == 1
    producer, = by('producer_code')
    assert producer['sha256'] == bound['provenance_base_dataset']['sha256']
    code = producer['code'].encode()
    assert sha(code) == producer['sha256']
    (HERE / 'wayformer_producer_snapshot.py').write_bytes(code)
    config, = by('producer_config')
    assert config['sha256'] == bound['read_config']['sha256']
    dump('PRODUCER_CONFIG_READBACK.json', config)
    provenance, = by('native_slot_provenance')
    line, = provenance['selected']
    assert line['fields']['slot_object_ids'] == row['slot_ids']
    dump('NATIVE_SLOT_PROVENANCE.json', provenance)
    locator = dict(status='MIXED_SCENE_NOT_OPENED', manifest=manifest, selected_scene=selected['scenes'][0],
                   physical_stat=by('scene_stat_only')[0], production_metadata=[r for r in evidence if r['kind'].startswith('production_')],
                   scene_digest_verification='MANIFEST_DECLARATION_ONLY; scene bytes not read',
                   cache_to_raw_source_binding='NOT_REGENERATED; independent cache bindings retained verbatim')
    dump('SOURCE_LOCATOR.json', locator)
    dump('CACHE_INDEX_SELECTED.json', dict(schema=idx['schema'], K=idx['K'], slots=idx['slots'],
                                         bindings=idx['bindings'], windows=[row], original_full_index_sha256=INDEX_SHA))
    (HERE / 'CACHED_HISTORY_INPUTS.npz').write_bytes(raw)
    rosters = {}
    for label, prefix, ids in (('native_cache', 's0_', row['slot_ids']), ('outside_cache', 'cand_', row['candidate_ids'])):
        mask = arrays[prefix + 'obj_trajs_mask']
        rosters[label] = dict(order='POST_SELECTION_CACHE_ORDER; NOT ORIGINAL_SOURCE_ORDER',
                             array_prefix=prefix, rows=[dict(cache_row=i, object_id=oid,
                             valid_frame_count=int(mask[i].sum()), valid_frame_indices=np.flatnonzero(mask[i]).tolist())
                             for i, oid in enumerate(ids)])
    dump('ROW_ROSTERS.json', rosters)
    dump('WINDOW.json', dict(key=row['key'], window_id=WINDOW, scenario_id='d82968fd52805109',
        target=dict(object_id='ego', native_cache_row=0, track_index_to_predict=int(arrays['track_index_to_predict']),
                    absolute_anchor_pose=None, pose_status='NOT_SUPPLIED_BY_HISTORY_CACHE'),
        action=dict(remove_id=row['slot_ids'][1], insert_id=row['candidate_ids'][0], action_key=[2, 1, 0],
                    compact_remove_slot=1, insert_candidate_row=0, insert_tail_slot=31),
        time=dict(anchor_us=row['key']['anchor_us'], history_frames=21, anchor_frame_index=20,
                  per_frame_timestamps_us=None, timestamp_status='NOT_EXPORTED; no assumed uniform sampling'),
        coordinates=dict(cache='Producer-derived target-centric features; values preserved verbatim',
                         producer_rule='subtract center_xyz; rotate xy and velocity by negative center heading; subtract center heading',
                         producer_reference='wayformer_producer_snapshot.py transform_trajs_to_center_coords',
                         absolute_scene_origin=None, mtr_frame_binding='NOT_ESTABLISHED'),
        map=dict(artifact='CACHED_HISTORY_INPUTS.npz', keys=['map_polylines','map_polylines_mask'],
                 shape=list(arrays['map_polylines'].shape), complete_static_map=False,
                 status='WAYFORMER_PREPROCESSED_CLIPPED_MAP; not the complete pre-model input'),
        source_order=None, status='PARTIAL_RECOVERABLE_HISTORY; UPSTREAM_SOURCE_ORDER_AND_FULL_MAP_OPEN'))
    dump('MISSING_SOURCE_EVIDENCE.json', dict(status='PARTIAL',
        searched_scope='Named dev_cl133 catalogue, its source export scaffold and production metadata, bound Wayformer producer/config/provenance, existing local history-cache tools.',
        facts=['The manifest resolves to a mixed 81-frame scene, anchor at frame 20.',
               'The source scaffold exposes scenarios and dataset metadata; its runtime directories are cache/mpl/numba/tmp.',
               'The inspected producer calls read_scenario before preprocess; local cache_build calls unpickle_scene before history_only.',
               'The selected provenance saves post-filter/post-sort/truncated native IDs, not a complete original roster.',
               'No existing source-selective history and complete-map projection was identified in this inspected route. This is not a claim of a global absence.'],
        missing=['Original ordered source track IDs and rows before validity filtering, sorting and truncation, including history-invalid rows.',
                 'Raw valid observations with actual history timestamps and absolute target anchor pose / map coordinate convention.',
                 'Complete static map geometry and attributes before model preprocessing.',
                 'Source-to-cache binding regeneration; actual MTR producer/configuration and its native selection are a separate second-stage responsibility.'],
        acceptable_upstream_input='An existing approved single-window history-only export, or an existing selector that reads past-through-anchor and complete static map at source, preserving source iteration order and producer evidence.',
        forbidden_fallback='Do not load the mixed pickle and drop future afterwards. Do not merge native and outside cache IDs into purported source order.'))


def verify():
    _, row, raw, arrays = source()
    load_receipts(False)
    assert (HERE / 'CACHED_HISTORY_INPUTS.npz').read_bytes() == raw
    checks = {}
    with np.load(HERE / 'CACHED_HISTORY_INPUTS.npz', allow_pickle=False) as z:
        assert set(z.files) == set(arrays)
        for key, expected in arrays.items():
            actual = z[key]
            assert actual.shape == expected.shape and actual.dtype == expected.dtype
            assert actual.tobytes() == expected.tobytes()
            checks[key] = dict(shape=list(actual.shape), dtype=str(actual.dtype), byte_equal=True,
                              value_bytes_sha256=sha(actual.tobytes()))
    rosters = json.loads((HERE / 'ROW_ROSTERS.json').read_bytes())
    assert [r['object_id'] for r in rosters['native_cache']['rows']] == row['slot_ids']
    assert [r['object_id'] for r in rosters['outside_cache']['rows']] == row['candidate_ids']
    window = json.loads((HERE / 'WINDOW.json').read_bytes())
    assert window['source_order'] is None and not window['map']['complete_static_map']
    assert window['target']['absolute_anchor_pose'] is None and window['time']['per_frame_timestamps_us'] is None
    return dict(status='PASS_FOR_PARTIAL_CACHE_PACKET; FULL_SOURCE_EXPORT_OPEN', arrays=checks,
                native_cache_rows=len(row['slot_ids']), outside_cache_rows=len(row['candidate_ids']),
                remote_native_slot_provenance_equal=True, original_source_order_recovered=False,
                full_static_map_recovered=False, absolute_anchor_pose_recovered=False,
                actual_history_timestamps_recovered=False, mixed_scene_opened=False,
                invocation='python -B export_packet.py --verify')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    if args.verify:
        result = verify()
        manifest = json.loads((HERE / 'PACKET_MANIFEST.json').read_bytes())
        for rel, item in manifest['files'].items():
            p = HERE / rel
            assert p.stat().st_size == item['bytes'] and sha(p.read_bytes()) == item['sha256']
        assert result == json.loads((HERE / 'READBACK.json').read_bytes())
    else:
        export()
        result = verify()
        dump('READBACK.json', result)
        excluded = {'PACKET_MANIFEST.json', 'HANDOFF.md', 'PUBLICATION.json'}
        files = {p.relative_to(HERE).as_posix():dict(bytes=p.stat().st_size,sha256=sha(p.read_bytes()))
                 for p in sorted(HERE.rglob('*')) if p.is_file() and p.name not in excluded and not p.name.startswith('CLAIMS_')}
        dump('PACKET_MANIFEST.json', dict(schema='cl722-single-window-partial-source-packet-v1', files=files,
            exclusions='The manifest, handoff, claims receipt and publication record are bound separately, avoiding circular hashes.'))
    print(json.dumps(dict(status=result['status'], arrays=len(result['arrays']), native_rows=32, outside_rows=104)))


if __name__ == '__main__':
    main()
