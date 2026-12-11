"""CL v0.83.3 (derived from tests_v0832/test_decide_c2_v4_1.py, kept unchanged; no changed expectation): three D-k
variants added -- the stage B server form (parent exe `... (deleted)`, running file root-owned: all criteria hold),
the same with a running file not owned by root, and a suffix variant (both: the two process criteria fail).
CL v0.83.2 (derived from tests_v0831/test_decide_c2_v4_1.py, kept unchanged): the `(sd-pam)` variant of v0.83.1
now uses a companion of a real user manager and passes (the approved exception; the only changed expectation); two
variants added: (sd-pam) under a parent that is not a real user manager, and (sd-pam) with a readable target reference.
CL v0.83.1: local tests of the C-2 criteria (remote_c2_v4_1.decide_c2_v4_1 / decide_pre_deploy), the launch
boundary of main(), and the reuse claim.  Payload = run_c2_v4_1.build_payload (the real bound local evidence).
Observation fixture: every value the server would have to show for the criteria to hold, taken from the payload /
config, the 09:07:41 ledger snapshot (poll_020) plus the batch 6/7 rows of the CL v0.76.2 stage B preflight, free and
the two other stages at the dev-v1 batch start (stale; fixture only, as CL81), the process scan of test_proc_scan's
baseline table.  The real v4.1 driver module, stage-0 d_parent / shared_budget compute the four gates.  One variant
per criterion (each must fail exactly the named set).  夹具测试 / 快照演练 only."""
import ast
import base64
import copy
import hashlib
import importlib.util
import json
import sys
import tempfile
import traceback
import types
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
TOOLS = HERE.parent
T5 = TOOLS.parent
V4 = T5 / 'cl75_driver_v4'
sys.path[:0] = [str(TOOLS), str(HERE), str(T5 / r'cl61_h5_contract\stage0\code')]
import run_c2_v4_1 as R  # noqa: E402
import test_proc_scan as TPS  # noqa: E402
import d_parent as D  # noqa: E402
import shared_budget  # noqa: E402

spec = importlib.util.spec_from_file_location('serial_driver_v41', str(T5 / 'cl83_driver_v4_1/serial_driver.py'))
S = importlib.util.module_from_spec(spec)
spec.loader.exec_module(S)
NS = R.remote_module()
PAY = R.build_payload('preflight')
PAY_DEPLOY = R.build_payload('deploy')
CFG_RAW = R.bound('config')
CFG = json.loads(CFG_RAW)
POLL20 = json.loads((V4 / r'stage_c\evidence\polls\poll_020.json').read_bytes())
DEV_RX = json.loads(R.bound('dev_receipt'))
B67 = next(r for r in R.jsonl(R.bound('stage_b_b0_stdout')) if r['kind'] == 'preflight')['info']['batches']
FREE = DEV_RX['steps'][0]['result']['free']
FRESH = 40333881345
B2 = 'train-s02-batch-0002'


def sha(b): return hashlib.sha256(b).hexdigest()


def snapshot_status():
    led = POLL20['result']['ledger']
    st0 = DEV_RX['steps'][0]['result']['stages']
    rows = copy.deepcopy(led['run_tokens']) + copy.deepcopy(led['non_terminal'])
    rows += [copy.deepcopy(B67[b]['ledger_row']) for b in ('train-s02-batch-0006', 'train-s02-batch-0007')]
    rows.append({'token': CFG['acceptance'][0]['token'], 'state': 'CLOSED_RESIDUAL', 'stage': 'autobot_h5', 'reserved_bytes': 29266132992,
                 'actual_written_bytes': 23024943104, 'task_id': 'cl63-train-s02-batch-0008-autobot-full',
                 'output_root': CFG['acceptance'][0]['output_root'], 'component': 'c'})
    a = led['autobot_h5']
    return {'inflight_unwritten_bytes': led['inflight_unwritten_bytes'], 'reserve_free_bytes': shared_budget.FLOOR,
            'stages': {'autobot_h5': {'cap_bytes': a['cap_bytes'], 'committed_bytes': a['committed_bytes'],
                                      'fixed_overhead_bytes': a['fixed_overhead_bytes'], 'reserved_bytes': a['reserved_bytes']},
                       'scenes': {'cap_bytes': st0['scenes']['cap'], 'committed_bytes': st0['scenes']['committed'],
                                  'fixed_overhead_bytes': st0['scenes']['fixed'], 'reserved_bytes': 0},
                       'wayformer_h5': {'cap_bytes': st0['wayformer_h5']['cap'], 'committed_bytes': st0['wayformer_h5']['committed'],
                                        'fixed_overhead_bytes': st0['wayformer_h5']['fixed'], 'reserved_bytes': 0}},
            'reservations': rows}


