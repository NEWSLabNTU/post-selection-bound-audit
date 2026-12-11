"""CL v0.88.1 unit tests of the C-2R tools (runner, remote decide, poll) -- no server, no SSH (the ssh call is injected).
Every refusal case names who refuses: here always the LOCAL TOOL (runner / remote criterion / poll); frozen-driver refusals
are in rehearse_c2r_wsl.py and rehearse_flow_c2r.py.  The status snapshot for the four-gate readings: the v0.83.4 preflight
ledger status with the stage C outcome put in (values of poll_004), marked as a snapshot, not a current reading.
Run: python -B test_c2r_tools.py   -> one JSON document on stdout; exit 1 when a case fails."""
import ast
import contextlib
import copy
import hashlib
import importlib.util
import io
import json
import shutil
import sys
import tempfile
import traceback
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
TOOLS = HERE.parent
T5 = TOOLS.parent
OLD = T5 / 'cl83_4_c2_tools'
sys.path[:0] = [str(TOOLS), str(OLD / 'tests'), str(T5 / 'cl61_h5_contract/stage0/code')]
import run_c2r_v4_1 as R  # noqa: E402
import poll_c2r as P  # noqa: E402
import test_proc_scan as TPS  # noqa: E402  (v0.83.4 fixture for clean scans, read only)
import d_parent as D  # noqa: E402
import shared_budget  # noqa: E402

spec = importlib.util.spec_from_file_location('serial_driver_v41', str(T5 / 'cl83_driver_v4_1/serial_driver.py'))
S = importlib.util.module_from_spec(spec)
spec.loader.exec_module(S)
NS = R.remote_module()
PAY = R.build_payload('preflight')
CFG = json.loads(R.bound('config'))
REC = json.loads(R.bound('record'))
NOTE = R.bound('note')
B3 = 'train-s02-batch-0003'
PRE = [json.loads(l) for l in (OLD / 'evidence/preflight/attempt_01/stdout.jsonl').read_text(encoding='utf-8').splitlines()]
RESULTS, DETAILS = {}, {}


def sha(b): return hashlib.sha256(b).hexdigest()


def record(name, fn):
    try:
        DETAILS[name] = fn()
        RESULTS[name] = 'PASS'
    except Exception as exc:
        RESULTS[name] = 'FAIL: %r %s' % (exc, traceback.format_exc()[-800:])


def snapshot_status():
    st = copy.deepcopy(next(r for r in PRE if r['kind'] == 'ledger_status')['status'])
    rows = st['reservations']
    old = PAY['old_0003']
    for row in rows:
        assert row['token'] not in (old['token'], '5e3dbde305b14ebca3652c817aadcb1c')
    rows.append({'token': '5e3dbde305b14ebca3652c817aadcb1c', 'state': 'COMMITTED', 'stage': 'autobot_h5', 'reserved_bytes': 32432517120, 'actual_written_bytes': 25576890368,
                 'task_id': 'cl63-train-s02-batch-0002-autobot-full', 'output_root': CFG['resume']['prior_committed'][-1]['output_root'], 'component': 'c'})
    rows.append({'token': old['token'], 'state': 'CLOSED_RESIDUAL', 'stage': 'autobot_h5', 'reserved_bytes': 32348696576, 'actual_written_bytes': old['committed_residual_bytes'],
                 'task_id': old['task_id'], 'output_root': old['output_root'], 'component': 'c'})
    st['stages']['autobot_h5']['committed_bytes'] = PAY['autobot_committed_baseline']
    return st


def clean_scan():
    return TPS.run(TPS.baseline())


def bound_obs(cfg):
    server, items, problems = NS['provenance_split'](cfg)
    bound = [{'path': p, 'non_absolute': True, 'looked_up': False, 'expected_sha256': s} if not p.startswith('/')
             else {'path': p, 'is_file': True, 'stable': True, 'sha256': s[0], 'expected_sha256': s} for p, s in server.items()]
    return bound, {'items': items, 'problems': problems, 'looked_up_on_server': False}


