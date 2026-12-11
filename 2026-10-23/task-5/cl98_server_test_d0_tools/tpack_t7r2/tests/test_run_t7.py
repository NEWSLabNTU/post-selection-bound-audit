"""CL v0.98 T7 local tests on Windows: both runners with a stub SSH, the config rule against the real rev9 config checks, the bound values, the scans of all three remote scripts, the upstream effective batch.  No network.
Run: python -B tests/test_run_t7.py <out-json>"""
import ast
import base64
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

HERE = Path(os.environ.get('CL98_T7_UNDER_TEST') or Path(__file__).resolve().parent.parent)
REAL = Path(__file__).resolve().parent.parent
T5 = REAL.parent.parent
sys.path.insert(0, str(HERE))
sys.path.insert(1, str(T5 / 'cl98_server_test_d0_tools'))
sys.path.insert(2, str(REAL / 'rev9' / 'src'))
sys.dont_write_bytecode = True
import runner_common_cl98 as C  # noqa: E402
import run_t7 as R  # noqa: E402
import run_t7_status as S  # noqa: E402
import run_t7_stop_old as X  # noqa: E402
import entry_config as EC  # noqa: E402
import entry_ledger as EL  # noqa: E402
import entry_checkpoint as CK  # noqa: E402

C.T5 = T5
CHECKS = []
LINE, LINE_S = R.APPROVAL_LINE, S.APPROVAL_LINE
GOOD_SCAN = {'vpn': [{'Name': C.VPN_NAME, 'ConnectionStatus': 'Connected'}], 'find_route': [{'InterfaceAlias': C.VPN_NAME}], 'exact_name': [], 'pattern_match': [], 'tcp_to_server': []}
WANT, WANT_S, WANT_X = C.prepare(R.GATE, T5)[3], C.prepare(S.GATE, T5)[3], C.prepare(X.GATE, T5)[3]
UNDER_TEST = bool(os.environ.get('CL98_T7_UNDER_TEST'))
if UNDER_TEST:
    R.GATE.remote_script = HERE / 'remote_t7_start.py'
    X.GATE.remote_script = HERE / 'remote_t7_stop_old.py'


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


def run(gate, ev, tail, ssh=None, scan=None, expected=None, group=None):
    return C.run_gate(gate, ['tool.py'] + tail, ev_root=str(ev), ssh=ssh or Ssh(), scanner=lambda: scan or GOOD_SCAN, which=lambda n: C.SSH_EXE, root=T5, expected_sha=expected or (WANT if gate is R.GATE else WANT_S), attempt_group=group)


