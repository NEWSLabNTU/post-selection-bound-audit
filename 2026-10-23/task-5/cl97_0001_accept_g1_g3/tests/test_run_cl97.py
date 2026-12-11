"""CL v0.97 runner tests with a stub SSH and a stub listing; no network, no server.  Run on Windows or Linux:  python -B tests/test_run_cl97.py <out-json>
Covers: approval line, two-step --confirmed, existing attempt, stdin SHA, gate prerequisites, one SSH only, timeout and 255 as remote_completion_unknown, exit codes of each gate, the G3b read order, the real delivered SHAs."""
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from types import SimpleNamespace

HERE = Path(os.environ.get('CL97_DIR_UNDER_TEST') or Path(__file__).resolve().parent.parent)
REAL = Path(__file__).resolve().parent.parent
T5 = REAL.parent
sys.path.insert(0, str(HERE))
sys.dont_write_bytecode = True
import runner_common_cl97 as C  # noqa: E402
import run_g1_deploy as RG1  # noqa: E402
import run_g3a_start as RG3A  # noqa: E402
import run_g3b_read as RG3B  # noqa: E402

C.T5 = T5
CHECKS = []
GOOD_SCAN = {'vpn': [{'Name': C.VPN_NAME, 'ConnectionStatus': 'Connected'}], 'find_route': [{'InterfaceAlias': C.VPN_NAME}], 'exact_name': [], 'pattern_match': [], 'tcp_to_server': []}


def check(name, ok, detail=None):
    CHECKS.append({'check': name, 'ok': bool(ok), 'detail': None if ok else repr(detail)[:1200]})


class Ssh:
    def __init__(self, rows=None, rc=0, raises=None, stderr=b''):
        self.rows, self.rc, self.raises, self.stderr, self.calls = rows or [], rc, raises, stderr, []

    def __call__(self, argv, input=None, capture_output=None, timeout=None):
        self.calls.append((argv, input, timeout))
        if self.raises:
            raise self.raises
        return SimpleNamespace(returncode=self.rc, stdout=''.join(json.dumps(r) + '\n' for r in self.rows).encode(), stderr=self.stderr)


def run(mod_gate, argv_tail, ev, ssh=None, scan=None, which=C.SSH_EXE, expected=None, main=None):
    line = argv_tail[0]
    kw = dict(ev_root=str(ev), ssh=ssh or Ssh(), scanner=lambda: scan or GOOD_SCAN, which=lambda n: which, root=T5, expected_sha=expected)
    argv = ['tool.py'] + argv_tail
    if main:
        return main(argv, **kw)
    return C.run_gate(mod_gate, argv, **kw)


def stdin_sha(gate):
    return C.prepare(gate, T5)[3]


def tmp():
    return Path(tempfile.mkdtemp(prefix='cl97run'))


def write_g1_ok(ev):
    d = ev / 'g1' / 'attempt_01'
    d.mkdir(parents=True)
    (d / 'G1_JUDGEMENT.json').write_text(json.dumps({'deployed_ok': True}))


def write_g3a_attempt(ev, rows=None):
    d = ev / 'g3a' / 'attempt_01'
    d.mkdir(parents=True)
    (d / 'PAYLOAD.json').write_text('{}')
    (d / 'stdout.jsonl').write_text(''.join(json.dumps(r) + '\n' for r in rows or []))


