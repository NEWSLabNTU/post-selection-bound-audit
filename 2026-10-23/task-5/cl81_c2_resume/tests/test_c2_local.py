"""CL v0.81 P2 local tests (no server).  Output wording: 快照演练 / 夹具测试 only.

A. The v4 driver (567968a6, unchanged, read-only import) on the C-2 draft config: load_config / start_problems refuse,
   and where.
B. Stage C's existing decide() (remote_stage_c 4cebace2) fed a C-2-shaped observation: which batch-9-specific
   criteria refuse it (the existing tool cannot be reused unchanged).
C. The C-2 criteria draft decide_c2(): one all-pass fixture, then one variant per criterion that must fail exactly
   that criterion; the four gates with the SAME formula (stage C four_gates) on a snapshot fixture: 09:07:41 ledger
   values (autobot_h5 stage, reservations of poll_020), the other two stages as recorded at the dev-v1 batch start,
   free = the dev-v1 batch-start statvfs value; plus branch fixtures (only B fails, both fail, stage cap fails,
   larger fresh isolation total used).  Hand arithmetic is checked independently of shared_budget."""
import copy
import hashlib
import json
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
C2 = HERE.parent
T5 = Path(r'D:\Codex\2026-10-23\task-5')
V4 = T5 / 'cl75_driver_v4'
sys.path[:0] = [str(C2), str(V4), str(V4 / 'stage_c'), str(T5 / r'cl61_h5_contract\stage0\code'),
                str(T5 / r'task_D_batch6_index_gate_native_v0_6\package\C')]
import serial_driver as S  # noqa: E402
import d_parent as D  # noqa: E402
import shared_budget  # noqa: E402
import cross_stage_ledger as C  # noqa: E402
import remote_decide_c2_draft as RD  # noqa: E402

CFG_PATH = C2 / 'SERIAL_CONFIG_C2_DRAFT.json'
CFG_RAW = CFG_PATH.read_bytes()
CFG_SHA = hashlib.sha256(CFG_RAW).hexdigest()
CFG = json.loads(CFG_RAW)
MANIFEST = json.loads((V4 / r'stage_b\evidence\PAYLOAD_MANIFEST.json').read_bytes())
HANDOFF = json.loads((V4 / 'HANDOFF.json').read_bytes())
POLL20 = json.loads((V4 / r'stage_c\evidence\polls\poll_020.json').read_bytes())
DEV_RX = json.loads((V4 / r'stage_c\evidence\receipt_reads\dev-v1_BATCH_RECEIPT.json').read_bytes())
M = RD.stage_c_module()
OLD_HELD_ROOT = '/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0001-autobot-sample-gate'


def payload():
    return {'config_sha256': CFG_SHA, 'code_files': MANIFEST['code_files'], 'inputs': MANIFEST['inputs'],
            'start': RD.PLAN[0], 'through': RD.PLAN[-1], 'old_held': '973eb53b534e4845af2ae608751484f2',
            'old_held_output_root': OLD_HELD_ROOT, 'accepted_token': CFG['acceptance'][0]['token'],
            'control_entries': POLL20['result']['control_listing'] + ['serial_config_c2.json'],
            'committed_9_20': {b['batch_id']: (b['token'], b['committed_bytes']) for b in HANDOFF['batches'] if b['batch_id'] != 'dev-v1'},
            'bound_count': len(M['bindings'](CFG))}


