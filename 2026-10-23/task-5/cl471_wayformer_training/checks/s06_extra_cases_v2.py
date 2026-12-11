"""CL471 supplement 06 extra cases, beyond the 49 and the dispatched one (supersedes v1, never run).
What v3.1 closes, and what remains: the expectations of E3 and E5-E8 describe the present bytes; they are not wishes.

usage: s06_extra_cases_v2.py R      R holds payload/ and h/ like a rehearsal directory; stand-in worlds only.
E1 v3:   the child's print meets ENOSPC at the old place  -> the finished child is recorded interrupted and restarted (the named risk)
E2 v3.1: the same injection                               -> its stdout is no longer there: finished, not restarted
E3 state file unwritable when a seed ends, third pending  -> finished is read; no launch; ALERT; latch NOT on disk;
   daemon restarted                                       -> finished read again; refused by the leftover config
E4 a contradicting file at the old path                   -> only the new path is believed, both ways
E5 log directory absent at a launch                       -> no child, latched, ALERT
E6 state file unwritable right after Popen                -> ALERT says refused although a child was started; state has no run
E7 state file unwritable, nothing pending                 -> finished is read; NO alert
E8 only the .out is absent when a child has ended         -> recorded interrupted and restarted, NO alert
"""
import hashlib
import json
import os
import shutil
import subprocess
import sys

R = os.path.abspath(sys.argv[1])
sys.path.insert(0, os.path.join(R, 'h'))
import s06_rehearse_v1 as d  # its functions; its R, H, P point into this directory

V3 = '714292b1c03033841b04ec653263b9a394f4c35df53451eff548027a33799932'
S6, S7, S8 = 'formal-s20261006-v1', 'formal-s20261007-v1', 'formal-s20261008-v1'
RESULTS = []


def result(name, ok, detail=''):
    RESULTS.append((name, bool(ok)))
    print('EXTRA_CASE %-44s %s %s' % (name, 'OK  ' if ok else 'FAIL', str(detail)[:300]), flush=True)


def run(root, fault, limit, n=1, harness='s06_harness_v1.py'):
    path = '%s/harness_%d.log' % (root, n)
    with open(path, 'x') as f:
        try:
            rc = subprocess.run([d.PY, '-B', d.H + '/s06_fault_harness_v2.py', os.path.join(d.H, harness), fault, root, 'stub', str(limit)],
                                stdout=f, stderr=subprocess.STDOUT, timeout=600).returncode
        except subprocess.TimeoutExpired:
            rc = 'timeout'
    sp = root + '/spawned.jsonl'
    return {'rc': rc, 'log': open(path, errors='replace').read(), 'state': json.load(open(root + '/w/daemon_state.json')),
            'spawned': [json.loads(l)['rid'] for l in open(sp)] if os.path.exists(sp) else [],
            'alerts': sorted(x for x in os.listdir(root + '/train') if x.startswith('ALERT_')) if os.path.isdir(root + '/train') else [],
            'marks': sorted(x for x in os.listdir(root + '/train') if 'INTERRUPTED' in x) if os.path.isdir(root + '/train') else []}


def running(base, name, rid, third_started=False):
    """A world whose daemon was down while `rid` was training: frozen, state 'running', process gone."""
    root = d.world(base, name)
    out = d.freeze(root, [x['name'] for x in d.selection(base, 'ok')])
    w = root + '/w'
    sums = root + '/repack/lzf/SHA256SUMS_LZF.txt'
    files = {'manifest': {'path': out['manifest'], 'sha256': out['manifest_sha256']},
             'roots_record': {'path': out['roots_record'], 'sha256': out['roots_sha256']},
             'train_roots': {'path': out['train_roots'], 'sha256': d.sha(out['train_roots'])},
             'sums': {'path': sums, 'sha256': d.sha(sums)}}
    rec = w + '/frozen/FREEZE_RECORD_f20.json'
    d.put(rec, json.dumps({'schema': 'cl471-freeze-record-v1', 'files': files}, indent=1, sort_keys=True))
    runs = {rid: {'seed': int(rid[8:16]), 'card': 'gpu1', 'version': 1, 'pid': 0, 'state': 'running', 'started': 'stand-in'}}
    d.put(w + '/daemon_state.json', json.dumps({'prepared': True, 'runs': runs, 'reported': {}, 'third_started': third_started, 'peaks': {},
                                                'freeze': {'path': rec, 'sha256': d.sha(rec)}}, indent=1, sort_keys=True))
    os.mkdir(root + '/train')
    return root


def line(path, status):
    d.put(path, json.dumps({'status': status, 'exit_code': 0}) + '\n')


def e1(base):
    root = d.seeded(base, 'E1_v3_full', 'third')
    src = os.path.join(d.P, 'formal_daemon_v3.py')
    assert hashlib.sha256(open(src, 'rb').read()).hexdigest() == V3
    shutil.copyfile(src, root + '/w/tools/formal_daemon_v3.py')
    a = run(root, 'old_stdout', 4, harness='s05_harness_v1.py')
    err = root + '/w/logs/%s.err' % S8
    enospc = os.path.isfile(err) and 'No space left' in open(err, errors='replace').read()
    runs = a['state']['runs']
    result('E1 v3: print fails, finished child redone',
           a['rc'] == 0 and 'INJECTED old_stdout' in a['log'] and enospc and runs.get(S8, {}).get('state') == 'interrupted_unused'
           and 'formal-s20261008-v2' in runs and a['marks'],
           'enospc=%s runs=%s' % (enospc, {k: v['state'] for k, v in runs.items()}))