def base_obs(cfg=None):
    NS['PAYLOAD'] = PAY
    cfg = cfg or CFG
    f = lambda s: {'kind': 'f', 'mode': '0o100444', 'sha256': s}  # noqa: E731
    code = {**{n: f(s) for n, s in PAY['code_files'].items()}, **{r: f(s) for r, s in PAY['ruling_files'].items()}, 'ruling': {'kind': 'd', 'mode': '0o40755'}}
    v4 = {**{n: f(s) for n, s in PAY['v4_code_files'].items()}, **{'inputs/' + n: f(s) for n, s in PAY['v4_inputs'].items()}, 'inputs': {'kind': 'd', 'mode': '0o40755'}}
    control = {rel: dict(rec) for rel, rec in NS['expected_control'](True).items()}
    dev, old = PAY['dev'], PAY['old_0003']
    free = next(r for r in PRE if r['kind'] == 'free_bytes')['f_bavail_x_f_frsize'] - 2 * old['committed_residual_bytes']
    iso = next(r for r in PRE if r['kind'] == 'isolation_ledgers')
    ev = {'ruling_record': {'sha256_read': PAY['rebind']['ruling_record']['sha256']}, 'ruling_id': REC['ruling_id'],
          **{'ruling_source_%d' % i: {'sha256_read': b['sha256']} for i, b in enumerate(PAY['rebind']['ruling_sources'])}}
    return {
        'mode': 'preflight', 'nvidia_smi': {'returncode': 0}, 'user': 'thsxw',
        'config': {'path': PAY['control_dir'] + '/' + PAY['config_name'], 'sha256': PAY['config_sha256'], 'size': 1},
        'load_config': 'ok', 'driver': {'file': 'x', 'version': 'cl75-serial-v4.1', 'sha256': PAY['code_files']['serial_driver.py']},
        'code_listing': code, 'v4_code_listing': v4, 'control_listing': control,
        'supplement_code_listing': {'supplement_committed.py': f('fa3c6266afebe7c54858d456958d55d38bfc8a21c14649e167d8efc87101569e')},
        'idx0': S.ORDER.index(B3), 'status_ok': True, 'status': snapshot_status(), 'isolation_files': {'count': 1, 'proc_refs': [], 'scan_ok': True},
        'isolation': [{'path': 'a', 'open': 'mode=ro&immutable=1', 'active_held_reserved_sum': sum(r.get('active_held_reserved_sum', 0) for r in iso['ledgers']), 'stat_before': {'': [1]}, 'stat_after': {'': [1]}}],
        'free': free, 'products': {b: {'output_root': 'x', 'exists': False} for b in NS['PLAN']}, 'plan_receipts': {b: [] for b in NS['PLAN']},
        'bound': bound_obs(cfg)[0], 'provenance': bound_obs(cfg)[1], 'interpreter': {'is_file': True, 'executable': True},
        'unitraj': {r: {'is_file': True, 'stable': True, 'sha256': s} for r, s in {**PAY['unitraj_bound'], **PAY['unitraj_register_only']}.items()},
        'dev': {'failure_receipt': {'is_file': True, 'stable': True, 'sha256': dev['failure_receipt_sha256'], 'recorded_residual': {'tree_state_sha256': dev['expected_tree_state_sha256']}},
                'measured_residual': {'tree_state_sha256': dev['expected_tree_state_sha256']}, 'acceptance_record_path': 'acc', 'acceptance_record_present': False},
        'new_files': {x['name']: {'is_file': True, 'stable': True, 'sha256': x['sha256'], 'size': x['size'], 'mode': '0o100444'} for x in PAY['new_files']},
        'progress': {'sha256': PAY['progress']['sha256'], 'size': PAY['progress']['size'], 'lines': PAY['progress']['lines']},
        'old_0003': {'receipt': {'is_file': True, 'stable': True, 'sha256': old['receipt_sha256'], 'recorded_residual': {'tree_state_sha256': old['expected_tree_state_sha256']}},
                     'measured_residual': {'tree_state_sha256': old['expected_tree_state_sha256']}, 'names_and_sizes': copy.deepcopy(old['names_and_sizes'])},
        'start_problems': [], 'start_evidence': {'dev-v1': ev}, 'commit_tokens': {b: {'ok': True} for b in NS['PLAN']}, 'loginctl': {'user_manager': 'running'},
        'scans': {'early': clean_scan(), 'isolation': clean_scan(), 'final': clean_scan()}}


def decide(obs, cfg=None, payload=None):
    NS['PAYLOAD'] = payload or PAY
    return NS['decide_c2r'](obs, cfg or CFG, S, D, shared_budget, payload or PAY)


def test_decide_positive():
    v = decide(base_obs())
    assert v['all_pass'] and not v['stop_reasons'], v['stop_reasons']
    g = v['four_gate_dry_run']
    assert g['next_batch'] == B3 and g['future_items_ids'] == ['train-s02-batch-0004', 'train-s02-batch-0005', 'train-s02-batch-0001']
    assert g['future_after_next'] == 73421365248 and g['A_driver']['future'] == 73421365248 and g['B_including_next']['future'] == 73421365248 + g['next_reservation']
    assert g['A_driver']['evaluate']['stages']['autobot_h5']['committed'] == PAY['autobot_committed_baseline']
    return {'criteria': sorted(v['checks']), 'count': len(v['checks']), 'future': g['future_after_next'], 'next_reservation': g['next_reservation'],
            'A_readings_snapshot': g['A_driver']['readings'], 'B_readings_snapshot': g['B_including_next']['readings'],
            'old_0003_residual_in_committed': PAY['autobot_committed_baseline']}


