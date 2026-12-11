"""CL v0.83.4 (derived from tests_v0833/test_cross_version.py, kept unchanged): D-q (runner side) and D-r, D-s over the
three versions.  Prompt §1(a)(b)(c) / §2; approval note 23:26 items 1-3; reviewer notes (b)-(d).
  * the real cl83_2_c2_tools/evidence, cl83_3_c2_tools/evidence and cl81_c2_resume/SERIAL_CONFIG_C2_DRAFT.json (read
    only; hashed before and after every case) -> preflight and launch run (one fake SSH each), deploy is refused by
    D-s alone;
  * v0.83.2 history, unchanged from v0.83.3 (pre-deploy refusal, nothing written; old stdin 8c8a0d22..., judge
    deploy_attempt_problems byte-identical to v0.83.2): the v0.83.3 cases on COPIES -> refused in all three modes;
  * v0.83.3 history (deployed, only bound_files_present_and_equal failed; old stdin 6e750e27...): on COPIES, each of
    the 6 attempt_01 files changed or missing, an extra file, attempt_01 / deploy / evidence missing, deploy/attempt_02
    (empty, full copy), launch/ (empty, with an attempt), preflight/ (empty, with an attempt), an unregistered entry, an
    attempt under a local-test dir, the exit code / stop_reasons / bad rewritten -> refused in all three modes, no SSH,
    nothing written; the unregistered-entry messages say only 「历史已偏离登记状态」;
  * its judge deployed_attempt_problems on copies WITHOUT the SHA pins, one condition at a time (exit 3 / 4, a note,
    another stdin, truncated, unparseable, pre-deploy not passed, deploy not verified, deployed false, launched true,
    other stop_reasons, other bad, a launch event) -> each named; the two judges are not interchangeable (the retry
    gate refuses the v0.83.3 attempt, the v0.83.3 judge refuses the v0.83.2 one) and the v0.83.3 check does not call
    the retry gate (AST);
  * D-q, runner: the provenance file missing / with another SHA / under another name -> refused in all modes before
    SSH; config variants (other name / SHA, an extra key, moved, deleted, no c2) -> provenance_problems names them;
  * launch over three versions: a launch attempt dir in any version refuses launch; this version's own launch attempt
    leaves preflight allowed.
SSH is a fake.  夹具测试 only."""
import ast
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

REAL2, REAL3, PROVF = R.PRIOR_EV, R.V833_EV, R.PROVENANCE_FILE[0]
MODES = ('deploy', 'preflight', 'launch')
OUT_OK = (3, (json.dumps({'kind': 'nvidia_smi'}) + '\n' + json.dumps({'kind': 'preflight_verdict', 'all_pass': False, 'stop_reasons': ['x']})
              + '\n' + json.dumps({'kind': 'done', 'launched': False}) + '\n').encode())


def tree(root):
    root = Path(root)
    if root.is_file():
        return {root.name: hashlib.sha256(root.read_bytes()).hexdigest()}
    return {p.relative_to(root).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest() if p.is_file() else 'dir'
            for p in sorted(root.rglob('*'))}


BEFORE = {str(p): tree(p) for p in (REAL2, REAL3, PROVF)}


class FakeSSH:
    def __init__(self):
        self.calls = 0

    def __call__(self, cmd, input=None, capture_output=True, timeout=None):
        self.calls += 1
        return subprocess.CompletedProcess(cmd, *OUT_OK, b'')


def line_for(mode):
    return '批准 CL v0.83.3 阶段 B：deploy' if mode == 'deploy' else R.approval_line(mode, 1)


def call(mode, ev_root, prior_ev=None, v833_ev=None, prov_file=None, line=None):
    ssh = FakeSSH()
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            R.run_mode(['run_c2_v4_1.py', mode, line or line_for(mode)], ssh=ssh, ev_root=ev_root, prior_ev=prior_ev, v833_ev=v833_ev,
                       prov_file=prov_file)
        return True, ssh.calls, None
    except SystemExit as exc:
        return False, ssh.calls, str(exc)


RESULTS, DETAILS = {}, {}


