"""CL v0.83.3 (derived from tests_v0832/test_runner_retry.py, kept unchanged): the same 17 cases on the v0.83.3
runner, its gate unchanged; changed only where prompt §1(b)/(c) changes the result: the version and approval lines
are v0.83.3 (test_approval_lines_are_v0_83_3, also refusing the v0.83.2 lines), and the first deploy records the
count over both versions (总第 2 次).  The v0.83.2 history check runs on every call against the real
cl83_2_c2_tools/evidence (read only); its own cases are tests/test_cross_version.py.
CL v0.83.2: local tests of the attempt gates of run_c2_v4_1.run_mode (prompt §1(b), approval note item 2).
The SSH call is replaced by a fake that returns canned remote outputs (rows shaped like remote_c2_v4_1's), each in a
fresh temporary evidence root; the real payload / stdin are built every call.  Checked: when a deploy retry is
allowed (every earlier attempt: exit exactly 3, complete output, pre-deploy refusal, deployed=false, no write-branch
event, same stdin), that every other earlier outcome refuses (exit 0 / 4 / 5 / 255 without output / local timeout /
missing `done` / a write event / unparseable output / other stdin / an attempt dir without evidence), that the line
must carry the right count, that launch stays one-shot whatever the earlier outcome, that preflight repeats, and that
earlier evidence is never changed.  夹具测试 only."""
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
import traceback
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
TOOLS = HERE.parent
sys.path.insert(0, str(TOOLS))
import run_c2_v4_1 as R  # noqa: E402

LINE = {m: R.APPROVALS[m] for m in R.APPROVALS}


def rows_bytes(*rows):
    return (''.join(json.dumps(r, sort_keys=True) + '\n' for r in rows)).encode('utf-8')


HEAD = [{'kind': 'nvidia_smi', 'returncode': 0}, {'kind': 'identity', 'tool_version': R.TOOL_VERSION}, {'kind': 'server_clock'},
        {'kind': 'process_scan', 'label': 'pre_deploy', 'ok': False}]
OUT = {
    'refused': (3, rows_bytes(*HEAD, {'kind': 'pre_deploy_verdict', 'all_pass': False, 'stop_reasons': ['processes_no_other_job_reference_or_unreadable']},
                              {'kind': 'done', 'deployed': False, 'launched': False, 'reason': 'pre-deploy criteria'})),
    'deployed_ok': (0, rows_bytes(*HEAD, {'kind': 'pre_deploy_verdict', 'all_pass': True, 'stop_reasons': []}, {'kind': 'code_deployed'},
                                  {'kind': 'config_written'}, {'kind': 'deploy_verified', 'ok': True},
                                  {'kind': 'preflight_verdict', 'all_pass': True, 'stop_reasons': []}, {'kind': 'done', 'deployed': True, 'launched': False})),
    'write_failed': (4, rows_bytes(*HEAD, {'kind': 'pre_deploy_verdict', 'all_pass': True, 'stop_reasons': []}, {'kind': 'deploy_failed'},
                                   {'kind': 'done', 'deployed': False, 'launched': False, 'reason': 'write failed'})),
    'deployed_criteria_fail': (5, rows_bytes(*HEAD, {'kind': 'pre_deploy_verdict', 'all_pass': True, 'stop_reasons': []}, {'kind': 'code_deployed'},
                                             {'kind': 'config_written'}, {'kind': 'deploy_verified', 'ok': True},
                                             {'kind': 'preflight_verdict', 'all_pass': False, 'stop_reasons': ['x']},
                                             {'kind': 'done', 'deployed': True, 'launched': False})),
    'exit_255_no_output': (255, b''),
    'refused_truncated_no_done': (3, rows_bytes(*HEAD, {'kind': 'pre_deploy_verdict', 'all_pass': False, 'stop_reasons': ['x']})),
    'refused_but_write_event': (3, rows_bytes(*HEAD, {'kind': 'pre_deploy_verdict', 'all_pass': False, 'stop_reasons': ['x']}, {'kind': 'code_deployed'},
                                              {'kind': 'done', 'deployed': False, 'launched': False})),
    'preflight_ok': (0, rows_bytes(*HEAD[:3], {'kind': 'preflight_verdict', 'all_pass': True, 'stop_reasons': []}, {'kind': 'done', 'launched': False})),
    'launch_refused': (3, rows_bytes(*HEAD[:3], {'kind': 'preflight_verdict', 'all_pass': False, 'stop_reasons': ['x']}, {'kind': 'done', 'launched': False})),
}
OUT['refused_garbage_line'] = (3, OUT['refused'][1].replace(b'{"kind": "server_clock"}\n', b'{"kind": "server_clock"}\nTraceback (most recent call last)\n'))


class FakeSSH:
    def __init__(self, outcome):
        self.outcome, self.calls = outcome, 0

    def __call__(self, cmd, input=None, capture_output=True, timeout=None):
        self.calls += 1
        assert cmd[-1].endswith(' -B -I -') and input.startswith(b'PAYLOAD_B64 = ')
        if self.outcome == 'timeout':
            raise subprocess.TimeoutExpired(cmd, timeout, output=b'', stderr=b'')
        rc, out = OUT[self.outcome]
        return subprocess.CompletedProcess(cmd, rc, out, b'')