def t_common(gate, label, prepare_ev=lambda ev: None):
    ev = tmp()
    try:
        prepare_ev(ev)
        want = stdin_sha(gate)
        line = gate.approval_line
        check(label + ': a wrong line is refused', C.run_gate(gate, ['t', 'wrong'], ev_root=str(ev)) == 2)
        check(label + ': extra arguments are refused', C.run_gate(gate, ['t', line, 'x'], ev_root=str(ev)) == 2)
        s = Ssh()
        check(label + ': without --confirmed exit 5, no attempt dir, no SSH', run(gate, [line], ev, s, expected=want) == 5 and not (ev / gate.name / 'attempt_01').exists() and not s.calls, s.calls)
        s = Ssh()
        check(label + ': an empty confirmation is refused', run(gate, [line, '--confirmed', ' '], ev, s, expected=want) == 2 and not s.calls)
        check(label + ': the reviewed stdin SHA differs: exit 3, no SSH', run(gate, [line, '--confirmed', 'ok'], ev, s, expected='0' * 64) == 3 and not s.calls and not (ev / gate.name / 'attempt_01').exists())
        bad_scan = dict(GOOD_SCAN, vpn=[])
        check(label + ': VPN not connected: exit 5, no attempt dir', run(gate, [line, '--confirmed', 'ok'], ev, s, scan=bad_scan, expected=want) == 5 and not s.calls and not (ev / gate.name / 'attempt_01').exists())
        other = dict(GOOD_SCAN, tcp_to_server=[{'RemoteAddress': C.SERVER}])
        check(label + ': another connection to the server: exit 5', run(gate, [line, '--confirmed', 'ok'], ev, s, scan=other, expected=want) == 5 and not s.calls)
        check(label + ': ssh is not Windows OpenSSH: exit 5', run(gate, [line, '--confirmed', 'ok'], ev, s, which=r'C:\other\ssh.exe', expected=want) == 5 and not s.calls)
        rows = [{'section': 'done', 'deployed': False}]
        s = Ssh(rows)
        code = run(gate, [line, '--confirmed', 'ok'], ev, s, expected=want)
        argv = s.calls[0][0] if s.calls else []
        check(label + ': exactly one SSH with the fixed command', len(s.calls) == 1 and argv[-1].endswith('/python -B -I -S -') and not any('data/h5' in a for a in argv), s.calls[:1] and s.calls[0][0])
        check(label + ': the stdin sent is the bound one', s.calls and C.sha(s.calls[0][1]) == want)
        check(label + ': timeout is the gate limit', s.calls and s.calls[0][2] == gate.ssh_timeout_s)
        check(label + ': evidence files written', all((ev / gate.name / 'attempt_01' / n).exists() for n in ('stdin.sha256', 'PAYLOAD.json', 'stdout.jsonl', 'stderr.txt', 'attempt.json', 'SSH_EXIT.json', gate.name.upper() + '_JUDGEMENT.json')), code)
        s2 = Ssh(rows)
        check(label + ': an existing attempt: exit 4, no SSH', run(gate, [line, '--confirmed', 'ok'], ev, s2, expected=want) == 4 and not s2.calls)
    finally:
        shutil.rmtree(ev, ignore_errors=True)
    for label2, ssh_stub in (('timeout', Ssh(raises=subprocess.TimeoutExpired('ssh', 1, output=b'{"section": "nvidia_smi"}\n', stderr=b'x'))), ('255', Ssh(rc=255))):
        ev = tmp()
        try:
            prepare_ev(ev)
            code = run(gate, [gate.approval_line, '--confirmed', 'ok'], ev, ssh_stub, expected=want)
            ex = json.loads((ev / gate.name / 'attempt_01' / 'SSH_EXIT.json').read_bytes())
            check('%s: %s: exit 1, remote_completion_unknown, one SSH, no retry' % (label, label2), code == 1 and ex['remote_completion_unknown'] is True and len(ssh_stub.calls) == 1, (code, ex))
        finally:
            shutil.rmtree(ev, ignore_errors=True)


def judge_gate(gate, rows, rc=0, prepare_ev=lambda ev: None, line=None):
    ev = tmp()
    try:
        prepare_ev(ev)
        s = Ssh(rows, rc=rc)
        code = run(gate, [line or gate.approval_line, '--confirmed', 'ok'], ev, s, expected=stdin_sha(gate))
        return code, json.loads((ev / gate.name / 'attempt_01' / (gate.name.upper() + '_JUDGEMENT.json')).read_bytes())
    finally:
        shutil.rmtree(ev, ignore_errors=True)


