"""CL580: release r5 and judge v2 (package v5, built by checks/s20_make_rehearse_r5.py from v4).  CL565 package r4 (built by checks/s19_make_rehearse_package_v4.py from s18_rehearse_package_v3.py; see there what changed): positive and negative rehearsal of every remote shell script, unchanged, in the isolated stand-in world.

usage (through checks/s11_ns_run_v1.sh): s13_rehearse_package_v1.py GROUP      GROUP: switch | release | other
Expectations are in this file, fixed before the first run.  Compared in every case:
  the exit code;  the first word of the last line;  for refusals a fragment of the reason (so that a case cannot pass for another reason);
  the stand-in task directory under /home is as before (but for the .part that v3.1 writes by itself);
  for every refusal and cut-off transfer: the task directory on /tmp3 and the sets of daemon processes are as before, too;
  and what the case's own last function adds.
Substitutions are the world's (see s14_world_lib_v3.py).  Besides: a PATH shim where a case injects a fault, named in the case; the pilot's two
pid literals where a case says so.
Where it stops: at the scripts' own ends.  The chain after the release is s13_rehearse_chain_v1.py.
Not covered: a TERM that a process survives for 30 s (refused beforehand instead), power loss, ssh itself."""
import datetime
import os
import re
import signal
import subprocess
import sys
import time

import s14_world_lib_v3 as w

MIG, STOP, START = 'remote/migrate_v3_2_r2.sh', 'remote/stop_v3_1_r2.sh', 'remote/start_v3_2_r4.sh'
CHECK, REL = 'remote/switch_check_v3_2_r2.sh', 'remote/release_hold_r5.sh'
LOOK = 'checks/s19_preswitch_look_142_v1.sh'
TMPD = '/tmp3/thsxw_wf/formal_tmp'
CMP, PIL = 'checks/s11_acceptance_compare_142_v3.sh', 'remote/stop_pilot2_monitor_v2.sh'
W, T, R, MK, L, XM = w.W, w.T, w.R, w.MK, w.L, w.XM
SUMS = L + '/SHA256SUMS_LZF.txt'
F20 = ('frozen_h_manifest_f20.jsonl', 'frozen_roots_f20.json', 'train_roots_f20.json', 'FREEZE_RECORD_f20.json')
P = w.products(20)
S = dict(main=0, loop=0)


# ---- setups
def must(rel):
    rc, lines = w.send(rel)
    assert rc == 0, (rel, rc, lines[-3:])


def migrated(**kw):
    w.fresh(**kw)
    must(MIG)


def stopped(**kw):
    migrated(**kw)
    must(STOP)


def started(**kw):
    stopped(**kw)
    must(START)


def ready():
    started(prods=P)
    age_line()  # r4


def pilot():
    w.fresh(daemon=False, repack=False)
    rec = w.text('records/s09_leftover_142_1.txt').split('### script\n', 1)[1].split('### processes', 1)[0]
    body = ''.join(m.group(1) + '\n' for m in re.finditer(r'^ +\d+\t(.*)$', rec, re.M))
    assert w.digest(body.encode()) == re.search(r'^([0-9a-f]{64})  ', rec, re.M).group(1)
    d = T + '/pilot2'
    w.put(d + '/code/run_dual.sh', body)
    w.put(d + '/code/pilot_wf2.py', 'raise SystemExit(0)\n')
    w.sh_stdin('cd %s\nnohup setsid bash %s/code/run_dual.sh > %s/run_dual.log 2> /dev/null < /dev/null &' % (d, d, d))
    assert w.wait_for(lambda: w.read(d + '/run_dual.log').count(' end rc=0 ') == 2, 30)
    time.sleep(1.5)
    found = [p for p in w.alive() if w.argv(p) == ['bash', d + '/code/run_dual.sh']]
    parent = {p: int(open('/proc/%d/stat' % p).read().rsplit(')', 1)[1].split()[1]) for p in found}
    mains = [p for p in found if parent[p] not in found]
    assert len(mains) == 1, parent
    S['main'] = mains[0]
    S['loop'] = [p for p in found if parent[p] == mains[0]][0]


def pilot_pins():
    return dict(edit=[('MAIN_PID=2562641', 'MAIN_PID=%d' % S['main']), ('LOOP_PID=2562650', 'LOOP_PID=%d' % S['loop'])])


# ---- changes
def then(*fns):
    def go():
        for f in fns:
            f()
    return go


def put(path, data='x\n'):
    return lambda: w.put(path, data)


def put_home(path, data='x\n'):
    return then(w.room_on_home, put(path, data))


def flip(path):
    return lambda: w.flip(path)


def move(a, b):
    return lambda: os.rename(a, b)


def line(path, s):
    return lambda: w.append(path, s + '\n')


def swap(path, a, b):
    def go():
        s = w.read(path)
        assert a in s, (path, a)
        w.put(path, s.replace(a, b))
    return go