def clean_scan():
    return TPS.run(TPS.baseline())


def base_obs():
    NS['PAYLOAD'] = PAY
    f = lambda s: {'kind': 'f', 'mode': '0o100444', 'sha256': s}
    code = {**{n: f(s) for n, s in PAY['code_files'].items()}, **{r: f(s) for r, s in PAY['ruling_files'].items()},
            'ruling': {'kind': 'd', 'mode': '0o40755'}}
    v4 = {**{n: f(s) for n, s in PAY['v4_code_files'].items()}, **{'inputs/' + n: f(s) for n, s in PAY['v4_inputs'].items()},
          'inputs': {'kind': 'd', 'mode': '0o40755'}}
    control = {rel: dict(rec) for rel, rec in NS['expected_control'](True).items()}
    dev = PAY['dev']
    return {
        'mode': 'preflight', 'nvidia_smi': {'returncode': 0}, 'user': 'thsxw',
        'config': {'path': PAY['control_dir'] + '/' + PAY['config_name'], 'sha256': PAY['config_sha256'], 'size': len(CFG_RAW)},
        'load_config': 'ok', 'driver': {'file': PAY['code_dir'] + '/serial_driver.py', 'version': 'cl75-serial-v4.1',
                                        'sha256': PAY['code_files']['serial_driver.py']},
        'code_listing': code, 'v4_code_listing': v4, 'control_listing': control,
        'supplement_code_listing': {'supplement_committed.py': f('fa3c6266afebe7c54858d456958d55d38bfc8a21c14649e167d8efc87101569e')},
        'idx0': S.ORDER.index(B2), 'status_ok': True, 'status': snapshot_status(),
        'isolation_files': {'count': 1, 'proc_refs': [], 'scan_ok': True},
        'isolation': [{'path': 'a', 'open': 'mode=ro&immutable=1', 'active_held_reserved_sum': FRESH, 'stat_before': {'': [1]}, 'stat_after': {'': [1]}}],
        'free': FREE, 'products': {b: {'output_root': 'x', 'exists': False} for b in NS['PLAN']},
        'plan_receipts': {b: [] for b in NS['PLAN']},
        'bound': [{'path': p, 'is_file': True, 'stable': True, 'sha256': s[0], 'expected_sha256': s} for p, s in NS['bindings'](CFG).items()],
        'interpreter': {'is_file': True, 'executable': True},
        'unitraj': {r: {'is_file': True, 'stable': True, 'sha256': s} for r, s in {**PAY['unitraj_bound'], **PAY['unitraj_register_only']}.items()},
        'dev': {'failure_receipt': {'is_file': True, 'stable': True, 'sha256': dev['failure_receipt_sha256'],
                                    'recorded_residual': {'tree_state_sha256': dev['expected_tree_state_sha256']}},
                'measured_residual': {'tree_state_sha256': dev['expected_tree_state_sha256']},
                'acceptance_record_path': 'acc', 'acceptance_record_present': False},
        'start_problems': [], 'start_evidence': {}, 'commit_tokens': {b: {'ok': True} for b in NS['PLAN']},
        'loginctl': {'user_manager': 'running'},
        'scans': {'early': clean_scan(), 'isolation': clean_scan(), 'final': clean_scan()}}


def decide(obs, cfg=None, payload=None):
    NS['PAYLOAD'] = payload or PAY
    return NS['decide_c2_v4_1'](obs, cfg or CFG, S, D, shared_budget, payload or PAY)


RESULTS, DETAILS = {}, {}


def record(name, fn):
    try:
        DETAILS[name] = fn()
        RESULTS[name] = 'PASS'
    except Exception as exc:
        RESULTS[name] = 'FAIL: %r %s' % (exc, traceback.format_exc()[-800:])


def scan_with(extra):
    return TPS.run(TPS.with_(extra))