def t_g1_codes():
    good_after = {'section': 'after_write_summary', 'target_ok': True, 'code_listing_unchanged': True, 'code_sha_mode_unchanged': True, 'out_tree_unchanged': True}
    code, v = judge_gate(RG1.GATE, [good_after, {'section': 'load_config', 'item': 'deployed_path', 'returncode': 0}, {'section': 'done', 'deployed': True}])
    check('g1 exit 0 only with deployed, checks and load_config', code == 0 and v['deployed_ok'] is True, (code, v))
    code, v = judge_gate(RG1.GATE, [good_after, {'section': 'load_config', 'item': 'deployed_path', 'returncode': 1}, {'section': 'done', 'deployed': True}])
    check('g1 load_config failure is exit 8', code == 8 and v['deployed_ok'] is False, code)
    code, v = judge_gate(RG1.GATE, [{'section': 'write_decision', 'allowed_to_continue': False}, {'section': 'done', 'deployed': False}])
    check('g1 a check before the write is exit 6', code == 6, code)
    code, v = judge_gate(RG1.GATE, [{'section': 'write_decision', 'allowed_to_continue': True}, {'section': 'write', 'written': False}, {'section': 'done', 'deployed': False}])
    check('g1 a failed write is exit 7', code == 7, code)
    code, v = judge_gate(RG1.GATE, [{'section': 'nvidia_smi'}])
    check('g1 no done row is exit 1 with completion unknown', code == 1 and v['remote_completion_unknown'] is True, code)


def t_g3a():
    check('g3a without the G1 record: exit 3', run(RG3A.GATE, [RG3A.GATE.approval_line, '--confirmed', 'ok'], d := tmp(), Ssh(), expected=stdin_sha(RG3A.GATE)) == 3)
    shutil.rmtree(d, ignore_errors=True)
    t_common(RG3A.GATE, 'g3a', write_g1_ok)
    judged = lambda rows, rc=0: judge_gate(RG3A.GATE, rows, rc, write_g1_ok)
    attempt, started = {'section': 'start_attempt'}, {'section': 'wrapper_started', 'wrapper_pid': 5}
    for kind in ('exit_record_obtained', 'stable_identity_no_exit_record_yet'):
        code, v = judged([{'section': 'start_decision', 'allowed_to_continue': True}, attempt, started, {'section': 'start_receipt', 'receipt_kind': kind}, {'section': 'done', 'launched': True}])
        check('g3a %s: exit 0, and scope says a receipt only' % kind, code == 0 and 'not the acceptance result' in v['scope'] and v['attempt_counts_as_used'] is True, (code, v.get('summary')))
    code, v = judged([{'section': 'start_decision', 'allowed_to_continue': True}, attempt, started, {'section': 'start_receipt', 'receipt_kind': 'identity_not_stable_or_missing'}, {'section': 'done', 'launched': True}])
    check('g3a no usable receipt: exit 7, used', code == 7 and v['attempt_counts_as_used'] is True, code)
    code, v = judged([{'section': 'start_decision', 'allowed_to_continue': False}, {'section': 'done', 'launched': False}])
    check('g3a start check stopped it: exit 6, not used', code == 6 and v['attempt_counts_as_used'] is False, code)
    code, v = judged([{'section': 'start_decision', 'allowed_to_continue': True}, attempt, {'section': 'start_failed', 'error': 'x'}, {'section': 'done', 'launched': False, 'attempted': True}])
    check('g3a start failed: exit 7, used', code == 7 and v['attempt_counts_as_used'] is True, code)
    code, v = judged([{'section': 'nvidia_smi'}, attempt])
    check('g3a sent and no end: exit 1, counts as used', code == 1 and v['attempt_counts_as_used'] is True and v['remote_completion_unknown'] is True, code)
    code, v = judged([], rc=255)
    check('g3a 255 with nothing back: counts as used', code == 1 and v['attempt_counts_as_used'] is True, code)
    for argv_part in ('accept-residual', 'data/h5'):
        check('g3a: the driver argv is in the payload only, not on the ssh command line (%s)' % argv_part, not any(argv_part in a for a in C.SSH), argv_part)
    payload = C.prepare(RG3A.GATE, T5)[4]
    check('g3a payload: driver argv is the plan template, no --ruling', payload['driver_argv'][4] == 'accept-residual' and '--ruling' not in payload['driver_argv'] and payload['driver_argv'][5].endswith('/' + C.DEPLOYED_NAME) and payload['driver_argv'][6] == C.ADOPTED_SHA and len(payload['driver_argv']) == 12, payload['driver_argv'])
    check('g3a payload: observation is the 120 s of the note', payload['launcher']['observe_seconds'] == 120, payload['launcher']['observe_seconds'])
    check('g3a: SSH limit is the 7,200 s of the note', RG3A.SSH_TIMEOUT_S == 7200)
    check('g3a: no 50,400 s anywhere in the tools', not any('50400' in p.read_text(encoding='utf-8') or '50,400' in p.read_text(encoding='utf-8') for p in (HERE / 'runner_common_cl97.py', HERE / 'run_g3a_start.py', HERE / 'run_g3b_read.py', HERE / 'remote_g3a_start.py', HERE / 'remote_g3b_read.py', HERE / 'wait_wrapper_g3a.py')))