def end_daemon(version=1, sig=signal.SIGKILL):
    def go():
        for p in w.daemons(version):
            os.kill(p, sig)
        assert w.wait_for(lambda: not w.daemons(version), 5)
    return go


def freeze_process(version=1):
    return lambda: [os.kill(p, signal.SIGSTOP) for p in w.daemons(version)] and time.sleep(0.5)


def worker(name):
    def go():
        subprocess.Popen(['/usr/bin/python3', '-c', 'import time; time.sleep(300)', name], start_new_session=True)
        time.sleep(0.5)
    return go


def shim(name, body):
    def go():
        w.put('%s/%s' % (S['shim'], name), '#!/bin/bash\n%s\n' % body, 0o755)  # a directory of this case alone
    return go


def shim_after_exit():
    pid = w.daemons(1)[0]
    shim('pgrep', 'test -d /proc/%d || mkdir -p %s/train\nexec /usr/bin/pgrep "$@"' % (pid, T))()


def small_tmp3():
    w.sh('mount -o remount,size=100g tmpfs /tmp3')


def linked_top():
    os.rename(T, T + '_real')
    os.symlink(T + '_real', T)


def two_v31():
    w.start_v31()


def v31_elsewhere():
    end_daemon()()
    d = '/tmp3/elsewhere'
    w.put(d + '/tools/formal_daemon_v3_1.py', 'import time\nprint("conditions A(", flush=True)\ntime.sleep(300)\n')
    w.start_v31(cwd=d)


def v31_other_log():
    end_daemon()()
    w.start_v31(log=w.LOGS + '/another.log')


def forking_daemon():
    """A daemon with a child of the same command line (a fork before exec): it must count as one.  The fake's bytes then fail the pins."""
    end_daemon()()
    w.room_on_home()
    w.put(W + '/tools/formal_daemon_v3_1.py', 'import os, time\nos.fork()\ntime.sleep(300)\n')
    w.sh_stdin('cd %s\nnohup setsid %s -B tools/formal_daemon_v3_1.py >> %s 2>&1 < /dev/null &' % (W, w.PY, w.OLDLOG))
    assert w.wait_for(lambda: len(w.daemons(1)) == 2, 10)


def second_repack():
    w.sh_stdin('cd %s\nnohup setsid bash %s >> %s/cl471/repack_daemon.log 2>&1 < /dev/null &' % (T, w.REPACK, T))
    assert w.wait_for(lambda: len(w.repackers()) == 2, 10)


def no_repack():
    for p in w.repackers():
        os.kill(p, signal.SIGKILL)
    assert w.wait_for(lambda: not w.repackers(), 5)


def home_read_only():
    w.sh('mount -o remount,ro tmpfs /home')


# ---- last functions: what else must be true
def staging():
    return sorted(n for n in os.listdir(T) if n.startswith('formal_v3_2.staging.'))


def after_migrate():
    root = ['GATES_PASSED.json', 'configs', 'control', 'daemon_state.json', 'frozen', 'logs', 'refs', 'tools']
    return (sorted(os.listdir(R)) == sorted(root) and not staging() and len(w.daemons(1)) == 1
            and w.digest(open(R + '/daemon_state.json', 'rb').read()).startswith('d1e5a613')
            and os.stat(R).st_mode & 0o777 == 0o700
            and open(R + '/tools/formal_daemon_v3_2.py', 'rb').read() == (w.PKG / 'remote/formal_daemon_v3_2.py').read_bytes()
            and open(R + '/tools/make_config_v2.py', 'rb').read() == (w.PKG / 'remote/make_config_v2.py').read_bytes())


def failed_then_again():
    """The ruling's case "migration fails midway": v3.1 and its old state are usable as they were; a second send then works beside the leftover."""
    ok = not os.path.lexists(R) and len(staging()) == 1 and len(w.daemons(1)) == 1
    rc, lines = w.send(MIG)
    return ok and rc == 0 and lines[-1].startswith('MIGRATED') and len(staging()) == 1 and len(w.daemons(1)) == 1


def left_unpublished():
    return len(staging()) == 1 and os.listdir(R) == [] and len(w.daemons(1)) == 1


def after_stop():
    return (not w.daemons(1) and not w.daemons(2) and len(w.repackers()) == 1 and os.path.isfile(w.HOLD)
            and not os.path.exists(SUMS) and not os.path.exists(T + '/train'))


def after_start():
    return (not w.daemons(1) and len(w.daemons(2)) == 1 and os.path.isfile(w.HOLD) and not os.path.exists(SUMS)
            and 'conditions A(lzf sums)=False B(gate1)=True' in w.read(w.NEWLOG) and 'loop error' not in w.read(w.NEWLOG))


