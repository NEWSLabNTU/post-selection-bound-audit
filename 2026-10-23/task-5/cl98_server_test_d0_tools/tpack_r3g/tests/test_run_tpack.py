"""CL v0.98 T-pack local tests on Windows: the runner with a stub SSH, the config rule against the real rev7 config checks, the short names, the five entries and the offline reclassification, the keys-only reader on real numpy values, the comparison step.  No network, no server.
Run: python -B tests/test_run_tpack.py <out-json>"""
import base64
import importlib.util
import json
import os
import pickle
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

HERE = Path(os.environ.get('CL98_TPACK_UNDER_TEST') or Path(__file__).resolve().parent.parent)
REAL = Path(__file__).resolve().parent.parent
T5 = REAL.parent.parent
BASE = T5 / 'cl98_server_test_d0_tools' / 'tpack_r3'  # unchanged files: the entry, its template, the five entries
sys.path.insert(0, str(HERE))
sys.path.insert(1, str(T5 / 'cl98_server_test_d0_tools'))
sys.path.insert(2, str(BASE / 'rev7' / 'src'))
sys.path.insert(3, str(BASE))
sys.dont_write_bytecode = True
import runner_common_cl98 as C  # noqa: E402
import run_tpack as R  # noqa: E402
import make_entries as ME  # noqa: E402
import entry_config as EC  # noqa: E402
import entry_env as ENV  # noqa: E402
import entry_ledger as EL  # noqa: E402

C.T5 = T5
CHECKS = []
LINE = R.APPROVAL_LINE
GOOD_SCAN = {'vpn': [{'Name': C.VPN_NAME, 'ConnectionStatus': 'Connected'}], 'find_route': [{'InterfaceAlias': C.VPN_NAME}], 'exact_name': [], 'pattern_match': [], 'tcp_to_server': []}
WANT = C.prepare(R.GATE, T5)[3]


def check(name, ok, detail=None):
    CHECKS.append({'check': name, 'ok': bool(ok), 'detail': None if ok else repr(detail)[:1200]})


def tmp():
    return Path(tempfile.mkdtemp(prefix='tp'))


class Ssh:
    def __init__(self, rows=None, rc=0, raises=None):
        self.rows, self.rc, self.raises, self.calls = rows or [], rc, raises, []

    def __call__(self, argv, input=None, capture_output=None, timeout=None):
        self.calls.append((argv, input, timeout))
        if self.raises:
            raise self.raises
        return SimpleNamespace(returncode=self.rc, stdout=''.join(json.dumps(r) + '\n' for r in self.rows).encode(), stderr=b'')


def run(ev, tail, ssh=None, scan=None, expected=WANT):
    return C.run_gate(R.GATE, ['tool.py'] + tail, ev_root=str(ev), ssh=ssh or Ssh(), scanner=lambda: scan or GOOD_SCAN, which=lambda n: C.SSH_EXE, root=T5, expected_sha=expected)