def variants():
    """name -> (mutation(obs, cfg, payload), the exact set of criteria that must fail)."""
    dev_out = PAY['dev']['output_root']
    driver = {4000: TPS.proc('python', 1, 900, TPS.U, [TPS.PY, '-B', '-I', PAY['code_dir'] + '/serial_driver.py', 'run'])}
    sdpam = TPS.sdpam()  # v0.83.2: companion of the baseline's real user manager 1722553
    other_ssh = {2101: TPS.unreadable(TPS.proc('sshd', 500, 201, TPS.U, ['sshd: thsxw@pts/3']))}
    holder = {4003: TPS.proc('python3', 1, 900, TPS.U, ['python3', 'holder.py'], cwd='/tmp', fd={'3': dev_out + '/0.h5'})}
    sup = {4005: TPS.proc('python', 1, 900, TPS.U, [TPS.PY, '-B', PAY['supplement_code_dir'] + '/supplement_committed.py', 'run'])}

    def setk(d, path, value):
        for k in path[:-1]:
            d = d[k]
        d[path[-1]] = value

    def code_extra(o, c, p):
        o['code_listing']['notes.txt'] = {'kind': 'f', 'mode': '0o100444', 'sha256': '0' * 64}

    def gates_only_b(o, c, p):
        g = NS['four_gates'](o['status'], o['free'], max(c['external_inflight_bytes'], FRESH), c['sequence'], o['idx0'], S, D, shared_budget)
        o['free'] += shared_budget.FLOOR - g['B_including_next']['readings']['completion_free_minus_inflight_minus_future'] - 1
    v = {
        'nvidia_smi_rc_9': (lambda o, c, p: setk(o, ['nvidia_smi', 'returncode'], 9), {'nvidia_smi_rc0'}),
        'config_sha_other': (lambda o, c, p: setk(o, ['config', 'sha256'], '0' * 64), {'config_sha'}),
        'load_config_refused': (lambda o, c, p: o.update(load_config='SystemExit: unsupported config schema'), {'load_config'}),
        'deployed_driver_is_v4': (lambda o, c, p: setk(o, ['driver', 'sha256'], '567968a686765a4173adb3b8790b2ba998790c137edfbf161379917ecbcdfdd4'), {'load_config'}),
        'config_common_utils_sha_differs': (lambda o, c, p: setk(c, ['code_sha256', 'unitraj/datasets/common_utils.py'], '0' * 64),
                                            {'config_code_sha256_as_payload'}),
        'config_resume_start_batch3': (lambda o, c, p: setk(c, ['resume', 'start'], 'train-s02-batch-0003'), {'config_resume_start_is_batch2'}),
        'execution_list_without_batch1': (lambda o, c, p: c.update(execution_list=list(NS['PLAN'][:4])), {'plan_execution_list_is_c2'}),
        'launch_through_not_batch1': (lambda o, c, p: p.update(through='train-s02-batch-0005'), {'launch_args_fixed_0002_0001'}),
        'launch_start_not_batch2': (lambda o, c, p: p.update(start='train-s02-batch-0003'), {'launch_args_fixed_0002_0001', 'config_resume_start_is_batch2'}),
        'after_deploy_extra_file': (code_extra, {'code_dir_v4_1_exact'}),
        'after_deploy_sha_differs': (lambda o, c, p: setk(o, ['code_listing', 'v4_rules.py', 'sha256'], '0' * 64), {'code_dir_v4_1_exact'}),
        'after_deploy_mode_0644': (lambda o, c, p: setk(o, ['code_listing', 'ruling/APPROVAL_NOTE_CL_v0_83.md', 'mode'], '0o100644'), {'code_dir_v4_1_exact'}),
        'after_deploy_pycache': (lambda o, c, p: o['code_listing'].update({'__pycache__': {'kind': 'd', 'mode': '0o40755'}}), {'code_dir_v4_1_exact'}),
        'after_deploy_ruling_file_missing': (lambda o, c, p: o['code_listing'].pop('ruling/RESUME_EXCEPTION_RULING_dev-v1.json'), {'code_dir_v4_1_exact'}),
        'code_dir_not_deployed': (lambda o, c, p: o.update(code_listing=None), {'code_dir_v4_1_exact'}),
        'v4_code_dir_input_changed': (lambda o, c, p: setk(o, ['v4_code_listing', 'inputs/dev_scene_manifest.json', 'sha256'], '0' * 64), {'v4_code_dir_exact'}),
        'unitraj_common_utils_differs': (lambda o, c, p: setk(o, ['unitraj', 'unitraj/datasets/common_utils.py', 'sha256'], '1' * 64), {'unitraj_root_bound_three'}),
        'unitraj_base_dataset_differs': (lambda o, c, p: setk(o, ['unitraj', 'unitraj/datasets/base_dataset.py', 'sha256'], '1' * 64), {'unitraj_root_bound_three'}),
        'unitraj_autobot_missing': (lambda o, c, p: setk(o, ['unitraj', 'unitraj/datasets/autobot_dataset.py'], {'is_file': False}), {'unitraj_root_bound_three'}),
        'unitraj_register_only_differs_no_criterion': (lambda o, c, p: setk(o, ['unitraj', 'unitraj/datasets/types.py', 'sha256'], '1' * 64), set()),
        'control_extra_file': (lambda o, c, p: o['control_listing'].update({'driver-old.log': {'kind': 'f', 'sha256': '0' * 64}}), {'control_dir_expected_state'}),
        'control_progress_changed': (lambda o, c, p: setk(o, ['control_listing', 'progress.jsonl', 'sha256'], '0' * 64), {'control_dir_expected_state'}),
        'control_dir_mtime_changed': (lambda o, c, p: setk(o, ['control_listing', 'dev-v1', 'mtime_ns'], 1), {'control_dir_expected_state'}),
        'control_supplement_file_missing': (lambda o, c, p: o['control_listing'].pop('supplement/SUPPLEMENT_c8f9bda2e52743e59083faea2f10922b.json'),
                                            {'control_dir_expected_state'}),
        'control_config_mode_0644': (lambda o, c, p: setk(o, ['control_listing', PAY['config_name'], 'mode'], '0o100644'), {'control_dir_expected_state'}),
        'acceptance_record_changed': (lambda o, c, p: setk(o, ['control_listing', 'acceptance/ACCEPTANCE_b7e7505aaaf54087aa1aa77c625496bf.json', 'sha256'], '0' * 64),
                                      {'control_dir_expected_state', 'acceptance_record_sha'}),
        'supplement_code_dir_missing': (lambda o, c, p: o.update(supplement_code_listing=None), {'supplement_code_dir_known_unreferenced'}),
        'supplement_tool_running': (lambda o, c, p: o['scans'].update(final=scan_with(sup)),
                                    {'supplement_code_dir_known_unreferenced', 'processes_no_other_job_reference_or_unreadable', 'dev_residual_no_process_reference'}),
        'ledger_status_not_ok': (lambda o, c, p: o.update(status_ok=False), {'ledger_status_rpc'}),
        'extra_active_reservation': (lambda o, c, p: o['status']['reservations'].append({'token': 'x' * 32, 'state': 'ACTIVE', 'stage': 'scenes', 'reserved_bytes': 1,
                                                                                         'actual_written_bytes': 0, 'task_id': 't', 'output_root': 'o'}),
                                     {'non_terminal_only_old_held'}),
        'dev_row_actual_differs': (lambda o, c, p: next(r for r in o['status']['reservations'] if r['token'] == PAY['dev']['token']).update(actual_written_bytes=1),
                                   {'dev_v1_closed_residual_as_billed'}),
        'dev_row_accepted_state_changed': (lambda o, c, p: next(r for r in o['status']['reservations'] if r['token'] == PAY['dev']['token']).update(state='COMMITTED'),
                                           {'dev_v1_closed_residual_as_billed'}),
        'batch8_held': (lambda o, c, p: next(r for r in o['status']['reservations'] if r['token'] == PAY['accepted_token']).update(state='HELD'),
                        {'batch8_closed_residual', 'non_terminal_only_old_held'}),
        'batch13_billed_differs': (lambda o, c, p: next(r for r in o['status']['reservations'] if r['token'] == PAY['committed_billed']['train-s02-batch-0013'][0]).update(actual_written_bytes=1),
                                   {'batches_6_7_9_20_committed_as_billed'}),
        'batch6_not_committed': (lambda o, c, p: next(r for r in o['status']['reservations'] if r['token'] == PAY['committed_billed']['train-s02-batch-0006'][0]).update(state='CLOSED_RESIDUAL'),
                                 {'batches_6_7_9_20_committed_as_billed'}),
        'dev_failure_receipt_sha_differs': (lambda o, c, p: setk(o, ['dev', 'failure_receipt', 'sha256'], '0' * 64), {'dev_failure_receipt_sha'}),
        'dev_residual_tree_differs': (lambda o, c, p: setk(o, ['dev', 'measured_residual'], {'tree_state_sha256': '2' * 64}), {'dev_residual_tree_state_measured'}),
        'dev_residual_missing': (lambda o, c, p: setk(o, ['dev', 'measured_residual'], {'error': "StateRejected('residual root is missing')"}), {'dev_residual_tree_state_measured'}),
        'dev_residual_referenced_by_process': (lambda o, c, p: o['scans'].update(final=scan_with(holder)),
                                               {'dev_residual_no_process_reference', 'processes_no_other_job_reference_or_unreadable'}),
        'acceptance_9e73_appeared': (lambda o, c, p: (o['dev'].update(acceptance_record_present=True), o['control_listing'].update(
            {'acceptance/ACCEPTANCE_9e73a61cde494566b926dd8424c1418b.json': {'kind': 'f', 'sha256': '3' * 64}})),
                                     {'dev_no_acceptance_record', 'control_dir_expected_state'}),
        'start_problems_not_empty': (lambda o, c, p: o.update(start_problems=['dev-v1: resume exception: ledger state COMMITTED, bound CLOSED_RESIDUAL: state changed']),
                                     {'resume_start_problems_empty'}),
        'commit_tokens_batch4_not_ok': (lambda o, c, p: o['commit_tokens'].update({'train-s02-batch-0004': {'ok': False}}), {'commit_tokens_all_ok'}),
        'product_dir_batch5_exists': (lambda o, c, p: o['products']['train-s02-batch-0005'].update(exists=True), {'product_dirs_absent'}),
        'committed_receipt_batch2': (lambda o, c, p: o['plan_receipts'].update({B2: [{'path': 'r', 'status': 'COMMITTED'}]}), {'no_committed_receipt_for_plan'}),
        'batch1_root_equals_old_held': (lambda o, c, p: p.update(old_held_output_root=next(e for e in c['sequence'] if e['batch_id'] == 'train-s02-batch-0001')['output_root']),
                                        {'batch1_full_root_differs_from_old_held_root'}),
        'another_driver_without_active_reservation': (lambda o, c, p: o['scans'].update(early=scan_with(driver)),
                                                      {'processes_no_other_job_reference_or_unreadable', 'dev_residual_no_process_reference'}),
        # CHANGED (approved exception): v0.83.1 `sd_pam_unreadable` expected the two process criteria to fail
        'sd_pam_companion_of_real_user_manager': (lambda o, c, p: o['scans'].update(final=scan_with(sdpam)), set()),
        'sd_pam_parent_not_real_user_manager': (lambda o, c, p: o['scans'].update(
            final=TPS.run(TPS.with_(sdpam, edit=lambda t: t[TPS.UM].update(exe='/usr/bin/python3.10')))),
            {'processes_no_other_job_reference_or_unreadable', 'dev_residual_no_process_reference'}),
        'sd_pam_with_readable_target_reference': (lambda o, c, p: o['scans'].update(final=TPS.run(TPS.with_(TPS.sdpam(cwd=dev_out)))),
                                                  {'processes_no_other_job_reference_or_unreadable', 'dev_residual_no_process_reference'}),
        # v0.83.3 (D-k)
        'dk_server_form_deleted_root_owned': (lambda o, c, p: o['scans'].update(final=TPS.run(TPS.server_table())), set()),
        'dk_server_form_deleted_not_root_owned': (lambda o, c, p: o['scans'].update(final=TPS.run(TPS.server_table(st=TPS.exe_stat(uid=TPS.U)))),
                                                  {'processes_no_other_job_reference_or_unreadable', 'dev_residual_no_process_reference'}),
        'dk_suffix_variant_no_space': (lambda o, c, p: o['scans'].update(final=TPS.run(TPS.server_table(exe='/usr/lib/systemd/systemd(deleted)'))),
                                       {'processes_no_other_job_reference_or_unreadable', 'dev_residual_no_process_reference'}),
        'other_ssh_session_of_this_account': (lambda o, c, p: (o['scans'].update(isolation=scan_with(other_ssh)),
                                                               o['isolation_files'].update(scan_ok=False),
                                                               o.update(isolation=[{'path': 'a', 'open': 'NOT_OPENED_ACTIVE_REFERENCE_OR_SCAN_NOT_CLEAN'}])),
                                              {'processes_no_other_job_reference_or_unreadable', 'dev_residual_no_process_reference',
                                               'isolation_no_reference_all_opened_unchanged'}),
        'isolation_referenced': (lambda o, c, p: o['isolation_files'].update(proc_refs=[{'pid': 1, 'path': 'a'}]), {'isolation_no_reference_all_opened_unchanged'}),
        'isolation_stat_changed': (lambda o, c, p: o['isolation'][0].update(stat_after={'': [2]}), {'isolation_no_reference_all_opened_unchanged'}),
        'isolation_fresh_above_configured': (lambda o, c, p: o['isolation'][0].update(active_held_reserved_sum=c['external_inflight_bytes'] + 1),
                                             {'isolation_fresh_not_above_configured'}),
        'bound_file_sha_differs': (lambda o, c, p: o['bound'][0].update(sha256='0' * 64), {'bound_files_present_and_equal'}),
        'interpreter_not_executable': (lambda o, c, p: o['interpreter'].update(executable=False), {'interpreter_present'}),
        'user_manager_degraded': (lambda o, c, p: o['loginctl'].update(user_manager='degraded'), {'user_manager_running'}),
        'four_gates_only_B_fails': (gates_only_b, {'four_gates_B_including_next'}),
        'four_gates_A_and_B_fail': (lambda o, c, p: o.update(free=shared_budget.FLOOR), {'four_gates_A_driver', 'four_gates_B_including_next'}),
    }
    return v