def t_runners():
    ev = tmp()
    try:
        s = Ssh()
        check('start: a wrong line is refused', C.run_gate(R.GATE, ['t', 'wrong'], ev_root=str(ev)) == 2)
        check('start: the T2-T6 line is refused', C.run_gate(R.GATE, ['t', '批准 CL v0.98：T4–T6 等卡脱离执行'], ev_root=str(ev)) == 2)
        check('start: the line of the earlier version is refused', C.run_gate(R.GATE, ['t', '批准 CL v0.98：T7 等卡脱离执行'], ev_root=str(ev)) == 2)
        check('start: the status line is refused', C.run_gate(R.GATE, ['t', LINE_S], ev_root=str(ev)) == 2)
        check('start: without --confirmed exit 5, no SSH, no attempt', run(R.GATE, ev, [LINE], s) == 5 and not s.calls and not (ev / 't7').exists())
        check('start: another stdin SHA: exit 3, no SSH', run(R.GATE, ev, [LINE, '--confirmed', 'ok'], s, expected='0' * 64) == 3 and not s.calls)
        check('start: VPN not connected: exit 5', run(R.GATE, ev, [LINE, '--confirmed', 'ok'], s, scan=dict(GOOD_SCAN, vpn=[])) == 5 and not s.calls)
        s = Ssh([{'section': 'done', 'reached': 'precheck', 'started': False, 'reason': 'no stage'}])
        code = run(R.GATE, ev, [LINE, '--confirmed', 'ok'], s)
        check('start: a precheck stop: exit 6, one SSH, the bound stdin, its limit', code == 6 and len(s.calls) == 1 and C.sha(s.calls[0][1]) == WANT and s.calls[0][2] == R.SSH_TIMEOUT_S, code)
        s2 = Ssh()
        check('start: an existing attempt: exit 4, no SSH', run(R.GATE, ev, [LINE, '--confirmed', 'ok'], s2) == 4 and not s2.calls)
    finally:
        shutil.rmtree(ev, ignore_errors=True)
    for label, rows, rc, want, raises in (('the job started', [{'section': 'done', 'reached': 'start', 'started': True}], 0, 0, None), ('not started', [{'section': 'done', 'reached': 'deploy', 'started': False, 'reason': 'x'}], 0, 6, None),
                                          ('no done row', [{'section': 'nvidia_smi'}], 0, 1, None), ('255', [], 255, 1, None), ('timeout', [], 0, 1, subprocess.TimeoutExpired('ssh', 1, output=b'', stderr=b''))):
        ev = tmp()
        try:
            s = Ssh(rows, rc, raises)
            code = run(R.GATE, ev, [LINE, '--confirmed', 'ok'], s)
            check('start exit table: %s: exit %d, one SSH' % (label, want), code == want and len(s.calls) == 1, code)
        finally:
            shutil.rmtree(ev, ignore_errors=True)
    if not UNDER_TEST:
        check('start: the stdin SHA written in the runner is the delivered one', WANT == R.EXPECTED_STDIN_SHA, (WANT, R.EXPECTED_STDIN_SHA))
        check('status: the stdin SHA written in the runner is the delivered one', WANT_S == S.EXPECTED_STDIN_SHA, (WANT_S, S.EXPECTED_STDIN_SHA))


def t_status_runner():
    ev = tmp()
    try:
        check('status: a wrong line is refused', C.run_gate(S.GATE, ['t', LINE], ev_root=str(ev)) == 2)
        check('status: the line of the earlier version is refused', C.run_gate(S.GATE, ['t', '批准 CL v0.98：T7 状态读取'], ev_root=str(ev)) == 2)
        s = Ssh()
        check('status: without --confirmed exit 5, no SSH, no attempt', run(S.GATE, ev, [LINE_S], s, group=S.next_group(ev)) == 5 and not s.calls and not (ev / 't7_status').exists())
        check('status: the first group is read_01', S.next_group(ev) == 'read_01', S.next_group(ev))
        rows = [{'section': 'ps', 'who': 'job', 'running': True}, {'section': 'done', 'all_read': True}]
        s = Ssh(rows)
        code = run(S.GATE, ev, [LINE_S, '--confirmed', 'ok'], s, group=S.next_group(ev))
        check('status: one SSH per read, the bound stdin, its own group', code == 0 and len(s.calls) == 1 and C.sha(s.calls[0][1]) == WANT_S and (ev / 't7_status' / 'read_01' / 'attempt_01').is_dir(), code)
        check('status: the next read is another group; the earlier stays', S.next_group(ev) == 'read_02', S.next_group(ev))
        s = Ssh(rows)
        check('status: an approved call goes to its own group, one call one SSH', run(S.GATE, ev, [LINE_S, '--confirmed', 'ok'], s, group=S.next_group(ev)) == 0 and len(s.calls) == 1 and (ev / 't7_status' / 'read_02').is_dir())
        s = Ssh(rows)
        check('status: the same group again is refused', run(S.GATE, ev, [LINE_S, '--confirmed', 'ok'], s, group='read_01') == 4 and not s.calls)
        data = base64.b64encode(b'{"state": "completed"}').decode()
        payload = S.make_payload(R.PATHS, 'f' * 64)
        path = R.PATHS['deploy_dir'] + '/job/terminal.json'
        adir = tmp()
        verdict, code = S.judge([{'section': 'file_meta', 'path': path, 'state': 'read', 'sha256': C.sha(b'{"state": "completed"}'), 'size': 22, 'sent': 22, 'whole': True}, {'section': 'file_part', 'item': path, 'part': 0, 'parts': 1, 'b64': data}, {'section': 'done'}], payload, {'exit_code': 0, 'done': {'section': 'done'}, 'remote_completion_unknown': False}, adir, adir)
        check('status judge: a terminal file decides, and the content is compared', code == 0 and verdict['job_state'] == 'TERMINAL' and verdict['terminal']['state'] == 'completed' and not verdict['mismatch'], verdict['summary'])
        verdict, code = S.judge([{'section': 'file_meta', 'path': path, 'state': 'read', 'sha256': '0' * 64}, {'section': 'file_part', 'item': path, 'part': 0, 'parts': 1, 'b64': data}, {'section': 'done'}], payload, {'exit_code': 0, 'done': {'section': 'done'}, 'remote_completion_unknown': False}, adir, adir)
        check('status judge: content that differs from what was stated is listed', verdict['mismatch'] == [path], verdict['mismatch'])
        verdict, code = S.judge([], payload, {'exit_code': None, 'done': None, 'remote_completion_unknown': True}, adir, adir)
        check('status judge: an unclear SSH is exit 1 and no state', code == 1 and verdict['job_state'] == 'NOT_KNOWN', verdict['summary'])
    finally:
        shutil.rmtree(ev, ignore_errors=True)