def t_runner():
    ev = tmp()
    try:
        s = Ssh()
        check('a wrong line is refused', C.run_gate(R.GATE, ['t', 'wrong'], ev_root=str(ev)) == 2)
        check('the T1R2 line is refused', C.run_gate(R.GATE, ['t', '批准 CL v0.98：路线 A T0＋T1 服务器执行'], ev_root=str(ev)) == 2)
        check('without --confirmed exit 5, no SSH, no attempt', run(ev, [LINE], s) == 5 and not s.calls and not (ev / 'tpack').exists())
        check('another stdin SHA: exit 3, no SSH', run(ev, [LINE, '--confirmed', 'ok'], s, expected='0' * 64) == 3 and not s.calls)
        check('VPN not connected: exit 5', run(ev, [LINE, '--confirmed', 'ok'], s, scan=dict(GOOD_SCAN, vpn=[])) == 5 and not s.calls)
        s = Ssh([{'section': 'done', 'reached': 'precheck', 'all_expected': False, 'reason': 'no stage'}])
        code = run(ev, [LINE, '--confirmed', 'ok'], s)
        check('a precheck stop: exit 6, one SSH, the bound stdin', code == 6 and len(s.calls) == 1 and C.sha(s.calls[0][1]) == WANT and s.calls[0][2] == R.SSH_TIMEOUT_S, code)
        s2 = Ssh()
        check('an existing attempt: exit 4, no SSH', run(ev, [LINE, '--confirmed', 'ok'], s2) == 4 and not s2.calls)
        check('the judgement file is written', (ev / 'tpack' / 'attempt_01' / 'TPACK_JUDGEMENT.json').exists())
    finally:
        shutil.rmtree(ev, ignore_errors=True)
    for label, rows, rc, want, raises in (('every step as expected', [{'section': 'step_result', 'id': 't2-trainer', 'kind': 'run', 'returncode': 0, 'expected': 0, 'ok': True}, {'section': 'done', 'reached': 'x', 'all_expected': True}], 0, 0, None),
                                          ('a run returned 9', [{'section': 'step_result', 'id': 't2-trainer', 'kind': 'run', 'returncode': 9, 'expected': 0, 'ok': False}, {'section': 'done', 'reached': 't2-trainer', 'all_expected': False}], 0, 9, None),
                                          ('a run returned 1', [{'section': 'step_result', 'id': 't3-data', 'kind': 'run', 'returncode': 1, 'expected': 0, 'ok': False}, {'section': 'done', 'reached': 't3-data', 'all_expected': False}], 0, 7, None),
                                          ('a wait limit', [{'section': 'step_result', 'id': 't3-data', 'kind': 'run', 'returncode': None, 'wait_limit_passed': True, 'expected': 0, 'ok': False}, {'section': 'done', 'reached': 't3-data', 'all_expected': False}], 0, 7, None),
                                          ('no done row', [{'section': 'nvidia_smi'}], 0, 1, None), ('255', [], 255, 1, None), ('timeout', [], 0, 1, subprocess.TimeoutExpired('ssh', 1, output=b'', stderr=b''))):
        ev = tmp()
        try:
            s = Ssh(rows, rc, raises)
            code = run(ev, [LINE, '--confirmed', 'ok'], s)
            check('exit table: %s: exit %d, one SSH' % (label, want), code == want and len(s.calls) == 1, code)
        finally:
            shutil.rmtree(ev, ignore_errors=True)
    if not os.environ.get('CL98_TPACK_UNDER_TEST'):
        check('the stdin SHA written in the runner is the delivered one', WANT == R.EXPECTED_STDIN_SHA, (WANT, R.EXPECTED_STDIN_SHA))


LONGEST = '/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/pytorch_lightning/trainer/connectors/callback_connector.py'