def test_base_all_pass():
    r = decide(base_obs())
    assert r['all_pass'], r['stop_reasons']
    g = r['four_gate_dry_run']
    assert g['future_items_ids'] == list(NS['PLAN'][1:]) and g['external_basis']['used'] == CFG['external_inflight_bytes']
    return {'criteria': list(r['checks']), 'count': len(r['checks']), 'readings_A': g['A_driver']['readings'],
            'readings_B': g['B_including_next']['readings']}


def test_each_criterion_variant():
    out, bad = {}, {}
    names = set(decide(base_obs())['checks'])
    covered = set()
    for name, (mutate, want) in variants().items():
        o, c, p = base_obs(), copy.deepcopy(CFG), copy.deepcopy(PAY)
        mutate(o, c, p)
        r = decide(o, c, p)
        got = set(r['stop_reasons'])
        out[name] = sorted(got)
        covered |= got
        if got != want:
            bad[name] = {'want': sorted(want), 'got': sorted(got)}
    assert not bad, bad
    assert covered == names, sorted(names - covered)
    return {'variants': len(out), 'criteria_each_failed_at_least_once': len(covered), 'results': out}


def pre_obs():
    NS['PAYLOAD'] = PAY_DEPLOY
    return {'nvidia_smi': {'returncode': 0}, 'code_dir_exists': False, 'config_path': 'c', 'config_exists': False,
            'control_listing': {rel: dict(rec) for rel, rec in NS['expected_control'](False).items()}, 'scan': clean_scan()}


