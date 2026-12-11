"""Dev derived inputs and the config template, checked with the unchanged code that will consume them.

1. build_dev_inputs.build() reproduces both files byte for byte and the SHAs recorded in DEV_INPUTS.json.
2. dev_scene_manifest.json rows have exactly the writer's MANIFEST_FIELDS (run_full_autobot_h5, unchanged),
   unique identities/names, export_name == 'sd_nuplan_v1.1_<scenario_id>.pkl'.
3. The unchanged writer's full_sample (run_full_autobot_h5) and the unchanged E build_expectations
   (frozen_sample_expectations) read dev_targets_ego.csv.gz + the dev cbound as start tokens:
   2,915 anchors, 2,915 expected ego targets, every anchor carries a start_token (checker takes the
   EXISTING_FROZEN_START_TOKEN path, so model_timestamps_sha256 is never compared).
4. SERIAL_CONFIG_TEMPLATE.json: serial_driver.load_config refuses it (14 unbound file_list SHAs); finalize_config
   binds exactly those items and nothing else; the dev entry carries the reviewed numbers.
   (CL v0.72: the template checked is launch_v0_72/SERIAL_CONFIG_TEMPLATE_v0_72.json, 18 unbound items.)"""
import collections
import gzip
import csv
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
S0_CODE = Path(r'D:\Codex\2026-10-23\task-5\cl61_h5_contract\stage0\code')
E_DIR = Path(r'D:\Codex\2026-10-23\task-5\task_D_batch6_index_gate_native_v0_6\package\E')
sys.path[:0] = [str(ROOT / 'dev_inputs'), str(ROOT / 'config'), str(ROOT), str(S0_CODE), str(E_DIR)]
import build_dev_inputs as B  # noqa: E402
import finalize_config  # noqa: E402
import serial_driver as S  # noqa: E402
import run_full_autobot_h5 as R  # noqa: E402  (unchanged stage-0 writer entry; pure-Python parts only)
from frozen_sample_expectations import build_expectations  # noqa: E402  (unchanged E)


def sha(b): return hashlib.sha256(b).hexdigest()


