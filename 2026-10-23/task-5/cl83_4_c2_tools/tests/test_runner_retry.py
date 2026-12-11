"""CL v0.83.4 (derived from tests_v0833/test_runner_retry.py, kept unchanged): the attempt gates of run_c2_v4_1.run_mode
under D-s.  Changed only where prompt §1(c)/(d) and approval note item 3 change the result:
  * deploy: refused in this version whatever the line (the v0.83.3 line, its retry line `第 n 次`, a v0.83.4-shaped
    line, the v0.83.2 lines), before any SSH, nothing written -- this replaces the v0.83.3 cases that ran deploy
    (first deploy, retry after a pre-deploy refusal, wrong count, refusal after exit 0 / 4 / 5 / 255 / timeout /
    missing done / write event / unparseable output / other stdin / an empty attempt dir, mixed history); the gate
    those cases exercised (gate, deploy_attempt_problems) is unchanged and is still the v0.83.2 judge, see
    test_cross_version.py and test_unchanged_vs_v0833.py;
  * the version and the lines are v0.83.4; the v0.83.2 and v0.83.3 lines refuse;
  * launch is one-shot whatever the outcome (unchanged), and counts over the three versions;
  * preflight repeats (unchanged) and stays allowed after a launch attempt of this version (reviewer note (c)).
The provenance and both histories are checked on every call against the real local files (read only); their own
cases are tests/test_cross_version.py.  The SSH call is a fake returning canned remote outputs; 夹具测试 only."""
import contextlib
import hashlib
import io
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

LINE = dict(R.APPROVALS)


def rows_bytes(*rows):
    return (''.join(json.dumps(r, sort_keys=True) + '\n' for r in rows)).encode('utf-8')


HEAD = [{'kind': 'nvidia_smi', 'returncode': 0}, {'kind': 'identity', 'tool_version': R.TOOL_VERSION}, {'kind': 'server_clock'}]
OUT = {
    'preflight_ok': (0, rows_bytes(*HEAD, {'kind': 'preflight_verdict', 'all_pass': True, 'stop_reasons': []}, {'kind': 'done', 'launched': False})),
    'preflight_fail': (3, rows_bytes(*HEAD, {'kind': 'preflight_verdict', 'all_pass': False, 'stop_reasons': ['x']}, {'kind': 'done', 'launched': False})),
    'launch_refused': (3, rows_bytes(*HEAD, {'kind': 'preflight_verdict', 'all_pass': False, 'stop_reasons': ['x']}, {'kind': 'done', 'launched': False})),
    'launched': (0, rows_bytes(*HEAD, {'kind': 'preflight_verdict', 'all_pass': True, 'stop_reasons': []}, {'kind': 'launch_command'},
                               {'kind': 'driver_started', 'pid': 1, 'stat': {}, 'ppid_is_1': True, 'own_session': True, 'alive': True, 'logs': []},
                               {'kind': 'done', 'launched': True})),
    'exit_255_no_output': (255, b''),
}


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
        with contextlib.redirect_stdout(io.StringIO()):  # run_mode prints the attempt summary
            R.run_mode(['run_c2_v4_1.py', mode, line], ssh=ssh, ev_root=root)
        return True, ssh.calls, None
    except SystemExit as exc:
        return False, ssh.calls, str(exc)


RESULTS, DETAILS = {}, {}


def case(fn):
    root = Path(tempfile.mkdtemp(prefix='cl834_retry_'))
    try:
        DETAILS[fn.__name__] = fn(root)
        RESULTS[fn.__name__] = 'PASS'
    except Exception as exc:
        RESULTS[fn.__name__] = 'FAIL: %r %s' % (exc, traceback.format_exc()[-900:])
    finally:
        shutil.rmtree(root, ignore_errors=True)


DEPLOY_LINES = ('批准 CL v0.83.4 阶段 B：deploy', '批准 CL v0.83.4 阶段 B：deploy 第 2 次', '批准 CL v0.83.3 阶段 B：deploy',
                '批准 CL v0.83.3 阶段 B：deploy 第 2 次', '批准 CL v0.83.2 阶段 B：deploy', '批准 CL v0.83.2 阶段 B：deploy 第 2 次', '')


def test_deploy_refused_whatever_the_line(root):
    out = {}
    for line in DEPLOY_LINES:
        ran, calls, msg = call(root, 'deploy', line, 'preflight_ok')
        assert not ran and calls == 0 and msg.startswith('deploy refused (D-s):'), (line, msg)
        assert 'history' not in msg and 'provenance' not in msg, msg  # the real histories and provenance hold: D-s alone
        out[line or '(empty)'] = msg
    assert not any(root.iterdir()), 'evidence written although refused'
    return out


def test_deploy_not_in_approvals(root):
    assert 'deploy' not in R.APPROVALS and R.MODES == ('deploy', 'preflight', 'launch')
    try:
        R.build_payload('deploy')
    except AssertionError:
        return 'build_payload(deploy) refused (mode not in APPROVALS)'
    raise AssertionError('build_payload(deploy) was built')