def variants():
    """name -> (mutation(obs, cfg, payload), the exact set of criteria that must fail)."""
    old = PAY['old_0003']
    note, rec, conf = (x['name'] for x in PAY['new_files'])
    run_rel = PAY['control_record_only']
    holder = {4003: TPS.proc('python3', 1, 900, TPS.U, ['python3', 'h.py'], cwd='/tmp', fd={'3': old['output_root'] + '/0.h5'})}

    def row(o, tok):
        return next(r for r in o['status']['reservations'] if r['token'] == tok)

    def setv(fn):
        return fn
    v = {
        'approval_note_missing': (lambda o, c, p: o['new_files'].__setitem__(note, {'exists': False, 'is_file': False}), {'three_new_files_present_readonly'}),
        'record_other_sha': (lambda o, c, p: o['new_files'][rec].update(sha256='0' * 64), {'three_new_files_present_readonly'}),
        'config_file_writable': (lambda o, c, p: o['new_files'][conf].update(mode='0o100644'), {'three_new_files_present_readonly'}),
        'new_file_other_size': (lambda o, c, p: o['new_files'][note].update(size=1), {'three_new_files_present_readonly'}),
        'control_extra_top_name': (lambda o, c, p: o['control_listing'].update({'stray.txt': {'kind': 'f'}}), {'control_dir_expected_state', 'control_dir_top_names_24_plus_3'}),
        'control_missing_new_file': (lambda o, c, p: o['control_listing'].pop(note), {'control_dir_expected_state', 'control_dir_top_names_24_plus_3'}),
        'control_extra_under_0002_outside_run': (lambda o, c, p: o['control_listing'].update({'train-s02-batch-0002/run-other': {'kind': 'd'}}), {'control_dir_expected_state'}),
        'old_control_entry_changed': (lambda o, c, p: o['control_listing']['serial_config_v4.json'].update(sha256='0' * 64), {'control_dir_expected_state'}),
        'old_0003_plan_write_changed': (lambda o, c, p: o['control_listing'][B3 + '/run-1793324090858532204/plan_write.json'].update(sha256='0' * 64), {'control_dir_expected_state'}),
        'progress_appended_before_launch': (lambda o, c, p: o['progress'].update(sha256='0' * 64, lines=16), {'progress_baseline_15_lines'}),
        'ledger_old_0003_other_state': (lambda o, c, p: row(o, old['token']).update(state='HELD'), {'old_0003_closed_residual_as_billed', 'non_terminal_only_old_held'}),
        'ledger_old_0003_other_actual': (lambda o, c, p: row(o, old['token']).update(actual_written_bytes=1), {'old_0003_closed_residual_as_billed'}),
        'ledger_old_0003_row_missing': (lambda o, c, p: o['status']['reservations'].remove(row(o, old['token'])), {'old_0003_closed_residual_as_billed'}),
        'ledger_0002_not_committed': (lambda o, c, p: row(o, '5e3dbde305b14ebca3652c817aadcb1c').update(state='ACTIVE'), {'batches_6_7_9_20_2_committed_as_billed', 'non_terminal_only_old_held'}),
        'ledger_active_row': (lambda o, c, p: o['status']['reservations'].append({'token': 'x', 'state': 'ACTIVE', 'stage': 'autobot_h5', 'reserved_bytes': 1, 'actual_written_bytes': 0}), {'non_terminal_only_old_held'}),
        'old_residual_billing_dropped': (lambda o, c, p: o['status']['stages']['autobot_h5'].update(committed_bytes=PAY['autobot_committed_baseline'] - old['committed_residual_bytes']), {'autobot_h5_committed_equals_baseline'}),
        'old_receipt_changed': (lambda o, c, p: o['old_0003']['receipt'].update(sha256='0' * 64), {'old_0003_receipt_sha'}),
        'old_residual_name_changed': (lambda o, c, p: o['old_0003']['names_and_sizes'].append(['extra', 1]), {'old_0003_residual_names_sizes'}),
        'old_residual_tree_changed': (lambda o, c, p: o['old_0003']['measured_residual'].update(tree_state_sha256='0' * 64), {'old_0003_residual_tree_state_measured'}),
        'old_residual_process_reference': (lambda o, c, p: o['scans'].__setitem__('final', TPS.run(TPS.with_(holder))),
                                           {'old_0003_residual_no_process_reference', 'dev_residual_no_process_reference', 'processes_no_other_job_reference_or_unreadable'}),
        'b0002_receipt_changed': (lambda o, c, p: o['control_listing'][PAY['b0002_receipt_rel']].update(sha256='0' * 64), {'batch2_receipt_sha', 'control_dir_expected_state'}),
        'new_root_exists': (lambda o, c, p: o['products'][B3].update(exists=True), {'product_dirs_absent'}),
        'start_problems_not_empty': (lambda o, c, p: o.__setitem__('start_problems', ['x']), {'resume_start_problems_empty'}),
        'driver_did_not_read_third_source': (lambda o, c, p: o['start_evidence']['dev-v1'].pop('ruling_source_2'), {'driver_read_record_and_three_sources'}),
        'commit_token_not_ok': (lambda o, c, p: o['commit_tokens'].update({B3: {'ok': False}}), {'commit_tokens_all_ok'}),
        'free_too_low': (lambda o, c, p: o.__setitem__('free', 1000), {'four_gates_A_driver', 'four_gates_B_including_next'}),
        'config_still_old_record': (lambda o, c, p: c['resume']['stopped_pending_ruling'][0].update(ruling_record={'path': '/x', 'sha256': '0' * 64}), {'dev_exception_rebound_as_registered'}),
        'config_two_sources': (lambda o, c, p: c['resume']['stopped_pending_ruling'][0]['ruling_sources'].pop(), {'dev_exception_rebound_as_registered'}),
        'config_old_task_id': (lambda o, c, p: next(e for e in c['sequence'] if e['batch_id'] == B3).update(task_id=old['task_id']), {'batch3_new_identity_in_config'}),
        'config_old_root': (lambda o, c, p: next(e for e in c['sequence'] if e['batch_id'] == B3).update(output_root=old['output_root']), {'batch3_new_identity_in_config'}),
        'bound_file_absent': (lambda o, c, p: o['bound'][0].update(is_file=False), {'bound_files_present_and_equal'}),
        'unknown_relative_binding': (lambda o, c, p: o['bound'].append({'path': 'rel.json', 'non_absolute': True, 'expected_sha256': ['0' * 64]}), {'bound_files_present_and_equal'}),
        'provenance_item_missing': (lambda o, c, p: o['provenance']['items'].pop(), {'bound_files_present_and_equal'}),
        'scan_unreadable_process': (lambda o, c, p: o['scans'].__setitem__('early', TPS.run(TPS.with_({2101: TPS.unreadable(TPS.proc('x', 500, 201, TPS.U, ['x']))}))),
                                    {'processes_no_other_job_reference_or_unreadable', 'dev_residual_no_process_reference', 'old_0003_residual_no_process_reference'}),
    }
    return v


def test_decide_negative():
    out = {}
    for name, (mut, want) in variants().items():
        obs, cfg, pay = base_obs(), copy.deepcopy(CFG), PAY
        mut(obs, cfg, pay)
        got = set(decide(obs, cfg)['stop_reasons'])
        assert got == want, (name, sorted(got), sorted(want))
        out[name] = {'refused_by': 'local tool (remote criterion)', 'criteria': sorted(got)}
    return out


