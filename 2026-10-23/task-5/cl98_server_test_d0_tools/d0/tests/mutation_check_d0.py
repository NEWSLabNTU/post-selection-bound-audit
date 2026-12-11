"""CL v0.98 D0: do the tests bite?  Each mutation weakens one defence in a temporary copy of d0/; the named group must then report a failed check, with an unchanged copy clean first.  A crash of the test file does not count as caught.
Run on Linux (WSL) inside the private tmpfs:  d0/tests/wsl_private_tmpfs.sh python3 -B -I d0/tests/mutation_check_d0.py <out-json> [group ...]"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

REAL = Path(__file__).resolve().parent.parent
FILES = ('remote_lib_d0.py', 'remote_d0_preflight.py', 'remote_d0_execute.py', 'd0_common.py', 'run_d0_preflight.py', 'run_d0_execute.py')
LIB, PR, EX, CO, RP, RE = FILES
M = (
    # step 1
    ('masks not judged', CO, "None if not masks or 'interrupt_ignored' not in masks else (not masks['interrupt_ignored'] and not masks['interrupt_blocked'] and masks['interrupt_caught'])", "True", 'pre'),
    ('mask bit read wrong', LIB, "masks.update(interrupt_ignored=bool(masks.get('SigIgn', 0) & 2),", "masks.update(interrupt_ignored=bool(masks.get('SigIgn', 0) & 4),", 'pre'),
    ('ACTIVE allowed', CO, "c('no_active_reservation', None if not known else status.get('active_rows') == [],", "c('no_active_reservation', True,", 'pre'),
    ('any ledger file allowed', CO, "None if not ledger_row.get('sha256') else ledger_row['sha256'] == bound_ledger_sha,", "True,", 'pre'),
    ('a new path may exist', CO, "None if label not in targets or targets[label].get('state') not in ('confirmed_absent', 'present') else targets[label].get('state') == 'confirmed_absent',", "True,", 'pre'),
    ('client reference ignored', CO, "    elif refs:\n        client_rule = False\n", "", 'pre'),
    ('a binding with a False', CO, "    fine = result['exit_code'] == 0 and not result['remote_completion_unknown'] and not false and not not_covered\n", "    fine = result['exit_code'] == 0 and not result['remote_completion_unknown'] and not not_covered\n", 'pre'),
    ('any unknown allowed', CO, "    not_covered = [u for u in unknown if u not in allowed]\n", "    not_covered = []\n", 'pre'),
    ('gap accepted without its checks', CO, "    if gap_accepted is not None and gap_accepted.get('accepted'):\n", "    if gap_accepted is not None:\n", 'pre'),
    ('two daemons accepted', PR, "    if len(rows) != 1:\n        return None\n", "    if not rows:\n        return None\n", 'pre'),
    ('step 1 count not judged', CO, "c('exactly_one_daemon', None if matches is None else matches == 1, count=matches)", "c('exactly_one_daemon', True, count=matches)", 'pre'),
    # step 2 before the interrupt
    ('identity not re-read', EX, "    if state != 'running':\n        raise Stop('the bound daemon identity is not running: %s' % state)\n", "", 'before'),
    ('start ticks not compared', EX, "    if state == 'gone' or row['start_ticks'] != DAEMON['start_ticks']:\n", "    if state == 'gone':\n", 'before'),
    ('code not re-read', EX, "        if meta['sha256'] != want:\n            raise Stop('code file %s differs from the first step' % name)\n", "", 'before'),
    ('code listing not compared', EX, "    if hit or names != sorted(B['code_files']):\n", "    if False:\n", 'before'),
    ('config not re-read', EX, "    if meta['sha256'] != B['config_sha256']:\n", "    if False:\n", 'before'),
    ('status not compared', EX, "    if wrong:\n        raise Stop('status differs from the first step: %s' % wrong)\n", "", 'before'),
    ('boot not compared', EX, "    if boot != B['boot_id']:\n", "    if False:\n", 'before'),
    ('new paths not checked', EX, "        if row.get('state') != ABSENT:\n            raise Stop('new path is not confirmed absent: %s' % path)\n", "", 'before'),
    ('dry load not judged', EX, "    if not equal:\n        raise Stop('the new code and config do not load to the planned identity')\n", "", 'before'),
    ('scan not judged', EX, "    if not allowed:\n        raise Stop('%s: the process scan does not allow going on' % label)\n", "", 'before'),
    # the interrupt and after
    ('a second interrupt', EX, "    os.kill(DAEMON['pid'], SIGINT_NUMBER)\n", "    os.kill(DAEMON['pid'], SIGINT_NUMBER)\n    time.sleep(0.2)\n    state, row = daemon_state()\n    if state == 'running':\n        os.kill(DAEMON['pid'], SIGINT_NUMBER)\n", 'exec'),
    ('falls back to terminate', EX, "            emit('interrupt_result', stopped=False, daemon_state=state, stat=row, socket=sock, note='no other signal, no socket removal: report and stop')\n", "            os.kill(DAEMON['pid'], 15)\n            emit('interrupt_result', stopped=False, daemon_state=state, stat=row, socket=sock, note='x')\n", 'exec'),
    ('socket residue ignored', EX, "        if state == 'gone' and sock.get('state') == ABSENT:\n", "        if state == 'gone':\n", 'exec'),
    ('socket removed', EX, "            raise Stop('the service did not stop inside the limit: daemon %s, socket %s' % (state, sock.get('state')))\n", "            os.remove(PAYLOAD['socket_path'])\n            raise Stop('x socket')\n", 'exec'),
    ('goes on after the limit', EX, "            raise Stop('the service did not stop inside the limit: daemon %s, socket %s' % (state, sock.get('state')))\n", "            return\n", 'exec'),
    ('backup overwrites', EX, "    fd = os.open(dst, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)\n", "    fd = os.open(dst, os.O_CREAT | os.O_WRONLY, 0o600)\n", 'skip'),
    ('no backup', EX, "    file_sha, size = copy_exclusive(db, backup)\n", "    file_sha, size = 'x', 0\n    return\n", 'exec'),
    ('migration failure goes on', EX, "        raise Stop('migration refused: %r' % (exc,))\n", "        return\n", 'exec'),
    ('read-back not judged', EX, "    if problems:\n        step('restore')\n", "    if False:\n        step('restore')\n", 'exec'),
    ('restart after a failed restore', EX, "        raise Stop('the migration read back wrong; restored from the backup: %s' % problems)\n", "        return\n", 'exec'),
    ('restart tried twice', EX, "        raise Stop('the new daemon gave no status inside the limit (rc %r)' % (rc,))\n", "        subprocess.Popen(argv, stdin=subprocess.DEVNULL, cwd=DAEMON['cwd'], start_new_session=True, close_fds=True)\n        raise Stop('x')\n", 'exec'),
    ('fixed overhead not read back', EX, "'new_stage_fixed_is_the_approved_value': new_stage.get('fixed_overhead_bytes') == PAYLOAD['fixed_overhead_bytes'],", "'new_stage_fixed_is_the_approved_value': True,", 'skip'),
    ('old file changed', EX, "    write_exclusive(PAYLOAD['paths']['new_config'], cfg, 0o444)\n", "    write_exclusive(PAYLOAD['paths']['new_config'], cfg, 0o444)\n    os.chmod(PAYLOAD['config_path'], 0o600)\n", 'skip'),
    ('new argv keeps the old code', CO, "new_argv = [(new_paths['code_dir'] + a[len(paths['code_dir']):]) if a.startswith(paths['code_dir'] + '/') else new_paths['new_config'] if a == paths['config_path'] else a for a in old_argv]", "new_argv = [new_paths['new_config'] if a == paths['config_path'] else a for a in old_argv]", 'exec'),
    ('patch adds the wrong cap', CO, 'new = old + b\'            "autobot_training": 17_179_869_184,\\n\'', 'new = old + b\'            "autobot_training": 17_179_869_185,\\n\'', 'exec'),
    ('fixed overhead not 0', CO, "FIXED_OVERHEAD = 0  #", "FIXED_OVERHEAD = 4294967296  #", 'pure'),
    # runners
    ('step 2 binding SHA not compared', RE, "        if C.sha(raw) != binding_sha:\n", "        if False:\n", 'pure'),
    ('step 2 script SHA not compared', RE, "        if script_sha != EXPECTED_SCRIPT_SHA:\n", "        if False:\n", 'pure'),
    ('stop after the interrupt called untouched', CO, "    elif interrupt_seen or done.get('interrupt_sent'):\n        code = 7\n", "", 'pure'),
)


def run_tests(copy, group, out):
    env = dict(os.environ, CL98_D0_UNDER_TEST=str(copy), PYTHONDONTWRITEBYTECODE='1')
    try:
        cp = subprocess.run([sys.executable, '-B', '-I', str(REAL / 'tests' / 'test_d0.py'), str(out), group], env=env, capture_output=True, timeout=500)
    except subprocess.TimeoutExpired:
        return 'timeout', None
    try:
        return cp.returncode, json.loads(Path(out).read_text(encoding='utf-8'))
    except (OSError, ValueError):
        return cp.returncode, None


def make_copy(work):
    if work.exists():
        shutil.rmtree(work)
    work.mkdir()
    for f in FILES:
        shutil.copy2(REAL / f, work / f)
    # d0_common finds runner_common_cl98 through its parent: the copy is one level down in the same layout
    common = (REAL.parent / 'runner_common_cl98.py').read_text(encoding='utf-8')
    assert common.count('T5 = HERE.parent\n') == 1
    (work.parent / 'runner_common_cl98.py').write_text(common.replace('T5 = HERE.parent\n', 'T5 = Path(%r)\n' % str(REAL.parent.parent)), encoding='utf-8')  # the bound inputs stay the real ones


def main():
    only = sys.argv[2:]
    work = Path(tempfile.mkdtemp(prefix='d0mut'))
    copy = work / 'd0'
    (work / 'o.json').write_text('')
    make_copy(copy)
    controls = {}
    for group in sorted({m[4] for m in M if m[4] != 'skip' and (not only or m[4] in only)}):
        code, doc = run_tests(copy, group, work / 'o.json')
        controls[group] = {'exit': code, 'failed': doc and doc['failed'], 'failures': doc and doc['failures'][:3]}
    results = []
    for label, name, old, new, group in M:
        if group == 'skip' or (only and group not in only):
            continue
        make_copy(copy)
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