def t_stop_runner():
    ev = tmp()
    try:
        s = Ssh()
        check('stop: a wrong line is refused', C.run_gate(X.GATE, ['t', LINE], ev_root=str(ev)) == 2)
        check('stop: the status line is refused', C.run_gate(X.GATE, ['t', LINE_S], ev_root=str(ev)) == 2)
        check('stop: without --confirmed exit 5, no SSH, no attempt', run(X.GATE, ev, [X.APPROVAL_LINE], s, expected=WANT_X, group=X.next_group(ev)) == 5 and not s.calls and not (ev / 't7_stop_old').exists())
        check('stop: another stdin SHA: exit 3, no SSH', run(X.GATE, ev, [X.APPROVAL_LINE, '--confirmed', 'ok'], s, expected='0' * 64, group=X.next_group(ev)) == 3 and not s.calls)
        check('stop: VPN not connected: exit 5', run(X.GATE, ev, [X.APPROVAL_LINE, '--confirmed', 'ok'], s, scan=dict(GOOD_SCAN, vpn=[]), expected=WANT_X, group=X.next_group(ev)) == 5 and not s.calls)
        check('stop: the first group is try_01', X.next_group(ev) == 'try_01', X.next_group(ev))
        s = Ssh([{'section': 'done', 'reached': 'check', 'signal_sent': False, 'gone': None, 'reason': 'x'}])
        code = run(X.GATE, ev, [X.APPROVAL_LINE, '--confirmed', 'ok'], s, expected=WANT_X, group=X.next_group(ev))
        check('stop: a refusal: exit 6, one SSH, the bound stdin, its limit, its own group', code == 6 and len(s.calls) == 1 and C.sha(s.calls[0][1]) == WANT_X and s.calls[0][2] == X.SSH_TIMEOUT_S and (ev / 't7_stop_old' / 'try_01' / 'attempt_01').is_dir(), code)
        check('stop: the next try is another group', X.next_group(ev) == 'try_02', X.next_group(ev))
        s2 = Ssh()
        check('stop: the same group again is refused', run(X.GATE, ev, [X.APPROVAL_LINE, '--confirmed', 'ok'], s2, expected=WANT_X, group='try_01') == 4 and not s2.calls)
    finally:
        shutil.rmtree(ev, ignore_errors=True)
    for label, rows, rc, want, raises in (('signalled and gone', [{'section': 'done', 'signal_sent': True, 'gone': True}], 0, 0, None), ('signalled and still there', [{'section': 'done', 'signal_sent': True, 'gone': False}], 0, 7, None), ('nothing sent', [{'section': 'done', 'signal_sent': False, 'gone': None}], 0, 6, None),
                                          ('no done row', [{'section': 'signal'}], 0, 1, None), ('255', [], 255, 1, None), ('timeout', [], 0, 1, subprocess.TimeoutExpired('ssh', 1, output=b'', stderr=b''))):
        ev = tmp()
        try:
            s = Ssh(rows, rc, raises)
            code = run(X.GATE, ev, [X.APPROVAL_LINE, '--confirmed', 'ok'], s, expected=WANT_X, group=X.next_group(ev))
            check('stop exit table: %s: exit %d, one SSH' % (label, want), code == want and len(s.calls) == 1, code)
        finally:
            shutil.rmtree(ev, ignore_errors=True)
    problems, step2, data, sha_, payload = C.prepare(X.GATE, T5)
    check('stop real: bindings, scans and lists hold', not problems, problems[:4])
    check('stop real: the job as its start evidence says, at the old places and the old interval', payload['job'] == dict(R.EARLIER_JOBS[0], deploy_dir=R.P + '/code/task_CL98_entry_rev9_t7', write_domain=R.P + '/runtime/task_CL98_t7', interval_s=1800), payload['job'])
    check('stop real: the guard, the wait and the SSH limit as proposed', (payload['guard_s'], payload['wait_gone_s'], X.SSH_TIMEOUT_S) == (120, 30, 300), None)
    check('stop real: the run identities and steps are the bound ones', payload['run_ids'] == [r[0] for r in R.RUNS] and payload['log_ids'] == ['t7-c64', 't7-c128', 't7-rep', 'cmp-rep', 't7-part', 't7-rest', 'cmp-rest'], payload['log_ids'])
    check('stop: its line is its own', X.APPROVAL_LINE == '批准 CL v0.98：T7 旧等卡作业停止', None)
    src = X.GATE.remote_script.read_text(encoding='utf-8')
    check('stop script: one kill call, SIGTERM only, no other way to signal, nothing written', src.count('os.kill') == 1 and "os.kill(JOB['pid'], 15)" in src and not any(t in src for t in ('os.killpg', '.terminate(', 'systemctl', 'signal.', 'os.open(', 'os.write', 'os.mkdir', '.unlink(')) and all("'rb'" in x for x in src.splitlines() if ' open(' in x), None)
    if not UNDER_TEST:
        check('stop: the stdin SHA written in the runner is the delivered one', WANT_X == X.EXPECTED_STDIN_SHA, (WANT_X, X.EXPECTED_STDIN_SHA))


