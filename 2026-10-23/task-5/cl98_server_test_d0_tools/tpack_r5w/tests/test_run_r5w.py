"""CL v0.98 T4-T6 wait-and-run local tests on Windows: both runners with a stub SSH, the config rule against the real rev8 config checks, the bound values, the scans of all three remote scripts, the job's card rule as text, the five entries.  No network.
Run: python -B tests/test_run_r5w.py <out-json>"""
import ast
import base64
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

HERE = Path(os.environ.get('CL98_R5W_UNDER_TEST') or Path(__file__).resolve().parent.parent)
REAL = Path(__file__).resolve().parent.parent
T5 = REAL.parent.parent
sys.path.insert(0, str(HERE))
sys.path.insert(1, str(T5 / 'cl98_server_test_d0_tools'))
sys.path.insert(2, str(REAL / 'rev8' / 'src'))
sys.dont_write_bytecode = True
import runner_common_cl98 as C  # noqa: E402
import run_r5w as R  # noqa: E402
import run_r5w_status as S  # noqa: E402
import entry_config as EC  # noqa: E402
import entry_ledger as EL  # noqa: E402
import entry_checkpoint as CK  # noqa: E402

C.T5 = T5
CHECKS = []
LINE, LINE_S = R.APPROVAL_LINE, S.APPROVAL_LINE
GOOD_SCAN = {'vpn': [{'Name': C.VPN_NAME, 'ConnectionStatus': 'Connected'}], 'find_route': [{'InterfaceAlias': C.VPN_NAME}], 'exact_name': [], 'pattern_match': [], 'tcp_to_server': []}
WANT, WANT_S = C.prepare(R.GATE, T5)[3], C.prepare(S.GATE, T5)[3]
UNDER_TEST = bool(os.environ.get('CL98_R5W_UNDER_TEST'))
if UNDER_TEST:
    R.GATE.remote_script = HERE / 'remote_r5w_start.py'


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
        check('start: the T2-T6 line is refused', C.run_gate(R.GATE, ['t', '批准 CL v0.98：T2–T6 服务器执行'], ev_root=str(ev)) == 2)
        check('start: the status line is refused', C.run_gate(R.GATE, ['t', LINE_S], ev_root=str(ev)) == 2)
        check('start: without --confirmed exit 5, no SSH, no attempt', run(R.GATE, ev, [LINE], s) == 5 and not s.calls and not (ev / 'r5w').exists())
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
        s = Ssh()
        check('status: without --confirmed exit 5, no SSH, no attempt', run(S.GATE, ev, [LINE_S], s, group=S.next_group(ev)) == 5 and not s.calls and not (ev / 'r5w_status').exists())
        check('status: the first group is read_01', S.next_group(ev) == 'read_01', S.next_group(ev))
        rows = [{'section': 'ps', 'who': 'job', 'running': True}, {'section': 'done', 'all_read': True}]
        s = Ssh(rows)
        code = run(S.GATE, ev, [LINE_S, '--confirmed', 'ok'], s, group=S.next_group(ev))
        check('status: one SSH per read, the bound stdin, its own group', code == 0 and len(s.calls) == 1 and C.sha(s.calls[0][1]) == WANT_S and (ev / 'r5w_status' / 'read_01' / 'attempt_01').is_dir(), code)
        check('status: the next read is another group; the earlier stays', S.next_group(ev) == 'read_02', S.next_group(ev))
        s = Ssh(rows)
        check('status: an approved call goes to its own group, one call one SSH', run(S.GATE, ev, [LINE_S, '--confirmed', 'ok'], s, group=S.next_group(ev)) == 0 and len(s.calls) == 1 and (ev / 'r5w_status' / 'read_02').is_dir())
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