def snapshot_status():
    """ledger at 09:07:41 (poll_020 / HANDOFF ledger_final) + the two non-autobot stages as recorded at the dev-v1
    batch start (receipt steps[0]); reserve_free_bytes = the floor shared_budget requires."""
    led = POLL20['result']['ledger']
    st0 = DEV_RX['steps'][0]['result']['stages']
    rows = copy.deepcopy(led['run_tokens']) + copy.deepcopy(led['non_terminal'])
    rows.append({'token': CFG['acceptance'][0]['token'], 'state': 'CLOSED_RESIDUAL', 'stage': 'autobot_h5',
                 'reserved_bytes': 29266132992, 'actual_written_bytes': 23024943104,
                 'task_id': 'cl63-train-s02-batch-0008-autobot-full', 'output_root': CFG['acceptance'][0]['output_root'],
                 'component': 'c'})
    a = led['autobot_h5']
    return {'inflight_unwritten_bytes': led['inflight_unwritten_bytes'], 'reserve_free_bytes': shared_budget.FLOOR,
            'stages': {'autobot_h5': {'cap_bytes': a['cap_bytes'], 'committed_bytes': a['committed_bytes'],
                                      'fixed_overhead_bytes': a['fixed_overhead_bytes'], 'reserved_bytes': a['reserved_bytes']},
                       'scenes': {'cap_bytes': st0['scenes']['cap'], 'committed_bytes': st0['scenes']['committed'],
                                  'fixed_overhead_bytes': st0['scenes']['fixed'], 'reserved_bytes': 0},
                       'wayformer_h5': {'cap_bytes': st0['wayformer_h5']['cap'], 'committed_bytes': st0['wayformer_h5']['committed'],
                                        'fixed_overhead_bytes': st0['wayformer_h5']['fixed'], 'reserved_bytes': 0}},
            'reservations': rows}


FREE_FIXTURE = DEV_RX['steps'][0]['result']['free']   # statvfs at the dev-v1 batch start (stale; fixture only)
FRESH_FIXTURE = 40333881345                            # stage C preflight immutable read (LAUNCH_NOTES L49; fixture only)


def base_obs():
    pay = payload()
    code = {**{n: {'kind': 'f', 'mode': '0o100444', 'sha256': s} for n, s in pay['code_files'].items()},
            **{'inputs/' + n: {'kind': 'f', 'mode': '0o100444', 'sha256': s} for n, s in pay['inputs'].items()},
            'inputs': {'kind': 'd', 'mode': '0o40755'}}
    return {'nvidia_smi': {'returncode': 0}, 'config': {'sha256': CFG_SHA}, 'load_config': 'ok', 'code_listing': code,
            'control_listing': {n: {'kind': 'x'} for n in pay['control_entries']}, 'status_ok': True, 'status': snapshot_status(),
            'start_problems': [], 'commit_tokens': {b: {'ok': True} for b in RD.PLAN},
            'products': {b: {'exists': False} for b in RD.PLAN}, 'isolation_files': {'count': 1, 'proc_refs': []},
            'isolation': [{'path': 'a', 'open': 'mode=ro&immutable=1', 'active_held_reserved_sum': FRESH_FIXTURE,
                           'stat_before': {'': [1]}, 'stat_after': {'': [1]}}],
            'free': FREE_FIXTURE,
            'bound': [{'path': p, 'is_file': True, 'stable': True, 'sha256': s[0], 'expected_sha256': s} for p, s in M['bindings'](CFG).items()],
            'interpreter': {'is_file': True, 'executable': True}, 'loginctl': {'user_manager': 'running'}}