def job_rule(job):
    """The job's own run_config, from its text: the config a run really gets, with nothing written twice here."""
    tree = ast.parse((HERE / 'job_t7.py').read_text(encoding='utf-8'))
    fn = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == 'run_config')
    ns = {'PAYLOAD': job, 'DDIR': job['deploy_dir'], 'WD': job['write_domain'], 'ROOT': job['root'], 'hash_file': lambda p: 'd' * 64, 'json': json}
    exec(compile(ast.Module([fn], []), 'job_rule', 'exec'), ns)
    return ns['run_config']


def job_payload_of(payload):
    return json.loads(base64.b64decode(payload['static']['job_payload.json']['b64']))


FILES = T5 / R.T1R2 / 'files'


def bound_upstream(rel):
    """The bytes T0 retrieved for a bound source file, found by the SHA the T1 config binds; none are read from the server here."""
    cfg = json.loads((FILES / 't1_config.json').read_bytes())
    want = cfg['fields']['bound_source_sha256']['value'][rel]
    named = [n for n in os.listdir(str(FILES / 't0')) if n.endswith('__' + rel.replace('/', '__'))]
    assert len(named) == 1, named
    data = (FILES / 't0' / named[0]).read_bytes()
    assert C.sha(data) == want, rel
    return data.decode('utf-8')