def t_g3b():
    ev = tmp()
    try:
        check('g3b without a G3a attempt: exit 3', RG3B.main(['t', RG3B.APPROVAL_LINE, '--confirmed', 'ok'], ev_root=str(ev), ssh=Ssh(), scanner=lambda: GOOD_SCAN, which=lambda n: C.SSH_EXE, root=T5, expected_sha=stdin_sha(RG3B.GATE)) == 3)
    finally:
        shutil.rmtree(ev, ignore_errors=True)
    want = stdin_sha(RG3B.GATE)

    def call(ev, line, rows=None, rc=0, ssh=None):
        s = ssh or Ssh(rows or [], rc=rc)
        return RG3B.main(['t', line, '--confirmed', 'ok'], ev_root=str(ev), ssh=s, scanner=lambda: GOOD_SCAN, which=lambda n: C.SSH_EXE, root=T5, expected_sha=want), s
    ev = tmp()
    try:
        write_g3a_attempt(ev, [{'section': 'start_receipt', 'driver': {'pid': 7, 'start_ticks': 70}, 'wrapper': {'pid': 6, 'start_ticks': 60}, 'boot_id_at_start': 'b'}])
        running = [{'section': 'state', 'state': 'RUNNING', 'reason': 'driver_identity_alive', 'facts': {'driver_identity': {'pid': 7, 'start_ticks': 70}, 'wrapper_identity': {'pid': 6, 'start_ticks': 60}, 'boot_id_at_start': 'b'}}, {'section': 'done', 'state': 'RUNNING'}]
        code, s = call(ev, RG3B.APPROVAL_LINE, running)
        check('g3b running: exit 6, one SSH', code == 6 and len(s.calls) == 1, code)
        code, s = call(ev, RG3B.APPROVAL_LINE, running)
        check('g3b the same read again: exit 4, no SSH', code == 4 and not s.calls, code)
        code, s = call(ev, RG3B.APPROVAL_LINE + ' 第 03 次', running)
        check('g3b a further read out of order: refused', code == 2 and not s.calls, code)
        code, s = call(ev, RG3B.APPROVAL_LINE + ' 第 01 次', running)
        check('g3b a read number 01 is not a line', code == 2 and not s.calls, code)
        code, s = call(ev, RG3B.APPROVAL_LINE + ' 第 02 次', running)
        check('g3b a named further read has its own evidence dir and the same stdin', code == 6 and (ev / 'g3b' / 'read_02' / 'attempt_01').is_dir() and C.sha(s.calls[0][1]) == want, code)
        diff = [{'section': 'state', 'state': 'RUNNING', 'reason': 'x', 'facts': {'driver_identity': {'pid': 8, 'start_ticks': 80}, 'wrapper_identity': {'pid': 6, 'start_ticks': 60}, 'boot_id_at_start': 'b'}}, {'section': 'done', 'state': 'RUNNING'}]
        code, s = call(ev, RG3B.APPROVAL_LINE + ' 第 03 次', diff)
        v = json.loads((ev / 'g3b' / 'read_03' / 'attempt_01' / 'G3B_JUDGEMENT.json').read_bytes())
        check('g3b identity differs from the G3a receipt: UNKNOWN, exit 7', code == 7 and v['state'] == 'UNKNOWN' and v['reason'] == 'identity_differs_from_g3a_receipt', v.get('summary'))
    finally:
        shutil.rmtree(ev, ignore_errors=True)
    ev = tmp()
    try:
        write_g3a_attempt(ev, [{'section': 'nvidia_smi'}])
        rows = [{'section': 'state', 'state': 'RUNNING', 'reason': 'driver_identity_alive', 'facts': {'driver_identity': {'pid': 8, 'start_ticks': 80}, 'boot_id_at_start': 'b'}}, {'section': 'done', 'state': 'RUNNING'}]
        code, s = call(ev, RG3B.APPROVAL_LINE, rows)
        v = json.loads((ev / 'g3b' / 'read_01' / 'attempt_01' / 'G3B_JUDGEMENT.json').read_bytes())
        check('g3b when G3a brought back no receipt: said as that, identities from the named dir', code == 6 and v['g3a_identity']['g3a_receipt'] == 'not_obtained_in_g3a', v.get('g3a_identity'))
    finally:
        shutil.rmtree(ev, ignore_errors=True)
    ev = tmp()
    try:
        write_g3a_attempt(ev)
        code, s = call(ev, RG3B.APPROVAL_LINE, [{'section': 'state', 'state': 'UNKNOWN', 'reason': 'exit_record_missing_both_gone', 'facts': {}}, {'section': 'done', 'state': 'UNKNOWN'}])
        check('g3b unknown: exit 7', code == 7, code)
        import base64
        odd = b'not the bound wrapper'
        code, s = call(ev, RG3B.APPROVAL_LINE + ' 第 02 次', [{'section': 'state', 'state': 'RUNNING', 'reason': 'x', 'facts': {}}, {'section': 'retrieved', 'item': 'launcher/wait_wrapper.py', 'complete': True, 'parts': 1, 'sha256': C.sha(odd), 'retrieved_bytes': len(odd)},
                                                               {'section': 'retrieved_part', 'item': 'launcher/wait_wrapper.py', 'part': 0, 'b64': base64.b64encode(odd).decode()}, {'section': 'done', 'state': 'RUNNING'}])
        v = json.loads((ev / 'g3b' / 'read_02' / 'attempt_01' / 'G3B_JUDGEMENT.json').read_bytes())
        check('g3b a wrapper file with another SHA: UNKNOWN, exit 7', code == 7 and v['reason'] == 'wrapper_file_differs_from_bound_sha', v.get('summary'))
        shutil.rmtree(ev / 'g3b' / 'read_02')
        code, s = call(ev, RG3B.APPROVAL_LINE + ' 第 02 次', [{'section': 'state', 'state': 'EXIT_RECORDED', 'reason': 'x', 'facts': {}}, {'section': 'launcher_records', 'exit_record': {'outcome': 'driver_exited', 'returncode': 1}}, {'section': 'done', 'state': 'EXIT_RECORDED'}])
        v = json.loads((ev / 'g3b' / 'read_02' / 'attempt_01' / 'G3B_JUDGEMENT.json').read_bytes())
        check('g3b exit recorded with rc 1 and nothing retrieved: exit 8, each condition false, fields 未取得', code == 8 and v['three_conditions'] == {'driver_rc_0': False, 'report_pass': False, 'acceptance_content_fits_bindings': False} and all(f['result'] == '未取得' for f in v['section_4_3_fields'] if f['field'].startswith('schema')), v.get('three_conditions'))
    finally:
        shutil.rmtree(ev, ignore_errors=True)
    payload = C.prepare(RG3B.GATE, T5)[4]
    ev = tmp()
    try:
        token = payload['batch']['token']
        write_g3a_attempt(ev, [{'section': 'acceptance_listing', 'item': 'names', 'names': ['A']}, {'section': 'control_listing', 'item': 'names', 'names': ['c']}])
        scope = RG3B.write_scope([{'section': 'acceptance_listing', 'item': 'names', 'names': ['A', token, 'ACCEPTANCE_%s.json' % token, 'odd']}, {'section': 'control_listing', 'item': 'names', 'names': ['c', 'extra']}], payload, ev)
        check('g3b write scope: names outside the expected are listed, in both directories', scope['acceptance_listing']['outside_expected'] == ['odd'] and scope['control_listing']['outside_expected'] == ['extra'], scope)
    finally:
        shutil.rmtree(ev, ignore_errors=True)
    check('g3b payload caps are those of the note', payload['retrieval_caps']['expected_set'] == 64 << 20 and payload['retrieval_caps']['verification'] == 64 << 20 and payload['retrieval_caps']['report'] == 8 << 20 and payload['retrieval_caps']['acceptance'] == 2 << 20, payload['retrieval_caps'])
    pay3a = C.prepare(RG3A.GATE, T5)[4]
    check('g3a and g3b name the same launcher dir', payload['launcher']['dir_name'] == pay3a['launcher']['dir_name'] and payload['launcher']['wrapper_sha256'] == pay3a['launcher']['wrapper_sha256'], None)