def part_a():
    out = {}
    try:
        S.load_config(CFG_PATH, CFG_SHA)
        out['load_config_c2'] = 'ACCEPTED'
    except SystemExit as exc:
        out['load_config_c2'] = 'SystemExit: %s' % exc
    tmp = Path(tempfile.mkdtemp(prefix='cl81_c2_'))
    alt = copy.deepcopy(CFG)
    alt['resume']['start'] = 'train-s02-batch-0009'
    p = tmp / 'alt.json'
    raw = json.dumps(alt).encode()
    p.write_bytes(raw)
    try:
        S.load_config(p, hashlib.sha256(raw).hexdigest())
        out['load_config_with_start_9'] = 'ok'
    except SystemExit as exc:
        out['load_config_with_start_9'] = 'SystemExit: %s' % exc
    idx0 = S.ORDER.index('train-s02-batch-0002')
    st = snapshot_status()
    probs9 = S.start_problems(alt, alt['sequence'], idx0, tmp, st, D, C)
    probs2 = S.start_problems(CFG, CFG['sequence'], idx0, tmp, st, D, C)
    dev_cov = 'dev-v1: earlier batch neither COMMITTED-checked nor ACCEPTED in the config'

    def local_only(p):  # problems caused only by this machine lacking the server files
        return (('receipt [Errno' in p) or ('receipt [WinError' in p) or p.endswith('product dir missing')
                or p.endswith('ACCEPTANCE record missing or unreadable'))
    out['start_problems_with_start_9'] = {'first': probs9[:1], 'dev_coverage_problem': dev_cov in probs9, 'count': len(probs9)}
    out['start_problems_with_start_2'] = {'non_local_problems': [p for p in probs2 if not local_only(p)],
                                          'local_file_problems': len([p for p in probs2 if local_only(p)])}
    ok = (out['load_config_c2'] == 'SystemExit: resume start must be the registered train-s02-batch-0009'
          and out['load_config_with_start_9'] == 'ok'
          and probs9[0] == 'start train-s02-batch-0002 is not the registered resume start train-s02-batch-0009'
          and dev_cov in probs9 and out['start_problems_with_start_2']['non_local_problems'] == [dev_cov])
    out['ok'] = ok
    out['reading'] = ('v4 refuses C-2 twice over: RESUME_START is a constant (L45, L146, L964) and every batch before the '
                      'start must be COMMITTED-checked or ACCEPTED (L1019-L1021); dev-v1 is neither and the draft does not '
                      'make it either')
    return out


def part_b():
    pay_c = dict(payload(), start='train-s02-batch-0002', through='train-s02-batch-0001',
                 control_files={}, control_dirs=[], acceptance_sha256='x', config_name='serial_config_c2.json', bound_count=payload()['bound_count'])
    obs = base_obs()
    obs['idx0'] = S.ORDER.index('train-s02-batch-0002')
    obs['config']['path'] = 'cfg'
    obs['dev'] = []
    v = M['decide'](obs, CFG, S, D, shared_budget, pay_c)
    must = {'config_resume_start_is_batch9', 'commit_tokens_all_ok', 'product_dirs_absent', 'dev_scenes_present_and_equal'}
    return {'stop_reasons': v['stop_reasons'], 'batch9_specific_present': sorted(must & set(v['stop_reasons'])),
            'ok': must <= set(v['stop_reasons'])}