def test_decide_record_only_entries_are_recorded_not_judged():
    obs = base_obs()
    obs['control_listing'][PAY['control_record_only'] + 'plan_verify.json'] = {'kind': 'f', 'size': 1, 'sha256': 'a' * 64}
    v = decide(obs)
    assert v['all_pass'] and 'plan_verify.json' in str(v['checks']['control_record_only_entries_listed']['entries'])
    return 'recorded'


def test_memory_never_a_criterion_and_read_failure_no_signal():
    src = R.REMOTE_SCRIPT.read_text(encoding='utf-8')
    tree = ast.parse(src)
    fn = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == 'decide_c2r')
    seg = ast.get_source_segment(src, fn)
    assert 'memory' not in seg.replace('The memory rows are not read here', '')
    called = {n.func.attr for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)}
    for bad in ('kill', 'killpg', 'unlink', 'remove', 'rmdir', 'rmtree', 'rename', 'truncate', 'send_signal', 'terminate'):
        assert bad not in called, bad
    NS['PAYLOAD'] = PAY

    def boom(cmd, timeout=120):
        raise RuntimeError('no such command')
    real = NS['run']
    NS['run'] = boom
    try:
        row = NS['memory_snapshot']('x', uid=1000)
    finally:
        NS['run'] = real
    assert row['read_errors'] and set(row['read_errors']) >= {'date', 'oomctl'}
    v1, v2 = decide(base_obs()), decide({**base_obs(), 'memory': {'garbage': True}})
    assert v1['all_pass'] and v2['all_pass']
    return {'read_errors_recorded': sorted(row['read_errors'])}


def test_oomctl_filter_and_psi():
    text = ('Dry Run: no\nSystem Context:\n\tMemory: Used: 1G\nMemory Pressure Monitored CGroups:\n\tPath: /user.slice/user-5.slice/user@5.service\n\t\tPressure: x\n'
            '\tPath: /user.slice/user-1000.slice/user@1000.service\n\t\tPressure: y\n\tPath: /system.slice/z\n\t\tPressure: z\n')
    got = NS['filter_oomctl'](text, 1000)
    assert got['other_branches_not_kept'] == 2 and '\t\tPressure: y' in got['kept_lines'] and '\t\tPressure: x' not in got['kept_lines'] and 'Dry Run: no' in got['kept_lines']
    snap, total = NS['psi']('some avg10=0.10 avg60=0 avg300=0 total=99\nfull avg10=0 avg60=0 avg300=0 total=5\n')
    assert total == {'some': '99', 'full': '5'} and snap['some']['avg10'] == '0.10' and 'total' not in snap['some']
    return 'ok'


def test_unchanged_functions_vs_v0834():
    def segs(path):
        src = Path(path).read_text(encoding='utf-8')
        return {n.name: ast.get_source_segment(src, n) for n in ast.parse(src).body if isinstance(n, (ast.FunctionDef, ast.ClassDef))}
    a, b = segs(OLD / 'remote_c2_v4_1.py'), segs(R.REMOTE_SCRIPT)
    same = ('emit', 'run', 'sha_file', 'stat_tuple', 'sha_stat', 'listing', 'status_rpc', 'isolation_ledger', 'bindings', 'loginctl', 'four_gates', 'stat_fields',
            'launch', 'sha_bytes', 'put', 'ProcFS', 'err_kind', 'under', 'arg_hits', 'visible_paths', 'hits_of', 'own_chain', 'read_items', 'cgroup_path',
            'companion_first_look', 'user_manager_companion', 'scan_processes', 'scan')
    diff = [n for n in same if a.get(n) != b.get(n)]
    assert not diff, diff
    ra, rb = segs(OLD / 'run_c2_v4_1.py'), segs(TOOLS / 'run_c2r_v4_1.py')
    rsame = ('deploy_attempt_problems', 'strict_jsonl', 'gate', 'attempt_dirs', 'top_segments', 'prior_judge', 'prior_version_problems', 'deployed_attempt_problems', 'v0833_history_problems')
    rdiff = [n for n in rsame if ra.get(n) != rb.get(n)]
    assert not rdiff, rdiff
    return {'remote_identical': same, 'runner_identical': rsame}


def test_provenance_split():
    assert R.provenance_problems()[0] == []
    server, items, probs = NS['provenance_split'](CFG)
    assert len(items) == 2 and not probs and 'SERIAL_CONFIG_C2_v4_1_DRAFT.json' not in server and 'SERIAL_CONFIG_C2_DRAFT.json' not in server
    out = {}
    for name, mut in (('c2r_other_sha', lambda c: c['c2r']['derived_from'].update(sha256='0' * 64)), ('c2r_extra_key', lambda c: c['c2r']['derived_from'].update(x=1)),
                      ('c2_other_path', lambda c: c['c2']['derived_from'].update(path='other.json')), ('c2r_missing', lambda c: c['c2r'].pop('derived_from'))):
        c = copy.deepcopy(CFG)
        mut(c)
        p, _ = R.provenance_problems(cfg=c)
        assert p, name
        out[name] = 'refused by local tool'
    c = copy.deepcopy(CFG)
    c['c2r']['same_again'] = dict(CFG['c2r']['derived_from'])  # the same pair elsewhere stays a server binding
    assert 'SERIAL_CONFIG_C2_v4_1_DRAFT.json' in NS['provenance_split'](c)[0]
    with tempfile.TemporaryDirectory() as tmp:
        f = Path(tmp) / 'SERIAL_CONFIG_C2_v4_1_DRAFT.json'
        f.write_bytes(b'changed')
        files = dict(R.PROVENANCE_FILES)
        files[('c2r', 'derived_from')] = (f, files[('c2r', 'derived_from')][1])
        assert any('SHA' in x for x in R.provenance_problems(prov_files=files)[0])
        files[('c2r', 'derived_from')] = (Path(tmp) / 'absent.json', files[('c2r', 'derived_from')][1])
        assert any('missing' in x for x in R.provenance_problems(prov_files=files)[0])
    return out


