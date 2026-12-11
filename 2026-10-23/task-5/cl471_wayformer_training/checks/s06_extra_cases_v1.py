"""CL471 supplement 06 extra cases (beyond the 49 and the dispatched one): does v3.1 remove the risk the gate record names?

usage: s06_extra_cases_v1.py R      R holds payload/ and h/ like a rehearsal directory; stand-in worlds only.
E1 v3,   /home stand-in full when the child prints -> the finished child is recorded as interrupted and restarted (the named risk)
E2 v3.1, the same                                   -> finished, not restarted
E3 v3.1, the state file cannot be written (ENOSPC) when a seed ends -> finished is read, nothing is launched, ALERT; same after a daemon restart
E4 v3.1, a contradicting file at the old path       -> only the new path is believed, both ways
E5 v3.1, log directory absent                       -> no child, latched, ALERT
"""
import json
import os
import shutil
import subprocess
import sys

R = os.path.abspath(sys.argv[1])
sys.path.insert(0, os.path.join(R, 'h'))
import s06_rehearse_v1 as d  # its functions; its R, H, P point into this directory

RESULTS = []


def result(case, ok, detail=''):
    RESULTS.append((case, ok))
    print('EXTRA_CASE %-40s %s %s' % (case, 'OK  ' if ok else 'FAIL', str(detail)[:300]), flush=True)


def full_disk(base, name, harness):
    root = d.seeded(base, name, 'third')
    if harness == 's05_harness_v1.py':
        shutil.copyfile(os.path.join(d.P, 'formal_daemon_v3.py'), root + '/w/tools/formal_daemon_v3.py')
    log = root + '/harness_1.log'
    with open(log, 'x') as f:
        rc = subprocess.run([d.PY, '-B', d.H + '/s06_full_disk_harness_v1.py', os.path.join(d.H, harness), root, 'stub', '4'],
                            stdout=f, stderr=subprocess.STDOUT, timeout=600).returncode
    return root, rc, open(log, errors='replace').read(), json.load(open(root + '/w/daemon_state.json'))['runs']


def seeded_running(base, name):
    root = d.world(base, name)
    out = d.freeze(root, [x['name'] for x in d.selection(base, 'ok')])
    d.seed_state(root, out, 'first')
    p = root + '/w/daemon_state.json'
    s = json.load(open(p))
    s['runs']['formal-s20261006-v1'] = {'seed': 20261006, 'card': 'gpu1', 'version': 1, 'pid': 0, 'state': 'running', 'started': 'stand-in'}
    with open(p, 'w') as f:  # this stand-in's own state file, made two lines above
        json.dump(s, f, indent=1, sort_keys=True)
    return root


def line(path, status):
    d.put(path, json.dumps({'status': status, 'exit_code': 0}) + '\n')


def main():
    for sub in ('worlds', 'base'):
        os.mkdir(os.path.join(R, sub))
    base = d.make_base()
    rid, third = 'formal-s20261006-v1', 'formal-s20261008-v1'

    root, rc, log, runs = full_disk(base, 'E1_v3_full', 's05_harness_v1.py')
    result('E1 v3: finished child taken as interrupted',
           rc == 0 and 'STANDIN_HOME_FULL' in log and runs[third]['state'] == 'interrupted_unused'
           and 'formal-s20261008-v2' in runs and os.path.exists(root + '/train/%s.INTERRUPTED_UNUSED.txt' % third),
           {k: v['state'] for k, v in runs.items()})

    root, rc, log, runs = full_disk(base, 'E2_v31_full', 's06_harness_v1.py')
    result('E2 v3.1: same disk, finished',
           rc == 0 and 'STANDIN_HOME_FULL' not in log and runs[third]['state'] == 'finished' and 'formal-s20261008-v2' not in runs
           and not [x for x in os.listdir(root + '/train') if 'INTERRUPTED' in x or 'ALERT' in x],
           {k: v['state'] for k, v in runs.items()})

    root = seeded_running(base, 'E3_state_full')
    line('%s/formal_logs/%s.out' % (root, rid), 'finished')
    state_before = d.sha(root + '/w/daemon_state.json')
    os.symlink('/dev/full', root + '/w/daemon_state.json.part')  # opened for writing only; os.replace is never reached
    for n in (1, 2):
        a = d.run(root, 'stub', 3, n=n)
        result('E3 state unwritable, daemon run %d' % n,
               a['rc'] == 0 and not a['spawned'] and ' finished %s' % rid in a['log'] and ' interrupted %s' % rid not in a['log']
               and a['alerts'] == ['ALERT_PRECONDITION_third.txt'] and 'No space left' in a['log']
               and d.sha(root + '/w/daemon_state.json') == state_before,
               'spawned=%s alerts=%s' % (a['spawned'], a['alerts']))

    for tag, new, old, want in (('new finished, old not', 'finished', 'interrupted', 'finished'),
                                ('new not, old finished', 'interrupted', 'finished', 'interrupted_unused')):
        root = seeded_running(base, 'E4_' + want)
        line('%s/formal_logs/%s.out' % (root, rid), new)
        line('%s/w/logs/%s.out' % (root, rid), old)
        a = d.run(root, 'stub', 1)
        got = a['state']['runs'][rid]
        result('E4 ' + tag, a['rc'] == 0 and got['state'] == want and got['result']['status'] == new, got.get('state'))

    root = d.seeded(base, 'E5_no_log_dir', 'first')
    os.rename(root + '/formal_logs', root + '/formal_logs_set_aside')  # this stand-in's own empty directory
    a = d.run(root, 'stub', 2)
    result('E5 log directory absent',
           a['rc'] == 0 and not a['spawned'] and (a['state'].get('blocked') or {}).get('where') == 'first'
           and 'formal_logs' in a['state']['blocked']['reason'] and a['alerts'] == ['ALERT_PRECONDITION_first.txt'],
           (a['state'].get('blocked') or {}).get('reason', '')[-160:])

    bad = [c for c, ok in RESULTS if not ok]
    print('EXTRA_RESULT %s cases=%d failed=%d %s' % ('FAIL' if bad else 'PASS', len(RESULTS), len(bad), bad), flush=True)
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