def tree(root):
    return {str(p.relative_to(root)): hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(root.rglob('*')) if p.is_file()}


def call(root, mode, line, outcome):
    """(ran, ssh calls, message): ran False when run_mode refused before any SSH."""
    ssh = FakeSSH(outcome)
    try:
        with __import__('contextlib').redirect_stdout(__import__('io').StringIO()):  # run_mode prints the attempt summary
            R.run_mode(['run_c2_v4_1.py', mode, line], ssh=ssh, ev_root=root)
        return True, ssh.calls, None
    except SystemExit as exc:
        return False, ssh.calls, str(exc)


RESULTS, DETAILS = {}, {}


def case(fn):
    root = Path(tempfile.mkdtemp(prefix='cl832_retry_'))
    try:
        DETAILS[fn.__name__] = fn(root)
        RESULTS[fn.__name__] = 'PASS'
    except Exception as exc:
        RESULTS[fn.__name__] = 'FAIL: %r %s' % (exc, traceback.format_exc()[-900:])
    finally:
        shutil.rmtree(root, ignore_errors=True)


def second(n):
    return '%s 第 %d 次' % (LINE['deploy'], n)


def test_first_deploy_runs_and_records(root):
    ran, calls, _ = call(root, 'deploy', LINE['deploy'], 'refused')
    a = root / 'deploy/attempt_01'
    pay = json.loads((a / 'PAYLOAD.json').read_text(encoding='utf-8'))
    att = json.loads((a / 'attempt.json').read_text(encoding='utf-8'))
    assert ran and calls == 1 and pay['approval_line'] == LINE['deploy'] and pay['attempt'] == 1 and pay['tool_version'] == 'cl-v0.83.3'
    assert att['exit_code'] == 3 and att['approval_line'] == LINE['deploy'] and sorted(p.name for p in a.iterdir()) == \
        ['PAYLOAD.json', 'SSH_EXIT.json', 'attempt.json', 'stderr.raw', 'stdin.sha256', 'stdout.jsonl']
    note = '总第 2 次 deploy 尝试；前次为 v0.83.2 attempt_01，部署前拒绝'
    assert pay['deploy_attempt_over_versions'] == att['deploy_attempt_over_versions'] == 2 and pay['over_versions_note'] == att['over_versions_note'] == note
    assert pay['prior_version_check']['problems'] == [] and pay['prior_version_check']['stdin_sha256'].startswith('8c8a0d22')
    return {'files': sorted(p.name for p in a.iterdir()), 'over_versions_note': note, 'prior_version_check': pay['prior_version_check']}


def test_retry_after_pre_deploy_refusal_allowed_with_count(root):
    call(root, 'deploy', LINE['deploy'], 'refused')
    before = tree(root / 'deploy/attempt_01')
    ran, calls, _ = call(root, 'deploy', second(2), 'refused')
    assert ran and calls == 1 and tree(root / 'deploy/attempt_01') == before
    pay = json.loads((root / 'deploy/attempt_02/PAYLOAD.json').read_text(encoding='utf-8'))
    assert pay['approval_line'] == second(2) and pay['attempt'] == 2 and pay['deploy_attempt_over_versions'] == 3
    ran, calls, _ = call(root, 'deploy', second(3), 'refused')
    assert ran and calls == 1 and (root / 'deploy/attempt_03').is_dir()
    return {'attempts': sorted(p.name for p in (root / 'deploy').iterdir())}


def test_retry_line_without_or_with_wrong_count_refused(root):
    call(root, 'deploy', LINE['deploy'], 'refused')
    out = {}
    for name, line in (('no_count', LINE['deploy']), ('count_3_for_attempt_2', second(3)), ('count_1', second(1))):
        ran, calls, msg = call(root, 'deploy', line, 'refused')
        assert not ran and calls == 0 and 'needs the approval line' in msg, (name, msg)
        out[name] = msg
    assert sorted(p.name for p in (root / 'deploy').iterdir()) == ['attempt_01']
    return out


def refused_after(root, outcome, text):
    call(root, 'deploy', LINE['deploy'], outcome)
    before = tree(root)
    ran, calls, msg = call(root, 'deploy', second(2), 'refused')
    assert not ran and calls == 0 and text in msg, (outcome, msg)
    assert tree(root) == before and not (root / 'deploy/attempt_02').exists()
    return msg


def test_prior_exit_0_refused(root):
    return refused_after(root, 'deployed_ok', 'remote exit code 0, not 3')


def test_prior_exit_4_refused(root):
    return refused_after(root, 'write_failed', 'remote exit code 4, not 3')


def test_prior_exit_5_refused(root):
    return refused_after(root, 'deployed_criteria_fail', 'remote exit code 5, not 3')