def test_c2r_ruling_six_files_read():
    assert R.c2r_local_problems() == []
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        for i in CFG['c2r']['ruling']['items']:
            (root / i['local_dir']).mkdir(exist_ok=True)
            shutil.copy(T5 / i['local_dir'] / i['name'], root / i['local_dir'] / i['name'])
        assert R.ruling_file_problems(CFG, root) == []
        out = {}
        for i in CFG['c2r']['ruling']['items']:
            f = root / i['local_dir'] / i['name']
            raw = f.read_bytes()
            f.write_bytes(raw + b' ')
            assert any(i['name'] in p for p in R.ruling_file_problems(CFG, root)), i['name']
            f.unlink()
            assert any(i['name'] in p for p in R.ruling_file_problems(CFG, root)), i['name']
            f.write_bytes(raw)
            out[i['name']] = 'changed and missing refused by local tool'
    c = copy.deepcopy(CFG)
    c['c2r']['ruling']['items'].pop()
    assert R.ruling_file_problems(c)
    return out


def test_registration_consistency_local_tool():
    out = {}

    def refused(name, cfg=None, rec=None, note=None, text=None):
        p = R.registration_problems(cfg or CFG, rec or REC, note or NOTE)
        assert p and (not text or any(text in x for x in p)), (name, p)
        out[name] = {'refused_by': 'local tool', 'problems': p}
    c = copy.deepcopy(CFG)
    c['resume']['stopped_pending_ruling'][0]['ruling_sources'].reverse()
    refused('sources_order', cfg=c, text='order')
    r = copy.deepcopy(REC)
    r['user_sources'][2]['name'] = 'OTHER.md'
    refused('record_source_name', rec=r, text='name')
    c = copy.deepcopy(CFG)
    c['c2r']['dev_exception_rebind']['new_record']['sha256'] = '0' * 64
    refused('rebind_registration_sha', cfg=c, text='dev_exception_rebind')
    # must_contain present in the file, but only in the reviewer's annex: the driver cannot see this, the local tool refuses
    annex_only = '用户原文段已含提示 §3.1 要求的四类内容'
    assert annex_only in NOTE.decode('utf-8') and annex_only not in R.user_section(NOTE.decode('utf-8'))[0]
    r = copy.deepcopy(REC)
    r['user_sources'][2]['must_contain'] = r['user_sources'][2]['must_contain'] + [annex_only]
    refused('must_contain_only_in_annex', rec=r, text='outside the user section')
    assert annex_only in NOTE.decode('utf-8')  # the whole-file match the driver does would accept it
    out['must_contain_only_in_annex']['driver_whole_file_match_would_accept'] = True
    r = copy.deepcopy(REC)
    r['user_sources'][2]['must_contain'] = []
    refused('must_contain_empty', rec=r)
    refused('note_other_bytes', note=NOTE + b' ', text='third ruling source')
    return out


def copy_ev(tmp, real, name):
    dst = Path(tmp) / name
    shutil.copytree(real, dst)
    return dst


def fake_ssh(calls, rc=0, stdout=b''):
    def ssh(cmd, input=None, capture_output=None, timeout=None):
        calls.append(cmd)
        return type('CP', (), {'returncode': rc, 'stdout': stdout, 'stderr': b''})()
    return ssh


def test_history_tamper_refuses_before_ssh():
    assert R.history_problems()[0] == []
    out = {}
    with tempfile.TemporaryDirectory() as tmp:
        def refused(name, base_ev, kw, mut, text):
            ev = copy_ev(tmp, base_ev, name)
            mut(ev)
            calls = []
            root = Path(tmp) / ('out_' + name)
            try:
                R.run_mode(['x', 'preflight', R.APPROVALS['preflight']], ssh=fake_ssh(calls), ev_root=root, **{kw: ev})
            except SystemExit as exc:
                assert text in str(exc), (name, str(exc)[:300])
                assert not calls and not root.exists(), name
                out[name] = 'refused by local tool before SSH'
                return
            raise AssertionError(name + ' not refused')
        v834 = R.V834_EV
        refused('v0834_attempt_02', v834, 'v834_ev', lambda e: (e / 'launch/attempt_02').mkdir(), 'other than preflight')
        refused('v0834_extra_poll', v834, 'v834_ev', lambda e: (e / 'polls/poll_005.json').write_text('{}'), 'four registered')
        refused('v0834_unknown_entry', v834, 'v834_ev', lambda e: (e / 'notes.txt').write_text('x'), 'unregistered')
        refused('v0834_deploy_dir', v834, 'v834_ev', lambda e: (e / 'deploy').mkdir(), 'unregistered')

        def attempt_exit(e):
            f = e / 'launch/attempt_01/attempt.json'
            d = json.loads(f.read_text(encoding='utf-8'))
            d['exit_code'] = 255
            f.write_text(json.dumps(d), encoding='utf-8')
        refused('v0834_launch_exit_differs', v834, 'v834_ev', attempt_exit, 'launch attempt_01')
        refused('v0833_launch_appears', R.V833_EV, 'v833_ev', lambda e: (e / 'launch/attempt_01').mkdir(parents=True), 'launch')
        refused('v0832_attempt_02', R.PRIOR_EV, 'prior_ev', lambda e: (e / 'deploy/attempt_02').mkdir(), 'attempt_01')
        # the 156 files themselves
        root = Path(tmp) / 'old_tree'
        for d in R.OLD_DIRS:
            shutil.copytree(T5 / d, root / d)
        assert R.old_evidence_problems(root) == []
        target = root / 'cl83_4_c2_tools/evidence/polls/poll_004.json'
        raw = target.read_bytes()
        target.write_bytes(raw + b' ')
        assert any('changed' in p for p in R.old_evidence_problems(root))
        target.unlink()
        assert any('missing' in p for p in R.old_evidence_problems(root))
        target.write_bytes(raw)
        (root / 'cl83_2_c2_tools/evidence/new.txt').write_text('x')
        assert any('added' in p for p in R.old_evidence_problems(root))
        out['old_evidence_changed_missing_added'] = 'refused by local tool'
        # CL87 and v0.88
        cl = Path(tmp) / 'cl87'
        shutil.copytree(R.CL87_DIR, cl)
        assert R.run_end_and_forensics_problems(cl) == []
        (cl / 'attempt_02').mkdir()
        assert any('attempt_01' in p for p in R.run_end_and_forensics_problems(cl))
        shutil.rmtree(cl / 'attempt_02')
        (cl / 'attempt_01/stderr.txt').write_text('x')
        assert any('stderr.txt' in p for p in R.run_end_and_forensics_problems(cl))
        v = Path(tmp) / 'v088'
        shutil.copytree(R.V088_DIR, v)
        assert R.v088_problems(v) == []
        (v / 'evidence/attempt_01').mkdir()
        (v / 'evidence/attempt_01/stdout.jsonl').write_text('{}')
        assert any('added' in p for p in R.v088_problems(v))
        out['cl87_and_v088'] = 'refused by local tool'
    return out


