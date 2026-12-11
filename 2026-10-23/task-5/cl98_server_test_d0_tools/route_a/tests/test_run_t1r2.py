"""CL v0.98 route A, next T0 + T1 runner tests (copied from test_run_t0t1.py) with a stub SSH and a stub listing; no network, no server.  Run: python -B tests/test_run_t0t1.py <out-json>
Covers: approval line, two-step --confirmed, existing attempt, stdin SHA, one SSH only, timeout and 255 as remote_completion_unknown, the exit table, the real delivered SHAs."""
import base64
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from types import SimpleNamespace

HERE = Path(os.environ.get('CL98_DIR_UNDER_TEST') or Path(__file__).resolve().parent.parent)
REAL = Path(__file__).resolve().parent.parent
T5 = REAL.parent.parent
sys.path.insert(0, str(HERE))
sys.path.insert(1, str(T5 / 'cl98_server_test_d0_tools'))
sys.dont_write_bytecode = True
import runner_common_cl98 as C  # noqa: E402
import run_t1_r2 as R  # noqa: E402

C.T5 = T5
CHECKS = []
GOOD_SCAN = {'vpn': [{'Name': C.VPN_NAME, 'ConnectionStatus': 'Connected'}], 'find_route': [{'InterfaceAlias': C.VPN_NAME}], 'exact_name': [], 'pattern_match': [], 'tcp_to_server': []}
WANT = C.prepare(R.GATE, T5)[3]
LINE = R.APPROVAL_LINE


def check(name, ok, detail=None):
    CHECKS.append({'check': name, 'ok': bool(ok), 'detail': None if ok else repr(detail)[:1200]})


class Ssh:
    def __init__(self, rows=None, rc=0, raises=None):
        self.rows, self.rc, self.raises, self.calls = rows or [], rc, raises, []

    def __call__(self, argv, input=None, capture_output=None, timeout=None):
        self.calls.append((argv, input, timeout))
        if self.raises:
            raise self.raises
        return SimpleNamespace(returncode=self.rc, stdout=''.join(json.dumps(r) + '\n' for r in self.rows).encode(), stderr=b'')


def run(ev, tail, ssh=None, scan=None, which=C.SSH_EXE, expected=WANT):
    return C.run_gate(R.GATE, ['tool.py'] + tail, ev_root=str(ev), ssh=ssh or Ssh(), scanner=lambda: scan or GOOD_SCAN, which=lambda n: which, root=T5, expected_sha=expected)


def tmp():
    return Path(tempfile.mkdtemp(prefix='cl98run'))


def t_order():
    ev = tmp()
    try:
        check('a wrong line is refused', C.run_gate(R.GATE, ['t', 'wrong'], ev_root=str(ev)) == 2)
        check('extra arguments are refused', C.run_gate(R.GATE, ['t', LINE, 'x'], ev_root=str(ev)) == 2)
        s = Ssh()
        check('without --confirmed exit 5, no attempt dir, no SSH', run(ev, [LINE], s) == 5 and not (ev / R.GATE_NAME).exists() and not s.calls)
        check('an empty confirmation is refused', run(ev, [LINE, '--confirmed', ' '], s) == 2 and not s.calls)
        check('another stdin SHA: exit 3, no SSH', run(ev, [LINE, '--confirmed', 'ok'], s, expected='0' * 64) == 3 and not s.calls and not (ev / R.GATE_NAME).exists())
        check('VPN not connected: exit 5, no attempt dir', run(ev, [LINE, '--confirmed', 'ok'], s, scan=dict(GOOD_SCAN, vpn=[])) == 5 and not s.calls and not (ev / R.GATE_NAME).exists())
        check('another connection to the server: exit 5', run(ev, [LINE, '--confirmed', 'ok'], s, scan=dict(GOOD_SCAN, tcp_to_server=[{'RemoteAddress': C.SERVER}])) == 5 and not s.calls)
        check('ssh is not Windows OpenSSH: exit 5', run(ev, [LINE, '--confirmed', 'ok'], s, which=r'C:\other\ssh.exe') == 5 and not s.calls)
        rows = [{'section': 'done', 'reached': 'deploy', 't1_run': False, 'reason': 'deploy stop point'}]
        s = Ssh(rows)
        code = run(ev, [LINE, '--confirmed', 'ok'], s)
        adir = ev / R.GATE_NAME / 'attempt_01'
        check('a stop point: exit 6, exactly one SSH with the fixed command', code == 6 and len(s.calls) == 1 and s.calls[0][0][-1] == R.PATHS['interpreter'] + ' -B -I -S -', (code, s.calls and s.calls[0][0]))
        check('the stdin sent is the bound one, with the SSH limit', C.sha(s.calls[0][1]) == WANT and s.calls[0][2] == R.SSH_TIMEOUT_S)
        check('evidence files written', all((adir / n).exists() for n in ('stdin.sha256', 'PAYLOAD.json', 'stdout.jsonl', 'stderr.txt', 'attempt.json', 'SSH_EXIT.json', 'T0T1_R2_JUDGEMENT.json')))
        kept = json.loads((adir / 'PAYLOAD.json').read_bytes().decode('utf-8'))
        check('PAYLOAD.json keeps the paths and SHAs, not the code bytes or the template', 'b64' not in json.dumps(kept['payload_fields']['deploy']) and 'template' not in kept['payload_fields']['t1'] and kept['confirmation_verbatim'] == 'ok')
        s2 = Ssh(rows)
        check('an existing attempt: exit 4, no SSH', run(ev, [LINE, '--confirmed', 'ok'], s2) == 4 and not s2.calls)
    finally:
        shutil.rmtree(ev, ignore_errors=True)
    for label, stub in (('timeout', Ssh(raises=subprocess.TimeoutExpired('ssh', 1, output=b'{"section": "nvidia_smi"}\n', stderr=b'x'))), ('255', Ssh(rc=255))):
        ev = tmp()
        try:
            code = run(ev, [LINE, '--confirmed', 'ok'], stub)
            ex = json.loads((ev / R.GATE_NAME / 'attempt_01' / 'SSH_EXIT.json').read_bytes())
            check('%s: exit 1, remote_completion_unknown, one SSH, no retry' % label, code == 1 and ex['remote_completion_unknown'] is True and len(stub.calls) == 1, (code, ex))
        finally:
            shutil.rmtree(ev, ignore_errors=True)


