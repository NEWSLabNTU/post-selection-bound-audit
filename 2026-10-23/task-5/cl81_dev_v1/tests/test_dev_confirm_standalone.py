"""CL v0.81 P1(e) local tests of the standalone confirmation draft (no shell is started; real receipt, manifest,
HANDOFF, server config and serial_driver v4 devfilter_plan; fixture result rows)."""
import copy
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
T5 = Path(r'D:\Codex\2026-10-23\task-5')
sys.path[:0] = [str(HERE.parent / 'tools'), str(T5 / 'cl75_driver_v4')]
import dev_confirm_standalone_draft as DC  # noqa: E402
import handoff_binding as HB  # noqa: E402
import serial_driver as S  # noqa: E402  (read-only import, python -B)

RECEIPT = T5 / r'cl75_driver_v4\stage_c\evidence\receipt_reads\dev-v1_BATCH_RECEIPT.json'
MANIFEST = T5 / r'cl63_serial_driver\dev_inputs\dev_scene_manifest.json'
CONFIG = T5 / r'cl75_driver_v4\stage_b3\evidence\files\serial_config_v4.json'
DRYRUN = HERE.parent / 'evidence' / 'R14_DRYRUN_14_DRAFT.json'


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def main():
    out, ok = {}, True
    assert sha(RECEIPT) == '49df3b1b7524ad418624112f489a2c769bd02fa62bb2ff74f6f355339ff48eb6'
    assert sha(CONFIG) == '0fb017ff90be8f529b45283915c0c7e8d6a1308428351d98028096a5634d01c3'
    items = json.loads(RECEIPT.read_bytes())['dev']['ego_missing']
    man = json.loads(MANIFEST.read_bytes())
    scenes = {(s['recording_id'], int(s['actual_anchor_timestamp_us'])): s for s in man['scenes']}
    exc = [e for e in items if e['category'] == 'EXCEPTION_IN_NATIVE_LOG']
    dry = json.loads(DRYRUN.read_bytes())
    r14_real = {(r['scenario_id'], r['export_name']): r for r in dry['items']}

    # 1. start gate
    g = {}
    g['real_dryrun_unverified'] = DC.start_gate(items, r14_real, None)
    mapped = {k: dict(v, result='MAPPED') for k, v in r14_real.items()}
    ruling = {'ruling_id': 'TEST-ONLY', 'r14_items': [list(k) for k in mapped]}
    g['all_mapped_with_ruling'] = DC.start_gate(items, mapped, ruling)
    g['all_mapped_no_ruling'] = DC.start_gate(items, mapped, None)
    one_not = dict(mapped)
    k0 = next(iter(one_not))
    one_not[k0] = dict(one_not[k0], result='NOT_MAPPED')
    g['one_not_mapped'] = DC.start_gate(items, one_not, ruling)
    unexplained = copy.deepcopy(items)
    unexplained[0]['category'] = 'UNEXPLAINED'
    g['unexplained_present'] = DC.start_gate(unexplained, mapped, ruling)
    good = (len(g['real_dryrun_unverified']) == 14 and g['all_mapped_with_ruling'] == []
            and len(g['all_mapped_no_ruling']) == 14 and len(g['one_not_mapped']) == 1 and len(g['unexplained_present']) == 1)
    out['start_gate'] = {'ok': good, 'problem_counts': {k: len(v) for k, v in g.items()},
                         'real_first_problem': g['real_dryrun_unverified'][:1]}
    ok &= good

    # 2. residual binding (HANDOFF stop.close_held.residual), product read-only, ledger CLOSED_RESIDUAL
    b = HB.dev_residual_binding(HB.load_handoff(T5 / r'cl75_driver_v4\HANDOFF.json'))
    row = {'state': 'CLOSED_RESIDUAL', 'token': b['token'], 'actual_written_bytes': b['committed_residual_bytes'],
           'output_root': b['output_root']}
    tree = {'tree_state_sha256': b['tree_state_sha256']}
    r = {'clean': DC.residual_problems(b, tree, row, []),
         'tree_differs': DC.residual_problems(b, {'tree_state_sha256': '0' * 64}, row, []),
         'ledger_held': DC.residual_problems(b, tree, dict(row, state='HELD'), []),
         'ledger_bytes_differ': DC.residual_problems(b, tree, dict(row, actual_written_bytes=1), []),
         'process_references': DC.residual_problems(b, tree, row, [{'pid': 7, 'reasons': ['fd:3']}]),
         'refs_check_unavailable': DC.residual_problems(b, tree, row, None),
         'null_binding': DC.residual_problems({'tree_state_sha256': None}, tree, row, [])}
    good = r['clean'] == [] and all(len(v) >= 1 for k, v in r.items() if k != 'clean')
    out['residual'] = {'ok': good, 'problem_counts': {k: len(v) for k, v in r.items()}}
    ok &= good

    # 3. request for all 783, not 14
    req = DC.request_all(items, scenes, '/mnt/disk1/thsxw/unitraj_av2_v1/data/scenarionet/task_D_dev_anchors_2026-10-23_v1')
    good = (len(req) == 783 and [x['export_name'] for x in req] == [e['export_name'] for e in items]
            and all(x['mapping_dir'] == 'scenarios' for x in req) and sum(1 for x in req if (x['scenario_id'], x['export_name']) in r14_real) == 14)
    out['request_all'] = {'ok': good, 'count': len(req), 'mapping_dirs': sorted({x['mapping_dir'] for x in req})}
    ok &= good

    # 4. plan: unchanged devfilter_plan, write domain = control-dir folder only
    cfg = json.loads(CONFIG.read_bytes())
    entry = next(e for e in cfg['sequence'] if e['batch_id'] == 'dev-v1')
    bcfg = S.batch_cfg(cfg, entry, 0)
    devdir = Path(cfg['control_dir']) / 'dev_confirm' / b['token'] / 'run-TEST'
    plan, worker = DC.plan_for(S, bcfg, req, devdir)
    sh = plan['shell']
    good = (plan['role'] == 'DEVFILTER' and len(plan['devfilter']['scenes']) == 783
            and sh['writable_dirs'] == [str(devdir)] and entry['output_root'] not in json.dumps(sh)
            and plan['devfilter']['output'] == str(devdir / 'dev_filter_result.json')
            and sh['rlimit_fsize_bytes'] == cfg['devfilter_rlimit_fsize_bytes']
            and worker[-1].endswith('dev_filter_confirm.py'))
    out['plan'] = {'ok': good, 'scenes': len(plan['devfilter']['scenes']), 'writable_dirs': sh['writable_dirs'],
                   'rlimit_fsize_bytes': sh['rlimit_fsize_bytes'], 'worker': worker}
    ok &= good

    # 5. post-processing: two separate records, both may hold; nothing confirmed by default
    def row_for(x, verdict, **inp):
        base = {'type': 'VEHICLE', 'valid_length': 81, 'track_length': 81, 'moving_distance': 5.0, 'valid_at_current': 1.0,
                'current_time_index': 20}
        base.update(inp)
        return {'export_name': x['export_name'], 'scenario_id': x['scenario_id'], 'sdc_id': x['sdc_id'], 'verdict': verdict,
                'filter_invoked': verdict in ('EGO_DROPPED', 'EGO_KEPT'), 'sdc_filter_input': base if verdict in ('EGO_DROPPED', 'EGO_KEPT') else None,
                'preprocess_error': 'TypeError: x' if verdict == 'ERROR' else None}
    rows = [row_for(x, 'EGO_DROPPED', moving_distance=0.4) for x in req]
    rows[1] = row_for(req[1], 'EGO_DROPPED', moving_distance=0.4, valid_at_current=0.0)   # both conditions at once
    rows[2] = row_for(req[2], 'EGO_KEPT')
    rows[3] = row_for(req[3], 'FILTER_NOT_INVOKED')
    rows[4] = row_for(req[4], 'ERROR')
    rows[5] = row_for(req[5], 'EGO_DROPPED')                       # dropped, but no derivable reason
    rows[6] = dict(row_for(req[6], 'EGO_DROPPED', moving_distance=0.4), sdc_id='other')  # id mismatch
    recs, probs = DC.post_rows(items, req, rows)
    r1 = recs[1]
    good = (probs == [] and recs[0]['confirmed_filter_drop'] and recs[0]['filter']['reason_codes_derived_from_recorded_input'] == ['F_VEHICLE_MOVING_DISTANCE_LT_2M']
            and r1['confirmed_filter_drop'] and r1['anchor_step']['valid_at_anchor'] is False
            and r1['filter']['reason_codes_derived_from_recorded_input'] == ['F_VEHICLE_MOVING_DISTANCE_LT_2M', 'F_NOT_VALID_AT_ANCHOR']
            and all(recs[k]['blocked'] for k in (2, 3, 4, 5, 6)) and recs[5]['filter']['consistency'] == 'DROPPED_WITHOUT_DERIVED_REASON'
            and sum(not x['blocked'] for x in recs) == 783 - 5)
    out['post_rows'] = {'ok': good, 'record_both_conditions': r1, 'blocked_indices': [k for k, x in enumerate(recs) if x['blocked']]}
    ok &= good
    # no result rows at all -> every one of the 783 stays blocked (769 are not confirmed by default)
    recs0, probs0 = DC.post_rows(items, req, [])
    good = len(probs0) == 1 and all(x['blocked'] for x in recs0) and len(recs0) == 783
    out['no_results_all_blocked'] = {'ok': good, 'blocked': sum(x['blocked'] for x in recs0),
                                     'filter_silent_blocked': sum(x['blocked'] for x in recs0 if x['receipt_category'] == 'FILTER_SILENT')}
    ok &= good
    shuffled = list(reversed(rows))
    recs1, probs1 = DC.post_rows(items, req, shuffled)
    good = probs1 == ['result rows do not match the request order'] and all(x['blocked'] for x in recs1)
    out['order_mismatch_all_blocked'] = {'ok': good}
    ok &= good
    out['status'] = 'PASS' if ok else 'FAIL'
    print(json.dumps(out, indent=1, ensure_ascii=False, default=str))
    return 0 if ok else 1


if __name__ == '__main__':
    raise SystemExit(main())
