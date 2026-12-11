"""CL v0.83.3 D-l (prompt §1(b) / §2; approval note 21:33 item 3): the v0.83.2 history check of run_c2_v4_1.
  * the real cl83_2_c2_tools/evidence (read only; its tree hashed before and after every case) -> allowed, in all
    three modes, judged with the OLD stdin SHA 8c8a0d22..., by deploy_attempt_problems byte-identical to v0.83.2;
  * on temporary COPIES of that evidence: each of the 6 attempt_01 files changed, each missing, an extra file,
    attempt_01 missing, deploy/attempt_02, launch/ (empty and with an attempt), preflight/, an attempt under another
    or a local-test directory, an unregistered entry -> refused in every mode before any SSH, nothing written;
  * the bound v0.83.2 runner changed -> refused; the own judge differing -> the v0.83.2 judge is loaded instead;
  * the old record cannot be verified with the new stdin SHA (and is not: the check uses the old one);
  * v0.83.3's own launch attempt dir -> launch refused (one-shot over both versions); first deploy -> 总第 2 次.
SSH is a fake.  夹具测试 only."""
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

REAL = R.PRIOR_EV
MODES = ('deploy', 'preflight', 'launch')
OUT_REFUSED = (3, (json.dumps({'kind': 'nvidia_smi'}) + '\n' + json.dumps({'kind': 'pre_deploy_verdict', 'all_pass': False, 'stop_reasons': ['x']})
                   + '\n' + json.dumps({'kind': 'done', 'deployed': False, 'launched': False}) + '\n').encode())


def tree(root):
    return {p.relative_to(root).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest() if p.is_file() else 'dir'
            for p in sorted(root.rglob('*'))}


REAL_BEFORE = tree(REAL)


class FakeSSH:
    def __init__(self):
        self.calls = 0

    def __call__(self, cmd, input=None, capture_output=True, timeout=None):
        self.calls += 1
        return subprocess.CompletedProcess(cmd, *OUT_REFUSED, b'')


def call(mode, prior_ev=None, ev_root=None, line=None):
    ssh = FakeSSH()
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            R.run_mode(['run_c2_v4_1.py', mode, line or R.approval_line(mode, 1)], ssh=ssh, ev_root=ev_root, prior_ev=prior_ev)
        return True, ssh.calls, None
    except SystemExit as exc:
        return False, ssh.calls, str(exc)


RESULTS, DETAILS = {}, {}


def case(name, fn):
    tmp = Path(tempfile.mkdtemp(prefix='cl833_xv_'))
    try:
        DETAILS[name] = fn(tmp)
        assert tree(REAL) == REAL_BEFORE, 'the real v0.83.2 evidence changed'
        RESULTS[name] = 'PASS'
    except Exception as exc:
        RESULTS[name] = 'FAIL: %r %s' % (exc, traceback.format_exc()[-900:])
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def copy_prior(tmp):
    dst = tmp / 'prior_evidence'
    shutil.copytree(REAL, dst)
    assert tree(dst) == REAL_BEFORE
    return dst


def refused_everywhere(tmp, mutate, text):
    """mutate a copy of the v0.83.2 evidence; every mode must refuse before SSH, writing nothing."""
    prior = copy_prior(tmp)
    mutate(prior)
    problems, _ = R.prior_version_problems(prior)
    assert problems and any(text in p for p in problems), problems
    out = {'problems': problems}
    ev = tmp / 'ev'
    for mode in MODES:
        ran, calls, msg = call(mode, prior_ev=prior, ev_root=ev)
        assert not ran and calls == 0 and 'refused (v0.83.2 history)' in msg, (mode, msg)
        out[mode] = msg[:300]
    assert not ev.exists(), 'evidence written although refused'
    return out