def t_short_names():
    name = R.safe_name(LONGEST)
    check('short names: short, stable, keep the file name', len(name) <= 16 + 1 + R.SAFE_BASE_CHARS and name == R.safe_name(LONGEST) and name.endswith('callback_connector.py'), name)
    check('short names: two paths with one base name stay apart', R.safe_name('/a/x.py') != R.safe_name('/b/x.py'))
    check('short names: a name with odd characters is still plain', all(c.isalnum() or c in '._-' for c in R.safe_name('/a/b c:d*.py')), R.safe_name('/a/b c:d*.py'))
    base = tmp()
    try:
        deep = base / ('d' * max(1, 90 - len(str(base)))) / 'evidence' / 'tpack' / 'attempt_01'  # about as deep as the real evidence directory
        table, problems = R.save_retrieved(deep / 'files', {LONGEST: (b'abc', C.sha(b'abc')), '/x/empty': (b'', C.sha(b''))})
        mapped = json.loads((deep / 'files' / 'FILE_NAME_MAP.json').read_bytes())
        check('save: a deep evidence directory that the old names overflowed now holds the file', table[LONGEST]['saved'] and not problems and (deep / 'files' / table[LONGEST]['saved_name']).read_bytes() == b'abc', problems)
        check('save: the map keeps the remote path, name, size and SHA', mapped[LONGEST]['saved_name'] == table[LONGEST]['saved_name'] and mapped[LONGEST]['sha256'] == C.sha(b'abc') and mapped['/x/empty']['size'] == 0, mapped)
        check('save: the old name would not have fit here', len(str(deep / 'files' / 't0' / LONGEST.lstrip('/').replace('/', '__'))) > 260)
        _t, problems = R.save_retrieved(deep / 'files2', {'/x/a': (b'abc', '0' * 64)})
        check('save: content that differs from its stated SHA is reported', problems and 'differs' in problems[0], problems)
        with mock.patch.object(Path, 'write_bytes', side_effect=[OSError('no room'), len(b'{}')]):
            _t, problems = R.save_retrieved(deep / 'files3', {'/x/a': (b'abc', None)})
        check('save: a write failure is recorded, not a crash that loses the judgement', problems == ['/x/a: not saved'], problems)
        rows = [{'section': 'retrieved_meta', 'path': '/x/a', 'sha256': C.sha(b'abc'), 'size': 3}, {'section': 'retrieved_meta', 'path': '/x/e', 'sha256': C.sha(b''), 'size': 0}, {'section': 'retrieved_meta', 'path': '/x/lost', 'sha256': 'b' * 64, 'size': 9}, {'section': 'retrieved', 'item': '/x/a', 'part': 0, 'parts': 1, 'b64': base64.b64encode(b'abc').decode()}, {'section': 'done', 'all_expected': True, 'reached': 'x'}]
        adir = base / 'a'
        adir.mkdir()
        verdict, code = R.judge(rows, {}, {'exit_code': 0, 'done': rows[-1], 'remote_completion_unknown': False}, adir, adir)
        check('judge: an empty file is saved, a lost one is listed, and neither changes the exit', code == 0 and verdict['save_problems'] == ['/x/lost: content did not come back whole'] and verdict['file_name_map']['/x/e']['saved'] is True, verdict['save_problems'])
    finally:
        shutil.rmtree(base, ignore_errors=True)


def remote_namespace(payload):
    ns = {'__name__': 'remote_under_test', 'PAYLOAD_B64': base64.b64encode(json.dumps(payload).encode()).decode()}
    exec(compile(R.GATE.remote_script.read_bytes(), 'remote', 'exec'), ns)
    return ns