def after_start_tmpdir():
    """r3: the daemon's environment holds exactly TMPDIR=TMPD, and TMPD is an empty, real directory of mode 700."""
    pids = w.daemons(2)
    if not (after_start() and len(pids) == 1 and os.path.isdir(TMPD) and not os.path.islink(TMPD)):
        return False
    with open('/proc/%d/environ' % pids[0], 'rb') as f:
        env = [e for e in f.read().split(b'\0') if e.startswith(b'TMPDIR=')]
    return env == [b'TMPDIR=' + TMPD.encode()] and os.stat(TMPD).st_mode & 0o777 == 0o700 and os.listdir(TMPD) == []


def wait_line(age):
    """Append a waiting line to v3.2's log, stamped `age` seconds before now (negative: in the future), as the daemon stamps it."""
    def go():
        stamp = time.strftime('%Y-%m-%dT%H:%M:%S%z', time.localtime(time.time() - age))
        w.append(w.NEWLOG, '%s conditions A(lzf sums)=False B(gate1)=True\n' % stamp)
    return go


def now_line(s):
    return lambda: w.append(w.NEWLOG, '%s %s\n' % (time.strftime('%Y-%m-%dT%H:%M:%S%z'), s))


def fresh_then_passes():
    """CL555 ruling 1 addition 1: after the refusal (already compared: nothing changed), a new waiting line lets the release pass."""
    wait_line(5)()
    rc, lines = w.send(REL)
    return rc == 0 and bool(lines) and lines[-1].startswith('RELEASED ') and after_release()


def line_age():
    lines = [x for x in w.read(w.NEWLOG).splitlines() if x.strip()]
    try:
        return time.time() - datetime.datetime.strptime(lines[-1].split(' ', 1)[0], '%Y-%m-%dT%H:%M:%S%z').timestamp()
    except (IndexError, ValueError):
        return -1.0


def age_line(at_least=155, limit=420):
    """r4 (CL565 A): wait in real time until the newest line of v3.2's log, the daemon's own, is at_least seconds old."""
    end = time.time() + limit
    while time.time() < end:
        if line_age() >= at_least:
            return
        time.sleep(1)
    raise RuntimeError('the newest log line did not reach %d s' % at_least)


def aged_started(**kw):
    started(**kw)
    age_line()


def aged_then_passes():
    """CL565 A: refused for a too new line (already compared: nothing changed); once the line is 155 s old the same script passes."""
    age_line()
    rc, lines = w.send(REL)
    return rc == 0 and bool(lines) and lines[-1].startswith('RELEASED ') and after_release()


def boundary(age):
    """r4: a waiting line stamped 10 s ago, and a date shim (this case's own directory) whose `date +%s` answers stamp + age."""
    def go():
        t = int(time.time()) - 10
        w.append(w.NEWLOG, '%s conditions A(lzf sums)=False B(gate1)=True\n' % time.strftime('%Y-%m-%dT%H:%M:%S%z', time.localtime(t)))
        shim('date', 'case "$*" in\n  "+%%s") echo %d ;;\n  *) exec /usr/bin/date "$@" ;;\nesac' % (t + age))()
    return go


def earlier_loop_error():
    """r4: an old loop error line, then a waiting line 200 s old as the newest line (stamps older than the daemon's line: only the
    newest line and the count of loop errors are read by the release)."""
    t = time.time()
    f = lambda s: time.strftime('%Y-%m-%dT%H:%M:%S%z', time.localtime(s))
    w.append(w.NEWLOG, "%s loop error OSError(28, 'No space left on device')\n" % f(t - 400))
    w.append(w.NEWLOG, '%s conditions A(lzf sums)=False B(gate1)=True\n' % f(t - 200))


def released_and_printed():
    return after_release() and any(x.startswith('LOOP_ERRORS 1 last=[') and x.endswith("loop error OSError(28, 'No space left on device')]")
                                   for x in S.get('lines', []))


def look_judge(expect_pass):
    def last():
        S['look'] = S.get('look', 0) + 1
        path = '/out/preswitch_%d.txt' % S['look']
        w.put(path, '\n'.join(S.get('lines', [])) + '\n')
        j = subprocess.run(['/usr/bin/python3', '-B', '/pkg/checks/s20_preswitch_judge_v2.py', path], stdout=subprocess.PIPE)
        w.put(path + '.judge', j.stdout)
        return (j.returncode == 0) == expect_pass
    return last


def after_release():
    rel = MK + '/HOLD_CL522.released'
    return not os.path.lexists(w.HOLD) and open(rel, 'rb').read() == w.hold_bytes()


def after_pilot():
    d = T + '/pilot2'
    return (not [p for p in w.alive() if w.argv(p) == ['bash', d + '/code/run_dual.sh']]
            and w.read(d + '/run_dual.log').splitlines()[-1] == 'ALL_DONE_DUAL' and os.path.isfile(d + '/stop_mon_dual'))


# ---- cases
cases = []


def case(name, setup, change, script, rc, word, reason='', last=None, **send):
    cases.append(dict(name=name, setup=setup, change=change, script=script, rc=rc, word=word, reason=reason, last=last, send=send))