def judged(rows, rc=0):
    ev = tmp()
    try:
        code = run(ev, [LINE, '--confirmed', 'ok'], Ssh(rows, rc=rc))
        return code, json.loads((ev / R.GATE_NAME / 'attempt_01' / 'T0T1_R2_JUDGEMENT.json').read_bytes().decode('utf-8'))
    finally:
        shutil.rmtree(ev, ignore_errors=True)


def good_report(config_sha):
    return {'status': 'stopped_after_imports', 'not_continuable': False, 'environment': {'raw_issues': [], 'unmatched': []},
            'launch_record': {'config_sha256': config_sha, 'interpreter_path': R.PATHS['interpreter'], 'interpreter_args': ['-B'], 'required_process_env': {k: {'value': v} for k, v in R.T1_ENV.items()}},
            'startup': {'env': {k: {'state': 'set', 'value': v} for k, v in R.T1_ENV.items()}}, 'import_report': {'sha_problems': [], 'runtime_api': {'torch.version.cuda': '12.8', 'device_api': 'not read: accelerator is not gpu'}, 'modules': {'unitraj': {'state': 'loaded', 'file': None, 'search_path': ['/x/unitraj']}},
                                                                                'autobot_route': {'model_name': 'autobot', 'bypassed_init': {'a': {'executed': False}, 'b': {'executed': False}}, 'loaded': {'unitraj.datasets.autobot_dataset': {}, 'unitraj.models.autobot.autobot': {}}}}}


def t1_rows(report, rc=0, config=b'{}'):
    out = json.dumps(report).encode()
    return [{'section': 't1_config', 'sha256': C.sha(config)}, {'section': 't1_config_content', 'item': 'config', 'part': 0, 'parts': 1, 'b64': base64.b64encode(config).decode()},
            {'section': 't1_end', 'returncode': rc, 'pid': 5, 'wait_limit_passed': False}, {'section': 't1_output_content', 'item': 'stdout', 'part': 0, 'parts': 1, 'b64': base64.b64encode(out).decode()},
            {'section': 'done', 'reached': 't1', 't1_run': True, 't1_returncode': rc}]


