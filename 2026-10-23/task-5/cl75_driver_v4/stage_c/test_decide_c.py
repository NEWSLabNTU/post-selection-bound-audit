"""Local test of remote_stage_c.decide() / four_gates() with the real bound config, the real serial_driver v4,
d_parent and shared_budget modules, and a status fixture built from the v0.72 preflight's real RPC status structure
(batch 7 COMMITTED and batch 8 CLOSED_RESIDUAL added).  One passing observation; then one variant per criterion, each
of which must fail exactly that criterion (the four-gate pair: free chosen so that only B fails, then both)."""
import copy
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
V4 = HERE.parent
T5 = V4.parent
sys.path[:0] = [str(HERE), str(V4), str(T5 / 'cl61_h5_contract/stage0/code')]
import run_stage_c as RC  # noqa: E402
import serial_driver as S  # noqa: E402
import d_parent as D  # noqa: E402
import shared_budget  # noqa: E402

M = RC.remote_module()
CFG = json.loads(RC.CONFIG.read_bytes())
PAY = RC.build_payload(launch=False)
V72 = T5 / 'cl63_serial_driver/launch_v0_72/evidence/preflight/stdout.jsonl'


def base_obs():
    st = next(json.loads(l) for l in V72.read_text(encoding='utf-8').splitlines() if '"ledger_status"' in l)['status']
    st = copy.deepcopy(st)
    st['reservations'] = [r for r in st['reservations'] if r['token'] not in ('12840f22610844b9badbc95aaf087d91', PAY['accepted_token'])]
    st['reservations'] += [{'token': '12840f22610844b9badbc95aaf087d91', 'state': 'COMMITTED', 'stage': 'autobot_h5', 'reserved_bytes': 1,
                            'actual_written_bytes': 1, 'task_id': 'cl63-train-s02-batch-0007-autobot-full', 'output_root': 'x', 'component': 'c'},
                           {'token': PAY['accepted_token'], 'state': 'CLOSED_RESIDUAL', 'stage': 'autobot_h5', 'reserved_bytes': 29266132992,
                            'actual_written_bytes': 23024943104, 'task_id': 'cl63-train-s02-batch-0008-autobot-full', 'output_root': 'y', 'component': 'c'}]
    st['stages']['autobot_h5']['committed_bytes'] = 70072086528 + 26093850624 + 23024943104
    code = {**{n: {'kind': 'f', 'mode': '0o100444', 'sha256': s} for n, s in PAY['code_files'].items()},
            **{'inputs/' + n: {'kind': 'f', 'mode': '0o100444', 'sha256': s} for n, s in PAY['inputs'].items()},
            'inputs': {'kind': 'd', 'mode': '0o40755'}}
    control = {**{k: {'kind': 'f', 'sha256': s} for k, s in PAY['control_files'].items()},
               PAY['config_name']: {'kind': 'f', 'sha256': PAY['config_sha256']}, **{d: {'kind': 'd'} for d in PAY['control_dirs']}}
    idx0 = S.ORDER.index('train-s02-batch-0009')
    return {'nvidia_smi': {'returncode': 0}, 'config': {'sha256': PAY['config_sha256'], 'path': 'cfg'}, 'load_config': 'ok',
            'code_listing': code, 'control_listing': control, 'status_ok': True, 'status': st, 'idx0': idx0,
            'start_problems': [], 'commit_tokens': {e['batch_id']: {'ok': True} for e in CFG['sequence'][idx0:]},
            'products': {e['batch_id']: {'exists': False} for e in CFG['sequence'][idx0:]},
            'isolation_files': {'count': 2, 'proc_refs': []},
            'isolation': [{'path': 'a', 'open': 'mode=ro&immutable=1', 'active_held_reserved_sum': 40333881345, 'active_held_unwritten_sum': 1,
                           'stat_before': {'': [1, 2, 3]}, 'stat_after': {'': [1, 2, 3]}},
                          {'path': 'b', 'open': 'mode=ro&immutable=1', 'stat_before': {}, 'stat_after': {}}],
            'free': 8051711963136,
            'bound': [{'path': p, 'is_file': True, 'stable': True, 'sha256': s[0], 'expected_sha256': s} for p, s in M['bindings'](CFG).items()],
            'interpreter': {'is_file': True, 'executable': True}, 'dev': [{'ok': True}] * 2915,
            'loginctl': {'user_manager': 'running'}, 'user': 'thsxw'}


def verdict(obs):
    return M['decide'](obs, CFG, S, D, shared_budget, PAY)


