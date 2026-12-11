"""CL471 supplement 06: rehearse the one-time start, the watcher's remote command and the acceptance compare on stand-ins, on 142.
Supersedes v1 (never run).

usage: s06_rehearse_start_v2.py R
The exact candidate bytes are sent on stdin to `bash --noprofile --norc -s`, as ssh142.py does.  Only their top assignment lines are
substituted: W and T (into R) and, for the start, PY (a stand-in interpreter; the real daemon is not executed, its constants are the live
paths).  pgrep is the real one, so nothing else that names these programs may run at the same time.  Every stand-in ends by itself;
nothing is signalled; nothing outside R is written; links are never followed.
"""
import hashlib
import importlib.util
import os
import re
import shutil
import stat
import subprocess
import sys
import time

sys.dont_write_bytecode = True
R = os.path.abspath(sys.argv[1])
P = os.path.join(R, 'payload')
LIVE = '/home/thsxw/wf_train'
ACC = 'frozen/acceptance_train-s02-batch-0001-wayformer-full-a2.json'
ANY_DAEMON = '[f]ormal_daemon[^ ]*[.]py'
OTHERS = '[t]rain_entry[.]py|[e]ntry_launcher[.]py|[m]ake_frozen[.]py|[m]ake_config[.]py'
STANDINS = {
    'ok': 'echo "stand-in daemon start; state {} argv=$*"\necho "stand-in conditions A(lzf sums)=False argv=$*"\nexec -a "standin $*" sleep 40\n',
    'dies': 'echo "stand-in daemon start; state {}"\necho "stand-in conditions A(lzf sums)=False"\nexit 1\n',
    'silent': 'exec -a "standin $*" sleep 16\n',
    'no_conditions': 'echo "stand-in daemon start; state {}"\nexec -a "standin $*" sleep 16\n',
    'loop_error': 'echo "stand-in daemon start; state {}"\necho "stand-in conditions A(x)"\necho "stand-in loop error X"\nexec -a "standin $*" sleep 16\n',
}
RESULTS = []


def payload(name):
    with open(os.path.join(P, name), 'rb') as f:
        data = f.read()
    print('INPUT %s %s' % (hashlib.sha256(data).hexdigest(), name), flush=True)
    assert b'\r' not in data, name
    return data.decode('utf-8')


START = payload('deploy_start_v3_1.sh')
COMPARE = payload('s06_acceptance_compare_142_v2.sh')
WATCH = payload('watch_launch_v4_1.sh')
PINNED = [l.split('  ', 1) for l in START.split("<<'PINNED'", 1)[1].split('\nPINNED\n', 1)[0].splitlines()[1:]]
PLACED = [l.split('  ', 1) for l in START.split("<<'PLACED'", 1)[1].split('\nPLACED\n', 1)[0].splitlines()[1:]]
PIN = {rel: s for s, rel in PINNED}


def once(text, old, new):
    assert text.count(old) == 1, (old, text.count(old))
    return text.replace(old, new)