def case(name, fn):
    tmp = Path(tempfile.mkdtemp(prefix='cl834_xv_'))
    try:
        DETAILS[name] = fn(tmp)
        assert {str(p): tree(p) for p in (REAL2, REAL3, PROVF)} == BEFORE, 'real evidence or provenance file changed'
        RESULTS[name] = 'PASS'
    except Exception as exc:
        RESULTS[name] = 'FAIL: %r %s' % (exc, traceback.format_exc()[-900:])
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def copy_of(real, tmp, name):
    dst = tmp / name
    shutil.copytree(real, dst)
    assert tree(dst) == BEFORE[str(real)]
    return dst


def refused_everywhere(tmp, version, mutate, text):
    """mutate a copy of the v0.83.2 or v0.83.3 evidence; every mode must refuse before SSH, writing nothing."""
    real, fn, label = (REAL2, R.prior_version_problems, 'v0.83.2 history') if version == 2 else (REAL3, R.v0833_history_problems, 'v0.83.3 history')
    ev = copy_of(real, tmp, 'v%d_evidence' % version)
    mutate(ev)
    problems, _ = fn(ev)
    assert problems and any(text in p for p in problems), problems
    out = {'problems': problems}
    root = tmp / 'ev'
    for mode in MODES:
        kw = {'prior_ev': ev} if version == 2 else {'v833_ev': ev}
        ran, calls, msg = call(mode, root, **kw)
        assert not ran and calls == 0 and 'refused (%s)' % label in msg, (mode, msg)
        out[mode] = msg[:400]
    assert not root.exists(), 'evidence written although refused'
    return out


# ---------- the real files ----------
def test_real_histories_and_provenance_allowed(tmp):
    p2, i2 = R.prior_version_problems()
    p3, i3 = R.v0833_history_problems()
    pp, ip = R.provenance_problems()
    assert p2 == [] and p3 == [] and pp == [] and i2['stdin_sha256'] == R.PRIOR_STDIN_SHA and i3['stdin_sha256'] == R.V833_STDIN_SHA
    assert i2['judge'].startswith('own (byte-identical') and i3['judge'].startswith('deployed_attempt_problems')
    out = {'v0832': i2, 'v0833': i3, 'provenance': ip}
    for mode in ('preflight', 'launch'):
        ran, calls, msg = call(mode, tmp / mode)
        assert ran and calls == 1, (mode, msg)
        pay = json.loads((tmp / mode / mode / 'attempt_01' / 'PAYLOAD.json').read_text(encoding='utf-8'))
        assert pay['prior_version_check']['problems'] == pay['v0833_history_check']['problems'] == pay['provenance_check']['problems'] == []
        assert pay['tool_version'] == 'cl-v0.83.4' and pay['bound_count'] == 168
        out[mode] = {k: pay.get(k) for k in ('attempt', 'approval_line', 'launch_attempt_over_versions', 'over_versions_note', 'history_state')}
    ran, calls, msg = call('deploy', tmp / 'deploy')
    assert not ran and calls == 0 and msg.startswith('deploy refused (D-s):') and 'history' not in msg and 'provenance' not in msg, msg
    assert not (tmp / 'deploy').exists()
    out['deploy'] = msg
    return out


def test_copies_of_real_evidence_allowed(tmp):
    assert R.prior_version_problems(copy_of(REAL2, tmp, 'a'))[0] == [] and R.v0833_history_problems(copy_of(REAL3, tmp, 'b'))[0] == []
    return 'both copies allowed'


# ---------- v0.83.3 judge, one condition at a time (no SHA pins) ----------
def judge_on(tmp, edit):
    a = tmp / 'attempt_01'
    shutil.copytree(REAL3 / 'deploy/attempt_01', a)
    rows = [json.loads(l) for l in (a / 'stdout.jsonl').read_text(encoding='utf-8').splitlines()]
    files = {n: json.loads((a / n).read_text(encoding='utf-8')) for n in ('attempt.json', 'SSH_EXIT.json')}
    raw = edit(rows, files, a)
    (a / 'stdout.jsonl').write_bytes(raw if raw is not None else ''.join(json.dumps(r, sort_keys=True) + '\n' for r in rows).encode('utf-8'))
    for n, rec in files.items():
        (a / n).write_text(json.dumps(rec, indent=1, ensure_ascii=False), encoding='utf-8')
    return R.deployed_attempt_problems(a, R.V833_STDIN_SHA)