def deploy_attempt(ev, n, stdin_sha, rc=3, kinds=('nvidia_smi', 'pre_deploy_verdict', 'done'), all_pass=False, deployed=False, note=None):
    a = ev / ('attempt_%02d' % n)
    a.mkdir(parents=True)
    rows = []
    for k in kinds:
        row = {'kind': k}
        if k == 'pre_deploy_verdict':
            row['all_pass'] = all_pass
        if k == 'done':
            row['deployed'] = deployed
        rows.append(row)
    (a / 'stdout.jsonl').write_text(''.join(json.dumps(r) + '\n' for r in rows), encoding='utf-8')
    (a / 'attempt.json').write_text(json.dumps({'exit_code': rc, 'note': note}), encoding='utf-8')
    (a / 'stdin.sha256').write_text(stdin_sha + '\n', encoding='utf-8')
    (a / 'PAYLOAD.json').write_text('{}', encoding='utf-8')
    return a


def test_gates():
    stdin = {m: sha(R.script_for(R.build_payload(m))) for m in R.APPROVALS}
    out = {'stdin_sha256': stdin}
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)

        def go(mode, line, root, rc=0, stdout=b'{"kind": "done"}\n'):
            calls = []
            try:
                res = R.run_mode(['x', mode, line], ssh=fake_ssh(calls, rc, stdout), ev_root=root)
                return 'ran', len(calls), res
            except SystemExit as exc:
                assert not calls
                return 'refused', 0, str(exc)
        # lines
        assert go('deploy', 'wrong line', tmp / 'a')[0] == 'refused'
        assert go('preflight', R.APPROVALS['deploy'], tmp / 'a')[0] == 'refused'
        # launch: one-shot whatever the outcome
        for label, rc, stdout in (('exit0', 0, b''), ('exit255', 255, b''), ('exit3', 3, b'')):
            root = tmp / ('launch_' + label)
            r = go('launch', R.APPROVALS['launch'], root, rc, stdout)
            assert r[:2] == ('ran', 1), r
            r = go('launch', R.APPROVALS['launch'], root)
            assert r[0] == 'refused' and 'one-shot' in r[2], r
        root = tmp / 'launch_timeout'

        def timeout_ssh(cmd, input=None, capture_output=None, timeout=None):
            raise R.subprocess.TimeoutExpired(cmd, timeout)
        res = R.run_mode(['x', 'launch', R.APPROVALS['launch']], ssh=timeout_ssh, ev_root=root)
        assert res['note'] == 'local timeout'
        assert go('launch', R.APPROVALS['launch'], root)[0] == 'refused'
        out['launch_one_shot'] = 'after exit 0, 3, 255 and timeout: refused by local tool'
        # the used v0.83.4 launch neither refuses nor allows: the first attempt of this version needs its own line only
        assert go('launch', R.APPROVALS['launch'], tmp / 'first')[:2] == ('ran', 1)
        assert go('launch', '批准 CL v0.83.4 阶段 C：launch', tmp / 'first2')[0] == 'refused'
        # preflight repeats, also after a launch attempt
        root = tmp / 'pf'
        assert go('preflight', R.APPROVALS['preflight'], root)[:2] == ('ran', 1)
        assert go('preflight', R.APPROVALS['preflight'], root)[:2] == ('ran', 1)
        # deploy retry
        line2 = R.APPROVALS['deploy'] + ' 第 2 次'
        root = tmp / 'd_ok'
        deploy_attempt(root / 'deploy', 1, stdin['deploy'])
        assert go('deploy', R.APPROVALS['deploy'], root)[0] == 'refused'  # needs the numbered line
        r = go('deploy', line2, root)
        assert r[:2] == ('ran', 1), r
        for label, kw, text in (('exit4_partial', dict(rc=4, kinds=('nvidia_smi', 'pre_deploy_verdict', 'config_written', 'deploy_failed', 'done'), all_pass=True), 'not 3'),
                                ('exit0_deployed', dict(rc=0, kinds=('nvidia_smi', 'pre_deploy_verdict', 'config_written', 'deploy_verified', 'done'), all_pass=True, deployed=True), 'not 3'),
                                ('exit255_empty', dict(rc=255, kinds=()), 'not 3'),
                                ('timeout', dict(rc=None, kinds=('nvidia_smi',), note='local timeout'), 'not 3'),
                                ('exit3_write_event', dict(rc=3, kinds=('nvidia_smi', 'pre_deploy_verdict', 'config_written', 'done')), 'write-branch'),
                                ('exit3_all_pass', dict(rc=3, all_pass=True), 'all_pass false'),
                                ('exit3_truncated', dict(rc=3, kinds=('nvidia_smi', 'pre_deploy_verdict')), 'incomplete')):
            root = tmp / ('d_' + label)
            deploy_attempt(root / 'deploy', 1, stdin['deploy'], **kw)
            r = go('deploy', line2, root)
            assert r[0] == 'refused' and text in r[2], (label, r)
            out['deploy_retry_' + label] = 'refused by local tool'
        root = tmp / 'd_payload'
        deploy_attempt(root / 'deploy', 1, '0' * 64)
        r = go('deploy', line2, root)
        assert r[0] == 'refused' and 'stdin SHA differs' in r[2]
        out['deploy_retry_changed_payload'] = 'refused by local tool'
        # evidence of one run
        root = tmp / 'ev'
        r = go('preflight', R.APPROVALS['preflight'], root, stdout=b'{"kind": "done", "launched": false}\n')
        a = root / 'preflight/attempt_01'
        assert sorted(p.name for p in a.iterdir()) == ['PAYLOAD.json', 'SSH_EXIT.json', 'attempt.json', 'stderr.raw', 'stdin.sha256', 'stdout.jsonl']
        doc = json.loads((a / 'PAYLOAD.json').read_text(encoding='utf-8'))
        assert doc['tool_version'] == 'cl-v0.88.1' and doc['c2r_local_check']['problems'] == [] and doc['v0834_history_check']['problems'] == []
    return out