def main():
    out, ok = {}, True
    v = verdict(base_obs())
    g = v['four_gate_dry_run']
    out['pass'] = {'all_pass': v['all_pass'], 'stop_reasons': v['stop_reasons'], 'readings_A': g['A_driver']['readings'],
                   'readings_B': g['B_including_next']['readings'], 'next_reservation': g['next_reservation'],
                   'future_after_next': g['future_after_next'], 'external_basis': g['external_basis']}
    ok &= v['all_pass'] is True
    inflight = base_obs()['status']['inflight_unwritten_bytes'] + max(CFG['external_inflight_bytes'], 40333881345)
    only_b = shared_budget.FLOOR + inflight + g['future_after_next'] + g['next_reservation'] // 2

    def mut(fn):
        o = base_obs()
        fn(o)
        return o
    cases = {
        'nvidia_smi_rc0': lambda o: o['nvidia_smi'].update(returncode=9),
        'config_sha': lambda o: o['config'].update(sha256='0' * 64),
        'load_config': lambda o: o.update(load_config='SystemExit: config SHA mismatch'),
        'code_dir_exact': lambda o: o['code_listing'].update({'__pycache__/x.pyc': {'kind': 'f', 'mode': '0o100644', 'sha256': 'x'}}),
        'control_dir_is_b3_state': lambda o: o['control_listing'].update({'train-s02-batch-0009': {'kind': 'd'}}),
        'acceptance_record_sha': None,
        'non_terminal_only_old_held': lambda o: o['status']['reservations'].append({'token': 'z', 'state': 'ACTIVE', 'stage': 'autobot_h5',
                                                                                    'reserved_bytes': 1, 'actual_written_bytes': 0}),
        'batch8_closed_residual': lambda o: [r.update(state='COMMITTED') for r in o['status']['reservations'] if r['token'] == PAY['accepted_token']],
        'resume_start_problems_empty': lambda o: o.update(start_problems=['train-s02-batch-0007: ledger state ACTIVE']),
        'commit_tokens_all_ok': lambda o: o['commit_tokens']['dev-v1'].update(ok=False),
        'product_dirs_absent': lambda o: o['products']['train-s02-batch-0012'].update(exists=True),
        'isolation_no_reference_all_opened_unchanged': lambda o: o['isolation_files'].update(proc_refs=[{'pid': 1, 'path': 'a'}]),
        'isolation_fresh_not_above_configured': lambda o: o['isolation'][0].update(active_held_reserved_sum=CFG['external_inflight_bytes'] + 1),
        'bound_files_present_and_equal': lambda o: o['bound'][3].update(sha256='f' * 64),
        'interpreter_present': lambda o: o['interpreter'].update(executable=False),
        'dev_scenes_present_and_equal': lambda o: o['dev'].__setitem__(5, {'ok': False}),
        'user_manager_running': lambda o: o['loginctl'].update(user_manager='degraded'),
    }
    for name, fn in cases.items():
        if name == 'acceptance_record_sha':
            o = base_obs()
            o['control_listing']['acceptance/ACCEPTANCE_%s.json' % PAY['accepted_token']]['sha256'] = '1' * 64
        else:
            o = mut(fn)
        r = verdict(o)
        expect = [name] if name != 'acceptance_record_sha' else ['control_dir_is_b3_state', 'acceptance_record_sha']
        if name == 'isolation_fresh_not_above_configured':
            expect = [name]  # gates still pass with the larger fresh value at 8 TB free
        good = r['stop_reasons'] == expect
        out[name] = {'stop_reasons': r['stop_reasons'], 'expected': expect, 'as_expected': good}
        ok &= good
    r = verdict(mut(lambda o: o.update(free=only_b)))
    out['gate_B_only_fails'] = {'stop_reasons': r['stop_reasons'], 'free': only_b, 'as_expected': r['stop_reasons'] == ['four_gates_B_including_next']}
    ok &= out['gate_B_only_fails']['as_expected']
    r = verdict(mut(lambda o: o.update(free=shared_budget.FLOOR)))
    out['gates_both_fail'] = {'stop_reasons': r['stop_reasons'], 'as_expected': r['stop_reasons'] == ['four_gates_A_driver', 'four_gates_B_including_next']}
    ok &= out['gates_both_fail']['as_expected']
    out['status'] = 'PASS' if ok else 'FAIL'
    out['bound_count'] = PAY['bound_count']
    print(json.dumps(out, indent=1, ensure_ascii=False, default=str))
    return 0 if ok else 1


if __name__ == '__main__':
    raise SystemExit(main())