def t_upstream_batch():
    """Note 00fc343b... point 3: per-device batch, accumulation and devices, from the bound files only."""
    method, config, train = bound_upstream('unitraj/configs/method/autobot.yaml'), bound_upstream('unitraj/configs/config.yaml'), bound_upstream('unitraj/train.py')
    check('upstream: the method file sets 128', re.search(r'^train_batch_size:\s*128\b', method, re.M) is not None, None)
    check('upstream: the config names one device', re.search(r'^devices:\s*\[\s*0\s*\]', config, re.M) is not None, None)
    check('upstream: per device is the batch over the devices', "train_batch_size = max(cfg.method['train_batch_size'] // len(cfg.devices),  1)" in train, None)
    check('upstream: accumulation is commented out, so the default', '# accumulate_grad_batches=cfg.method.Trainer.accumulate_grad_batches' in train and not re.search(r'^\s*accumulate_grad_batches\s*=', train, re.M), None)
    check('upstream: the strategy line is ddp when not debug, and the devices come from the config', 'strategy="auto" if cfg.debug else "ddp"' in train and 'devices=1 if cfg.debug else cfg.devices' in train, None)


def job_rule(job):
    """The job's own run_config, from its text: the config a run really gets, with nothing written twice here."""
    tree = ast.parse((HERE / 'job_t7.py').read_text(encoding='utf-8'))
    wanted = [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name in ('run_config', 'batch_of')]
    ns = {'PAYLOAD': job, 'DDIR': job['deploy_dir'], 'WD': job['write_domain'], 'ROOT': job['root'], 'hash_file': lambda p: 'd' * 64, 'json': json}
    exec(compile(ast.Module(wanted, []), 'job_rule', 'exec'), ns)
    return ns['run_config']


def job_payload_of(payload):
    return json.loads(base64.b64decode(payload['static']['job_payload.json']['b64']))


