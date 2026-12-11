"""CL471 supplement 06: rehearse the one-time start script and the acceptance compare on stand-ins, on 142, inside a new directory R.

usage: s06_rehearse_start_v1.py R
The exact candidate scripts are sent on stdin to `bash --noprofile --norc -s`, as ssh142.py does.  Only their top assignment lines are
substituted: W and T (into R) and, for the start, PY (a stand-in interpreter that prints the start line and sleeps 60 s; the real daemon is
not executed, because its constants are the live paths).  pgrep is the real one.  Nothing outside R is written; nothing is signalled.
"""
import hashlib
import json
import os
import shutil
import subprocess
import sys
import time

R = os.path.abspath(sys.argv[1])
LIVE = '/home/thsxw/wf_train'
START = open(os.path.join(R, 'payload', 'deploy_start_v3_1.sh'), encoding='utf-8').read()
COMPARE = open(os.path.join(R, 'payload', 's06_acceptance_compare_142_v1.sh'), encoding='utf-8').read()
ACC = 'frozen/acceptance_train-s02-batch-0001-wayformer-full-a2.json'
PINNED = [l.split('  ', 1) for l in START.split("<<'PINNED'", 1)[1].split('\nPINNED\n', 1)[0].splitlines()[1:]]
PLACED = [l.split('  ', 1) for l in START.split("<<'PLACED'", 1)[1].split('\nPLACED\n', 1)[0].splitlines()[1:]]
RESULTS = []


def once(text, old, new):
    assert text.count(old) == 1, (old, text.count(old))
    return text.replace(old, new)