def switch_cases():
    g, M = w.fresh, 'MIGRATE_REFUSED'
    case('migrate', g, None, MIG, 0, 'MIGRATED', last=after_migrate)
    case('migrate twice', migrated, None, MIG, 3, M, 'exists: ' + R)
    case('migrate hold absent', g, move(w.HOLD, MK + '/elsewhere'), MIG, 3, M, 'not a regular file')
    case('migrate hold other bytes', g, flip(w.HOLD), MIG, 3, M, 'other bytes')
    case('migrate hold is a link', g, then(move(w.HOLD, MK + '/real'), lambda: os.symlink(MK + '/real', w.HOLD)), MIG, 3, M, 'not a regular file')
    case('migrate sums exist', g, put(SUMS), MIG, 3, M, 'exists: ' + SUMS)
    case('migrate sums part exists', g, put(SUMS + '.part'), MIG, 3, M, 'exists: ' + SUMS + '.part')
    case('migrate train exists', g, lambda: os.mkdir(T + '/train'), MIG, 3, M, 'exists: %s/train' % T)
    case('migrate no daemon', g, end_daemon(), MIG, 3, M, 'formal daemon processes: 0')
    case('migrate two daemons', g, two_v31, MIG, 3, M, 'formal daemon processes: 2')
    case('migrate fork child counts as one', g, forking_daemon, MIG, 3, M, 'a pinned file under /home differs')
    for n in ('make_frozen.py', 'make_config.py', 'launch_preconditions_v1.py', 'entry_launcher.py', 'train_entry.py'):
        case('migrate worker ' + n, g, worker(n), MIG, 3, M, 'freeze, launch or training processes')
    case('migrate old state changed', g, flip(W + '/daemon_state.json'), MIG, 3, M, 'other bytes: %s/daemon_state.json' % W)
    case('migrate code changed', g, flip(W + '/entry/train_entry.py'), MIG, 3, M, 'a pinned file under /home differs')
    case('migrate acceptance changed', g, flip('%s/frozen/%s' % (W, w.ACC)), MIG, 3, M, 'other bytes')
    case('migrate second acceptance', g, put_home(W + '/frozen/acceptance_other.json'), MIG, 3, M, 'another acceptance file')
    for n in F20:
        case('migrate f20 ' + n, g, put_home('%s/frozen/%s' % (W, n)), MIG, 3, M, 'exists: %s/frozen/%s' % (W, n))
    case('migrate formal config', g, put_home(W + '/configs/formal-s20261006-v1.json'), MIG, 3, M, 'files of a formal launch')
    case('migrate formal in logs', g, put_home(W + '/logs/formal-s20261006-v1.preconditions.txt'), MIG, 3, M, 'files of a formal launch')
    wait = '2026-11-23T00:00:02+0800 conditions A(lzf sums)=False B(gate1)=True'
    case('migrate log shows A', g, then(line(w.OLDLOG, '2026-11-23T00:00:01+0800 conditions A(lzf sums)=True B(gate1)=True'), line(w.OLDLOG, wait)), MIG, 3, M, 'v3.1 log shows')
    case('migrate log shows a launch', g, then(line(w.OLDLOG, '2026-11-23T00:00:01+0800 launched formal-s20261006-v1 pid 9'), line(w.OLDLOG, wait)), MIG, 3, M, 'v3.1 log shows')
    case('migrate log not waiting', g, line(w.OLDLOG, '2026-11-23T00:00:01+0800 idle check []'), MIG, 3, M, 'newest log line')
    case('migrate TERM ignored', lambda: w.fresh(term_ignored=True), None, MIG, 3, M, 'SIGTERM is ignored or caught')
    case('migrate daemon not asleep', g, freeze_process(), MIG, 3, M, 'never asleep')
    case('migrate /tmp3 low', g, small_tmp3, MIG, 3, M, 'the line is')
    case('migrate top is a link', g, linked_top, MIG, 3, M, 'not a directory')
    case('migrate wrong cwd', g, v31_elsewhere, MIG, 3, M, 'working directory')
    case('migrate wrong log', g, v31_other_log, MIG, 3, M, 'log of')
    case('migrate nvidia-smi fails (shim)', g, shim('nvidia-smi', 'exit 1'), MIG, 3, M, 'nvidia-smi', path_first='/tmp/shim')
    case('migrate write fails midway (EFBIG)', g, None, MIG, 4, 'MIGRATE_INCOMPLETE', 'gate config copy', failed_then_again,
         prefix="trap '' XFSZ; ulimit -f 4; ")
    case('migrate copy fails (shim)', g, shim('cat', 'case "$1" in */refs/autobot*) exit 1;; esac\nexec /usr/bin/cat "$@"'), MIG, 4,
         'MIGRATE_INCOMPLETE', 'reference copy', failed_then_again_shim, path_first='/tmp/shim')
    case('migrate target appears at publish (shim)', g, shim('mv', 'mkdir %s\nexec /usr/bin/mv "$@"' % R), MIG, 4, 'MIGRATE_INCOMPLETE',
         'not published', left_unpublished, path_first='/tmp/shim')
    case('migrate cut off in transfer', g, None, MIG, None, None, half=True)

    s, N = migrated, 'STOP_REFUSED'
    case('stop', s, None, STOP, 0, 'STOPPED_V31', last=after_stop)
    case('stop before migration', g, None, STOP, 3, N, 'migration is not complete')
    case('stop payload changed', s, flip(R + '/tools/make_config_v2.py'), STOP, 3, N, 'migration is not complete')
    case('stop hold absent', s, move(w.HOLD, MK + '/elsewhere'), STOP, 3, N, 'not a regular file')
    case('stop sums exist', s, put(SUMS), STOP, 3, N, 'exists: ' + SUMS)
    case('stop train exists', s, lambda: os.mkdir(T + '/train'), STOP, 3, N, 'exists: %s/train' % T)
    case('stop worker', s, worker('make_frozen.py'), STOP, 3, N, 'freeze, launch or training processes')
    case('stop not asleep', s, freeze_process(), STOP, 3, N, 'never asleep')
    case('stop log shows A', s, then(line(w.OLDLOG, '2026-11-23T00:00:01+0800 conditions A(lzf sums)=True B(gate1)=True'), line(w.OLDLOG, wait)), STOP, 3, N, 'v3.1 log shows')
    case('stop two daemons', s, two_v31, STOP, 3, N, 'formal daemon processes: 2')
    case('stop new log exists', s, put(w.NEWLOG), STOP, 3, N, 'exists: ' + w.NEWLOG)
    case('stop wrong cwd', s, v31_elsewhere, STOP, 3, N, 'working directory')
    case('stop twice', stopped, None, STOP, 3, N, 'formal daemon processes: 0')
    case('stop conditions fail after the exit (shim)', s, shim_after_exit, STOP, 4, 'STOP_UNCONFIRMED', 'after the exit',
         lambda: not w.daemons(1), path_first='/tmp/shim')
    case('stop cut off in transfer', s, None, STOP, None, None, half=True)

    t, A = stopped, 'START_REFUSED'
    case('start', t, None, START, 0, 'STARTED_V32', last=after_start)
    case('start with /home read-only', t, home_read_only, START, 0, 'STARTED_V32', last=after_start)
    case('start r3 sets TMPDIR of the daemon', t, None, START, 0, 'STARTED_V32', last=after_start_tmpdir)
    case('start r3 tmp directory exists', t, lambda: os.mkdir(TMPD), START, 3, A, 'exists: ' + TMPD)
    case('start r4 tmp directory cannot be made (shim)', t, shim('mkdir', 'exit 1'), START, 5, 'START_NOT_STARTED', 'cannot create ' + TMPD,
         path_first='/tmp/shim')
    case('start r4 tmp directory of mode 755 (shim)', t, shim('mkdir', 'exec /usr/bin/mkdir -m 755 -- "$4"'), START, 5, 'START_NOT_STARTED',
         'owner or mode of ' + TMPD, path_first='/tmp/shim')
    case('start r4 daemon without TMPDIR (nohup shim drops it)', t, shim('nohup', 'unset TMPDIR\nexec /usr/bin/nohup "$@"'), START, 4,
         'START_UNCONFIRMED', 'not one TMPDIR in the environment of', path_first='/tmp/shim')
    case('start r4 daemon with two TMPDIR entries (nohup shim)', t, shim('nohup', 'exec /usr/bin/python3 -c \'import ctypes, os, sys\nenv = [k + "=" + v for k, v in os.environ.items()] + ["TMPDIR=" + os.environ.get("TMPDIR", "")]\nargs = ["/usr/bin/nohup"] + sys.argv[1:]\nlibc = ctypes.CDLL(None, use_errno=True)\nA = (ctypes.c_char_p * (len(args) + 1))(*[a.encode() for a in args], None)\nE = (ctypes.c_char_p * (len(env) + 1))(*[e.encode() for e in env], None)\nlibc.execve(b"/usr/bin/nohup", A, E)\nraise SystemExit("execve failed")\' "$@"'), START, 4,
         'START_UNCONFIRMED', 'not one TMPDIR in the environment of', path_first='/tmp/shim')
    case('start r4 daemon with another TMPDIR (nohup shim)', t, shim('nohup', 'export TMPDIR=/tmp3/thsxw_wf/other_tmp\nexec /usr/bin/nohup "$@"'),
         START, 4, 'START_UNCONFIRMED', 'TMPDIR of ', path_first='/tmp/shim')
    case('start while v3.1 runs', s, None, START, 3, A, 'formal daemon processes: 1')
    case('start without migration', g, end_daemon(sig=signal.SIGTERM), START, 3, A, 'no new root')
    case('start payload changed', t, flip(R + '/tools/formal_daemon_v3_2.py'), START, 3, A, 'a file of the new root differs')
    case('start new state changed', t, flip(R + '/daemon_state.json'), START, 3, A, 'a file of the new root differs')
    case('start frozen not empty', t, put(R + '/frozen/x'), START, 3, A, 'not empty')
    case('start extra entry', t, put(R + '/extra'), START, 3, A, 'unexpected entries')
    case('start extra tool', t, put(R + '/tools/extra.py'), START, 3, A, 'unexpected entries')
    case('start root mode 755', t, lambda: os.chmod(R, 0o755), START, 3, A, 'owner or mode')
    case('start part left in new root', t, put(R + '/daemon_state.json.part', ''), START, 3, A, 'daemon_state.json.part')
    case('start hold absent', t, move(w.HOLD, MK + '/elsewhere'), START, 3, A, 'not a regular file')
    case('start sums exist', t, put(SUMS), START, 3, A, 'exists: ' + SUMS)
    case('start train exists', t, lambda: os.mkdir(T + '/train'), START, 3, A, 'exists: %s/train' % T)
    case('start old state changed', t, flip(W + '/daemon_state.json'), START, 3, A, 'other bytes')
    case('start log exists', t, put(w.NEWLOG), START, 3, A, 'exists: ' + w.NEWLOG)
    case('start worker', t, worker('train_entry.py'), START, 3, A, 'freeze, launch or training processes')
    case('start /tmp3 low', t, small_tmp3, START, 3, A, 'the line is')
    case('start twice', started, None, START, 3, A, 'formal daemon processes: 1')
    case('start launch lost (shim)', t, shim('nohup', 'exit 0'), START, 4, 'START_UNCONFIRMED', 'formal daemon processes: 0', path_first='/tmp/shim')
    case('start cut off in transfer', t, None, START, None, None, half=True)