def t_values():
    problems, step2, data, s, payload = C.prepare(R.GATE, T5)
    check('real: bindings, scans and lists hold', not problems, problems[:4])
    problems_s = C.prepare(S.GATE, T5)[0]
    check('real status: bindings, scans and lists hold', not problems_s, problems_s[:4])
    check('real: the job script is deployed and scanned, its SHA in the payload', payload['deploy']['files']['job_t7.py']['sha256'] == C.sha((T5 / R.TOOL_REL / 'job_t7.py').read_bytes()) and not step2['payload_checks']['job_token_scan']['problems'], None)
    job = job_payload_of(payload)
    check('values: limits as the note: run, compare, job, interval, SSH', (job['wait']['run'], job['wait']['compare'], job['wait']['limit'], job['wait']['interval'], R.SSH_TIMEOUT_S, S.SSH_TIMEOUT_S) == (3600, 1800, 86400, 300, 900, 900), job['wait'])
    check('values: a sample every 5 seconds', job['wait']['sample'] == 5, job['wait'])
    check('values: the line is 80 %, the order 128 then 64', job['memory_ratio'] == [8, 10] and job['selection_order'] == [128, 64], None)
    check('values: 805 samples leave a tail of 37 with 64 and with 128', job['samples'] == 805 and 805 % 64 == 37 and 805 % 128 == 37, None)
    indices = json.loads(base64.b64decode(payload['static']['segment_indices.json']['b64']))
    check('values: the sample list is bound: indices 0-804 in order', indices == list(range(805)), indices[:3])
    for label, name, value in (('another line', 'MEMORY_RATIO', (9, 10)), ('another order', 'SELECTION_ORDER', (64, 128)), ('another candidate set', 'CANDIDATES', (64, 256)), ('another job limit', 'WAIT_LIMIT_S', 1), ('another interval', 'WAIT_INTERVAL_S', 1800), ('another earlier job', 'EARLIER_JOBS', ({'pid': 1, 'start_ticks': 1, 'lstart': 'x'},)), ('another sample count', 'SAMPLE_COUNT', 800)):
        with mock.patch.object(R, name, value):
            check('values: %s is a binding problem' % label, bool(R.binding_checks(T5)[0]), None)
    ids = [r['id'] for r in job['runs']]
    check('plan: at most five runs, these identities', ids == ['t7-c64', 't7-c128', 't7-rep', 't7-part', 't7-rest'] and all(r['accelerator'] == 'gpu' and r['devices'] == [0] for r in job['runs']), ids)
    check('plan: no 256 anywhere, no other candidate', [x.get('batch') for x in job['steps'] if x.get('role') == 'candidate'] == [64, 128] and '256' not in json.dumps(job['steps']), None)
    check('plan: the three after the choice take the chosen batch', [x['batch'] for x in job['steps'] if x.get('role') == 'verify'] == ['selected'] * 3 and [x['kind'] for x in job['steps']] == ['run', 'run', 'select', 'run', 'compare', 'run', 'run', 'compare'], None)
    check('plan: the first candidate, and only it, opens with the table of five', [x['id'] for x in job['steps'] if x.get('check_environment')] == ['t7-c64'], None)
    check('plan: epochs 2, 2, 2, 1, 2', [r['epochs'] for r in job['runs']] == [2, 2, 2, 1, 2], None)
    total = sum(r['reservation'] for r in job['runs'])
    check('budget: each 1 GiB, 5 GiB in all', total == 5 * R.GIB and all(r['reservation'] == R.GIB for r in job['runs']), total)
    check('paths: new deploy directory and write domain, nothing of an earlier tool', R.PATHS['deploy_dir'].endswith('/task_CL98_entry_rev9_t7r2') and R.PATHS['write_domain'].endswith('/task_CL98_t7r2') and not any(x in json.dumps({k: v for k, v in payload.items() if k not in ('deploy', 'static')}) for x in ('r4w', 'r5w', 'rev7', 'task_CL98_tpack', '/task_CL98_t7"', 'rev9_t7"')), R.PATHS)
    check('paths: no binding reads an earlier tool or its evidence', not any(x in rel for rel, _ in R.BINDINGS for x in ('tpack_r3', 'tpack_r4w', 'tpack_r5w')), [rel for rel, _ in R.BINDINGS])
    check('status: names the T7 places, no checkpoint or sample list, the timing file', S.make_payload(R.PATHS, 'x')['deploy_dir'] == R.PATHS['deploy_dir'] and 'sample_manifest.jsonl' not in S.RECORD_NAMES and 'timing_rank0.jsonl' in S.RECORD_NAMES and S.LEDGER_PID == 2553001, None)
    check('card: target and environment name the same card, and the one index', payload['gpu_target'] == dict(index=0, bus_id='00000000:01:00.0', name='NVIDIA GeForce RTX 5090', visible='0', order='PCI_BUS_ID', logical=0, proc_root='/proc', unattributed_mib=1024) and all(r['env']['CUDA_VISIBLE_DEVICES'] == '0' and r['env']['CUDA_DEVICE_ORDER'] == 'PCI_BUS_ID' for r in job['runs']), payload['gpu_target'])
    check('approval lines are the T7r2 ones, apart from the earlier version', LINE == '批准 CL v0.98：T7r2 等卡脱离执行' and LINE_S == '批准 CL v0.98：T7r2 状态读取', None)
    check('earlier job: named in the start payload, as its start evidence says', payload['earlier_jobs'] == [{'pid': 186679, 'start_ticks': 700812159, 'lstart': 'Sun Nov  1 19:00:23 2026'}] and not R.earlier_job_problems(T5), payload['earlier_jobs'])
    check('the six documents are bound', all(any(x in rel for rel, _ in R.BINDINGS) for x in ('PROMPT_CL_v0_98_T7_local_v1', 'APPROVAL_NOTE_CL_v0_98_T7_local', 'RULINGS_2026-11-01_1614', 'RULINGS_2026-11-01_1609', 'RULINGS_2026-11-01_1757', 'APPROVAL_NOTE_CL_v0_98_T7r2_local')), None)
    check('entries: the five, unchanged', C.sha((T5 / R.ENTRIES_REL).read_bytes()) == R.ENTRIES_SHA, None)
    start = R.GATE.remote_script.read_text(encoding='utf-8')
    jobtext = (T5 / R.TOOL_REL / 'job_t7.py').read_text(encoding='utf-8')
    status = S.GATE.remote_script.read_text(encoding='utf-8')
    for tok in ('os.kill', '.terminate(', 'systemctl', '.unlink(', 'signal.', 'shutil'):
        check('no %s in the start, job or status script' % tok, tok not in start and tok not in jobtext and tok not in status, tok)
    check('job: no path B and no corun threshold left', 'corun' not in jobtext and "'shared'" not in jobtext and "'B'" not in jobtext, None)
    check('status script: writes nothing, sends nothing', not any(t in status for t in ("os.open(", 'os.write', 'os.mkdir', '.sendall(', 'socket.socket(')) and all("'rb'" in x for x in status.splitlines() if ' open(' in x), None)
    return payload, job