def t_real_bindings():
    for gate, label in ((RG1.GATE, 'g1'), (RG3A.GATE, 'g3a'), (RG3B.GATE, 'g3b')):
        problems, step2, data, s, payload, cand = C.prepare(gate, T5)
        check('%s: every real binding, the adopted config and the scans hold' % label, not problems, problems[:5])
        if not os.environ.get('CL97_DIR_UNDER_TEST'):
            check('%s: the stdin SHA written in the runner is the delivered one' % label, s == gate.expected_stdin_sha, (s, gate.expected_stdin_sha))
    base_raw, cand_raw = (T5 / C.BASE_REL).read_bytes(), (T5 / C.ADOPTED_REL).read_bytes()
    bad = cand_raw.replace(b'"train-s02-batch-0001"', b'"train-s02-batch-0001x"', 1)
    check('a changed config fails the local check', C.check_adopted(base_raw, bad)[0]['problems'] != [])
    gate = RG1.GATE
    check('a changed config: prepare refuses', C.prepare(gate, T5, cand_override=bad)[0] != [])


def main():
    t_common(RG1.GATE, 'g1')
    t_g1_codes()
    t_g3a()
    t_g3b()
    t_real_bindings()
    failed = [c for c in CHECKS if not c['ok']]
    Path(sys.argv[1]).write_text(json.dumps({'total': len(CHECKS), 'failed': len(failed), 'failures': failed, 'checks': CHECKS}, indent=1, ensure_ascii=False), encoding='utf-8')
    print('%d checks, %d failed' % (len(CHECKS), len(failed)))
    for c in failed:
        print('FAIL', ascii(c['check']), ascii(c['detail'])[:600])
    return 1 if failed else 0


if __name__ == '__main__':
    raise SystemExit(main())