def test_pre_deploy():
    out = {}
    NS['PAYLOAD'] = PAY_DEPLOY
    r = NS['decide_pre_deploy'](pre_obs(), PAY_DEPLOY)
    assert r['all_pass'], r['stop_reasons']
    out['base'] = list(r['checks'])
    tampered = copy.deepcopy(PAY_DEPLOY)
    tampered['file_items']['d_parent.py']['b64'] = base64.b64encode(b'tampered').decode()
    for name, mutate, payload, want in (
            ('code_dir_already_exists', lambda o: o.update(code_dir_exists=True), PAY_DEPLOY, {'code_dir_absent_before_deploy'}),
            ('config_file_already_exists', lambda o: o.update(config_exists=True), PAY_DEPLOY, {'config_file_absent_before_deploy'}),
            ('control_extra_entry', lambda o: o['control_listing'].update({'x': {'kind': 'f'}}), PAY_DEPLOY, {'control_dir_expected_state_before_deploy'}),
            ('control_dir_missing', lambda o: o.update(control_listing=None), PAY_DEPLOY, {'control_dir_expected_state_before_deploy'}),
            ('payload_file_tampered', lambda o: None, tampered, {'payload_equals_manifest'}),
            ('nvidia_smi_failed', lambda o: o['nvidia_smi'].update(returncode=1), PAY_DEPLOY, {'nvidia_smi_rc0'}),
            ('concurrent_driver', lambda o: o.update(scan=scan_with({4000: TPS.proc('python', 1, 900, TPS.U, ['python3', 'serial_driver.py', 'run'])})),
             PAY_DEPLOY, {'processes_no_other_job_reference_or_unreadable'})):
        o = pre_obs()
        mutate(o)
        NS['PAYLOAD'] = payload
        got = set(NS['decide_pre_deploy'](o, payload)['stop_reasons'])
        assert got == want, (name, got)
        out[name] = sorted(got)
    return out