def sha(path):
    with open(path, 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()


def result(case, ok, detail=''):
    RESULTS.append((case, ok))
    print('START_CASE %-34s %s %s' % (case, 'OK  ' if ok else 'FAIL', str(detail)[:260]), flush=True)


def world(name):
    root = os.path.join(R, 'start_worlds', name)
    w, t = os.path.join(root, 'w'), os.path.join(root, 't')
    for d in ('configs', 'control', 'entry', 'frozen', 'logs', 'tools'):  # the live layout; no refs, no formal_logs, no train
        os.makedirs(os.path.join(w, d))
    os.makedirs(t)
    for _, rel in PINNED:
        shutil.copyfile(os.path.join(LIVE, rel), os.path.join(w, rel))
    stub = os.path.join(root, 'standin_python')
    with open(stub, 'x') as f:
        f.write('#!/bin/bash\necho "stand-in daemon start; state {} argv=$*"\nsleep 60\n')
    os.chmod(stub, 0o755)
    return root


def snapshot(root):
    out = {}
    for d, dirs, files in os.walk(root):
        for x in dirs:
            out[os.path.join(d, x)] = 'dir'
        for x in files:
            out[os.path.join(d, x)] = sha(os.path.join(d, x))
    return out


def send(text):
    p = subprocess.run(['bash', '--noprofile', '--norc', '-s'], input=text, capture_output=True, text=True, timeout=120)
    return p.returncode, p.stdout + p.stderr


def local(text, root, start=True):
    text = once(text, '\nW=/home/thsxw/wf_train\n', '\nW=%s/w\n' % root)
    text = once(text, '\nT=/tmp3/thsxw_wf\n', '\nT=%s/t\n' % root)
    if start:
        text = once(text, '\nPY=/home/thsxw/cl464/venv310/bin/python\n', '\nPY=%s/standin_python\n' % root)
    return text


def refused(case, prepare, needle):
    root = world(case)
    prepare(root)
    before = snapshot(root)
    rc, out = send(local(START, root))
    same = snapshot(root) == before
    result('refused: ' + case, rc == 3 and 'START_REFUSED' in out and needle in out and same,
           'rc=%s found=%s nothing_written=%s' % (rc, needle in out, same))


def append(rel):
    def change(root):
        with open(os.path.join(root, rel), 'a') as f:
            f.write('\n')
    return change


def make(rel, directory=False):
    def change(root):
        p = os.path.join(root, rel)
        if directory:
            os.makedirs(p)
        else:
            os.makedirs(os.path.dirname(p), exist_ok=True)
            open(p, 'x').close()
    return change


def count(pattern):
    p = subprocess.run(['pgrep', '-u', 'thsxw', '-fc', pattern], capture_output=True, text=True)
    return int(p.stdout.strip() or 0)


def main():
    if count('[t]ools/formal_daemon'):
        print('START_REHEARSAL_NOT_RUN: a formal daemon is running')
        return 1
    print('START %s; pinned %d, placed %d' % (time.strftime('%FT%T%z'), len(PINNED), len(PLACED)), flush=True)
    result('pin list', len(PINNED) == 20 and len(PLACED) == 3)

    for i, (_, rel) in enumerate(PINNED):
        refused('pinned_%02d_%s' % (i, os.path.basename(rel)[:28]), append('w/' + rel), 'a pinned file differs')
    for case, rel, isdir in (('logs_exists', 't/formal_logs', True), ('write_domain_exists', 't/train', True), ('refs_exists', 'w/refs', True),
                             ('daemon_exists', 'w/tools/formal_daemon_v3_1.py', False), ('checker_exists', 'w/tools/launch_preconditions_v1.py', False),
                             ('manifest_exists', 'w/frozen/frozen_h_manifest_f20.jsonl', False), ('roots_exists', 'w/frozen/frozen_roots_f20.json', False),
                             ('train_roots_exists', 'w/frozen/train_roots_f20.json', False), ('freeze_exists', 'w/frozen/FREEZE_RECORD_f20.json', False)):
        refused(case, make(rel, isdir), 'already exists')
    refused('dangling_link', lambda root: os.symlink(root + '/nowhere', root + '/t/formal_logs'), 'already exists')
    for case, rel in (('old_config', 'w/configs/formal-s20261006-v1.json'), ('old_control', 'w/control/formal-s20261006-v1.stop_request.json'),
                      ('old_log', 'w/logs/formal-s20261006-v1.out')):
        refused(case, make(rel), 'earlier formal launch')

    root = world('cut_off')
    before = snapshot(root)
    text = local(START, root)
    cuts = [int(len(text) * f) for f in (0.25, 0.5, 0.75, 0.97)] + [text.rindex('main "$@"')]
    outs = [send(text[:c]) for c in cuts]
    result('cut-off transfer runs nothing', snapshot(root) == before and not any('START_STEP' in o for _, o in outs), [rc for rc, _ in outs])

    root = world('positive')
    rc, out = send(local(START, root))
    w, logs = root + '/w', root + '/t/formal_logs'
    print(out, flush=True)
    placed = all(os.path.isfile(os.path.join(w, rel)) and sha(os.path.join(w, rel)) == want for want, rel in PLACED)
    untouched = all(sha(os.path.join(w, rel)) == want for want, rel in PINNED)
    log = logs + '/formal_daemon_v3_1.log'
    line = open(log).read() if os.path.isfile(log) else ''
    result('positive start', rc == 0 and 'CHECKS_OK' in out and 'STARTED pid=' in out and placed and untouched,
           'rc=%s placed=%s pinned_untouched=%s' % (rc, placed, untouched))
    result('daemon log in the new directory', 'argv=-B tools/formal_daemon_v3_1.py' in line and not os.listdir(w + '/logs'), line.strip())
    result('acceptance before recorded',
           open(logs + '/acceptance_0001.before.sha256').read().split() == [dict((r, s) for s, r in PINNED)[ACC], ACC]
           and sha(logs + '/acceptance_0001.before.json') == dict((r, s) for s, r in PINNED)[ACC])
    v4, v41 = count('[t]ools/formal_daemon_v3[.]py'), count('[t]ools/formal_daemon_v3_1[.]py')
    result('watcher v4 misses v3.1; v4.1 sees it', v4 == 0 and v41 == 1, 'v4=%d v4.1=%d' % (v4, v41))
    refused('daemon_running', lambda _: None, 'formal daemon processes: 1')
    before = snapshot(root)
    rc, out = send(local(START, root))
    result('second start refused', rc == 3 and snapshot(root) == before, rc)

    cmp_text = local(COMPARE, root, start=False)
    rc, out = send(cmp_text)
    result('compare: not frozen yet', rc == 2 and 'NOT_FROZEN_YET' in out, rc)
    with open(w + '/frozen/FREEZE_RECORD_f20.json', 'x') as f:
        f.write(json.dumps({'stand_in': True}))
    rc, out = send(cmp_text)
    result('compare: same', rc == 0 and 'SAME' in out, rc)
    with open(os.path.join(w, ACC), 'a') as f:
        f.write('\n')
    rc, out = send(cmp_text)
    result('compare: different', rc == 3 and 'DIFFERENT' in out, rc)
    root2 = world('compare_unrecorded')
    make('w/frozen/FREEZE_RECORD_f20.json')(root2)
    rc, out = send(local(COMPARE, root2, start=False))
    result('compare: nothing recorded', rc == 4 and 'CANNOT_COMPARE' in out, rc)

    for _ in range(90):
        if not count('[t]ools/formal_daemon'):
            break
        time.sleep(1)
    result('stand-in ended by itself', count('[t]ools/formal_daemon') == 0)
    bad = [c for c, ok in RESULTS if not ok]
    print('START_REHEARSAL %s cases=%d failed=%d %s' % ('FAIL' if bad else 'PASS', len(RESULTS), len(bad), bad), flush=True)
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