def t_config_rule():
    problems, step2, data, s, payload = C.prepare(R.GATE, T5)
    check('real: bindings, scans and lists hold', not problems, problems[:4])
    check('real: every run goes through the adapter, by its explicit value, and its file is deployed and bound', payload['common']['multistep_lr_adapter'] == 'drop_verbose_keyword_v1' and payload['common']['entry_code_sha256'].get('entry_lr_adapter.py') == payload['deploy']['files']['entry_lr_adapter.py']['sha256'], payload['common'].get('multistep_lr_adapter'))
    plan = {x['id']: x for x in payload['steps']}
    check('real: the gate target, the gpu environment and the devices name the same card', payload['gpu_target'] == dict(index=0, bus_id='00000000:01:00.0', name='NVIDIA GeForce RTX 5090', visible='0', order='PCI_BUS_ID', logical=0, proc_root='/proc', unattributed_mib=1024) and all(r['env']['CUDA_VISIBLE_DEVICES'] == '0' and r['env']['CUDA_DEVICE_ORDER'] == 'PCI_BUS_ID' and r['devices'] == [0] for r in payload['runs'] if r['accelerator'] == 'gpu'), payload['gpu_target'])
    check('real: eight gpu runs, two cpu runs, as planned', [r['id'] for r in payload['runs'] if r['accelerator'] == 'gpu'] == ['t4-a', 't4-b', 't5-part', 't5-rest', 't5-branch', 't6-whole', 't6-from-9', 't6-from-10'] and [r['id'] for r in payload['runs'] if r['accelerator'] == 'cpu'] == ['t2-trainer', 't3-data'], None)
    check('real: the cpu environment does not ask for a bus order', all('CUDA_DEVICE_ORDER' not in r['env'] for r in payload['runs'] if r['accelerator'] == 'cpu'), None)
    with mock.patch.dict(R.GPU_ENV, {'CUDA_VISIBLE_DEVICES': '1'}):
        check('real: an environment naming another card is a binding problem', any('target card' in p for p in R.binding_checks(T5)[0]), None)
    check('real: T2 alone is judged on the optimizer check; the milestone step reads the two saved states', plan['t2-trainer'].get('check_optimizer') is True and [x['id'] for x in payload['steps'] if x.get('check_optimizer')] == ['t2-trainer'] and plan['cmp-t6-milestone']['saved_state_epochs'] == [9, 10], plan['t2-trainer'])
    ns = remote_namespace(payload)
    ctx = {'frozen_sha': {k: 'c' * 64 for k in ('test_application.json', 'frozen_h_manifest.jsonl', 'frozen_roots.json', 'segment_indices.json')}, 'done_runs': {}, 'configs': {}}
    app = json.loads(base64.b64decode(payload['static']['test_application.json']['b64']))
    for step in [x for x in payload['steps'] if x['kind'] == 'run']:
        run = ns['RUNS_BY_ID'][step['id']]
        if step.get('parent'):
            with mock.patch.dict(ctx['done_runs'], {step['parent']: {'output_dir': '/x/' + step['parent'], 'lineage': __file__}}):
                doc = ns['run_config'](run, ctx, step)
        else:
            doc = ns['run_config'](run, ctx, step)
        try:
            values = EC.resolve(doc, step['mode'])
            EC.check_flow(values, step['mode'], step['mode'])
            EL.check_application_row(app, values)
            problem = None
        except Exception as exc:
            problem = repr(exc)
        check('config rule: %s passes the real config checks and fits its application row' % step['id'], problem is None, problem)
        if step['id'] == 't2-trainer':
            check('config rule: T2 cpu, devices the count 1, no GPU in the environment', values['accelerator'] == 'cpu' and values['devices'] == 1 and values['required_process_env']['CUDA_VISIBLE_DEVICES'] == '', values['devices'])
        if step['id'] == 't4-a':
            check('config rule: T4 gpu, devices a one-element list', values['accelerator'] == 'gpu' and values['devices'] == [0] and values['required_process_env']['CUDA_VISIBLE_DEVICES'] == '0', values['devices'])
            check('config rule: highest, and the launcher handles the cuBLAS value', values['float32_matmul_precision'] == 'highest' and values['required_process_env']['CUBLAS_WORKSPACE_CONFIG'] == ':4096:8', values['required_process_env'])
            check('config rule: the decided test values', (values['strategy'], values['train_shuffle'], values['drop_last'], values['load_num_workers'], values['precision'], values['profiler'], values['logger'], values['train_batch_size'], values['accumulate_grad_batches'], values['lr_scale_with_batch'], values['seed']) == ('auto', False, False, 0, '32-true', 'none', 'none', 1, 1, False, 20261006), values['precision'])
    for label, accelerator, devices in (('gpu with the count', 'gpu', 1), ('cpu with the gpu list', 'cpu', [0])):
        try:
            EC.check_flow(dict(values, accelerator=accelerator, devices=devices), 'segment', 'segment')
            refused = False
        except EC.ConfigRefused:
            refused = True
        check('config rule: %s is refused' % label, refused)
    total = sum(r['budget_reservation_bytes'] for r in app['runs'])
    check('budget: within 16 GiB', total <= R.STAGE_CAP, total)
    import entry_launcher as launcher
    child, record = launcher.apply_env(dict(R.GPU_ENV), {'PATH': 'x'})
    check('launcher: sets the cuBLAS value before the interpreter starts', child['CUBLAS_WORKSPACE_CONFIG'] == ':4096:8' and record['CUBLAS_WORKSPACE_CONFIG']['action'] == 'set', record)
    check('launcher: verifies an equal value', launcher.apply_env(dict(R.GPU_ENV), dict(R.GPU_ENV))[1]['CUBLAS_WORKSPACE_CONFIG']['action'] == 'verified')
    try:
        launcher.apply_env(dict(R.GPU_ENV), {'CUBLAS_WORKSPACE_CONFIG': ':16:8'})
        refused = False
    except launcher.LaunchRefused:
        refused = True
    check('launcher: another value already set stops', refused)
    check('no run is planned to end in a HELD, 10 runs, 9.75 GiB', 't5-config-change' not in [r[0] for r in R.RUNS] and len(R.RUNS) == 10 and total == 9984 << 20, total)
    check('T6: the epochs cross the first milestone of the bound yaml (10), resuming at 9 and 10', [r for r in R.RUNS if r[0] == 't6-whole'][0][4] > 10 and {x['epoch'] for x in R.STEPS if x['id'].startswith('t6-from')} == {9, 10})
    check('the deploy set is the import closure', 'tpack_compare.py' in payload['deploy']['files'] and 'compare_runs.py' in payload['deploy']['files'] and 'settle_held.py' not in payload['deploy']['files'], sorted(payload['deploy']['files']))
    check('the entry code bound is the launcher check set', 'train_entry.py' in payload['common']['entry_code_sha256'] and 'entry_launcher.py' in payload['common']['entry_code_sha256'])
    check('the SSH command names no path but the interpreter', not any('task_CL98' in a for a in C.SSH))
    numpy = __import__('numpy')
    table = {'train-s02-batch-0007_sample-0-%d-0' % i: {'kalman_difficulty': numpy.zeros(3), 'h5_path': '/x/0.h5'} for i in range(3)}
    check('keys only: the real numpy form reads with nothing of it built', ns['file_list_keys'](pickle.dumps(table)) == list(table))
    sentinel = tmp() / 'ran'
    evil = b'cos\nsystem\n(S\'echo x > ' + str(sentinel).encode().replace(b'\\', b'/') + b'\'\ntR.'
    try:
        ns['file_list_keys'](evil)
        refused = False
    except Exception:
        refused = True
    check('keys only: a reduce to os.system runs nothing and is refused', refused and not sentinel.exists())
    head = T5 / 'cl63_serial_driver/launch_v0_72/evidence/final/files/data/h5/train-s02-batch-0007-autobot-full/file_list.pkl.head'
    check('keys only: the retrieved head of this batch has the key form', __import__('re').match(R.ROOT['key_pattern'], head.read_bytes().split(b'\x8c!', 1)[1].split(b'\x94', 1)[0].decode('ascii')) is not None, head.read_bytes()[14:60])