def test_real_v0832_evidence_allowed_in_every_mode(tmp):
    problems, info = R.prior_version_problems()
    assert problems == [] and info['stdin_sha256'] == R.PRIOR_STDIN_SHA and info['judge'].startswith('own (byte-identical')
    out = {'problems': problems, 'info': info}
    for mode in MODES:
        ran, calls, msg = call(mode, ev_root=tmp / mode)
        assert ran and calls == 1, (mode, msg)
        pay = json.loads((tmp / mode / mode / 'attempt_01' / 'PAYLOAD.json').read_text(encoding='utf-8'))
        assert pay['prior_version_check']['problems'] == [] and pay['tool_version'] == 'cl-v0.83.3'
        out[mode] = {k: pay.get(k) for k in ('attempt', 'approval_line', 'deploy_attempt_over_versions', 'launch_attempt_over_versions', 'over_versions_note')}
    assert out['deploy']['over_versions_note'] == '总第 2 次 deploy 尝试；前次为 v0.83.2 attempt_01，部署前拒绝'
    assert out['deploy']['deploy_attempt_over_versions'] == 2 and out['launch']['launch_attempt_over_versions'] == 1
    return out


def test_copy_of_real_evidence_allowed(tmp):
    problems, _ = R.prior_version_problems(copy_prior(tmp))
    assert problems == []
    return problems


def make_changed(name):
    def mutate(prior):
        p = prior / 'deploy/attempt_01' / name
        p.write_bytes(p.read_bytes() + b' ')
    return mutate


def make_missing(name):
    return lambda prior: (prior / 'deploy/attempt_01' / name).unlink()


def test_old_record_not_verifiable_with_new_stdin_sha(tmp):
    new = R.sha(R.script_for(R.build_payload('deploy')))
    got_new = R.deploy_attempt_problems(REAL / 'deploy/attempt_01', new)
    got_old = R.deploy_attempt_problems(REAL / 'deploy/attempt_01', R.PRIOR_STDIN_SHA)
    assert new != R.PRIOR_STDIN_SHA and got_old == [] and got_new == ['stdin SHA differs from this run (other tool or payload)'], (got_new, got_old)
    return {'new_deploy_stdin_sha256': new, 'with_new_sha': got_new, 'with_old_sha': got_old}


def test_judge_identical_to_v0832_ast(tmp):
    old = R.top_segments(R.PRIOR_RUNNER[0].read_text(encoding='utf-8'), R.PRIOR_SAME)
    new = R.top_segments((TOOLS / 'run_c2_v4_1.py').read_text(encoding='utf-8'), R.PRIOR_SAME)
    assert all(old.values()) and old == new
    return {k: hashlib.sha256(v.encode()).hexdigest() for k, v in old.items()}


def test_own_judge_differs_then_v0832_judge_loaded(tmp):
    src = (TOOLS / 'run_c2_v4_1.py').read_text(encoding='utf-8').replace("problems.append('no pre_deploy_verdict with all_pass false')",
                                                                          "problems.append('no pre_deploy_verdict with all_pass false (edited)')")
    judge, how = R.prior_judge(own=src)
    assert how.startswith('loaded from v0.83.2') and judge is not R.deploy_attempt_problems
    assert judge(REAL / 'deploy/attempt_01', R.PRIOR_STDIN_SHA) == []
    assert judge(REAL / 'deploy/attempt_01', '0' * 64) == ['stdin SHA differs from this run (other tool or payload)']
    return how


def test_bound_v0832_runner_changed_refused(tmp):
    fake = tmp / 'run_c2_v4_1.py'
    fake.write_bytes(R.PRIOR_RUNNER[0].read_bytes() + b'\n')
    problems, info = R.prior_version_problems(prior_runner=(fake, R.PRIOR_RUNNER[1]))
    assert problems and 'SHA mismatch' in problems[0] and info['judge'] is None, problems
    return problems


def test_own_launch_attempt_refuses_launch(tmp):
    (tmp / 'launch/attempt_01').mkdir(parents=True)
    ran, calls, msg = call('launch', ev_root=tmp)
    assert not ran and calls == 0 and 'launch is one-shot' in msg, msg
    return msg