def main():
    out = {}
    record = json.loads((ROOT / 'dev_inputs/DEV_INPUTS.json').read_text(encoding='utf-8'))
    manifest_raw, targets_raw, inputs, checks, n = B.build()
    assert manifest_raw == (ROOT / 'dev_inputs/dev_scene_manifest.json').read_bytes()
    assert targets_raw == (ROOT / 'dev_inputs/dev_targets_ego.csv.gz').read_bytes()
    assert sha(manifest_raw) == record['outputs']['dev_scene_manifest.json']['sha256']
    assert sha(targets_raw) == record['outputs']['dev_targets_ego.csv.gz']['sha256']
    assert record['generator']['sha256'] == sha((ROOT / 'dev_inputs/build_dev_inputs.py').read_bytes())
    out['reproducible'] = {'dev_scene_manifest.json': sha(manifest_raw), 'dev_targets_ego.csv.gz': sha(targets_raw)}
    out['join_checks'] = checks

    manifest = json.loads(manifest_raw)
    rows = collections.OrderedDict()
    for row in manifest['scenes']:
        assert set(row) == R.MANIFEST_FIELDS and type(row['actual_anchor_timestamp_us']) is int
        assert row['export_name'] == 'sd_nuplan_v1.1_%s.pkl' % row['scenario_id'] == row['path'].rsplit('/', 1)[1]
        assert row['export_name'] not in rows
        rows[row['export_name']] = row
    assert manifest['batch_id'] == 'dev-v1' and len(rows) == 2915
    assert len({(r['recording_id'], r['actual_anchor_timestamp_us']) for r in rows.values()}) == 2915

    plan = {'batch_id': 'dev-v1', 'a_targets': {'path': str(ROOT / 'dev_inputs/dev_targets_ego.csv.gz'), 'sha256': sha(targets_raw)},
            'start_tokens': {'path': str(B.CBOUND), 'sha256': B.EXPECTED['cbound']}}
    sample, identities = R.full_sample(plan, rows)
    expected = build_expectations(a_list=Path(plan['a_targets']['path']), a_sha256=plan['a_targets']['sha256'], sample=sample,
                                  batch_id='dev-v1', batch_identities={tuple(x) for x in identities})
    assert len(sample['anchors']) == 2915 and all('start_token' in a for a in sample['anchors'])
    assert (expected['anchor_count'], expected['target_count'], expected['expected_ego_training_targets']) == (2915, 2915, 2915)
    assert {t for _, _, t in expected['training_identities']} == {'ego'}
    by_sid = {r['scenario_id']: r for r in rows.values()}
    assert all(a['start_token'] in by_sid for a in sample['anchors'])
    out['unchanged_writer_reads_dev_inputs'] = {
        'full_sample_anchors': len(sample['anchors']), 'anchors_with_start_token': sum('start_token' in a for a in sample['anchors']),
        'expected_targets': expected['target_count'], 'expected_ego': expected['expected_ego_training_targets'],
        'checker_path': 'EXISTING_FROZEN_START_TOKEN (needs_binding False)'}

    with gzip.open(ROOT / 'dev_inputs/dev_targets_ego.csv.gz', 'rt', encoding='utf-8-sig', newline='') as handle:
        trows = list(csv.DictReader(handle))
    cb = {r['start_token']: r for r in json.loads(B.CBOUND.read_bytes())['rows']}
    assert all(t['model_timestamps_sha256'] == cb[s['scenario_id']]['expected_timestamps_sha256']
               for t, s in zip(trows, manifest['scenes']))
    out['model_timestamps_sha256_source'] = 'dev cbound expected_timestamps_sha256 for 2915/2915 rows (substitute source)'

    # CL v0.72: the current template is launch_v0_72/SERIAL_CONFIG_TEMPLATE_v0_72.json (order 7-20, dev, 2-5, 1)
    template = json.loads((ROOT / 'launch_v0_72/SERIAL_CONFIG_TEMPLATE_v0_72.json').read_text(encoding='utf-8'))
    sampled = [i for i, e in enumerate(template['sequence']) if e['sample']]
    missing = S.unbound(template)
    assert missing == template['preflight_required']['items'] and len(missing) == len(sampled) == 18
    raw = json.dumps(template).encode()
    tpath = HERE / '_template_copy.json'
    tpath.write_bytes(raw)
    try:
        try:
            S.load_config(tpath, sha(raw))
            raise AssertionError('template must be refused')
        except SystemExit as exc:
            out['template_refused'] = str(exc)[:120]
    finally:
        tpath.unlink()   # test scratch file only
    pre = {'file_sha256': {e['sample']['file_list']['path']: sha(e['batch_id'].encode()) for e in template['sequence'] if e['sample']}}
    final = finalize_config.finalize(template, pre)
    assert S.unbound(final) == [] and final['status'] == 'BOUND_FOR_REVIEW'
    diff = [i for i, (a, b) in enumerate(zip(template['sequence'], final['sequence'])) if a != b]
    assert diff == sampled
    for i in sampled:
        a, b = template['sequence'][i], final['sequence'][i]
        a2 = json.loads(json.dumps(a))
        a2['sample']['file_list']['sha256'] = b['sample']['file_list']['sha256']
        assert a2 == b
    for bad in ({'file_sha256': dict(list(pre['file_sha256'].items())[1:])},
                {'file_sha256': dict(pre['file_sha256'], **{'/x/file_list.pkl': '0' * 64})}):
        try:
            finalize_config.finalize(template, bad)
            raise AssertionError('incomplete or extra preflight must be refused')
        except ValueError:
            pass
    dev = next(e for e in template['sequence'] if e['batch_id'] == 'dev-v1')
    assert [e['batch_id'] for e in template['sequence']] == S.ORDER
    assert dev['reservation_targets'] == 29733 and dev['targets'] == 2915 and dev['sample'] is None
    assert dev['a_targets']['sha256'] == sha(targets_raw) and dev['scene_manifest']['sha256'] == sha(manifest_raw)
    assert dev['commit_tokens']['recordings'] == ['1ee9399285ba49c193dea19226950b7d']
    import d_parent as D  # unchanged stage-0 formula
    out['template'] = {'unbound_items': len(missing), 'finalize_binds_only_those': True,
                       'dev_reservation_targets': dev['reservation_targets'],
                       'dev_reservation_bytes': S.reservation_of(dev, D)}
    out['status'] = 'PASS'
    print(json.dumps(out, sort_keys=True, indent=1))


if __name__ == '__main__':
    main()