def job_rule(job):
    """The job's own run_config, from its text: the config a run really gets, with nothing written twice here."""
    tree = ast.parse((HERE / 'job_r5w.py').read_text(encoding='utf-8'))
    fn = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == 'run_config')
    ns = {'PAYLOAD': job, 'DDIR': job['deploy_dir'], 'WD': job['write_domain'], 'ROOT': job['root'], 'hash_file': lambda p: 'd' * 64, 'json': json}
    exec(compile(ast.Module([fn], []), 'job_rule', 'exec'), ns)
    return ns['run_config']


def job_payload_of(payload):
    return json.loads(base64.b64decode(payload['static']['job_payload.json']['b64']))


def t_values():
    problems, step2, data, s, payload = C.prepare(R.GATE, T5)
    check('real: bindings, scans and lists hold', not problems, problems[:4])
    problems_s = C.prepare(S.GATE, T5)[0]
    check('real status: bindings, scans and lists hold', not problems_s, problems_s[:4])
    check('real: the job script is deployed and scanned, its SHA in the payload', payload['deploy']['files']['job_r5w.py']['sha256'] == C.sha((T5 / R.TOOL_REL / 'job_r5w.py').read_bytes()) and not step2['payload_checks']['job_token_scan']['problems'], None)
    job = job_payload_of(payload)
    check('values: the four of the note, written as decided', (job['wait']['interval'], job['wait']['limit'], job['common']['gpu_allocator_limit_mib'], job['corun_free_mib']) == (1800, 86400, 4096, 8192), (job['wait'], job['corun_free_mib']))
    check('values: single-run and compare limits unchanged', (job['wait']['run'], job['wait']['compare']) == (3600, 1800), job['wait'])
    with mock.patch.object(R, 'CORUN_FREE_MIB', 4096):
        check('values: another threshold is a binding problem', any('37d01f43' in p for p in R.binding_checks(T5)[0]))
    with mock.patch.object(R, 'WAIT_LIMIT_S', 1):
        check('values: another wait limit is a binding problem', any('37d01f43' in p for p in R.binding_checks(T5)[0]))
    ids = [r['id'] for r in job['runs']]
    check('plan: eight runs, new identities, T4-T6 order, T2 and T3 not redone', ids == ['x-t4-a', 'x-t4-b', 'x-t5-part', 'x-t5-rest', 'x-t5-branch', 'x-t6-whole', 'x-t6-from-9', 'x-t6-from-10'] and all(r['accelerator'] == 'gpu' and r['devices'] == [0] for r in job['runs']), ids)
    check('plan: each run has the epochs and the reservation T2-T6 had', [(r['epochs'], r['reservation']) for r in job['runs']] == [(4, R.GIB), (4, R.GIB), (2, R.GIB), (4, R.GIB), (4, R.GIB), (12, 3 * R.GIB // 2), (12, R.GIB), (12, R.GIB)], None)
    total = sum(r['reservation'] for r in job['runs'])
    check('budget: 8,704 MiB, with what T2, T3 and the first T4 pair billed still under the cap', total == 8704 * R.MIB and total + 7843840 + 2 * 86798336 <= R.STAGE_CAP, total)
    check('plan: the first run opens with the table; the steps keep the order of T2-T6', [x for x in job['steps'] if x.get('check_environment')] == [job['steps'][0]] and job['steps'][0]['id'] == 'x-t4-a' and [x['id'].replace('x-', '') for x in job['steps']] == ['t4-a', 't4-b', 'cmp-t4', 't5-part', 'r-wrong-sha', 'r-wrong-run', 'r-unregistered', 't5-rest', 'cmp-t5-rest', 't5-branch', 'cmp-t5-branch', 't6-whole', 'cmp-t6-milestone', 't6-from-9', 'cmp-t6-9', 't6-from-10', 'cmp-t6-10'], None)
    milestone = next(x for x in job['steps'] if x.get('mode') == 'milestone')
    check('plan: the T6 criterion is the corrected one, milestone 10', (milestone['milestone'], milestone['gamma'], milestone['saved_state_epochs'], milestone['steps_per_epoch']) == (10, 0.5, [9, 10], 8), milestone)
    check('paths: new deploy directory and write domain, nothing of tpack_r3g', 'rev8_r5w' in R.PATHS['deploy_dir'] and R.PATHS['write_domain'].endswith('/task_CL98_r5w') and 'rev7' not in json.dumps({k: v for k, v in payload.items() if k not in ('deploy', 'static')}) and 'task_CL98_tpack' not in json.dumps({k: v for k, v in payload.items() if k not in ('deploy', 'static')}), R.PATHS)
    outer = json.dumps({k: v for k, v in payload.items() if k not in ('deploy', 'static')}) + json.dumps({k: v for k, v in job.items() if k != 'template'})
    check('paths: nothing of the first start: its deploy directory, write domain or run identities', 'rev8_r4w' not in outer and 'task_CL98_r4w' not in outer and 'w-t4-a' not in outer and 'w-t4-b' not in outer and all(r['id'].startswith('x-') for r in job['runs']), None)
    check('rev8: the entry bytes are the ones of the first start', all(C.sha((T5 / 'cl98_server_test_d0_tools/tpack_r4w/rev8/src' / n).read_bytes()) == sp['sha256'] for n, sp in payload['deploy']['files'].items() if n != 'job_r5w.py'), None)
    check('status paths: the same new places only, and no checkpoint or sample list', S.make_payload(R.PATHS, 'x')['deploy_dir'] == R.PATHS['deploy_dir'] and 'sample_manifest.jsonl' not in S.RECORD_NAMES and not any(n.endswith('.ckpt') for n in S.RECORD_NAMES), None)
    check('status: the D0 daemon PID and its file caps', S.LEDGER_PID == 2553001 and S.CAPS == {'file': 8 << 20, 'total': 64 << 20}, S.CAPS)
    check('logind: the named files', payload['logind'] == {'main': '/etc/systemd/logind.conf', 'dropin_dirs': ['/etc/systemd/logind.conf.d', '/run/systemd/logind.conf.d', '/usr/local/lib/systemd/logind.conf.d', '/usr/lib/systemd/logind.conf.d'], 'linger_dir': '/var/lib/systemd/linger'}, payload['logind'])
    check('card: target and environment name the same card', payload['gpu_target'] == dict(index=0, bus_id='00000000:01:00.0', name='NVIDIA GeForce RTX 5090', visible='0', order='PCI_BUS_ID', logical=0, proc_root='/proc', unattributed_mib=1024) and all(r['env']['CUDA_VISIBLE_DEVICES'] == '0' and r['env']['CUDA_DEVICE_ORDER'] == 'PCI_BUS_ID' for r in job['runs']), payload['gpu_target'])
    check('approval lines as the draft names them', LINE == '批准 CL v0.98：T4–T6 等卡脱离执行' and LINE_S == '批准 CL v0.98：T4–T6 状态读取', None)
    check('binding list holds the prompt, the note, the rulings and the T2-T6 report', all(any(x in rel for rel, _ in R.BINDINGS) for x in ('PROMPT_CL_v0_98_T4T6', 'APPROVAL_NOTE_CL_v0_98_T4T6', 'RULINGS_2026-11-01_1129', 'T2T6_EXECUTION_REPORT')), None)
    check('entry: rev8 binds the entries of T1 as they were', C.sha((T5 / R.ENTRIES_REL).read_bytes()) == R.ENTRIES_SHA, None)
    check('the SSH command names no path but the interpreter', not any('task_CL98' in a for a in C.SSH), None)
    start = R.GATE.remote_script.read_text(encoding='utf-8')
    status = S.GATE.remote_script.read_text(encoding='utf-8')
    for tok in ('os.kill', 'signal', '.terminate(', 'systemctl', 'loginctl enable', '.unlink('):
        check('no %s in the start or the job or the status script' % tok, tok not in start.replace('signalled', '') and tok not in (T5 / R.TOOL_REL / 'job_r5w.py').read_text(encoding='utf-8').replace('signalled', '') and tok not in status.replace('signals', ''), tok)
    check('status script: writes nothing, sends nothing', not any(t in status for t in ("os.open(", 'os.write', 'os.mkdir', '.sendall(', 'socket.socket(')) and all("'rb'" in x for x in status.splitlines() if ' open(' in x), None)
    return payload, job


def t_config_rule():
    payload, job = t_values()
    frozen = {k: 'c' * 64 for k in ('test_application.json', 'frozen_h_manifest.jsonl', 'frozen_roots.json', 'segment_indices.json')}
    app = json.loads(base64.b64decode(payload['static']['test_application.json']['b64']))
    rule = job_rule(job)
    bindings, docs = {}, {}
    for step in [x for x in job['steps'] if x['kind'] == 'run']:
        run_row = next(r for r in job['runs'] if r['id'] == step['id'])
        ctx = {'frozen_sha': frozen, 'done_runs': {x['parent']: {'output_dir': '/x/' + x['parent'], 'lineage': __file__} for x in job['steps'] if x.get('parent')}}
        doc = rule(run_row, ctx, step)
        try:
            resolved = EC.resolve(doc, step['mode'])
            EC.check_flow(resolved, step['mode'], step['mode'])
            EL.check_application_row(app, resolved)
            problem = None
        except Exception as exc:
            problem = repr(exc)
        check('config rule: %s from the job rule passes the real rev8 checks and fits its application row' % step['id'], problem is None, problem)
        bindings[step['id']] = CK.binding_config_sha256(resolved)
        docs[step['id']] = {k: v['value'] for k, v in doc['fields'].items()}
    check('config rule: every run has one binding: a compare and every resume hold it equal', len(set(bindings.values())) == 1 and len(bindings) == 8, bindings)
    check('config rule: one exp_name for all eight, not a run identity', {d['exp_name'] for d in docs.values()} == {R.EXP_NAME} and R.EXP_NAME not in docs, {d['exp_name'] for d in docs.values()})
    allowed = {'run_identity', 'output_dir', 'budget_reservation_bytes', 'segment', 'parent_roots', 'verification_roots', 'approved_verification_rule_version'}
    first = docs['x-t4-a']
    check('config rule: what differs between runs is only identity, root, reservation, segment and parents', all(not ({k for k in set(first) | set(d) if first.get(k) != d.get(k)} - allowed) for d in docs.values()), {k: sorted(j for j in set(first) | set(d) if first.get(j) != d.get(j)) for k, d in docs.items()})
    check('config rule: T4 and its second run differ in identity and root only', {k for k in docs['x-t4-a'] if docs['x-t4-a'][k] != docs['x-t4-b'][k]} == {'run_identity', 'output_dir'}, None)
    check('config rule: the allocator limit reaches each run through the field', resolved['gpu_allocator_limit_mib'] == 4096, None)
    import entry_launcher as launcher
    child, record = launcher.apply_env(dict(R.GPU_ENV), {'PATH': 'x'})
    check('launcher: sets the bus order and the cuBLAS value before the interpreter starts', child['CUDA_DEVICE_ORDER'] == 'PCI_BUS_ID' and child['CUBLAS_WORKSPACE_CONFIG'] == ':4096:8', record)
    check('deploy set: the import closure plus the job; rev8 changes only entry_config and train_entry', sorted(payload['deploy']['files']) == sorted(R.import_closure(T5 / R.SRC_REL) + ['job_r5w.py']) and sorted(n for n, sp in payload['deploy']['files'].items() if n != 'job_r5w.py' and C.sha((T5 / 'cl98_server_test_d0_tools/tpack_r3/rev7/src' / n).read_bytes()) != sp['sha256']) == ['entry_config.py', 'train_entry.py'], None)
    check('the entry code bound is the launcher check set, without the job', 'train_entry.py' in payload['deploy']['files'] and 'job_r5w.py' not in job['common']['entry_code_sha256'], None)


def main():
    for fn in (t_runners, t_status_runner, t_config_rule):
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