def failed_then_again_shim():
    return failed_then_again()


def release_cases():
    N, ok5, ver5 = 'RELEASE_REFUSED', '%s/%s.ok' % (MK, P[4]), '%s/%s.verified' % (XM, P[4])
    case('release', ready, None, REL, 0, 'RELEASED', last=after_release)
    case('release /home read-only', ready, home_read_only, REL, 0, 'RELEASED', last=after_release)
    case('release only 15 batches', lambda: aged_started(prods=w.products(15)), None, REL, 3, N, 'not batches 0001-0020')
    case('release 19 batches', lambda: aged_started(prods=w.products(19)), None, REL, 3, N, 'not batches 0001-0020')
    dup = P[:19] + ['train-s02-batch-0007-wayformer-full-a2']
    case('release duplicate instead of 0020', lambda: aged_started(prods=dup), None, REL, 3, N, 'not batches 0001-0020')
    case('release 21 with a duplicate', lambda: aged_started(prods=P + dup[-1:]), None, REL, 3, N, 'not batches 0001-0020')
    case('release receipt absent', ready, move(ver5, ver5 + '.aside'), REL, 3, N, '.ok and .verified sets differ')
    case('release receipt not a digest', ready, put(ver5, 'abc\n'), REL, 3, N, 'not a receipt digest')
    case('release FAILED marker', ready, put(MK + '/%s.FAILED' % P[4]), REL, 3, N, 'a FAILED marker')
    case('release job running', ready, put(MK + '/%s.running' % P[4]), REL, 3, N, 'another .running marker')
    case('release stray lzf directory', ready, lambda: os.mkdir(L + '/train-s02-batch-0003-wayformer-full-a9'), REL, 3, N, 'lzf directories differ')
    case('release empty h5', ready, put('%s/%s/0.h5' % (L, P[4]), ''), REL, 3, N, 'absent or empty')
    case('release differences 1', ready, swap(ok5, '"differences": 0', '"differences": 1'), REL, 3, N, '0 differences')
    case('release differences 10', ready, swap(ok5, '"differences": 0', '"differences": 0.5'), REL, 3, N, '0 differences')
    case('release count differs', ready, swap(ok5, '"groups_compared": 34287', '"groups_compared": 342870'), REL, 3, N, "AutoBot's 34287")
    case('release other destination', ready, swap(ok5, '"dst": "', '"dst": "/elsewhere'), REL, 3, N, 'repack destination')
    case('release no repack daemon', ready, no_repack, REL, 3, N, 'repack daemons: 0')
    case('release two repack daemons', ready, second_repack, REL, 3, N, 'repack daemons: 2')
    case('release repack script changed', ready, flip(w.REPACK), REL, 3, N, 'other bytes')
    case('release before the switch', lambda: w.fresh(prods=P), None, REL, 3, N, 'command line of')
    case('release no daemon', ready, end_daemon(2), REL, 3, N, 'formal daemon processes: 0')
    case('release state changed', ready, flip(R + '/daemon_state.json'), REL, 3, N, 'a file of the new root differs')
    case('release frozen not empty', ready, put(R + '/frozen/x'), REL, 3, N, 'not empty')
    case('release hold other bytes', ready, flip(w.HOLD), REL, 3, N, 'other bytes')
    case('release hold absent', ready, move(w.HOLD, MK + '/elsewhere'), REL, 3, N, 'not a regular file')
    case('release name taken', ready, put(MK + '/HOLD_CL522.released'), REL, 3, N, 'exists: ')
    case('release sums exist', ready, put(SUMS), REL, 3, N, 'exists: ' + SUMS)
    case('release train exists', ready, lambda: os.mkdir(T + '/train'), REL, 3, N, 'exists: %s/train' % T)
    case('release worker', ready, worker('make_config_v2.py'), REL, 3, N, 'freeze, launch or training processes')
    alert = '2026-11-23T00:00:01+0800 ALERT PRECONDITION prepare x'
    case('release log shows an alert', ready,
         then(line(w.NEWLOG, alert), line(w.NEWLOG, '2026-11-23T00:00:02+0800 conditions A(lzf sums)=False B(gate1)=True')), REL, 3, N, 'v3.2 log shows')
    case('release r3 newest line 3 h old', ready, wait_line(3 * 3600), REL, 3, N, 's old (the bound is 720 s)')
    case('release r3 newest line 730 s old', ready, wait_line(730), REL, 3, N, 's old (the bound is 720 s)')
    case('release r3 newest line 700 s old passes', ready, wait_line(700), REL, 0, 'RELEASED', last=after_release)
    case('release r3 newest line from the future', ready, wait_line(-3600), REL, 3, N, 'from the future')
    case('release r3 newest line a fresh ENOSPC loop error', ready, now_line("loop error OSError(28, 'No space left on device')"), REL, 3, N,
         'not a waiting line')
    case('release r4 refused as too new, then passes once the line is 155 s old', lambda: started(prods=P), None, REL, 3, N,
         'the newest log line is only', last=aged_then_passes)
    case('release r4 the reproduced case: a loop error, then a fresh waiting line', ready,
         then(now_line("loop error OSError(28, 'No space left on device')"), wait_line(0)), REL, 3, N, 'the newest log line is only')
    case('release r4 line 149 s old (date shim)', ready, boundary(149), REL, 3, N, 'the newest log line is only 149 s old', path_first='/tmp/shim')
    case('release r4 line 151 s old passes (date shim)', ready, boundary(151), REL, 0, 'RELEASED', last=after_release, path_first='/tmp/shim')
    case('release r4 grep returns 2 (shim)', ready, shim('grep', 'case "$*" in\n  *make_frozen*) exit 2 ;;\nesac\nexec /usr/bin/grep "$@"'),
         REL, 3, N, 'or is unreadable', path_first='/tmp/shim')
    case('release r4 daemon stopped (T)', ready, freeze_process(2), REL, 3, N, 'never asleep without a child')
    case('release r4 an earlier loop error, then normal waiting: passes and prints it', ready, earlier_loop_error, REL, 0, 'RELEASED',
         last=released_and_printed)
    case('release /tmp3 low', ready, small_tmp3, REL, 3, N, 'the line is')
    case('release twice', lambda: (ready(), must(REL)), None, REL, 3, N, 'not a regular file')
    case('release rename fails (shim)', ready, shim('mv', 'exit 1'), REL, 4, 'RELEASE_UNCONFIRMED', 'rename failed', path_first='/tmp/shim')
    case('release cut off in transfer', ready, None, REL, None, None, half=True)