class Counter:
    def __init__(self):
        self.calls = []

    def __call__(self, cfg, obs):
        self.calls.append((cfg, obs))


def run_main(mode, obs, payload_edit=None, deploy_rc=None, decide_stub=None):
    payload = copy.deepcopy(PAY_DEPLOY if mode == 'deploy' else PAY)
    payload['mode'] = mode
    if payload_edit:
        payload_edit(payload)
    saved = {k: NS[k] for k in ('observe', 'deploy', 'decide_c2_v4_1', 'emit')}
    seen = {'observe': 0}

    def observe():
        seen['observe'] += 1
        return obs, CFG, S, D, shared_budget
    NS.update(PAYLOAD=payload, observe=observe, deploy=lambda: deploy_rc, emit=lambda kind, **kw: None)
    if decide_stub:
        NS['decide_c2_v4_1'] = decide_stub
    launcher = Counter()
    try:
        rc = NS['main'](launcher=launcher)
    finally:
        NS.update(saved)
    return rc, len(launcher.calls), seen['observe']


def test_launch_boundary():
    ok_obs, bad_obs = base_obs(), base_obs()
    bad_obs['control_listing']['stray.log'] = {'kind': 'f'}
    all_pass = lambda *a, **k: {'all_pass': True, 'stop_reasons': [], 'checks': {}}
    cases = {
        'deploy_all_pass_never_launches': (run_main('deploy', ok_obs), (0, 0, 1)),
        'deploy_refused_before_writing_no_observe_no_launch': (run_main('deploy', ok_obs, deploy_rc=3), (3, 0, 0)),
        'deploy_write_failed_no_launch': (run_main('deploy', ok_obs, deploy_rc=4), (4, 0, 0)),
        'deploy_post_criteria_fail_no_launch': (run_main('deploy', bad_obs), (5, 0, 1)),
        'preflight_all_pass_never_launches': (run_main('preflight', ok_obs), (0, 0, 1)),
        'preflight_fail_no_launch': (run_main('preflight', bad_obs), (3, 0, 1)),
        'launch_one_criterion_fails_zero_calls': (run_main('launch', bad_obs), (3, 0, 1)),
        'launch_all_pass_exactly_one_call': (run_main('launch', ok_obs), (0, 1, 1)),
        'launch_through_0005_even_if_verdict_stubbed_pass': (run_main('launch', ok_obs, payload_edit=lambda p: p.update(through='train-s02-batch-0005'),
                                                                      decide_stub=all_pass), (3, 0, 1)),
        'unknown_mode': (run_main('run', ok_obs), (2, 0, 0)),
    }
    bad = {k: {'got': got, 'want': want} for k, (got, want) in cases.items() if got != want}
    assert not bad, bad
    # the real launch(): the argv handed to run() ends exactly with launch <config> <sha> 0002 0001
    tmp = Path(tempfile.mkdtemp(prefix='cl831_launch_'))
    captured = []

    def fake_run(cmd, timeout=120):
        captured.append(cmd)
        return {'cmd': cmd, 'returncode': 0, 'stdout': json.dumps({'event': 'driver_launched', 'pid': 1, 'logs': 'driver-run-x'}) + '\n', 'stderr': ''}
    saved = {k: NS[k] for k in ('run', 'emit', 'time')}
    stub_time = types.SimpleNamespace(time=__import__('time').time, time_ns=__import__('time').time_ns, sleep=lambda s: None)
    NS.update(run=fake_run, emit=lambda kind, **kw: None, time=stub_time, PAYLOAD=dict(PAY, control_dir=str(tmp)))
    try:
        obs = base_obs()
        NS['PAYLOAD'] = dict(PAY, control_dir=str(tmp))
        NS['launch'](CFG, obs)
    finally:
        NS.update(saved)
        tmp.rmdir()
    argv = captured[0]
    assert argv == [CFG['python'], '-B', '-I', PAY['code_dir'] + '/serial_driver.py' if False else __import__('os').path.join(PAY['code_dir'], 'serial_driver.py'),
                    'launch', obs['config']['path'], obs['config']['sha256'], 'train-s02-batch-0002', 'train-s02-batch-0001'], argv
    return {'cases': {k: got for k, (got, want) in cases.items()}, 'launch_argv_tail': argv[4:]}


