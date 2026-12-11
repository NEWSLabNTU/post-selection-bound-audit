"""CL v0.66 local tests: batch 1 derived manifest and the 20-batch config template, checked with the unchanged code.

1. build_batch1_manifest.build() reproduces batch1_scene_manifest.json byte for byte (twice) and the SHA in BATCH1_INPUTS.json.
2. Rows carry exactly the writer's MANIFEST_FIELDS; 1,416 unique identities/names; export_name rule.
3. The unchanged writer's full_sample (run_full_autobot_h5) and the unchanged E build_expectations read the manifest with
   the cbound as start tokens and A 355221cd: 1,416 anchors, 15,772 expected targets, every anchor has a start_token.
4. SERIAL_CONFIG_TEMPLATE_v0_72.json (CL v0.72 successor of SERIAL_CONFIG_TEMPLATE_1_5.json): order 7-20, dev, 2-5, 1; 18 unbound file_list SHAs (driver refuses it); once those are
   bound the new driver's load_config accepts it; batch 1 is the only NOT_APPLICABLE train batch and has no sample;
   batches 2-5 carry their sample bindings; code_sha256 equals the files on disk; future obligations fall to 0."""
import collections
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
B15 = HERE.parent
ROOT = B15.parent
S0_CODE = Path(r'D:\Codex\2026-10-23\task-5\cl61_h5_contract\stage0\code')
S1R2_CODE = Path(r'D:\Codex\2026-10-23\task-5\cl61_h5_contract\stage1r2\code')
E_DIR = Path(r'D:\Codex\2026-10-23\task-5\task_D_batch6_index_gate_native_v0_6\package\E')
A_LOCAL = Path(r'D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23\task_A\outputs\full_v1_0_2_final'
               r'\train_anchors_stride_02s_cap500.csv.gz')
sys.path[:0] = [str(B15), str(ROOT / 'config'), str(ROOT), str(S0_CODE), str(E_DIR)]
import build_batch1_manifest as M  # noqa: E402
import finalize_config  # noqa: E402
import serial_driver as S  # noqa: E402
import d_parent as D  # noqa: E402  (unchanged stage-0 formula)
import run_full_autobot_h5 as R  # noqa: E402  (unchanged stage-0 writer entry; pure-Python parts only)
from frozen_sample_expectations import build_expectations  # noqa: E402  (unchanged E)

B1 = 'train-s02-batch-0001'


def sha(b): return hashlib.sha256(b).hexdigest()