def test_deploy_payload_three_files_only():
    p = R.build_payload('deploy')
    assert sorted(p['file_items']) == sorted(n for n, _ in R.NEW_FILES) and p['write_order'] == [n for n, _ in R.NEW_FILES]
    assert p['write_order'] == ['APPROVAL_NOTE_CL_v0_88_1.md', 'RESUME_EXCEPTION_RULING_dev-v1_c2r.json', 'serial_config_c2r_v4_1.json']
    assert 'file_items' not in R.build_payload('preflight')
    assert len(p['code_files']) + len(p['ruling_files']) == 14
    return {x['name']: x['sha256'] for x in p['new_files']}


# ---------- poll ----------
RUN_TAG = 'run-new'
PATHS = {b: '/c/%s/%s/BATCH_RECEIPT.json' % (b, RUN_TAG) for b in P.PLAN}


def line(bid, run_tag=RUN_TAG, status='COMMITTED', token=None, rsha='r' * 64):
    return json.dumps({'batch_id': bid, 'run_tag': run_tag, 'status': status, 'token': token if token is not None else 'tok' + bid[-4:], 'receipt_path': PATHS.get(bid), 'receipt_sha256': rsha, 'failure': None})


def receipt(bid, run_tag=RUN_TAG, status='COMMITTED', token=None, rsha='r' * 64, task=None, mkdir=None):
    return {'sha256': rsha, 'batch_id': bid, 'token': token if token is not None else 'tok' + bid[-4:], 'run_tag': run_tag, 'status': status,
            'reserve_task_id': task or (P.NEW_0003['task_id'] if bid == P.PLAN[0] else 'other'), 'mkdir_path': mkdir or (P.NEW_0003['output_root'] if bid == P.PLAN[0] else '/o')}


def reading(lines=(), receipts=None, **kw):
    r = {'prefix': {'sha256': P.BASE_SHA, 'bytes': P.BASE_SIZE, 'lines': P.BASE_LINES}, 'progress_ends_with_newline': True, 'run_tag': RUN_TAG, 'new_lines': list(lines),
         'receipts': {str(i): x for i, x in enumerate(receipts or [])}, 'driver': {'alive': True}, 'progress_line_count': 15 + len(lines), 'date': 'd'}
    r.update(kw)
    return r