REUSE = {'remote_stage_c.py': (V4 / 'stage_c/remote_stage_c.py', '4cebace281e84b35182b70fb6e559d810be1b4f312476de8811624ae625e12bf',
                               ['emit', 'run', 'sha_file', 'stat_tuple', 'sha_stat', 'listing', 'status_rpc', 'isolation_ledger', 'bindings',
                                'loginctl', 'four_gates', 'stat_fields', 'launch']),
         'remote_stage_b.py': (V4 / 'stage_b/remote_stage_b.py', '2f36083aaabebfcd23b843b90d8fd517c20d72377bc8ad0eabf8b29f1253f8a5', ['sha_bytes', 'put'])}


def test_reused_functions_byte_identical():
    new = (TOOLS / 'remote_c2_v4_1.py').read_text(encoding='utf-8')
    fn_new = {n.name: ast.get_source_segment(new, n) for n in ast.parse(new).body if isinstance(n, ast.FunctionDef)}
    out = {}
    for label, (path, digest, names) in REUSE.items():
        raw = path.read_bytes()
        assert sha(raw) == digest, label
        src = raw.decode('utf-8')
        fn_old = {n.name: ast.get_source_segment(src, n) for n in ast.parse(src).body if isinstance(n, ast.FunctionDef)}
        differ = [n for n in names if fn_old.get(n) != fn_new.get(n)]
        assert not differ, (label, differ)
        out[label] = names
    out['not_reused_from_stage_c'] = sorted(set(n.name for n in ast.parse(REUSE['remote_stage_c.py'][0].read_text(encoding='utf-8')).body
                                               if isinstance(n, ast.FunctionDef)) - set(REUSE['remote_stage_c.py'][2]))
    return out