def t_entries():
    issues = ME.raw_issues((T5 / R.T1R2 / 'files' / 't1.stdout').read_bytes())
    entries = ME.build_entries(issues)
    check('entries: five, exact, as the note lists', [(e['kind'], e['module']) for e in entries] == [('metadata_missing', 'lightning_fabric'), ('version_attribute_missing', 'metadrive'), ('outside_purelib', 'metadrive'), ('version_attribute_missing', 'scenarionet'), ('outside_purelib', 'scenarionet')], entries)
    check('entries: the file written is the one built', json.loads((BASE / 'APPROVED_ENVIRONMENT_EXCEPTIONS.json').read_bytes()) == entries)
    check('entries: real_path is the raw value of the stdout, __init__.py included', all(e['real_path'] == next(i for i in issues if i['kind'] == e['kind'] and i['module'] == e['module'])['real_path'] and e['real_path'].endswith('/__init__.py') for e in entries))
    check('entries: version kinds carry both version fields, outside_purelib neither', all(('version_attribute' in e and 'metadata_version' in e) == (e['kind'] != 'outside_purelib') for e in entries))
    check('entries: the types are as stated', entries[0]['version_attribute'] == '2.6.6' and entries[0]['metadata_version'] is None and entries[1]['version_attribute'] is None and entries[1]['metadata_version'] == '0.4.3' and entries[3]['metadata_version'] == '0.0.1')
    check('entries: the schema check takes them', ENV.approved_entry_problem(entries) is None)
    result = ME.reclassify(issues, entries)
    check('offline: five matched, none unmatched, none unused', result['raw_issues'] == 5 and result['matched'] == 5 and result['unmatched'] == [] and result['unused_approved_entries'] == [], result)
    saved = json.loads((BASE / 'OFFLINE_RECLASSIFICATION.json').read_bytes())
    check('offline: the record says offline, not a passed server T1', 'not a server T1' in saved['scope'] and 'rc 9' in saved['scope'], saved['scope'])
    new = json.loads((BASE / 't1_config_with_entries.json').read_bytes())
    old = json.loads((T5 / R.T1R2 / 'files' / 't1_config.json').read_bytes())
    check('new config: only the table, the status and the notice differ', {k for k in old['fields'] if old['fields'][k] != new['fields'][k]} == {'approved_environment_exceptions'} and {k for k in old if k != 'fields' and old[k] != new[k]} == {'status', 'notice'} and new['status'].endswith('OFFLINE_ONLY'))
    check('original config untouched', C.sha((T5 / R.T1R2 / 'files' / 't1_config.json').read_bytes()) == ME.CONFIG_SHA)
    for label, change in (('another SHA', lambda e: e[0].update(sha256='0' * 64)), ('another path', lambda e: e[1].update(real_path='/other/__init__.py')), ('another version', lambda e: e[1].update(metadata_version='9'))):
        bad = json.loads(json.dumps(entries))
        change(bad)
        check('offline: an entry with %s does not match' % label, ME.reclassify(issues, bad)['unmatched'], label)
    check('offline: a missing entry leaves its issue unmatched', len(ME.reclassify(issues, entries[1:])['unmatched']) == 1)
    check('offline: a new issue stays unmatched', ME.reclassify(issues + [dict(issues[0], module='numpy')], entries)['unmatched'])
    for label, change in (('a different SHA in the stdout', lambda i: i[0].update(sha256='0' * 64)), ('a different version in the stdout', lambda i: i[1].update(metadata_version='9')), ('a row gone', lambda i: i.pop())):
        bad = json.loads(json.dumps(issues))
        change(bad)
        try:
            ME.build_entries(bad)
            ok = False
        except ValueError:
            ok = True
        check('build: stops on %s' % label, ok)