def e2(base):
    root = d.seeded(base, 'E2_v31_full', 'third')
    a = run(root, 'old_stdout', 4)
    runs = a['state']['runs']
    result('E2 v3.1: child stdout is off the old place',
           a['rc'] == 0 and 'INJECTED old_stdout' not in a['log'] and runs.get(S8, {}).get('state') == 'finished'
           and 'formal-s20261008-v2' not in runs and not a['alerts'] and not a['marks'],
           {k: v['state'] for k, v in runs.items()})


def e3(base):
    root = running(base, 'E3_state_full', S6)
    line('%s/formal_logs/%s.out' % (root, S6), 'finished')
    state = d.sha(root + '/w/daemon_state.json')
    for n, why in ((1, 'No space left'), (2, 'config already exists')):
        a = run(root, 'state', 3, n=n)
        alert = [l for l in a['log'].splitlines() if 'ALERT PRECONDITION third' in l]
        result('E3 state unwritable, daemon run %d' % n,
               a['rc'] == 0 and not a['spawned'] and ' finished %s' % S6 in a['log'] and ' interrupted %s' % S6 not in a['log']
               and len(alert) == 1 and why in a['log'].split('ALERT PRECONDITION third', 1)[-1]
               and a['alerts'] == ['ALERT_PRECONDITION_third.txt'] and not a['state'].get('blocked')
               and d.sha(root + '/w/daemon_state.json') == state,
               'spawned=%s alert_lines=%d latch_on_disk=%s' % (a['spawned'], len(alert), bool(a['state'].get('blocked'))))


def e4(base):
    for tag, new, old, want in (('new finished, old not', 'finished', 'interrupted', 'finished'),
                                ('new not, old finished', 'interrupted', 'finished', 'interrupted_unused')):
        root = running(base, 'E4_' + want, S6)
        line('%s/formal_logs/%s.out' % (root, S6), new)
        line('%s/w/logs/%s.out' % (root, S6), old)
        a = run(root, 'none', 1)
        got = a['state']['runs'][S6]
        result('E4 ' + tag, a['rc'] == 0 and got['state'] == want and got['result']['status'] == new, got.get('state'))


def e5(base):
    root = d.seeded(base, 'E5_no_log_dir', 'first')
    os.rename(root + '/formal_logs', root + '/formal_logs_set_aside')  # this stand-in's own empty directory
    a = run(root, 'none', 2)
    b = a['state'].get('blocked') or {}
    result('E5 log directory absent at launch',
           a['rc'] == 0 and not a['spawned'] and b.get('where') == 'first' and 'formal_logs' in b.get('reason', '')
           and a['alerts'] == ['ALERT_PRECONDITION_first.txt'], b.get('reason', '')[-150:])


def e6(base):
    root = d.seeded(base, 'E6_after_popen', 'first')
    a = run(root, 'state_after_spawn', 3)
    path = root + '/train/ALERT_PRECONDITION_first.txt'
    text = open(path).read() if os.path.isfile(path) else ''
    result('E6 after Popen: "refused" but started',
           a['rc'] == 0 and a['spawned'] == [S6] and 'nothing will be launched' in text
           and a['state']['runs'] == {} and not a['state'].get('blocked'),
           'spawned=%s runs_on_disk=%s' % (a['spawned'], list(a['state']['runs'])))


def e7(base):
    root = running(base, 'E7_nothing_pending', S8, third_started=True)
    line('%s/formal_logs/%s.out' % (root, S8), 'finished')
    state = d.sha(root + '/w/daemon_state.json')
    a = run(root, 'state', 3)
    result('E7 nothing pending: no alert',
           a['rc'] == 0 and not a['spawned'] and not a['alerts'] and ' finished %s' % S8 in a['log'] and 'loop error' in a['log']
           and d.sha(root + '/w/daemon_state.json') == state, 'alerts=%s' % a['alerts'])


def e8(base):
    root = running(base, 'E8_out_absent', S6)
    a = run(root, 'none', 1)
    result('E8 .out absent: redone, no alert',
           a['rc'] == 0 and a['state']['runs'][S6]['state'] == 'interrupted_unused' and a['spawned'] == ['formal-s20261006-v2']
           and not a['alerts'] and a['marks'], 'spawned=%s alerts=%s' % (a['spawned'], a['alerts']))


def main():
    for sub in ('worlds', 'base'):
        os.mkdir(os.path.join(R, sub))
    base = d.make_base()
    for fn in (e1, e2, e3, e4, e5, e6, e7, e8):
        try:
            fn(base)
        except Exception as exc:
            result(fn.__name__, False, 'case error %r' % exc)
    bad = [c for c, ok in RESULTS if not ok]
    print('EXTRA_RESULT %s cases=%d failed=%d %s' % ('FAIL' if bad else 'PASS', len(RESULTS), len(bad), bad), flush=True)
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