def t_config_rule():
    payload, job = t_values()
    frozen = {k: 'c' * 64 for k in ('test_application.json', 'frozen_h_manifest.jsonl', 'frozen_roots.json', 'segment_indices.json')}
    app = json.loads(base64.b64decode(payload['static']['test_application.json']['b64']))
    rule = job_rule(job)
    for selected in (64, 128):
        bindings, docs = {}, {}
        for step in [x for x in job['steps'] if x['kind'] == 'run']:
            run_row = next(r for r in job['runs'] if r['id'] == step['id'])
            ctx = {'frozen_sha': frozen, 'selected': selected, 'done_runs': {x['parent']: {'output_dir': '/x/' + x['parent'], 'lineage': __file__} for x in job['steps'] if x.get('parent')}}
            doc = rule(run_row, ctx, step)
            try:
                resolved = EC.resolve(doc, step['mode'])
                EC.check_flow(resolved, step['mode'], step['mode'])
                EL.check_application_row(app, resolved)
                problem = None
            except Exception as exc:
                problem = repr(exc)
            check('config rule, choice %d: %s passes the real rev9 checks and fits its application row' % (selected, step['id']), problem is None, problem)
            bindings[step['id']] = CK.binding_config_sha256(resolved)
            docs[step['id']] = {k: v['value'] for k, v in doc['fields'].items()}
        chosen = 't7-c%d' % selected
        check('config rule, choice %d: the chosen candidate, repeat, part and rest have one binding' % selected, len({bindings[chosen], bindings['t7-rep'], bindings['t7-part'], bindings['t7-rest']}) == 1, bindings)
        check('config rule, choice %d: batch follows the choice' % selected, [docs[k]['train_batch_size'] for k in ('t7-c64', 't7-c128', 't7-rep', 't7-part', 't7-rest')] == [64, 128, selected, selected, selected], None)
        allowed = {'run_identity', 'output_dir', 'train_batch_size', 'segment', 'parent_roots', 'verification_roots', 'approved_verification_rule_version'}
        first = docs['t7-c64']
        check('config rule, choice %d: only batch and segment, identity, root and parents differ' % selected, all(not ({k for k in set(first) | set(d) if first.get(k) != d.get(k)} - allowed) for d in docs.values()), {k: sorted(j for j in set(first) | set(d) if first.get(j) != d.get(j)) for k, d in docs.items()})
        check('config rule, choice %d: medium, 32-true, 0.00075 unscaled, no allocator limit, one exp_name' % selected, all(d['float32_matmul_precision'] == 'medium' and d['precision'] == '32-true' and d['learning_rate'] == 0.00075 and d['lr_scale_with_batch'] is False and d['gpu_allocator_limit_mib'] is None and d['exp_name'] == R.EXP_NAME and d['load_num_workers'] == 0 for d in docs.values()), None)
    import entry_launcher as launcher
    child, record = launcher.apply_env(dict(R.GPU_ENV), {'PATH': 'x'})
    check('launcher: sets the bus order and the cuBLAS value before the interpreter starts', child['CUDA_DEVICE_ORDER'] == 'PCI_BUS_ID' and child['CUBLAS_WORKSPACE_CONFIG'] == ':4096:8', record)
    changed = sorted(n for n, sp in payload['deploy']['files'].items() if n != 'job_t7.py' and C.sha((T5 / 'cl98_server_test_d0_tools/tpack_r5w/rev8/src' / n).read_bytes()) != sp['sha256'])
    check('rev9: only entry_config and train_entry differ from the entry of the last run', changed == ['entry_config.py', 'train_entry.py'], changed)


def main():
    for fn in (t_runners, t_status_runner, t_stop_runner, t_upstream_batch, t_config_rule):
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
