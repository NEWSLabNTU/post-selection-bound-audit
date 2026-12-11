"""CL v0.98 D0 revision: do the tests bite?  Each mutation weakens one defence in a temporary copy; the named group must then report a failed check, with an unchanged copy clean first.
Run on Linux (WSL) inside the private tmpfs:  tests/wsl_private_tmpfs.sh python3 -B -I tests/mutation_check_d0r2.py <out-json> [group ...]"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

REAL = Path(__file__).resolve().parent.parent
BASE = REAL.parent / 'd0'
FILES = ('remote_d0r2_execute.py', 'd0r2_common.py', 'run_d0r2_execute.py', 'D0_EXECUTE_BINDING_v2.json')
EX, CO, RE, _B = FILES
M = (
    # the binding
    ('a missing field accepted', CO, "    if missing:\n        raise BindingRefused('%s: fields missing: %s' % (label, missing))\n", "", 'pre'),
    ('failed criteria accepted', CO, "    if bad:\n        raise BindingRefused('criteria do not hold: %s' % sorted(bad))\n", "", 'pre'),
    ('any unknown accepted', CO, "    if set(unknown) - {GAP_CRITERION} - {k for k in unknown if k.startswith(('snapshot_', 'stage_not_yet', 'database_under'))}:\n", "    if False:\n", 'pre'),
    ('a gap not accepted is taken', CO, "    if GAP_CRITERION in unknown and (not gap or gap.get('accepted') is not True):\n", "    if False:\n", 'pre'),
    ('config content not required', CO, "    if config_bytes is None or C.sha(config_bytes) != config_row.get('sha256'):\n", "    if False:\n", 'pre'),
    ('the identity leaves out the legacy rows', CO, "'budgets': budgets, 'legacy_committed': legacy})", "'budgets': budgets, 'legacy_committed': []})", 'pre'),
    ('a v1 binding taken', CO, "    if binding.get('schema') != SCHEMA:\n", "    if False:\n", 'pure'),
    ('the earlier sshd is not refused', CO, "    payload['stale_identities'] = [OLD.G2_ACCEPTED_IDENTITY] + list(binding['stale_own_session_identities'])\n", "    payload['stale_identities'] = [OLD.G2_ACCEPTED_IDENTITY]\n", 'pure'),
    ('the snapshot used for the identity', CO, "    old_identity = identity_of(json.loads(config_bytes.decode('utf-8')))\n", "    old_identity = C.one(rows, 'snapshot', 'summary')['config_json']\n", 'pre'),
    # step 2 before the interrupt
    ('identity not re-read', EX, "    if state != 'running':\n        raise Stop('the bound daemon identity is not running: %s' % state)\n", "", 'before'),
    ('start ticks not compared', EX, "    if state == 'gone' or row['start_ticks'] != DAEMON['start_ticks']:\n", "    if state == 'gone':\n", 'before'),
    ('code not re-read', EX, "        if meta['sha256'] != want:\n            raise Stop('code file %s differs from the first step' % name)\n", "", 'before'),
    ('code listing not compared', EX, "    if hit or names != sorted(B['code_files']):\n", "    if False:\n", 'before'),
    ('config not re-read', EX, "    if meta['sha256'] != B['config_sha256']:\n", "    if False:\n", 'before'),
    ('status not compared', EX, "    if wrong:\n        raise Stop('status differs from the first step: %s' % wrong)\n", "", 'before'),
    ('status missing fields not judged', EX, "    if missing:\n        raise Stop('status incomplete: %s' % missing)\n", "", 'before'),
    ('the last reading dropped', EX, "        recheck_before_stop(ctx, last=True)\n", "", 'before'),
    ('socket not compared', EX, "    if {k: sock.get(k) for k in B['socket']} != B['socket']:\n", "    if False:\n", 'before'),
    ('cgroup and open database not compared', EX, "        if row is None or row.get('start_ticks') != DAEMON['start_ticks'] or row.get('cgroup') != DAEMON['cgroup'] or PAYLOAD['ledger_path'] not in (row.get('fd_targets') or []):\n", "        if False:\n", 'before'),
    ('masks not read again', EX, "    if masks['interrupt_ignored'] or masks['interrupt_blocked'] or not masks['interrupt_caught']:\n", "    if False:\n", 'before'),
    ('boot not compared', EX, "    if boot != B['boot_id']:\n", "    if False:\n", 'before'),
    ('new paths not checked', EX, "            if row.get('state') != ABSENT:\n                raise Stop('new path is not confirmed absent: %s' % path)\n", "", 'before'),
    ('dry load not judged', EX, "        if not equal:\n            raise Stop('the %s code and config do not load to the planned identity' % label)\n", "", 'before'),
    ('the old pair not loaded', EX, "(('old', PAYLOAD['code_dir'], PAYLOAD['config_path'], B['old_config_json']), ('new',", "(('new',", 'before'),
    ('scan not judged', EX, "    if not allowed:\n        raise Stop('%s: the process scan does not allow going on' % label)\n", "", 'before'),
    ('the rule covers the daemon', EX, "    return me.get('pid') != DAEMON['pid'] and not any(", "    return not any(", 'before'),
    ('the rule takes an earlier identity', EX, "    return me.get('pid') != DAEMON['pid'] and not any((me.get('pid'), me.get('start_ticks')) == (s.get('pid'), s.get('start_ticks')) for s in PAYLOAD['stale_identities'])\n", "    return me.get('pid') != DAEMON['pid']\n", 'before'),
    ('the rule takes a gap not accepted', EX, "    if gap is None or gap.get('accepted') is not True or not gap.get('identity'):\n", "    if gap is None or not gap.get('identity'):\n", 'before'),
    # after the stop
    ('the view not judged', EX, "    if summary['view'] != 'confirmed':\n        emit('after_stop', summary, problems=['view not confirmed'], baseline=False)\n", "    if False:\n        emit('after_stop', summary, problems=['view not confirmed'], baseline=False)\n", 'after'),
    ('the comparison skipped', EX, "    wrong = compare_with_fresh(snapshot, ctx['fresh_status'])\n", "    wrong = []\n", 'after'),
    ('tokens not compared', EX, "    if set(rows) != set(seen):\n", "    if False:\n", 'after'),
    ('reservation fields not compared', EX, "        if differs:\n            problems.append('reservation %s differs from the last status: %s' % (token, differs))\n", "", 'after'),
    ('stage sets not compared', EX, "    if set(budgets) != set(fresh['stages']):\n", "    if False:\n", 'after'),
    ('stage totals not compared', EX, "        if have != {k: usage[k] for k in have}:\n", "        if False:\n", 'after'),
    ('in-flight not compared', EX, "    if inflight != fresh['inflight_unwritten_bytes']:\n", "    if False:\n", 'after'),
    ('stored identity not compared', EX, "    if stored != B['old_config_json']:\n", "    if False:\n", 'after'),
    ('a database error ends unclear', EX, "KeyError, TypeError, RuntimeError, sqlite3.Error) as exc:\n", "KeyError, TypeError) as exc:\n", 'after'),
    ('side file after the migration ignored', EX, "    if summary['view'] != 'confirmed':\n        emit('read_back',", "    if False:\n        emit('read_back',", 'after'),
    # the interrupt and after
    ('a second interrupt', EX, "    os.kill(DAEMON['pid'], SIGINT_NUMBER)\n", "    os.kill(DAEMON['pid'], SIGINT_NUMBER)\n    time.sleep(0.2)\n    state, row = daemon_state()\n    if state == 'running':\n        os.kill(DAEMON['pid'], SIGINT_NUMBER)\n", 'exec'),
    ('falls back to terminate', EX, "            emit('interrupt_result', stopped=False, daemon_state=state, stat=row, socket=sock, note='no other signal, no socket removal: report and stop')\n", "            os.kill(DAEMON['pid'], 15)\n            emit('interrupt_result', stopped=False, daemon_state=state, stat=row, socket=sock, note='x')\n", 'exec'),
    ('socket residue ignored', EX, "        if state == 'gone' and sock.get('state') == ABSENT:\n", "        if state == 'gone':\n", 'exec'),
    ('socket removed', EX, "            raise Stop('the service did not stop inside the limit: daemon %s, socket %s' % (state, sock.get('state')))\n", "            os.remove(PAYLOAD['socket_path'])\n            raise Stop('x socket')\n", 'exec'),
    ('goes on after the limit', EX, "            raise Stop('the service did not stop inside the limit: daemon %s, socket %s' % (state, sock.get('state')))\n", "            return\n", 'exec'),
    ('no backup', EX, "    file_sha, size = copy_exclusive(db, backup)\n", "    file_sha, size = 'x', 0\n    return\n", 'exec'),
    ('migration failure goes on', EX, "        raise Stop('migration refused: %r' % (exc,))\n", "        return\n", 'exec'),
    ('read-back not judged', EX, "    if problems:\n        step('restore')\n", "    if False:\n        step('restore')\n", 'exec'),
    ('restart after a failed restore', EX, "        raise Stop('the migration read back wrong; restored from the backup: %s' % problems)\n", "        return\n", 'exec'),
    ('restart tried twice', EX, "        raise Stop('the new daemon gave no status inside the limit (rc %r)' % (rc,))\n", "        subprocess.Popen(argv, stdin=subprocess.DEVNULL, cwd=DAEMON['cwd'], start_new_session=True, close_fds=True)\n        raise Stop('x')\n", 'exec'),
    # the restart check
    ('completed though the child exited', EX, "'child_not_exited': rc is None, ", "", 'exec'),
    ('completed though the pid is gone', EX, "'pid_present': state == 'present', ", "", 'exec'),
    ('completed though a zombie', EX, "'not_a_zombie': (row or {}).get('state') != 'Z', ", "", 'exec'),
    ('start ticks not compared after status', EX, "'start_ticks_same': first is not None and (row or {}).get('start_ticks') == first['start_ticks'], ", "", 'exec'),
    ('socket not checked after status', EX, "'socket_present': sock.get('kind') == 'socket'}", "}", 'exec'),
    ('no first identity needed', EX, "'start_identity_taken': first is not None,", "", 'skip'),
    ('the alive result not judged', EX, "    if not ok:\n        raise Stop('the new daemon did not stay after answering status: %s' % sorted(k for k, v in alive.items() if not v))\n", "", 'exec'),
    ('the identity read late, not kept', EX, "    ctx['new_daemon'] = dict(first)\n", "    ctx['new_daemon'] = {'pid': proc.pid, 'start_ticks': None}\n", 'exec'),
    # runner
    ('step 2 binding SHA not compared', RE, "        if C.sha(raw) != binding_sha:\n", "        if False:\n", 'pure'),
    ('step 2 script SHA not compared', RE, "        if script_sha != EXPECTED_SCRIPT_SHA:\n", "        if False:\n", 'pure'),
    ('the old approval line accepted', RE, "APPROVAL_LINE = '批准 CL v0.98：D0 修订版停服迁移重启'", "APPROVAL_LINE = '批准 CL v0.98：D0 停服迁移重启'", 'pure'),
)


def run_tests(copy, group, out):
    env = dict(os.environ, CL98_D0_UNDER_TEST=str(copy), PYTHONDONTWRITEBYTECODE='1')
    try:
        cp = subprocess.run([sys.executable, '-B', '-I', str(REAL / 'tests' / 'test_d0r2.py'), str(out), group], env=env, capture_output=True, timeout=590)
    except subprocess.TimeoutExpired:
        return 'timeout', None
    try:
        return cp.returncode, json.loads(Path(out).read_text(encoding='utf-8'))
    except (OSError, ValueError):
        return cp.returncode, None


def make_copy(work):
    """d0_rev2 and the unchanged d0 side by side, with the common runner one level up, as in the real layout; the bound inputs stay the real ones."""
    for d in (work / 'd0_rev2', work / 'd0'):
        if d.exists():
            shutil.rmtree(d)
    (work / 'd0_rev2').mkdir()
    for f in FILES:
        shutil.copy2(REAL / f, work / 'd0_rev2' / f)
    (work / 'd0').mkdir()
    for f in ('remote_lib_d0.py', 'remote_d0_preflight.py', 'remote_d0_execute.py', 'd0_common.py', 'run_d0_preflight.py', 'run_d0_execute.py'):
        shutil.copy2(BASE / f, work / 'd0' / f)
    target = work / 'd0' / 'evidence' / 'd0_preflight' / 'attempt_01'
    target.mkdir(parents=True)
    shutil.copy2(BASE / 'evidence' / 'd0_preflight' / 'attempt_01' / 'D0_EXECUTE_BINDING.json', target / 'D0_EXECUTE_BINDING.json')
    common = (REAL.parent / 'runner_common_cl98.py').read_text(encoding='utf-8')
    assert common.count('T5 = HERE.parent\n') == 1
    (work / 'runner_common_cl98.py').write_text(common.replace('T5 = HERE.parent\n', 'T5 = Path(%r)\n' % str(REAL.parent.parent)), encoding='utf-8')


def main():
    only = sys.argv[2:]
    work = Path(tempfile.mkdtemp(prefix='d0r2mut'))
    copy = work / 'd0_rev2'
    (work / 'o.json').write_text('')
    make_copy(work)
    controls = {}
    for group in sorted({m[4] for m in M if m[4] != 'skip' and (not only or m[4] in only)}):
        code, doc = run_tests(copy, group, work / 'o.json')
        controls[group] = {'exit': code, 'failed': doc and doc['failed'], 'failures': doc and doc['failures'][:3]}
    results = []
    for label, name, old, new, group in M:
        if group == 'skip' or (only and group not in only):
            continue
        make_copy(work)
        src = (copy / name).read_bytes().decode('utf-8')
        if src.count(old) != 1:
            results.append({'mutation': label, 'file': name, 'group': group, 'caught': False, 'problem': 'pattern occurs %d times' % src.count(old)})
            print(ascii(label), 'PATTERN', src.count(old), flush=True)
            continue
        (copy / name).write_bytes(src.replace(old, new).encode('utf-8'))
        (work / 'o.json').write_text('')
        code, doc = run_tests(copy, group, work / 'o.json')
        control = controls[group]
        clean = control['exit'] == 0 and control['failed'] == 0
        caught = clean and code != 0 and (code == 'timeout' or (doc is not None and doc['failed'] > 0))
        results.append({'mutation': label, 'file': name, 'group': group, 'caught': caught, 'exit': code, 'control_clean': clean, 'first_failures': doc and [c['check'] for c in doc['failures'][:3]]})
        print(ascii(label), 'caught' if caught else 'NOT CAUGHT', code, flush=True)
    missed = [r for r in results if not r['caught']]
    Path(sys.argv[1]).write_text(json.dumps({'controls': controls, 'total': len(results), 'caught': len(results) - len(missed), 'not_caught': missed, 'results': results}, indent=1, ensure_ascii=False), encoding='utf-8')
    print('controls', {k: (v['exit'], v['failed']) for k, v in controls.items()})
    print('%d mutations, %d caught, %d not caught' % (len(results), len(results) - len(missed), len(missed)))
    shutil.rmtree(work, ignore_errors=True)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