def row(rows, kind):
    return next(r for r in rows if r['kind'] == kind)


def test_v0833_judge_each_condition(tmp):
    def setall(key, value):
        return lambda rows, files, a: [f.update({key: value}) for f in files.values()] and None
    cases = {
        'unchanged_reserialized': (lambda rows, files, a: None, None),
        'exit_3': (setall('exit_code', 3), 'remote exit code 3, not 5'),
        'exit_4_attempt_json_only': (lambda rows, files, a: files['attempt.json'].update(exit_code=4), 'attempt.json: remote exit code 4, not 5'),
        'exit_none_local_timeout': (lambda rows, files, a: [f.update(exit_code=None, note='local timeout') for f in files.values()] and None, "note 'local timeout'"),
        'other_stdin_recorded': (lambda rows, files, a: (a / 'stdin.sha256').write_text('0' * 64 + '\n', encoding='utf-8') and None,
                                 'stdin.sha256 is not the old stdin SHA'),
        'attempt_2_recorded': (setall('attempt', 2), 'not deploy 1'),
        'truncated_no_done': (lambda rows, files, a: rows.pop() and None, 'stdout incomplete'),
        'unparseable_line': (lambda rows, files, a: ''.join(json.dumps(r, sort_keys=True) + '\n' for r in rows[:3]).encode() + b'Traceback\n'
                             + ''.join(json.dumps(r, sort_keys=True) + '\n' for r in rows[3:]).encode(), 'stdout not completely parseable'),
        'pre_deploy_not_passed': (lambda rows, files, a: row(rows, 'pre_deploy_verdict').update(all_pass=False), 'no pre_deploy_verdict with all_pass true'),
        'deploy_not_verified': (lambda rows, files, a: row(rows, 'deploy_verified').update(ok=False), 'no deploy_verified with ok true'),
        'done_deployed_false': (lambda rows, files, a: rows[-1].update(deployed=False), 'done says deployed=False'),
        'done_launched_true': (lambda rows, files, a: rows[-1].update(launched=True), 'launched=True'),
        'stop_reasons_two': (lambda rows, files, a: row(rows, 'preflight_verdict').update(stop_reasons=R.V833_STOP + ['four_gates_A_driver']),
                             'preflight_verdict stop_reasons'),
        'stop_reasons_other': (lambda rows, files, a: row(rows, 'preflight_verdict').update(stop_reasons=['config_sha']), 'preflight_verdict stop_reasons'),
        'bad_other_file': (lambda rows, files, a: row(rows, 'preflight_verdict')['checks']['bound_files_present_and_equal'].update(bad=['/x/y.json']),
                           "bad ['/x/y.json']"),
        'bad_two_files': (lambda rows, files, a: row(rows, 'preflight_verdict')['checks']['bound_files_present_and_equal'].update(
            bad=R.V833_BAD + ['/x/y.json']), 'bound_files_present_and_equal bad'),
        'launch_command_event': (lambda rows, files, a: rows.insert(-1, {'kind': 'launch_command'}) and None, "launch events present: ['launch_command']"),
        'driver_started_event': (lambda rows, files, a: rows.insert(-1, {'kind': 'driver_started'}) and None, "launch events present: ['driver_started']"),
        'deploy_failed_event_added': (lambda rows, files, a: rows.insert(6, {'kind': 'deploy_failed'}) and None, 'event chain differs'),
    }
    out = {}
    for name, (edit, text) in cases.items():
        sub = tmp / name
        sub.mkdir()
        got = judge_on(sub, edit)
        if text is None:
            assert got == [], (name, got)
        else:
            assert got and any(text in p for p in got), (name, got)
        out[name] = got
    return out