def part_c():
    out, ok = {}, True
    pay = payload()
    v = RD.decide_c2(base_obs(), CFG, S, D, shared_budget, pay, M)
    g = v['four_gate_dry_run']
    inflight = snapshot_status()['inflight_unwritten_bytes'] + max(CFG['external_inflight_bytes'], FRESH_FIXTURE)
    R = {b: D.batch_reservation(next(e for e in CFG['sequence'] if e['batch_id'] == b)['targets']) for b in RD.PLAN}
    nxt, fut = R[RD.PLAN[0]], sum(R[b] for b in RD.PLAN[1:])
    a = snapshot_status()['stages']['autobot_h5']
    base = a['committed_bytes'] + a['reserved_bytes'] + a['fixed_overhead_bytes']
    hand = {'inflight': inflight, 'next_R2': nxt, 'future_after_next': fut, 'R': R,
            'A_realtime': FREE_FIXTURE - inflight - nxt, 'A_completion': FREE_FIXTURE - inflight - fut,
            'B_completion': FREE_FIXTURE - inflight - fut - nxt, 'stage_plus_future_A': base + fut,
            'stage_plus_future_B': base + fut + nxt, 'stage_plus_next': base + nxt}
    rd = g['A_driver']['readings'], g['B_including_next']['readings']
    arith = (rd[0]['realtime_free_minus_inflight_minus_next'] == hand['A_realtime']
             and rd[0]['completion_free_minus_inflight_minus_future'] == hand['A_completion']
             and rd[1]['completion_free_minus_inflight_minus_future'] == hand['B_completion']
             and rd[0]['stage_committed_reserved_fixed_plus_future'] == hand['stage_plus_future_A']
             and rd[1]['stage_committed_reserved_fixed_plus_future'] == hand['stage_plus_future_B']
             and rd[0]['stage_committed_reserved_fixed_plus_next'] == hand['stage_plus_next']
             and g['future_items_ids'] == list(RD.PLAN[1:]))
    out['snapshot_rehearsal'] = {'all_pass': v['all_pass'], 'stop_reasons': v['stop_reasons'], 'readings_A': rd[0], 'readings_B': rd[1],
                                 'hand_arithmetic': hand, 'arithmetic_equal': arith, 'external_basis': g['external_basis'],
                                 'future_items': g['future_items'],
                                 'inputs_note': 'autobot_h5 + reservations: 09:07:41 snapshot; scenes / wayformer_h5 stages and free: '
                                                'dev-v1 batch start (stale); fresh isolation: stage C preflight value -- fixture only'}
    ok &= v['all_pass'] is True and arith

    def mut(fn):
        o = base_obs()
        fn(o)
        return o
    variants = {
        'nvidia_smi_rc0': (lambda o: o['nvidia_smi'].update(returncode=9), None),
        'config_sha': (lambda o: o['config'].update(sha256='0' * 64), None),
        'load_config': (lambda o: o.update(load_config='SystemExit: resume start must be the registered train-s02-batch-0009'), None),
        'code_dir_exact': (lambda o: o['code_listing'].update({'__pycache__/x.pyc': {'kind': 'f', 'mode': '0o100644', 'sha256': 'x'}}), None),
        'control_dir_is_stage_c_end_state': (lambda o: o['control_listing'].update({'train-s02-batch-0002': {'kind': 'd'}}), None),
        'non_terminal_only_old_held': (lambda o: o['status']['reservations'].append({'token': 'z', 'state': 'ACTIVE', 'stage': 'autobot_h5', 'reserved_bytes': 1, 'actual_written_bytes': 0}), None),
        'dev_v1_closed_residual_as_billed': (lambda o: [r.update(actual_written_bytes=1) for r in o['status']['reservations'] if r['token'] == '9e73a61cde494566b926dd8424c1418b'], None),
        'batch8_closed_residual': (lambda o: [r.update(state='COMMITTED') for r in o['status']['reservations'] if r['token'] == CFG['acceptance'][0]['token']], None),
        'batches_9_20_committed_as_billed': (lambda o: [r.update(actual_written_bytes=r['actual_written_bytes'] + 1) for r in o['status']['reservations'] if r['token'] == '015b0a94d77f4d8ba169ef0a00304ff1'], None),
        'resume_start_problems_empty': (lambda o: o.update(start_problems=['dev-v1: earlier batch neither COMMITTED-checked nor ACCEPTED in the config']), None),
        'commit_tokens_all_ok': (lambda o: o['commit_tokens']['train-s02-batch-0003'].update(ok=False), None),
        'product_dirs_absent': (lambda o: o['products']['train-s02-batch-0001'].update(exists=True), None),
        'isolation_no_reference_all_opened_unchanged': (lambda o: o['isolation_files'].update(proc_refs=[{'pid': 1, 'path': 'a'}]), None),
        'isolation_fresh_not_above_configured': (lambda o: o['isolation'][0].update(active_held_reserved_sum=CFG['external_inflight_bytes'] + 1), None),
        'bound_files_present_and_equal': (lambda o: o['bound'][3].update(sha256='f' * 64), None),
        'interpreter_present': (lambda o: o['interpreter'].update(executable=False), None),
        'user_manager_running': (lambda o: o['loginctl'].update(user_manager='degraded'), None),
    }
    for name, (fn, _) in variants.items():
        r = RD.decide_c2(mut(fn), CFG, S, D, shared_budget, pay, M)
        good = r['stop_reasons'] == [name]
        out[name] = {'stop_reasons': r['stop_reasons'], 'as_expected': good}
        ok &= good
    # static criteria: plan / start / batch-1 roots
    r = RD.decide_c2(base_obs(), CFG, S, D, shared_budget, dict(pay, through='train-s02-batch-0005'), M)
    out['plan_is_c2_without_dev'] = {'stop_reasons': r['stop_reasons'], 'as_expected': r['stop_reasons'] == ['plan_is_c2_without_dev']}
    ok &= out['plan_is_c2_without_dev']['as_expected']
    r = RD.decide_c2(base_obs(), CFG, S, D, shared_budget, dict(pay, start='train-s02-batch-0009'), M)
    out['start_9_refused'] = {'stop_reasons': r['stop_reasons'],
                              'as_expected': {'config_resume_start_is_batch2', 'plan_is_c2_without_dev'} <= set(r['stop_reasons'])}
    ok &= out['start_9_refused']['as_expected']
    r = RD.decide_c2(base_obs(), CFG, S, D, shared_budget, dict(pay, old_held_output_root=next(e for e in CFG['sequence'] if e['batch_id'] == 'train-s02-batch-0001')['output_root']), M)
    out['batch1_full_root_differs_from_old_held_root'] = {'stop_reasons': r['stop_reasons'],
                                                         'as_expected': r['stop_reasons'] == ['batch1_full_root_differs_from_old_held_root']}
    ok &= out['batch1_full_root_differs_from_old_held_root']['as_expected']
    # gate branches (fixtures)
    only_b = shared_budget.FLOOR + inflight + fut + nxt // 2
    r = RD.decide_c2(mut(lambda o: o.update(free=only_b)), CFG, S, D, shared_budget, pay, M)
    out['gate_B_only_fails'] = {'free': only_b, 'stop_reasons': r['stop_reasons'], 'as_expected': r['stop_reasons'] == ['four_gates_B_including_next']}
    r = RD.decide_c2(mut(lambda o: o.update(free=shared_budget.FLOOR)), CFG, S, D, shared_budget, pay, M)
    out['gates_both_fail'] = {'stop_reasons': r['stop_reasons'], 'as_expected': r['stop_reasons'] == ['four_gates_A_driver', 'four_gates_B_including_next']}
    cap_push = a['cap_bytes'] - base - nxt + 1
    r = RD.decide_c2(mut(lambda o: o['status']['stages']['autobot_h5'].update(committed_bytes=a['committed_bytes'] + cap_push)), CFG, S, D, shared_budget, pay, M)
    out['stage_cap_fails'] = {'added_committed': cap_push, 'stop_reasons': r['stop_reasons'],
                              'as_expected': r['stop_reasons'] == ['four_gates_A_driver', 'four_gates_B_including_next']}
    bigger = CFG['external_inflight_bytes'] - 1
    r = RD.decide_c2(mut(lambda o: o['isolation'][0].update(active_held_reserved_sum=bigger)), CFG, S, D, shared_budget, pay, M)
    out['external_rule_max'] = {'used': r['four_gate_dry_run']['external_basis']['used'],
                                'as_expected': r['four_gate_dry_run']['external_basis']['used'] == CFG['external_inflight_bytes'] and r['all_pass']}
    for k in ('gate_B_only_fails', 'gates_both_fail', 'stage_cap_fails', 'external_rule_max'):
        ok &= out[k]['as_expected']
    out['ok'] = ok
    return out


def main():
    a, b, c = part_a(), part_b(), part_c()
    status = 'PASS (快照演练 / 夹具测试通过)' if a['ok'] and b['ok'] and c['ok'] else 'FAIL'
    print(json.dumps({'status': status, 'config_sha256': CFG_SHA, 'A_v4_driver_refuses_c2': a,
                      'B_existing_stage_c_decide_on_c2': b, 'C_decide_c2_draft': c}, indent=1, ensure_ascii=False, default=str))
    return 0 if status.startswith('PASS') else 1


if __name__ == '__main__':
    raise SystemExit(main())