def sha(path):
    with open(path, 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()


def result(case, ok, detail=''):
    RESULTS.append((case, bool(ok)))
    print('START_CASE %-38s %s %s' % (case, 'OK  ' if ok else 'FAIL', str(detail)[:300]), flush=True)


def case(name, fn):
    try:
        fn()
    except Exception as exc:
        result(name, False, 'case error %r' % exc)


def count(pattern):
    p = subprocess.run(['pgrep', '-u', 'thsxw', '-fc', pattern], capture_output=True, text=True)
    return int(p.stdout.strip() or 0)


def quiet(limit=120):
    for _ in range(limit):
        if not count(ANY_DAEMON) and not count(OTHERS):
            return True
        time.sleep(1)
    return False


def world(name, standin='ok'):
    root = os.path.join(R, 'start_worlds', re.sub(r'[^A-Za-z0-9_]', '_', name))  # no blanks, and no '.py' that pgrep could match
    w, t = os.path.join(root, 'w'), os.path.join(root, 't')
    for d in ('configs', 'control', 'entry', 'frozen', 'logs', 'tools'):  # the live layout; no refs, no formal_logs, no train
        os.makedirs(os.path.join(w, d))
    os.makedirs(t)
    for _, rel in PINNED:
        shutil.copyfile(os.path.join(LIVE, rel), os.path.join(w, rel))
    py = os.path.join(root, 'standin_python')
    with open(py, 'x') as f:
        f.write('#!/bin/bash\n' + STANDINS[standin])
    os.chmod(py, 0o755)
    return root


def snapshot(root):
    out = {}
    for d, dirs, files in os.walk(root):  # does not follow links
        for x in dirs + files:
            p = os.path.join(d, x)
            m = os.lstat(p).st_mode
            if stat.S_ISLNK(m):
                out[p] = 'link ' + os.readlink(p)
            elif stat.S_ISREG(m):
                out[p] = sha(p)
            else:
                out[p] = 'type %o' % stat.S_IFMT(m)
    return out


def send(text):
    try:
        p = subprocess.run(['bash', '--noprofile', '--norc', '-s'], input=text, capture_output=True, text=True, timeout=120)
        return p.returncode, p.stdout + p.stderr
    except subprocess.TimeoutExpired:
        return 'timeout', ''


def local(text, root, start=True):
    text = once(text, '\nW=/home/thsxw/wf_train\n', '\nW=%s/w\n' % root)
    text = once(text, '\nT=/tmp3/thsxw_wf\n', '\nT=%s/t\n' % root)
    if start:
        text = once(text, '\nPY=/home/thsxw/cl464/venv310/bin/python\n', '\nPY=%s/standin_python\n' % root)
    return text


def check_refusal(name, root, needle):
    before = snapshot(root)
    rc, out = send(local(START, root))
    same = snapshot(root) == before
    result('refused: ' + name, rc == 3 and 'START_REFUSED' in out and needle in out and same,
           'rc=%s found=%s nothing_written=%s' % (rc, needle in out, same))


def refused(name, prepare, needle):
    def go():
        root = world(name)
        prepare(root)
        check_refusal(name, root, needle)
        if not quiet():  # a guard that failed has started a stand-in; let it end, so the next case is judged by its own reason
            result('refused: %s left a process' % name, False)
    case('refused: ' + name, go)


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


def literals():
    spec = importlib.util.spec_from_file_location('v31', os.path.join(P, 'formal_daemon_v3_1.py'))
    fd = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(fd)  # constants and functions only; main() is not called
    t = re.search(r'^T=(\S+)$', START, re.M).group(1)
    apart = os.path.commonpath([fd.LOGS, fd.OUT]) not in (fd.LOGS, fd.OUT)
    other_disk = os.stat(os.path.dirname(fd.LOGS)).st_dev != os.stat(fd.W).st_dev
    result('unmodified LOGS: value, outside OUT, off /home',
           fd.LOGS == t + '/formal_logs' and apart and other_disk and fd.LOGS + '/formal_daemon_v3_1.log' in WATCH,
           '%s apart=%s other_disk=%s' % (fd.LOGS, apart, other_disk))


def other_process(name, argv0, needle):
    def go():
        root = world(name)
        p = subprocess.Popen([sys.executable, '-c', 'import time;time.sleep(4)', argv0])
        time.sleep(0.5)
        check_refusal(name, root, needle)
        p.wait(timeout=30)
        quiet()
    case(name, go)


def cut_off():
    root = world('cut_off')
    before = snapshot(root)
    text = local(START, root)
    cuts = [int(len(text) * f) for f in (0.25, 0.5, 0.75, 0.97)] + [text.rindex('main "$@"')]
    outs = [send(text[:c]) for c in cuts]
    result('cut-off transfer runs nothing', snapshot(root) == before and not any('START_STEP' in o for _, o in outs), [rc for rc, _ in outs])


def watcher_round(root, script_text):
    m = re.search(r"r=\$\(ssh \$O thsxw@10\.2\.15\.142 '(.*?)' < /dev/null\)", script_text)
    cmd = m.group(1).replace('/tmp3/thsxw_wf', root + '/t')
    reading = subprocess.run(['bash', '-c', cmd], capture_output=True, text=True, timeout=60).stdout.strip()
    path = os.path.join(root, 'watch_copy.sh')
    with open(path, 'x') as f:
        f.write(script_text)
    shell = 'ssh() { case "$*" in *10.4.42.241*) return 0;; *) echo "$STANDIN";; esac; }; export -f ssh; bash "$1" launch "" once'
    p = subprocess.run(['bash', '-c', shell, 'x', path], capture_output=True, text=True, timeout=60, env=dict(os.environ, STANDIN=reading))
    return reading, p.returncode


def positive():
    root = world('positive')
    rc, out = send(local(START, root))
    print(out, flush=True)
    w, logs = root + '/w', root + '/t/formal_logs'
    placed = all(os.path.isfile(os.path.join(w, rel)) and sha(os.path.join(w, rel)) == want for want, rel in PLACED)
    untouched = all(sha(os.path.join(w, rel)) == want for want, rel in PINNED)
    started = rc == 0 and re.search(r'^STARTED pid=\d+ ', out, re.M) and 'CHECKS_OK' in out
    result('positive start', started and placed and untouched, 'rc=%s placed=%s pinned_untouched=%s' % (rc, placed, untouched))
    if not started:
        quiet()
        return
    line = open(logs + '/formal_daemon_v3_1.log').read()
    result('daemon log in the new directory', 'argv=-B tools/formal_daemon_v3_1.py' in line and not os.listdir(w + '/logs'), line.strip())
    result('acceptance before recorded', open(logs + '/acceptance_0001.before.sha256').read().split() == [PIN[ACC], ACC]
           and sha(logs + '/acceptance_0001.before.json') == PIN[ACC])
    reading, wrc = watcher_round(root, WATCH)
    result('v4.1 bytes: remote command and round', ' daemon=1 ' in reading and 'conditions A(' in reading and wrc == 9, '%s rc=%s' % (reading, wrc))
    v4 = count('[t]ools/formal_daemon_v3[.]py')
    result('v4 pattern cannot see v3.1', v4 == 0 and count('[t]ools/formal_daemon_v3_1[.]py') == 1, 'v4=%d' % v4)
    check_refusal('daemon running', root, 'formal daemon processes: 1')
    result('stand-in ended by itself', quiet())
    check_refusal('second start after the daemon has gone', root, 'already exists')
    reading, _ = watcher_round_again(root)
    result('v4.1 reports a gone daemon', ' daemon=0 ' in reading, reading)
    rc, out = send(local(COMPARE, root, start=False))
    result('compare on the start\'s own record', rc == 2 and 'NOT_FROZEN_YET' in out, rc)


def watcher_round_again(root):
    m = re.search(r"r=\$\(ssh \$O thsxw@10\.2\.15\.142 '(.*?)' < /dev/null\)", WATCH)
    cmd = m.group(1).replace('/tmp3/thsxw_wf', root + '/t')
    return subprocess.run(['bash', '-c', cmd], capture_output=True, text=True, timeout=60).stdout.strip(), None


def unconfirmed(kind, needle):
    def go():
        root = world('unconfirmed_' + kind, kind)
        rc, out = send(local(START, root))
        result('unconfirmed: ' + kind, rc == 4 and 'START_UNCONFIRMED: ' + needle in out and 'STARTED pid=' not in out, 'rc=%s' % rc)
        result('unconfirmed: %s ended' % kind, quiet())
    case('unconfirmed: ' + kind, go)


def compare(name, want_rc, word, recorded=True, record=False, edit=None):
    def go():
        root = world('compare_' + name)
        if recorded:
            os.makedirs(root + '/t/formal_logs')
            with open(root + '/t/formal_logs/acceptance_0001.before.sha256', 'x') as f:
                f.write('%s  %s\n' % (PIN[ACC], ACC))
        if record:
            make('w/frozen/FREEZE_RECORD_f20.json')(root)
        p = os.path.join(root, 'w', ACC)
        if edit == 'changed':
            append('w/' + ACC)(root)
        elif edit == 'empty':
            os.truncate(p, 0)  # this stand-in's own copy, as a failed rewrite would leave it
        elif edit == 'missing':
            os.rename(p, p + '.set_aside')
        before = snapshot(root)
        rc, out = send(local(COMPARE, root, start=False))
        result('compare: ' + name, rc == want_rc and word in out and snapshot(root) == before, 'rc=%s' % rc)
    case('compare: ' + name, go)


def main():
    if count(ANY_DAEMON) or count(OTHERS):
        print('START_REHEARSAL_NOT_RUN: a daemon, training or freeze process is running')
        return 1
    print('START %s; pinned %d, placed %d' % (time.strftime('%FT%T%z'), len(PINNED), len(PLACED)), flush=True)
    result('pin list', len(PINNED) == 20 and len(PLACED) == 3)
    case('literals', literals)

    for i, (_, rel) in enumerate(PINNED):
        refused('pinned_%02d_%s' % (i, os.path.basename(rel)[:28]), append('w/' + rel), 'a pinned file differs')
    for name, rel, isdir in (('logs_exists', 't/formal_logs', True), ('write_domain_exists', 't/train', True), ('refs_exists', 'w/refs', True),
                             ('daemon_exists', 'w/tools/formal_daemon_v3_1.py', False), ('checker_exists', 'w/tools/launch_preconditions_v1.py', False),
                             ('manifest_exists', 'w/frozen/frozen_h_manifest_f20.jsonl', False), ('roots_exists', 'w/frozen/frozen_roots_f20.json', False),
                             ('train_roots_exists', 'w/frozen/train_roots_f20.json', False), ('freeze_exists', 'w/frozen/FREEZE_RECORD_f20.json', False)):
        refused(name, make(rel, isdir), 'already exists')
    refused('dangling_link', lambda root: os.symlink(root + '/nowhere', root + '/t/formal_logs'), 'already exists')
    refused('interpreter', lambda root: os.chmod(root + '/standin_python', 0o644), 'interpreter is not executable')
    refused('other_acceptance', make('w/frozen/acceptance_train-s02-batch-0002-wayformer-full.json'), 'acceptance files besides 0001')
    for name, rel in (('old_config', 'w/configs/formal-s20261006-v1.json'), ('old_control', 'w/control/formal-s20261006-v1.stop_request.json'),
                      ('old_log', 'w/logs/formal-s20261006-v1.out')):
        refused(name, make(rel), 'earlier formal launch')
    other_process('old daemon by bare name', 'formal_daemon_v2.py', 'formal daemon processes: 1')
    other_process('training process', 'train_entry.py', 'training, launch or freeze processes: 1')
    other_process('launcher process', 'entry_launcher.py', 'training, launch or freeze processes: 1')
    other_process('freeze process', 'tools/make_frozen.py', 'training, launch or freeze processes: 1')
    case('cut-off', cut_off)
    case('positive', positive)
    quiet()
    unconfirmed('dies', 'daemon pids')
    unconfirmed('silent', 'no start line')
    unconfirmed('no_conditions', 'no first-round conditions line')
    unconfirmed('loop_error', 'the first round reports an error')

    compare('equal, no record', 2, 'NOT_FROZEN_YET')
    compare('equal, record', 0, 'SAME', record=True)
    compare('changed, record', 3, 'DIFFERENT freeze_record=present', record=True, edit='changed')
    compare('changed, no record', 3, 'DIFFERENT freeze_record=absent', edit='changed')
    compare('emptied, no record', 3, 'DIFFERENT freeze_record=absent', edit='empty')
    compare('file missing', 4, 'CANNOT_COMPARE', edit='missing')
    compare('nothing recorded', 4, 'CANNOT_COMPARE', recorded=False, record=True)

    result('no stand-in left', quiet())
    bad = [c for c, ok in RESULTS if not ok]
    print('START_REHEARSAL %s cases=%d failed=%d %s' % ('FAIL' if bad else 'PASS', len(RESULTS), len(bad), bad), flush=True)
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