def test_v0833_record_not_verifiable_with_new_stdin(tmp):
    new = {m: R.sha(R.script_for(R.build_payload(m))) for m in ('preflight', 'launch')}
    a = REAL3 / 'deploy/attempt_01'
    old = R.deployed_attempt_problems(a, R.V833_STDIN_SHA)
    with_new = {m: R.deployed_attempt_problems(a, s) for m, s in new.items()}
    assert old == [] and all(any('stdin.sha256 is not the old stdin SHA' in p for p in v) for v in with_new.values())
    assert R.V833_STDIN_SHA not in new.values() and R.PRIOR_STDIN_SHA not in new.values()
    return {'new_stdin': new, 'with_old': old, 'with_new': with_new}


def test_two_judges_not_interchangeable(tmp):
    retry_gate_on_v0833 = R.deploy_attempt_problems(REAL3 / 'deploy/attempt_01', R.V833_STDIN_SHA)
    v0833_judge_on_v0832 = R.deployed_attempt_problems(REAL2 / 'deploy/attempt_01', R.PRIOR_STDIN_SHA)
    assert any('remote exit code 5, not 3' in p for p in retry_gate_on_v0833) and any('write-branch events present' in p for p in retry_gate_on_v0833)
    assert any('remote exit code 3, not 5' in p for p in v0833_judge_on_v0832)
    src = (TOOLS / 'run_c2_v4_1.py').read_text(encoding='utf-8')
    called = {}
    for n in ast.parse(src).body:
        if isinstance(n, ast.FunctionDef) and n.name in ('v0833_history_problems', 'deployed_attempt_problems'):
            called[n.name] = sorted({x.id for x in ast.walk(n) if isinstance(x, ast.Name)} & {'deploy_attempt_problems', 'gate', 'prior_judge'})
    assert called == {'v0833_history_problems': [], 'deployed_attempt_problems': []}, called
    return {'retry_gate_on_v0833_attempt': retry_gate_on_v0833, 'v0833_judge_on_v0832_attempt': v0833_judge_on_v0832,
            'retry_gate_names_used_by_v0833_check': called}


# ---------- v0.83.2 judge identity (unchanged from v0.83.3) ----------
def test_v0832_judge_identical_to_v0832_ast(tmp):
    old = R.top_segments(R.PRIOR_RUNNER[0].read_text(encoding='utf-8'), R.PRIOR_SAME)
    new = R.top_segments((TOOLS / 'run_c2_v4_1.py').read_text(encoding='utf-8'), R.PRIOR_SAME)
    assert all(old.values()) and old == new
    return {k: hashlib.sha256(v.encode()).hexdigest() for k, v in old.items()}


def test_own_judge_differs_then_v0832_judge_loaded(tmp):
    src = (TOOLS / 'run_c2_v4_1.py').read_text(encoding='utf-8').replace("problems.append('no pre_deploy_verdict with all_pass false')",
                                                                          "problems.append('no pre_deploy_verdict with all_pass false (edited)')")
    judge, how = R.prior_judge(own=src)
    assert how.startswith('loaded from v0.83.2') and judge is not R.deploy_attempt_problems
    assert judge(REAL2 / 'deploy/attempt_01', R.PRIOR_STDIN_SHA) == []
    return how


def test_bound_v0832_runner_changed_refused(tmp):
    fake = tmp / 'run_c2_v4_1.py'
    fake.write_bytes(R.PRIOR_RUNNER[0].read_bytes() + b'\n')
    problems, info = R.prior_version_problems(prior_runner=(fake, R.PRIOR_RUNNER[1]))
    assert problems and 'SHA mismatch' in problems[0] and info['judge'] is None, problems
    return problems


# ---------- launch over three versions; preflight after this version's launch ----------
def test_launch_dir_in_any_version_refuses_launch(tmp):
    out = {}
    v2 = copy_of(REAL2, tmp, 'v2')
    (v2 / 'launch/attempt_01').mkdir(parents=True)
    out['v0832'] = call('launch', tmp / 'e2', prior_ev=v2)
    v3 = copy_of(REAL3, tmp, 'v3')
    (v3 / 'launch/attempt_01').mkdir(parents=True)
    out['v0833'] = call('launch', tmp / 'e3', v833_ev=v3)
    (tmp / 'e4/launch/attempt_01').mkdir(parents=True)
    out['v0834'] = call('launch', tmp / 'e4')
    assert all(not ran and calls == 0 for ran, calls, _ in out.values())
    assert 'launch is one-shot over both versions' in out['v0832'][2] and 'launch is one-shot over the three versions' in out['v0833'][2]
    assert 'launch is one-shot' in out['v0834'][2]
    return {k: v[2][:300] for k, v in out.items()}