def main():
    out = {}
    record = json.loads((B15 / 'BATCH1_INPUTS.json').read_text(encoding='utf-8'))
    raw1, _, checks, n = M.build()
    raw2 = M.build()[0]
    on_disk = (B15 / 'batch1_scene_manifest.json').read_bytes()
    assert raw1 == raw2 == on_disk and sha(on_disk) == record['outputs']['batch1_scene_manifest.json']['sha256']
    assert record['generator']['sha256'] == sha((B15 / 'build_batch1_manifest.py').read_bytes())
    out['batch1_manifest_reproducible'] = {'sha256': sha(on_disk), 'builds_compared': 2, 'rows': n}
    out['batch1_join_checks'] = checks

    manifest = json.loads(on_disk)
    rows = collections.OrderedDict()
    for row in manifest['scenes']:
        assert set(row) == R.MANIFEST_FIELDS and type(row['actual_anchor_timestamp_us']) is int
        assert row['export_name'] == 'sd_nuplan_v1.1_%s.pkl' % row['scenario_id'] == row['path'].rsplit('/', 1)[1]
        assert row['export_name'] not in rows
        rows[row['export_name']] = row
    assert manifest['batch_id'] == B1 and len(rows) == 1416
    assert len({(r['recording_id'], r['actual_anchor_timestamp_us']) for r in rows.values()}) == 1416

    plan = {'batch_id': B1, 'a_targets': {'path': str(A_LOCAL), 'sha256': '355221cd865cfa03fc1959d44a4547501b1d8643c67dc0c5a2a7b20bedcc8fb3'},
            'start_tokens': {'path': str(M.CBOUND), 'sha256': M.EXPECTED['cbound']}}
    sample, identities = R.full_sample(plan, rows)
    expected = build_expectations(a_list=A_LOCAL, a_sha256=plan['a_targets']['sha256'], sample=sample, batch_id=B1,
                                  batch_identities={tuple(x) for x in identities})
    assert len(sample['anchors']) == 1416 and all('start_token' in a for a in sample['anchors'])
    assert (expected['anchor_count'], expected['target_count']) == (1416, 15772)
    out['unchanged_writer_reads_batch1'] = {'full_sample_anchors': 1416, 'anchors_with_start_token': 1416,
                                            'expected_targets': expected['target_count'],
                                            'expected_ego': expected['expected_ego_training_targets'],
                                            'checker_path': 'EXISTING_FROZEN_START_TOKEN (needs_binding False)'}

    tpl_raw = (ROOT / 'launch_v0_72/SERIAL_CONFIG_TEMPLATE_v0_72.json').read_bytes()  # CL v0.72 successor of the v0.66 template
    template = json.loads(tpl_raw)
    seq = template['sequence']
    by_id = {e['batch_id']: e for e in seq}
    assert [e['batch_id'] for e in seq] == S.ORDER and len(seq) == 20
    sampled = [i for i, e in enumerate(seq) if e['sample']]
    assert S.unbound(template) == template['preflight_required']['items'] and len(sampled) == 18
    assert template['section_1_1_not_applicable'] == [B1]
    assert [e['batch_id'] for e in seq if e['sample'] is None] == ['dev-v1', B1]
    assert [e['batch_id'] for e in seq if e.get('section_1_1') == 'NOT_APPLICABLE'] == ['dev-v1', B1]
    for name, digest in template['code_sha256'].items():
        path = (S1R2_CODE / name) if name == 'supervisor.py' else (ROOT / name) if name in (
            'serial_driver.py', 'dev_filter_confirm.py', 'verify_full_h5.py') else (S0_CODE / name)
        assert sha(path.read_bytes()) == digest, name
    b1 = by_id[B1]
    assert (b1['anchors'], b1['targets'], b1['conversion_binding']) == (1416, 15772, None)
    assert b1['scene_manifest']['sha256'] == sha(on_disk) and b1['start_tokens']['sha256'] == M.EXPECTED['cbound']
    assert b1['dataset_mapping']['sha256'] == M.EXPECTED['dataset_mapping']
    assert b1['commit_tokens']['recordings'] == ['3d00322a14e8425dafb207b91c030547'] and b1['commit_tokens']['index'] == []
    assert b1['commit_tokens']['expected_ledger']['3d00322a14e8425dafb207b91c030547'] == {
        'task_id': 'task-d-train-s02-batch-0001', 'stage': 'scenes',
        'output_root': '/mnt/disk1/thsxw/unitraj_av2_v1/data/scenarionet/train-s02-batch-0001'}
    for n_ in range(2, 6):
        e = by_id['train-s02-batch-%04d' % n_]
        assert e['sample']['compare'] is True and e['sample']['file_list']['sha256'] == 'PREFLIGHT_REQUIRED'
        assert len(e['commit_tokens']['index']) == 1 and e['commit_tokens']['source']['path'].endswith('/dispatch.result.json')

    tpath = HERE / '_tpl.json'
    try:
        tpath.write_bytes(tpl_raw)
        try:
            S.load_config(tpath, sha(tpl_raw))
            raise AssertionError('template must be refused')
        except SystemExit as exc:
            out['template_refused'] = str(exc)[:100]
        pre = {'file_sha256': {e['sample']['file_list']['path']: sha(e['batch_id'].encode()) for e in seq if e['sample']}}
        final = finalize_config.finalize(template, pre)
        fraw = json.dumps(final, sort_keys=True).encode()
        tpath.unlink()  # test scratch file only
        tpath.write_bytes(fraw)
        accepted = S.load_config(tpath, sha(fraw))  # the new driver's validation accepts the bound 20-batch config
        assert [e['batch_id'] for e in accepted['sequence']] == S.ORDER
    finally:
        if tpath.exists():
            tpath.unlink()  # test scratch file only
    out['bound_template_accepted_by_load_config'] = True

    futures = [S.future_obligations(seq, i, D) for i in range(20)]
    totals = [f['total'] for f in futures]
    assert all(a > b for a, b in zip(totals, totals[1:])) and totals[-1] == 0
    assert [i['batch_id'] for i in futures[0]['items']] == S.ORDER[1:]
    assert next(i for i in futures[0]['items'] if i['batch_id'] == 'dev-v1')['basis'].startswith('ESTIMATE')
    res = {e['batch_id']: S.reservation_of(e, D) for e in seq}
    assert res[B1] == ((((15772 * 684254 * 5 + 3) // 4) + 4095) // 4096) * 4096 + 512 * 1024 * 1024
    out['future_obligations_at_start'] = {e['batch_id'].replace('train-s02-', ''): t for e, t in zip(seq, totals)}
    out['reservations'] = {k.replace('train-s02-', ''): v for k, v in res.items()}
    out['template'] = {'sha256': sha(tpl_raw), 'entries': 20, 'unbound_items': 18, 'not_applicable_train': [B1]}
    out['status'] = 'PASS'
    print(json.dumps(out, sort_keys=True, indent=1))


if __name__ == '__main__':
    main()