def test_first_preflight_runs_and_records(root):
    ran, calls, _ = call(root, 'preflight', LINE['preflight'], 'preflight_ok')
    a = root / 'preflight/attempt_01'
    pay = json.loads((a / 'PAYLOAD.json').read_text(encoding='utf-8'))
    att = json.loads((a / 'attempt.json').read_text(encoding='utf-8'))
    assert ran and calls == 1 and pay['approval_line'] == LINE['preflight'] and pay['attempt'] == 1 and pay['tool_version'] == 'cl-v0.83.4'
    assert sorted(p.name for p in a.iterdir()) == ['PAYLOAD.json', 'SSH_EXIT.json', 'attempt.json', 'stderr.raw', 'stdin.sha256', 'stdout.jsonl']
    assert pay['prior_version_check']['problems'] == [] and pay['prior_version_check']['stdin_sha256'].startswith('8c8a0d22')
    assert pay['v0833_history_check']['problems'] == [] and pay['v0833_history_check']['stdin_sha256'].startswith('6e750e27')
    assert pay['provenance_check']['problems'] == [] and pay['provenance_check']['server_bindings'] == 168 == pay['bound_count']
    assert pay['history_state'] == att['history_state'] and R.STATE in pay['history_state']
    assert 'file_items' not in pay and 'config_item' not in pay and 'launch_attempt_over_versions' not in pay
    return {'files': sorted(p.name for p in a.iterdir()), 'history_state': pay['history_state'],
            'checks': {k: pay[k] for k in ('prior_version_check', 'v0833_history_check', 'provenance_check')}}


def test_launch_one_shot_whatever_the_outcome(root):
    out = {}
    for outcome in ('launch_refused', 'launched', 'exit_255_no_output', 'timeout'):
        sub = root / outcome
        ran, calls, _ = call(sub, 'launch', LINE['launch'], outcome)
        assert ran and calls == 1
        pay = json.loads((sub / 'launch/attempt_01/PAYLOAD.json').read_text(encoding='utf-8'))
        assert pay['launch_attempt_over_versions'] == 1 and pay['over_versions_note'] == '三个版本合计第 1 次 launch 尝试；v0.83.2、v0.83.3 无 launch 尝试'
        before = tree(sub)
        for line in (LINE['launch'], LINE['launch'] + ' 第 2 次'):
            ran, calls, msg = call(sub, 'launch', line, 'launch_refused')
            assert not ran and calls == 0 and 'launch is one-shot' in msg, (outcome, msg)
        assert tree(sub) == before
        out[outcome] = msg
    return out


def test_preflight_repeats(root):
    for _ in range(3):
        ran, calls, _ = call(root, 'preflight', LINE['preflight'], 'preflight_fail')
        assert ran and calls == 1
    ran, calls, msg = call(root, 'preflight', LINE['preflight'] + ' 第 2 次', 'preflight_ok')
    assert not ran and calls == 0
    return {'attempts': sorted(p.name for p in (root / 'preflight').iterdir())}


def test_preflight_allowed_after_own_launch_attempt(root):
    """reviewer note (c): one-shot holds for launch only; read-only preflight stays allowed after a launch attempt."""
    out = {}
    for outcome in ('launched', 'launch_refused'):
        sub = root / outcome
        ran, calls, _ = call(sub, 'launch', LINE['launch'], outcome)
        assert ran and calls == 1 and (sub / 'launch/attempt_01').is_dir()
        before = tree(sub / 'launch')
        for n in (1, 2):
            ran, calls, msg = call(sub, 'preflight', LINE['preflight'], 'preflight_ok')
            assert ran and calls == 1 and (sub / ('preflight/attempt_%02d' % n)).is_dir(), (outcome, msg)
        assert tree(sub / 'launch') == before
        ran, calls, msg = call(sub, 'launch', LINE['launch'], 'launch_refused')
        assert not ran and calls == 0 and 'launch is one-shot' in msg
        out[outcome] = sorted(p.relative_to(sub).as_posix() for p in sub.glob('*/attempt_*'))
    return out


def test_approval_lines_are_v0_83_4(root):
    assert R.APPROVALS == {'preflight': '批准 CL v0.83.4 只读预检：preflight', 'launch': '批准 CL v0.83.4 阶段 C：launch'}
    assert R.approval_line('launch', 1) == R.APPROVALS['launch'] and R.approval_line('preflight', 3) == R.APPROVALS['preflight']
    refused = {}
    for mode, line in (('preflight', '批准 CL v0.83.3 只读预检：preflight'), ('launch', '批准 CL v0.83.3 阶段 C：launch'),
                       ('preflight', '批准 CL v0.83.2 只读预检：preflight'), ('launch', '批准 CL v0.83.2 阶段 C：launch'),
                       ('launch', '批准 CL v0.83.4 阶段 C：launch 第 1 次')):
        ran, calls, msg = call(root, mode, line, 'launch_refused')
        assert not ran and calls == 0 and 'needs the approval line' in msg, (line, msg)
        refused[line] = msg
    assert not any((root / m).exists() and any((root / m).iterdir()) for m in ('deploy', 'preflight', 'launch'))
    return {'lines': R.APPROVALS, 'refused': refused}


def test_usage(root):
    out = {}
    for argv in (['run_c2_v4_1.py', 'run', 'x'], ['run_c2_v4_1.py', 'preflight'], ['run_c2_v4_1.py']):
        try:
            R.run_mode(argv, ssh=FakeSSH('preflight_ok'), ev_root=root)
            raise AssertionError('ran')
        except SystemExit as exc:
            assert str(exc).startswith('usage:'), exc
            out[' '.join(argv[1:]) or '(none)'] = str(exc)
    return out


def main():
    for fn in [v for k, v in sorted(globals().items()) if k.startswith('test_')]:
        case(fn)
    out = {'cases': RESULTS, 'details': DETAILS, 'runner_sha256': hashlib.sha256((TOOLS / 'run_c2_v4_1.py').read_bytes()).hexdigest(),
           'status': 'PASS (夹具测试通过)' if all(v == 'PASS' for v in RESULTS.values()) else 'FAIL'}
    print(json.dumps(out, indent=1, ensure_ascii=False, default=str))
    return 0 if out['status'].startswith('PASS') else 1


if __name__ == '__main__':
    raise SystemExit(main())