def test_own_launch_attempt_leaves_preflight_allowed(tmp):
    (tmp / 'launch/attempt_01').mkdir(parents=True)
    ran, calls, msg = call('preflight', tmp)
    assert ran and calls == 1 and (tmp / 'preflight/attempt_01').is_dir(), msg
    ran2, calls2, msg2 = call('launch', tmp)
    assert not ran2 and calls2 == 0 and 'launch is one-shot' in msg2
    return {'preflight': 'ran', 'launch': msg2}


def test_old_lines_refused(tmp):
    out = {}
    for mode, line in (('deploy', '批准 CL v0.83.3 阶段 B：deploy 第 2 次'), ('preflight', '批准 CL v0.83.3 只读预检：preflight'),
                       ('launch', '批准 CL v0.83.3 阶段 C：launch'), ('launch', '批准 CL v0.83.2 阶段 C：launch')):
        ran, calls, msg = call(mode, tmp / 'ev', line=line)
        assert not ran and calls == 0, msg
        assert ('refused (D-s)' in msg) if mode == 'deploy' else ('needs the approval line' in msg), msg
        out[line] = msg
    return out


# ---------- D-q, runner ----------
def test_provenance_file_missing_or_changed_refused(tmp):
    out = {}
    exact = tmp / 'exact' / PROVF.name
    exact.parent.mkdir()
    exact.write_bytes(PROVF.read_bytes())
    ran, calls, msg = call('preflight', tmp / 'ok', prov_file=(exact, R.PROVENANCE_FILE[1]))
    assert ran and calls == 1, msg  # control: an exact copy is accepted
    changed = tmp / 'changed' / PROVF.name
    changed.parent.mkdir()
    changed.write_bytes(PROVF.read_bytes() + b' ')
    renamed = tmp / 'renamed' / 'SERIAL_CONFIG_C2_DRAFT_copy.json'
    renamed.parent.mkdir()
    renamed.write_bytes(PROVF.read_bytes())
    for name, pf, text in (('missing', (tmp / 'none' / PROVF.name, R.PROVENANCE_FILE[1]), 'provenance file missing'),
                           ('sha_differs', (changed, R.PROVENANCE_FILE[1]), 'provenance file SHA'),
                           ('other_name', (renamed, R.PROVENANCE_FILE[1]), 'config c2.derived_from is')):
        problems, _ = R.provenance_problems(prov_file=pf)
        assert any(text in p for p in problems), (name, problems)
        for mode in MODES:
            ran, calls, msg = call(mode, tmp / ('ev_' + name), prov_file=pf)
            assert not ran and calls == 0 and 'refused (provenance)' in msg, (name, mode, msg)
        assert not (tmp / ('ev_' + name)).exists()
        out[name] = problems
    return out


def test_provenance_config_variants(tmp):
    cfg = json.loads(R.bound('config'))
    prov = dict(cfg['c2']['derived_from'])

    def variant(edit):
        c = json.loads(json.dumps(cfg))
        edit(c)
        return c
    cases = {
        'other_name': (lambda c: c['c2']['derived_from'].update(path='SERIAL_CONFIG_C2_DRAFT_v2.json'), 'config c2.derived_from is'),
        'other_sha': (lambda c: c['c2']['derived_from'].update(sha256='2' * 64), 'config c2.derived_from is'),
        'extra_key': (lambda c: c['c2']['derived_from'].update(note='x'), 'config c2.derived_from is'),
        'moved': (lambda c: (c.update(derived_from=prov), c['c2'].pop('derived_from')), 'config c2.derived_from is None'),
        'deleted': (lambda c: c['c2'].pop('derived_from'), 'config c2.derived_from is None'),
        'no_c2': (lambda c: c.pop('c2'), 'config c2.derived_from is None'),
    }
    out = {}
    for name, (edit, text) in cases.items():
        problems, info = R.provenance_problems(cfg=variant(edit))
        assert any(text in p for p in problems) and any('remote provenance_split' in p for p in problems), (name, problems)
        out[name] = problems
    extra, _ = R.provenance_problems(cfg=variant(lambda c: c['c2'].update(extra={'path': 'other.json', 'sha256': '1' * 64})))
    assert extra == []  # the runner checks the provenance record; the extra relative binding fails the remote criterion (test_decide)
    out['extra_relative_pair_elsewhere_runner'] = 'no runner problem; criterion fails remotely (test_decide_c2_v4_1.test_dq_variants)'
    return out


