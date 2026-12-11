"""CL471 supplement 06: every line number and SHA the report cites, found by script in the delivered bytes."""
import hashlib
import pathlib

H = pathlib.Path(__file__).resolve().parent.parent


def cite(rel, *needles):
    lines = (H / rel).read_bytes().decode('utf-8', 'replace').replace('\r\n', '\n').split('\n')
    for n in needles:
        hits = [i + 1 for i, l in enumerate(lines) if n in l]
        print('CITE %s:%s  %s' % (rel, ','.join(map(str, hits)) or 'NOT FOUND', n.strip()))


d = 'remote/formal_daemon_v3_1.py'
cite(d, "LOGS = '", "open(LOGS + '/%s.out' % rid, 'ab')", "open(LOGS + '/%s.err' % rid, 'ab')", "for l in open(LOGS + '/%s.out'", "W + '/logs/", "p = subprocess.Popen(",
     'start_new_session=True', 'save_state(s)', "s['third_started'] = True", "info['restart_pending'] = False", "log('ALERT PRECONDITION'", 'def block(', 'if s.get(\'blocked\'):',
     "log('loop error'", "info['state'] = 'interrupted_unused'", "if len(rows) < 1000", "def smi(", "used.get(c['index'], 10 ** 9)", "info['state'] = 'finished'")
cite('entry/train_entry.py', "print(json.dumps(dict(payload, exit_code=code)", "'run_end_record.json'", "events({'kind': 'run_end', 'completed_epochs': ctx.completed, 'saved_epochs': ctx.saved_epochs, 'terminal_state'",
     'settlement = guard.backend.settle_success', 'num_workers', 'settled = _settle_failure(')
cite('entry/entry_budget.py', 'os.fsync(handle.fileno())', "return {'mode': 'local_budget', 'state': 'LOCAL_SETTLED'")
cite('remote/make_frozen.py', "with open(bpath, 'w'", "with open(mpath, 'wb')")
cite('remote/watch_launch_v4_1.sh', 'formal_daemon_v3_1[.]py', 'if [ "$a" -gt 0 ]', 'if [ "$d" -eq 0 ]', '"$n" -ge 2', '241 unreachable')
cite('remote/ssh142.py', '    return 0')
cite('remote/deploy_start_v3_1.sh', 'CHECKS_OK"', 'mkdir "$LOGS"', 'nohup setsid', 'echo "STARTED pid=')
for rel in (d, 'remote/formal_daemon_v3.py', 'remote/launch_preconditions_v1.py', 'remote/watch_launch_v4.sh', 'remote/watch_launch_v4_1.sh', 'remote/deploy_start_v3_1.sh',
            'checks/s06_acceptance_compare_142_v2.sh', 'remote/ssh142.py', 'ref241/configs/formal-s20261007-v1.json', 'remote/repack_daemon.sh'):
    b = (H / rel).read_bytes()
    print('SHA %s %s lines=%d CR=%d' % (hashlib.sha256(b).hexdigest(), rel, b.count(b'\n'), b.count(b'\r')))