def test_poll_judge():
    out = {}
    ok = P.judge(reading([line(P.PLAN[0])], [receipt(P.PLAN[0])]), 15)
    assert not ok['problems'] and not ok['not_committed'] and len(ok['new']) == 1
    full = P.judge(reading([line(b) for b in P.PLAN], [receipt(b) for b in P.PLAN]), 15)
    assert not full['problems']
    assert not P.judge(reading(), 15)['problems']  # line 15 (old run_tag) is in the prefix, not judged

    def bad(name, res, text):
        got = P.judge(res, 15)['problems']
        assert any(text in x for x in got), (name, got)
        out[name] = 'poll stops and reports'
    b0, b1, b2 = P.PLAN[:3]
    bad('prefix_changed', reading(prefix={'sha256': '0' * 64, 'bytes': P.BASE_SIZE, 'lines': 15}), 'first 15 lines')
    bad('repeat_0003', reading([line(b0), line(b0)], [receipt(b0), receipt(b0)]), 'repeated batch')
    bad('out_of_order', reading([line(b1)], [receipt(b1)]), 'another order')
    bad('skip_0004', reading([line(b0), line(b2)], [receipt(b0), receipt(b2)]), 'another order')
    bad('other_run_tag_not_filtered', reading([line(b0, run_tag='run-other')], [receipt(b0, run_tag='run-other')]), 'not filtered')
    bad('receipt_sha_differs', reading([line(b0)], [receipt(b0, rsha='0' * 64)]), 'receipt SHA')
    bad('receipt_unreadable', reading([line(b0)], [{'error': 'x'}]), 'receipt SHA')
    bad('receipt_token_differs', reading([line(b0)], [receipt(b0, token='t2')]), 'token')
    bad('receipt_run_tag_differs', reading([line(b0)], [receipt(b0, run_tag='run-x')]), 'run_tag')
    bad('old_token', reading([line(b0, token=P.OLD_TOKEN)], [receipt(b0, token=P.OLD_TOKEN)]), 'old token')
    bad('old_root_in_receipt', reading([line(b0)], [receipt(b0, mkdir='/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0003-autobot-full')]), 'not the new one')
    bad('old_task_in_receipt', reading([line(b0)], [receipt(b0, task='cl63-train-s02-batch-0003-autobot-full')]), 'not the new one')
    stopped = dict(receipt(b0, status='STOPPED_BEFORE_RESERVE'), batch_id=None)
    sb = P.judge(reading([line(b0, status='STOPPED_BEFORE_RESERVE')], [stopped]), 15)
    assert sb['not_committed'] and not sb['problems'], sb  # that receipt has no batch_id: not a contradiction, still a stop
    nc = P.judge(reading([line(b0, status='FAILED_HELD_CLOSED')], [receipt(b0, status='FAILED_HELD_CLOSED')]), 15)
    assert nc['not_committed'] and not nc['problems']
    return out


def test_poll_decide_and_loop():
    out = {}
    b0 = P.PLAN[0]
    with tempfile.TemporaryDirectory() as tmp:
        ev = Path(tmp)
        a = ev / 'launch/attempt_01'
        a.mkdir(parents=True)
        (a / 'stdout.jsonl').write_text(json.dumps({'kind': 'driver_started', 'pid': 7, 'stat': {'start_ticks': 9}}) + '\n', encoding='utf-8')

        def go(results, limit='6', sleep=None, clock=None):
            calls = []

            def ssh(cmd, input=None, capture_output=None, timeout=None):
                calls.append(input)
                res = results[min(len(calls) - 1, len(results) - 1)]
                if res == 'fail':
                    return type('CP', (), {'returncode': 255, 'stdout': b'', 'stderr': b'x'})()
                return type('CP', (), {'returncode': 0, 'stdout': json.dumps(res).encode(), 'stderr': b''})()
            naps = []
            rep = P.main(['poll', '1800', limit, '15'], ev=ev, ssh=ssh, sleep=(lambda s: naps.append(s)), clock=clock or (lambda: 0))
            shutil.rmtree(ev / 'polls')
            return rep, len(calls), naps
        rep, n, naps = go([reading(), reading([line(b0)], [receipt(b0)])])
        assert rep['stop'] == 'new COMMITTED line(s)' and n == 2 and naps == [1800, 1800]
        out['committed_line_ends_call'] = rep['stop']
        rep, n, _ = go(['fail'])
        assert rep['stop'] == 'ssh or output failure' and n == 1
        out['ssh_failure_no_retry'] = 'one ssh, report, stop'
        rep, n, _ = go([reading(driver={'alive': False})])
        assert rep['stop'] == 'driver gone' and n == 1
        rep, n, _ = go([reading([line(b0, status='FAILED_HELD_CLOSED')], [receipt(b0, status='FAILED_HELD_CLOSED')])])
        assert rep['stop'] == 'a line is not COMMITTED' and n == 1
        rep, n, _ = go([reading([line(b0, run_tag='run-other')], [receipt(b0, run_tag='run-other')])])
        assert rep['stop'] == 'contradiction' and n == 1
        rep, n, _ = go([reading(memory={'oomctl': {'read_error': 'x'}, 'meminfo': {'read_error': 'y'}})], limit='0')
        assert rep['stop'] == 'limit reached' and n == 0
        t = iter(range(0, 10 ** 9, 3600))
        rep, n, _ = go([reading(memory={'oomctl': {'read_error': 'x'}})], limit='3', clock=lambda: next(t))
        assert rep['stop'] == 'limit reached' and n >= 1
        out['memory_read_failure_changes_nothing'] = 'no stop from a failed memory read'
        try:
            P.main(['poll', '60', '1', '15'], ev=ev, ssh=None)
            raise AssertionError('interval < 1800 accepted')
        except AssertionError as exc:
            assert 'accepted' not in str(exc)
        script = P.POLL
        assert 'kill' not in script and 'unlink' not in script and 'timedatectl' not in script
        assert 'batch-0003-autobot-full-r2' in script and 'serial_config_c2r_v4_1.json' in script
    return out


def main():
    with contextlib.redirect_stdout(io.StringIO()):  # the tools print their reports
        for name, fn in sorted((k, v) for k, v in globals().items() if k.startswith('test_') and callable(v)):
            record(name, fn)
    out = {'results': RESULTS, 'details': DETAILS, 'tools': {n: sha((TOOLS / n).read_bytes()) for n in ('remote_c2r_v4_1.py', 'run_c2r_v4_1.py', 'poll_c2r.py')},
           'summary': {'cases': len(RESULTS), 'passed': sum(v == 'PASS' for v in RESULTS.values())}}
    print(json.dumps(out, indent=1, ensure_ascii=False, default=str))
    return 0 if all(v == 'PASS' for v in RESULTS.values()) else 1


if __name__ == '__main__':
    sys.exit(main())