def test_prior_exit_255_without_output_refused(root):
    msg = refused_after(root, 'exit_255_no_output', 'remote exit code 255, not 3')
    sx = json.loads((root / 'deploy/attempt_01/SSH_EXIT.json').read_text(encoding='utf-8'))
    assert 'not taken as "never connected"' in sx['note_255']
    return msg


def test_prior_local_timeout_refused(root):
    msg = refused_after(root, 'timeout', 'remote exit code None, not 3')
    assert 'local timeout' in msg
    return msg


def test_prior_output_missing_done_refused(root):
    return refused_after(root, 'refused_truncated_no_done', 'stdout incomplete')


def test_prior_with_write_event_refused(root):
    return refused_after(root, 'refused_but_write_event', "write-branch events present: ['code_deployed']")


def test_prior_unparseable_output_refused(root):
    return refused_after(root, 'refused_garbage_line', 'stdout not completely parseable')


def test_prior_other_tool_or_payload_refused(root):
    call(root, 'deploy', LINE['deploy'], 'refused')
    (root / 'deploy/attempt_01/stdin.sha256').write_text('0' * 64 + '\n', encoding='utf-8')  # as if another tool / payload had run
    ran, calls, msg = call(root, 'deploy', second(2), 'refused')
    assert not ran and calls == 0 and 'stdin SHA differs' in msg, msg
    return msg


def test_prior_attempt_dir_without_evidence_refused(root):
    (root / 'deploy/attempt_01').mkdir(parents=True)  # e.g. the runner died before the SSH returned
    ran, calls, msg = call(root, 'deploy', second(2), 'refused')
    assert not ran and calls == 0 and 'evidence files missing' in msg, msg
    return msg


def test_mixed_history_one_bad_attempt_blocks_forever(root):
    call(root, 'deploy', LINE['deploy'], 'refused')
    call(root, 'deploy', second(2), 'timeout')
    ran, calls, msg = call(root, 'deploy', second(3), 'refused')
    assert not ran and calls == 0 and 'attempt_02' in msg and 'attempt_01' not in msg, msg
    return msg


def test_launch_one_shot_whatever_the_outcome(root):
    out = {}
    for outcome in ('launch_refused', 'exit_255_no_output', 'timeout'):
        sub = root / outcome
        ran, calls, _ = call(sub, 'launch', LINE['launch'], outcome)
        assert ran and calls == 1
        before = tree(sub)
        for line in (LINE['launch'], LINE['launch'] + ' 第 2 次'):
            ran, calls, msg = call(sub, 'launch', line, 'launch_refused')
            assert not ran and calls == 0 and 'launch is one-shot' in msg, (outcome, msg)
        assert tree(sub) == before
        out[outcome] = msg
    return out


def test_preflight_repeats(root):
    for _ in range(3):
        ran, calls, _ = call(root, 'preflight', LINE['preflight'], 'preflight_ok')
        assert ran and calls == 1
    ran, calls, msg = call(root, 'preflight', LINE['preflight'] + ' 第 2 次', 'preflight_ok')
    assert not ran and calls == 0
    return {'attempts': sorted(p.name for p in (root / 'preflight').iterdir())}


def test_approval_lines_are_v0_83_3(root):
    assert R.APPROVALS == {'deploy': '批准 CL v0.83.3 阶段 B：deploy', 'preflight': '批准 CL v0.83.3 只读预检：preflight',
                           'launch': '批准 CL v0.83.3 阶段 C：launch'}
    assert R.approval_line('deploy', 2) == '批准 CL v0.83.3 阶段 B：deploy 第 2 次' and R.approval_line('launch', 1) == R.APPROVALS['launch']
    refused = {}
    for mode, line in (('deploy', '批准 CL v0.83.1 阶段 B：deploy'), ('deploy', '批准 CL v0.83.2 阶段 B：deploy'),
                       ('deploy', '批准 CL v0.83.2 阶段 B：deploy 第 2 次'), ('preflight', '批准 CL v0.83.2 只读预检：preflight'),
                       ('launch', '批准 CL v0.83.2 阶段 C：launch')):
        ran, calls, msg = call(root, mode, line, 'refused' if mode == 'deploy' else 'launch_refused')
        assert not ran and calls == 0 and 'needs the approval line' in msg, (line, msg)
        refused[line] = msg
    assert not any((root / m).exists() and any((root / m).iterdir()) for m in ('deploy', 'preflight', 'launch'))
    return {'lines': R.APPROVALS, 'retry_example': R.approval_line('deploy', 2), 'refused': refused}


def main():
    for fn in [v for k, v in sorted(globals().items()) if k.startswith('test_')]:
        case(fn)
    out = {'cases': RESULTS, 'details': DETAILS, 'runner_sha256': hashlib.sha256((TOOLS / 'run_c2_v4_1.py').read_bytes()).hexdigest(),
           'status': 'PASS (夹具测试通过)' if all(v == 'PASS' for v in RESULTS.values()) else 'FAIL'}
    print(json.dumps(out, indent=1, ensure_ascii=False, default=str))
    return 0 if out['status'].startswith('PASS') else 1


if __name__ == '__main__':
    raise SystemExit(main())