def test_retry_line_of_v0832_not_usable(tmp):
    ran, calls, msg = call('deploy', ev_root=tmp, line='批准 CL v0.83.2 阶段 B：deploy 第 2 次')
    assert not ran and calls == 0 and "needs the approval line '批准 CL v0.83.3 阶段 B：deploy'" in msg, msg
    return msg


def main():
    for name in sorted(R.PRIOR_ATTEMPT):
        case('changed_%s_refused' % name, lambda tmp, n=name: refused_everywhere(tmp, make_changed(n), 'deploy/attempt_01/%s SHA' % n))
        case('missing_%s_refused' % name, lambda tmp, n=name: refused_everywhere(tmp, make_missing(n), 'not exactly the 6 registered files'))
    for name, mutate, text in (
            ('extra_file_in_attempt_01_refused', lambda p: (p / 'deploy/attempt_01/notes.txt').write_text('x'), 'not exactly the 6 registered files'),
            ('attempt_01_missing_refused', lambda p: shutil.rmtree(p / 'deploy/attempt_01'), 'deploy/attempt_01 missing'),
            ('deploy_dir_missing_refused', lambda p: shutil.rmtree(p / 'deploy'), 'deploy/attempt_01 missing'),
            ('evidence_dir_missing_refused', lambda p: shutil.rmtree(p), 'evidence dir missing'),
            ('deploy_attempt_02_empty_refused', lambda p: (p / 'deploy/attempt_02').mkdir(), 'not exactly [attempt_01]'),
            ('deploy_attempt_02_full_copy_refused', lambda p: shutil.copytree(p / 'deploy/attempt_01', p / 'deploy/attempt_02'), 'deploy/attempt_02'),
            ('deploy_extra_file_refused', lambda p: (p / 'deploy/README.txt').write_text('x'), 'not exactly [attempt_01]'),
            ('launch_dir_empty_refused', lambda p: (p / 'launch').mkdir(), 'launch is one-shot over both versions'),
            ('launch_attempt_01_refused', lambda p: (p / 'launch/attempt_01').mkdir(parents=True), 'launch is one-shot over both versions'),
            ('preflight_dir_refused', lambda p: (p / 'preflight/attempt_01').mkdir(parents=True), 'v0.83.2 preflight/ exists'),
            ('attempt_under_other_dir_refused', lambda p: (p / 'launch_v2/attempt_01').mkdir(parents=True), 'unregistered entries'),
            ('attempt_under_local_test_dir_refused', lambda p: (p / 'local/attempt_01').mkdir(), "other than deploy/attempt_01: ['local/attempt_01']"),
            ('unregistered_top_level_file_refused', lambda p: (p / 'notes.json').write_text('{}'), 'unregistered entries'),
            ('stdout_rewritten_as_deployed_refused', lambda p: (p / 'deploy/attempt_01/stdout.jsonl').write_bytes(
                (p / 'deploy/attempt_01/stdout.jsonl').read_bytes().replace(b'"deployed": false', b'"deployed": true')), 'stdout.jsonl SHA')):
        case(name, lambda tmp, m=mutate, t=text: refused_everywhere(tmp, m, t))
    for fn in [v for k, v in sorted(globals().items()) if k.startswith('test_')]:
        case(fn.__name__, fn)
    out = {'cases': RESULTS, 'details': DETAILS, 'runner_sha256': hashlib.sha256((TOOLS / 'run_c2_v4_1.py').read_bytes()).hexdigest(),
           'real_v0832_evidence_unchanged': tree(REAL) == REAL_BEFORE, 'real_v0832_evidence_entries': len(REAL_BEFORE),
           'status': 'PASS (夹具测试通过)' if all(v == 'PASS' for v in RESULTS.values()) and tree(REAL) == REAL_BEFORE else 'FAIL'}
    print(json.dumps(out, indent=1, ensure_ascii=False, default=str))
    return 0 if out['status'].startswith('PASS') else 1


if __name__ == '__main__':
    raise SystemExit(main())