def t_exit_table():
    cfg = C.sha(b'{}')
    code, v = judged(t1_rows(good_report(cfg)))
    check('T1 rc 0 and the report fits: exit 0, scope says not more', code == 0 and all(v['t1_fit'].values()) and 'not compatibility' in v['scope'], (code, v.get('t1_fit')))
    for label, change in (('another config', lambda r: r['launch_record'].__setitem__('config_sha256', 'x')), ('another interpreter', lambda r: r['launch_record'].__setitem__('interpreter_path', 'x')),
                          ('extra interpreter flags', lambda r: r['launch_record'].__setitem__('interpreter_args', ['-B', '-S'])), ('GPU list differs at the first line', lambda r: r['startup']['env']['CUDA_VISIBLE_DEVICES'].__setitem__('value', '0')),
                          ('hash seed differs in the launcher record', lambda r: r['launch_record']['required_process_env']['PYTHONHASHSEED'].__setitem__('value', '1')),
                          ('a runtime API call is recorded', lambda r: r['import_report']['runtime_api'].__setitem__('cuda.is_available', True)), ('the static string is missing', lambda r: r['import_report']['runtime_api'].pop('torch.version.cuda')),
                          ('an issue stayed in the report', lambda r: r['environment']['raw_issues'].append({'kind': 'x'})), ('no route record', lambda r: r['import_report'].pop('autobot_route')), ('an init was executed', lambda r: r['import_report']['autobot_route']['bypassed_init']['a'].__setitem__('executed', True)),
                          ('the model module is not in the chain', lambda r: r['import_report']['autobot_route']['loaded'].pop('unitraj.models.autobot.autobot')), ('unitraj has a file', lambda r: r['import_report']['modules']['unitraj'].__setitem__('file', '/x/__init__.py')), ('unitraj has two paths', lambda r: r['import_report']['modules']['unitraj']['search_path'].append('/y')), ('another status', lambda r: r.__setitem__('status', 'x'))):
        rep = good_report(cfg)
        change(rep)
        code, v = judged(t1_rows(rep))
        check('T1 rc 0 but %s: exit 7' % label, code == 7, (code, v.get('t1_fit')))
    code, v = judged(t1_rows({'status': 'not_continuable', 'not_continuable': True, 'environment': {'unmatched': [{'kind': 'metadata_missing'}]}}, rc=9))
    check('T1 rc 9: exit 9, the unmatched rows are in the judgement', code == 9 and v['t1_environment']['unmatched'], code)
    code, v = judged(t1_rows({'refused': 'imported files differ', 'exit_code': 2}, rc=2))
    check('T1 rc 2: exit 7, the refusal is in the judgement', code == 7 and v['t1_refused'] == 'imported files differ', code)
    rows = t1_rows(good_report(cfg))
    rows[2] = {'section': 't1_end', 'returncode': None, 'pid': 5, 'wait_limit_passed': True}
    rows[-1] = {'section': 'done', 'reached': 't1', 't1_run': True, 't1_returncode': None}
    code, v = judged(rows)
    check('T1 past its wait limit: exit 7', code == 7 and v['summary']['wait_limit_passed'] is True, code)
    code, v = judged([{'section': 'done', 'reached': 't1_config', 't1_run': False, 'stops': ['x']}])
    check('a config stop: exit 6, the stop reason kept', code == 6 and v['summary']['stops'] == ['x'], code)
    code, v = judged([{'section': 'nvidia_smi'}])
    check('no done row: exit 1, completion unknown', code == 1 and v['remote_completion_unknown'] is True, code)


def t_real():
    problems = C.prepare(R.GATE, T5)[0]
    check('every real binding, list and scan holds', not problems, problems[:4])
    if not os.environ.get('CL98_DIR_UNDER_TEST'):
        check('the stdin SHA written in the runner is the delivered one', WANT == R.EXPECTED_STDIN_SHA, (WANT, R.EXPECTED_STDIN_SHA))
    check('the SSH limit is an explicit number', type(R.SSH_TIMEOUT_S) is int and R.SSH_TIMEOUT_S > R.T1_WAIT_SECONDS)
    root_bad = tmp()
    try:
        check('a changed list row is caught by the binding check', R.binding_checks(T5)[0] == [])
        keep = R.RECEIPTS
        R.RECEIPTS = (('0009', '0' * 64),) + keep[1:]
        check('a receipt SHA not in the freeze draft is caught', R.binding_checks(T5)[0] != [])
        R.RECEIPTS = keep
        keep12 = R.CLOSURE_12
        R.CLOSURE_12 = ('torch/nn/functional.py',) + keep12[1:]
        check('a source not in the closure list is caught', R.binding_checks(T5)[0] != [])
        R.CLOSURE_12 = keep12
        keep_chain = R.ROUTE_CHAIN
        R.ROUTE_CHAIN = keep_chain[1:]
        check('a route file nobody reads is caught', R.binding_checks(T5)[0] != [])
        R.ROUTE_CHAIN = keep_chain
        keep_constants = R.entry_constants
        R.entry_constants = lambda path: dict(keep_constants(path), BYPASSED_INIT_SHA256={'unitraj/models/__init__.py': '0' * 64})
        check('a bypassed SHA in the entry that CL92 does not have is caught', R.binding_checks(T5)[0] != [])
        R.entry_constants = keep_constants
    finally:
        shutil.rmtree(root_bad, ignore_errors=True)


def main():
    t_order()
    t_exit_table()
    t_real()
    failed = [c for c in CHECKS if not c['ok']]
    Path(sys.argv[1]).write_text(json.dumps({'total': len(CHECKS), 'failed': len(failed), 'failures': failed, 'checks': CHECKS}, indent=1, ensure_ascii=False), encoding='utf-8')
    print('%d checks, %d failed' % (len(CHECKS), len(failed)))
    for c in failed:
        print('FAIL', ascii(c['check']), ascii(c['detail'])[:600])
    return 1 if failed else 0


if __name__ == '__main__':
    raise SystemExit(main())