def other_cases():
    def groups(*want):
        def last():
            rc, lines = w.send(CHECK)
            got = [x.split()[1] for x in lines if x.startswith(('GROUP', 'NEW_ROOT'))]
            return rc == 0 and got == ['READY' if x else 'NOT_MET' for x in want]
        return last
    case('check waiting', w.fresh, None, CHECK, 0, 'END_SWITCH_CHECK', last=groups(1, 0, 0, 0))
    case('check migrated', migrated, None, CHECK, 0, 'END_SWITCH_CHECK', last=groups(1, 0, 0, 1))
    case('check stopped', stopped, None, CHECK, 0, 'END_SWITCH_CHECK', last=groups(0, 1, 1, 1))
    case('check started', started, None, CHECK, 0, 'END_SWITCH_CHECK', last=groups(0, 0, 0, 1))
    case('check hold absent', stopped, move(w.HOLD, MK + '/elsewhere'), CHECK, 0, 'END_SWITCH_CHECK', last=groups(0, 0, 0, 1))

    acc = (w.PKG / 'records/s11_fixtures/home/thsxw/wf_train/frozen' / w.ACC).read_bytes()
    new, rec = '%s/frozen/%s' % (R, w.ACC), R + '/frozen/FREEZE_RECORD_f20.json'
    case('compare not frozen', migrated, None, CMP, 2, 'NOT_FROZEN_YET')
    case('compare no new root', w.fresh, None, CMP, 4, 'CANNOT_COMPARE')
    case('compare same', migrated, then(put(new, acc), put(rec, '{}')), CMP, 0, 'SAME')
    case('compare written, no record', migrated, put(new, acc), CMP, 2, 'NOT_FROZEN_YET')
    case('compare new differs', migrated, then(put(new, b'{}'), put(rec, '{}')), CMP, 3, 'DIFFERENT')
    case('compare new truncated', migrated, put(new, b''), CMP, 3, 'DIFFERENT')
    case('compare home changed', migrated, flip('%s/frozen/%s' % (W, w.ACC)), CMP, 3, 'DIFFERENT')
    case('compare record without file', migrated, put(rec, '{}'), CMP, 4, 'CANNOT_COMPARE')
    case('compare no before', migrated, move(w.LOGS + '/acceptance_0001.before.sha256', w.LOGS + '/aside'), CMP, 4, 'CANNOT_COMPARE')

    case('preswitch look: all absent before the switch', w.fresh, None, LOOK, 0, 'END_PRESWITCH', last=look_judge(True))
    case('preswitch look: formal_tmp exists', w.fresh, lambda: os.mkdir(T + '/formal_tmp'), LOOK, 0, 'END_PRESWITCH', last=look_judge(False))
    case('preswitch look: after start r4', started, None, LOOK, 0, 'END_PRESWITCH', last=look_judge(False))

    d, N = T + '/pilot2', 'PILOT_STOP_REFUSED'
    case('pilot ends (pids substituted)', pilot, None, PIL, 0, 'PILOT_MONITOR_ENDED', last=after_pilot, send_fn=pilot_pins)
    case('pilot recorded pids absent (no substitution)', pilot, None, PIL, 3, N, 'not exactly the recorded script')
    case('pilot script changed', pilot, flip(d + '/code/run_dual.sh'), PIL, 3, N, "script's bytes differ", send_fn=pilot_pins)
    case('pilot run still going', pilot, worker('pilot_wf2.py'), PIL, 3, N, 'a pilot training process exists', send_fn=pilot_pins)
    case('pilot runs not both rc 0', pilot, swap(d + '/run_dual.log', 'D2_fp32_b128_w4_mig_s2 end rc=0', 'D2_fp32_b128_w4_mig_s2 end rc=1'),
         PIL, 3, N, 'not both recorded', send_fn=pilot_pins)
    case('pilot stop file exists (loop held still)', pilot, lambda: os.kill(S['loop'], signal.SIGSTOP) or os.mkdir(d + '/stop_mon_dual'), PIL, 3, N, 'stop file exists', send_fn=pilot_pins)
    case('pilot cut off in transfer', pilot, None, PIL, None, None, half=True, send_fn=pilot_pins_none)