def test_payload_from_bound_evidence():
    exp, source = R.control_expected(CFG)
    assert len(exp) == 155 and sum('sha256' in v for v in exp.values()) == 41
    assert PAY['bound_count'] == len(NS['bindings'](CFG)) and PAY['config_sha256'] == R.B['config'][1]
    assert set(PAY['committed_billed']) == {'train-s02-batch-%04d' % n for n in [6, 7] + list(range(9, 21))}
    return {'control_expected_entries': len(exp), 'with_sha256': 41, 'bound_count': PAY['bound_count'],
            'ledger_daemon_argv': PAY['ledger_daemon_argv'], 'unitraj_register_only': PAY['unitraj_register_only'],
            'sources': sorted(set(source.values()))}


def main():
    for fn in [v for k, v in sorted(globals().items()) if k.startswith('test_')]:
        record(fn.__name__, fn)
    out = {'cases': RESULTS, 'details': DETAILS, 'remote_sha256': sha((TOOLS / 'remote_c2_v4_1.py').read_bytes()),
           'runner_sha256': sha((TOOLS / 'run_c2_v4_1.py').read_bytes()),
           'status': 'PASS (夹具测试 / 快照演练通过)' if all(v == 'PASS' for v in RESULTS.values()) else 'FAIL'}
    print(json.dumps(out, indent=1, ensure_ascii=False, default=str))
    return 0 if out['status'].startswith('PASS') else 1


if __name__ == '__main__':
    raise SystemExit(main())