def main():
    for name in sorted(R.PRIOR_ATTEMPT):  # v0.83.2: the v0.83.3 cases, unchanged
        case('v0832_changed_%s_refused' % name, lambda tmp, n=name: refused_everywhere(tmp, 2, lambda p: (p / 'deploy/attempt_01' / n).write_bytes(
            (p / 'deploy/attempt_01' / n).read_bytes() + b' '), 'deploy/attempt_01/%s SHA' % n))
        case('v0832_missing_%s_refused' % name, lambda tmp, n=name: refused_everywhere(tmp, 2, lambda p: (p / 'deploy/attempt_01' / n).unlink(),
                                                                                        'not exactly the 6 registered files'))
    for name, mutate, text in (
            ('extra_file_in_attempt_01_refused', lambda p: (p / 'deploy/attempt_01/notes.txt').write_text('x'), 'not exactly the 6 registered files'),
            ('attempt_01_missing_refused', lambda p: shutil.rmtree(p / 'deploy/attempt_01'), 'deploy/attempt_01 missing'),
            ('deploy_dir_missing_refused', lambda p: shutil.rmtree(p / 'deploy'), 'deploy/attempt_01 missing'),
            ('evidence_dir_missing_refused', lambda p: shutil.rmtree(p), 'evidence dir missing'),
            ('deploy_attempt_02_empty_refused', lambda p: (p / 'deploy/attempt_02').mkdir(), 'not exactly [attempt_01]'),
            ('deploy_attempt_02_full_copy_refused', lambda p: shutil.copytree(p / 'deploy/attempt_01', p / 'deploy/attempt_02'), 'deploy/attempt_02'),
            ('launch_dir_empty_refused', lambda p: (p / 'launch').mkdir(), 'launch'),
            ('launch_attempt_01_refused', lambda p: (p / 'launch/attempt_01').mkdir(parents=True), 'launch'),
            ('preflight_dir_refused', lambda p: (p / 'preflight/attempt_01').mkdir(parents=True), 'preflight/ exists'),
            ('attempt_under_local_test_dir_refused', lambda p: (p / 'local/attempt_01').mkdir(), "other than deploy/attempt_01: ['local/attempt_01']"),
            ('unregistered_top_level_file_refused', lambda p: (p / 'notes.json').write_text('{}'), 'unregistered entries')):
        case('v0832_' + name, lambda tmp, m=mutate, t=text: refused_everywhere(tmp, 2, m, t))
    for name in sorted(R.V833_ATTEMPT):  # v0.83.3
        case('v0833_changed_%s_refused' % name, lambda tmp, n=name: refused_everywhere(tmp, 3, lambda p: (p / 'deploy/attempt_01' / n).write_bytes(
            (p / 'deploy/attempt_01' / n).read_bytes() + b' '), 'deploy/attempt_01/%s SHA' % n))
        case('v0833_missing_%s_refused' % name, lambda tmp, n=name: refused_everywhere(tmp, 3, lambda p: (p / 'deploy/attempt_01' / n).unlink(),
                                                                                        '历史已偏离登记状态: v0.83.3 deploy/attempt_01 holds'))

    def rewrite(old, new):
        def mutate(p):
            f = p / 'deploy/attempt_01' / ('attempt.json' if old.startswith(b'"exit_code"') else 'stdout.jsonl')
            raw = f.read_bytes()
            assert raw.count(old) == 1, (old, raw.count(old))
            f.write_bytes(raw.replace(old, new))
        return mutate
    for name, mutate, text in (
            ('extra_file_in_attempt_01_refused', lambda p: (p / 'deploy/attempt_01/notes.txt').write_text('x'), '历史已偏离登记状态'),
            ('attempt_01_missing_refused', lambda p: shutil.rmtree(p / 'deploy/attempt_01'), '历史已偏离登记状态: v0.83.3 deploy/attempt_01 missing'),
            ('deploy_dir_missing_refused', lambda p: shutil.rmtree(p / 'deploy'), 'deploy/attempt_01 missing'),
            ('evidence_dir_missing_refused', lambda p: shutil.rmtree(p), 'evidence dir missing'),
            ('deploy_attempt_02_empty_refused', lambda p: (p / 'deploy/attempt_02').mkdir(), 'not exactly [attempt_01]'),
            ('deploy_attempt_02_full_copy_refused', lambda p: shutil.copytree(p / 'deploy/attempt_01', p / 'deploy/attempt_02'), 'deploy/attempt_02'),
            ('deploy_extra_file_refused', lambda p: (p / 'deploy/README.txt').write_text('x'), 'not exactly [attempt_01]'),
            ('launch_dir_empty_refused', lambda p: (p / 'launch').mkdir(), '历史已偏离登记状态: v0.83.3 launch/ exists'),
            ('launch_attempt_01_refused', lambda p: (p / 'launch/attempt_01').mkdir(parents=True), 'launch is one-shot over the three versions'),
            ('preflight_dir_empty_refused', lambda p: (p / 'preflight').mkdir(), '历史已偏离登记状态: v0.83.3 preflight/ exists'),
            ('preflight_attempt_01_refused', lambda p: (p / 'preflight/attempt_01').mkdir(parents=True), 'preflight/attempt_01'),
            ('unregistered_dir_refused', lambda p: (p / 'regression_v0834').mkdir(), "历史已偏离登记状态: v0.83.3 evidence has unregistered entries: ['regression_v0834']"),
            ('unregistered_top_level_file_refused', lambda p: (p / 'notes.json').write_text('{}'), '历史已偏离登记状态: v0.83.3 evidence has unregistered entries'),
            ('attempt_under_local_test_dir_refused', lambda p: (p / 'wsl/attempt_01').mkdir(), "other than deploy/attempt_01: ['wsl/attempt_01']"),
            ('exit_code_rewritten_3_refused', rewrite(b'"exit_code": 5', b'"exit_code": 3'), 'attempt.json: remote exit code 3, not 5'),
            ('stop_reasons_rewritten_refused', rewrite(b'"stop_reasons": ["bound_files_present_and_equal"]',
                                                       b'"stop_reasons": ["bound_files_present_and_equal", "config_sha"]'), 'preflight_verdict stop_reasons'),
            ('bad_rewritten_refused', rewrite(b'"bad": ["SERIAL_CONFIG_C2_DRAFT.json"]', b'"bad": ["SERIAL_CONFIG_C2_DRAFT_v2.json"]'),
             "bad ['SERIAL_CONFIG_C2_DRAFT_v2.json']")):
        case('v0833_' + name, lambda tmp, m=mutate, t=text: refused_everywhere(tmp, 3, m, t))
    for fn in [v for k, v in sorted(globals().items()) if k.startswith('test_')]:
        case(fn.__name__, fn)
    now = {str(p): tree(p) for p in (REAL2, REAL3, PROVF)}
    out = {'cases': RESULTS, 'details': DETAILS, 'runner_sha256': hashlib.sha256((TOOLS / 'run_c2_v4_1.py').read_bytes()).hexdigest(),
           'real_unchanged': now == BEFORE, 'real_entries': {k: len(v) for k, v in BEFORE.items()},
           'status': 'PASS (夹具测试通过)' if all(v == 'PASS' for v in RESULTS.values()) and now == BEFORE else 'FAIL'}
    print(json.dumps(out, indent=1, ensure_ascii=False, default=str))
    return 0 if out['status'].startswith('PASS') else 1


if __name__ == '__main__':
    raise SystemExit(main())