def pilot_pins_none():
    return {}


def run(c, number):
    S['shim'] = '/tmp/shim_%d' % number
    c['setup']()
    if c['change']:
        c['change']()
    send = dict(c['send'])
    if 'send_fn' in send:
        send.update(send.pop('send_fn')())
    if send.get('path_first'):
        send['path_first'] = S['shim']
    procs =lambda: (w.daemons(1), w.daemons(2), w.repackers())
    before = (w.snapshot(W), w.snapshot(T), procs())
    rc, lines = w.send(c['script'], **send)
    last = lines[-1] if lines else ''
    S['lines'] = lines
    wrong = []
    if c['rc'] is None:  # a cut-off transfer: it does nothing (compared below) and reports no success, whatever bash's rc
        if any(x.startswith(('MIGRATED', 'STOPPED_V31', 'STARTED_V32', 'RELEASED', 'PILOT_MONITOR_ENDED')) for x in lines):
            wrong.append('success word')
    else:
        if rc != c['rc']:
            wrong.append('rc')
        if not last or last.split()[0] != c['word']:
            wrong.append('word')
        if c['reason'] not in last:
            wrong.append('reason')
    if w.snapshot(W) != before[0]:
        wrong.append('/home changed')
    if c['rc'] in (None, 3) or (c['script'] in (CHECK, CMP, LOOK)):
        if w.snapshot(T) != before[1]:
            wrong.append('/tmp3 changed')
        if procs() != before[2]:
            wrong.append('processes changed')
    if c['last'] and not c['last']():
        wrong.append('after-check')
    print('%s %-52s rc=%s/%s word=%s reason=%r wrong=%s | %s'
          % ('OK  ' if not wrong else 'DIFF', c['name'], rc, c['rc'], c['word'], c['reason'][:50], wrong, last[:200]), flush=True)
    return not wrong


if __name__ == '__main__':
    group = sys.argv[1]
    part, parts = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (0, 1)
    {'switch': switch_cases, 'release': release_cases, 'other': other_cases}[group]()
    results = []
    for number, c in enumerate(cases):
        if number % parts != part:
            continue
        try:
            results.append(run(c, number))
        except Exception as exc:
            print('DIFF %-52s harness exception %r' % (c['name'], exc), flush=True)
            results.append(False)
    w.end_all()
    print('PACKAGE_REHEARSAL group=%s part=%d/%d cases=%d of %d differences=%d' % (group, part, parts, len(results), len(cases), results.count(False)))
    raise SystemExit(1 if results.count(False) else 0)