def t_compare_tool():
    spec = importlib.util.spec_from_file_location('tpack_compare_under_test', BASE / 'rev7' / 'src' / 'tpack_compare.py')
    tc = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(tc)
    base = tmp()
    try:
        def make(name, steps, exposure):
            d = base / name
            d.mkdir()
            (d / 'step_log_rank0.jsonl').write_text(''.join(json.dumps(r) + '\n' for r in steps))
            (d / 'exposure_rank0.jsonl').write_text(''.join(json.dumps(r) + '\n' for r in exposure))
            return str(d)
        rows = [{'epoch': e, 'batch_idx': 0, 'lr_hex': ['0x1p-3'], 'scheduler_states': [{'last_epoch': e}]} for e in (1, 2, 3, 4)]
        exposure = [{'epoch': e, 'indices': [0]} for e in (1, 2, 3, 4)]

        def result(steps_b, exposure_b, chain=(1, 2, 3, 4), load=lambda p: {'k': 1}):
            a = make('a%d' % len(os.listdir(base)), rows, exposure)
            b = make('b%d' % len(os.listdir(base)), steps_b, exposure_b)
            lc_rows = [{'kind': 'checkpoint_complete', 'epoch': e, 'root_id': 'B', 'checkpoint_sha256': 's%d' % e, 'checkpoint_path': 'p%d' % e} for e in chain]
            with mock.patch.object(tc.lc, 'load_bound_roots', return_value={'rows': lc_rows}), mock.patch.object(tc.lc, 'check_structure', return_value=[]), mock.patch.object(tc.lc, 'main_chain', return_value=lc_rows), mock.patch.object(tc.lc, 'check_running_prefix', return_value=[]), mock.patch.object(tc.cr, 'checkpoint_paths_by_epoch', return_value={4: ['x']}):
                return tc.compare_resume({'run_a': a, 'run_b': b, 'lineage_a': 'l', 'from_epoch': 3, 'final_epoch': 4, 'root_b': 'B', 'bound_roots': []}, loader=load)
        same = [r for r in rows if r['epoch'] >= 3]
        check('compare: resumed steps equal: no difference', result(same, [r for r in exposure if r['epoch'] >= 3]) == [], result(same, [r for r in exposure if r['epoch'] >= 3]))
        changed = json.loads(json.dumps(same))
        changed[0]['lr_hex'] = ['0x1p-4']
        check('compare: one learning rate differs: found', result(changed, [r for r in exposure if r['epoch'] >= 3]) != [])
        check('compare: a sample sequence differs: found', result(same, [{'epoch': 3, 'indices': [9]}, {'epoch': 4, 'indices': [0]}]) != [])
        check('compare: no steps in the range: found', any('no step' in str(d) for d in result([], [])), result([], []))
        check('compare: a chain with a gap: found', any('main chain' in str(d) for d in result(same, [r for r in exposure if r['epoch'] >= 3], chain=(1, 2, 4))))
        base_rate = 0.00075

        def milestone_rows(change_at=11, per_epoch=8, epochs=12, gamma=0.5, step_gap=False, last_epoch_off=False, log_before_step=False, no_step_at_end=None):
            """The bound order: the scheduler has stepped by the time the last row of an epoch is written.  log_before_step is the shape r2's criterion assumed."""
            out, step = [], 0

            def rate_in(epoch):
                return base_rate if epoch < change_at else base_rate * gamma
            for epoch in range(1, epochs + 1):
                for batch in range(per_epoch):
                    step += 2 if step_gap and epoch == 5 and batch == 0 else 1
                    stepped = batch == per_epoch - 1 and not log_before_step and epoch != no_step_at_end
                    state = epoch if stepped else epoch - 1
                    out.append({'epoch': epoch, 'batch_idx': batch, 'global_step': step, 'lr_hex': [rate_in(epoch + 1 if stepped else epoch).hex()], 'scheduler_states': [{'last_epoch': state + (1 if last_epoch_off else 0)}]})
            return out

        def saved_state(epoch, rate, last_epoch=None, meta_rate=None, meta_epoch=None):
            last = epoch if last_epoch is None else last_epoch
            return {'cl89_meta': {'scheduler_last_epoch': [last if meta_epoch is None else meta_epoch], 'lr_hex': [(meta_rate if meta_rate is not None else rate).hex()]}, 'lr_schedulers': [{'last_epoch': last, '_last_lr': [rate]}]}
        good_saved = {'c9': saved_state(9, base_rate), 'c10': saved_state(10, base_rate * 0.5)}

        def milestone(rows_in, states=None, paths=None):
            d = make('m%d' % len(os.listdir(base)), rows_in, [])
            with mock.patch.object(tc.cr, 'checkpoint_paths_by_epoch', return_value={9: ['c9'], 10: ['c10']} if paths is None else paths):
                return tc.compare_milestone({'run_a': d, 'lineage_a': 'l', 'milestone': 10, 'steps_per_epoch': 8, 'gamma': 0.5, 'final_epoch': 12, 'saved_state_epochs': [9, 10]}, loader=(states or good_saved).__getitem__)
        diffs, table, saved = milestone(milestone_rows())
        half = (base_rate * 0.5).hex()
        check('milestone: epochs 1-10 used the base rate, 11-12 half, the scheduler E-1 while training: no difference', diffs == [] and [r['epoch'] for r in table] == list(range(1, 13)) and table[9]['lr_used'] == base_rate.hex() and table[10]['lr_used'] == half and [r['last_epoch_while_training'] for r in table] == list(range(12)), diffs[:2])
        check('milestone: the last row of epoch 10 shows the scheduler after its step, apart from the rate epoch 10 used', table[9]['last_row_lr_after_step'] == half and table[9]['last_row_last_epoch'] == 10 and table[8]['last_row_lr_after_step'] == base_rate.hex(), table[9])
        check('milestone: the states saved at 9 and 10 sit on either side of the change', [(r['epoch'], r['last_epoch'], r['lr_after_step']) for r in saved] == [(9, [9], [base_rate.hex()]), (10, [10], [half])], saved)
        check('milestone: the shape the r2 criterion assumed is what is now found wrong', milestone(milestone_rows(log_before_step=True))[0] != [])
        for label, rows_in in (('changes an epoch early', milestone_rows(change_at=10)), ('changes an epoch late', milestone_rows(change_at=12)), ('never changes', milestone_rows(change_at=99)), ('another gamma', milestone_rows(gamma=0.25)), ('a missing step', milestone_rows()[:-1]), ('a gap in the step count', milestone_rows(step_gap=True)), ('the scheduler state is off by one', milestone_rows(last_epoch_off=True)), ('one epoch end with no scheduler step', milestone_rows(no_step_at_end=5))):
            check('milestone: found when the rate or the steps are wrong: ' + label, milestone(rows_in)[0] != [], label)
        per_step = milestone_rows()
        for i, row in enumerate(per_step):
            row['scheduler_states'] = [{'last_epoch': i}]
        check('milestone: a per-step scheduler is found, the interval is not assumed', any(d['path'] == 'scheduler_states' for d in milestone(per_step)[0]))
        shuffled = milestone_rows()
        shuffled[3]['batch_idx'], shuffled[7]['batch_idx'] = shuffled[7]['batch_idx'], shuffled[3]['batch_idx']
        check('milestone: found when the batches are not in order', any(d['path'] == 'steps' for d in milestone(shuffled)[0]))
        for label, states in (('saved before the step', {'c9': saved_state(9, base_rate, last_epoch=8), 'c10': good_saved['c10']}),
                              ('epoch 10 saved with the old rate', {'c9': good_saved['c9'], 'c10': saved_state(10, base_rate)}),
                              ('epoch 9 saved with the new rate', {'c9': saved_state(9, base_rate * 0.5), 'c10': good_saved['c10']}),
                              ('the meta rate alone wrong', {'c9': good_saved['c9'], 'c10': saved_state(10, base_rate * 0.5, meta_rate=base_rate)}),
                              ('the meta last_epoch alone wrong', {'c9': good_saved['c9'], 'c10': saved_state(10, base_rate * 0.5, meta_epoch=9)}),
                              ('the scheduler state alone behind', {'c9': good_saved['c9'], 'c10': saved_state(10, base_rate * 0.5, last_epoch=9, meta_epoch=10)}),
                              ('the scheduler rate alone wrong', {'c9': good_saved['c9'], 'c10': saved_state(10, base_rate, meta_rate=base_rate * 0.5)}),
                              ('no scheduler in the state', {'c9': {}, 'c10': good_saved['c10']})):
            check('milestone: a saved state is found wrong: ' + label, any(d['path'] == 'saved_state' for d in milestone(milestone_rows(), states)[0]), label)
        check('milestone: a saved epoch with no checkpoint is found', any(d['path'] == 'saved_state' for d in milestone(milestone_rows(), paths={9: ['c9']})[0]))
        calls = iter([{'k': 1}, {'k': 2}])
        check('compare: the final state differs: found', result(same, [r for r in exposure if r['epoch'] >= 3], load=lambda p: next(calls)) != [])
    finally:
        shutil.rmtree(base, ignore_errors=True)


def main():
    for fn in (t_runner, t_short_names, t_config_rule, t_entries, t_compare_tool):
        try:
            fn()
        except Exception:
            import traceback
            check(fn.__name__ + ' raised', False, traceback.format_exc()[-1200:])
    failed = [c for c in CHECKS if not c['ok']]
    Path(sys.argv[1]).write_text(json.dumps({'total': len(CHECKS), 'failed': len(failed), 'failures': failed, 'checks': CHECKS}, indent=1, ensure_ascii=False), encoding='utf-8')
    print('%d checks, %d failed' % (len(CHECKS), len(failed)))
    for c in failed:
        print('FAIL', ascii(c['check']), ascii(c['detail'])[:900])
    return 1 if failed else 0


if __name__ == '__main__':
    raise SystemExit(main())
