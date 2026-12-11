"""CL534 part 5 B: the states of watcher v4 as poll4's probe sees them, produced inside WSL.

Each state has its own user, mount and PID namespace, made by exactly rehearse_package_v2.py's chain: private tmpfs at /home, /mnt, /tmp,
/var/tmp, /dev/shm and /run; the mount of / itself read-only (mounts below it keep their own flags); the copies read-only at /mnt/harness.
This account has a real /home/thsxw: inside, it is hidden under the tmpfs.

Before the first write of every state, and once before any state starts, the driver refuses unless confined:
  sandbox_case_v2.py's own check; its own process table and the six private mounts; every other reachable mount that is read-write and
  writable by this account at its top must be in WRITABLE_LISTED; no cgroup that this account could write or end processes through
  (cgroup mounts' roots, this process's own cgroups with their parents, and this account's user@1000 service).
What that chain does NOT close, so no guarantee is claimed: the network, IPC and cgroup namespaces are shared; /dev/mqueue, this account's
terminals under /dev/pts and any file of this account deeper inside a root-owned read-write submount are not shut off.  Nothing here uses them.
A refusal is reported and the run stops: closing a route needs another mount or namespace, which is the reviewer's decision.

Produced by the real installer and the real watcher v4, unedited, each as a process of its own:
  waiting; held by a failed M_X record; held by a malformed record; held after the gate; died by a pin refusal; installer stopped without a PID.
  For the last two an nvidia-smi shim in front of the world's changes one installed start-check script at the moment it is called.
Crafted, only where the real one cannot be had without a signal or days of waiting; each STATE line says how it was made.
Not covered: the owner test [ -O /proc/PID ] (one namespace has one uid); a failing pgrep.

No signal: no process is signalled by this script and none has a time limit that would signal it.  In every world a start check would end
run_failed with a record, so the watcher never reaches its smoke stop.  A state past the backstop ends itself (_exit); when a state's first
process ends, the kernel ends what is left in that namespace and discards its tmpfs.  If a state does not end, the driver reports it and stops.
Outside the namespaces the only writes are the copies in one new /tmp folder, which is left as it is.

Bound: REFERENCES.sha256 beside this file pins three lists (made by the lead at the freeze: `sha256sum` lines named package.sha256,
frozen.sha256, FIXTURES.sha256): the package list O records/rehearsal_01/package.sha256, the sandbox's list rehearsal_02/frozen.sha256 and
the fixture list.  Package, sandbox and fixtures are then checked against those lists.  No digest is typed here.

The probe's externals are observed through PATH shims, so only PATH lookups are seen; rehearse_poll4.py looks for absolute-path commands.

Output, one line each:
  WORLD|probe_sha256|SHA   WORLD|driver_sha256|SHA   WORLD|sandbox_sha256|SHA   WORLD|collector_sha256|SHA or -   WORLD|pin|list|SHA
  CONFINED|compared|mismatches|scope
  STATE|name|expected watch|expected fields that differ from the world's default|how it was made|probe rc|probe stdout as base64
  PROBE_ERR|name|base64
  OBSERVE|name|external calls|calls naming a start-check path|calls the installer's watcher search would find|changes in the private mounts
  WORLD_CHECK|name|compared|mismatches|scope|every mismatch as JSON
  PRODUCED|name|base64 JSON
  COLLECT|name|rc|end marker seen|changes|stdout base64|stderr base64
  WORLD_END|states|failed|probe SHA

usage (in WSL): python3 -I -B wsl_watch_states.py PACKAGE_DIR FROZEN_SANDBOX FIXTURE_DIR PROBE_SH COLLECTOR_SH
                COLLECTOR_SH may be '-'; FIXTURE_DIR is rehearsal_02/fixtures, with frozen.sha256 in the folder above it"""
import ast, base64, faulthandler, hashlib, json, os, re, stat, subprocess, sys, tempfile, time, traceback, types

HARNESS = '/mnt/harness'
FX = HARNESS + '/fixtures'
H = '/home/thsxw/cl417_exposure'
X, Y, W = H + '/mx_r2', H + '/my_r2', H + '/ctl/watch4'
BUS = '00000000_04_00.0'
MY, B2, B3 = 'cl417-my-s20261007-v1', 'cl417-my-smokeb2-s20261007-v1', 'cl417-my-smokeb3-s20261007-v1'
B2_SCRIPT = '%s/scripts/%s/%s/start_241.sh' % (W, BUS, B2)
SMOKE_B2, SMOKE_B3 = H + '/smoke/my_r2_b2/code', H + '/smoke/my_r2_b3/code'
MY_LOG = Y + '/runtime/%s/runs/r/step_log_rank0.jsonl' % MY
BACKSTOP_S, DRIVER_WAIT_S = 300, 360
REFERENCES = ('package.sha256', 'frozen.sha256', 'FIXTURES.sha256')
PACKAGE_FILES = ('watch_241_v4.py', 'install_watch4_241.sh', 'cpu_probe.py', 'SCRIPT_SHA256.json', 'start_241_my_cl526.sh')
PRIVATE = ('/home', '/mnt', '/tmp', '/var/tmp', '/dev/shm', '/run')
WRITABLE_LISTED = ('/dev/mqueue',)
USER_CGROUP = 'user.slice/user-1000.slice/user@1000.service'
PREFLIGHT = 'confinement'
DONE = {'kind': 'main', 'terminal': 'finished'}
FAILED = {'kind': 'finish', 'state': 'run_failed'}
HALF_RECORD = {'kind': 'raw', 'data': '{"state":"comp'}
STAND_IN = 'import sys\nsys.stdin.read()\n'
TOOLS = ('nvidia-smi', 'date', 'pgrep', 'wc', 'grep', 'find', 'head', 'stat', 'df', 'tail', 'tr')  # the probe gets only these
ARGV_DIR, ARGV_LOG, HOOK = '/home/thsxw/.argv', '/home/thsxw/.argv_log', '/home/thsxw/.hook'

# the expectations, written before any run; what a state does not name has the world's default
DEFAULT = {'gpu_query': 'ok', 'job': 'gone', 'entry': 'gone', 'terminal': 'absent', 'steps_stale': 'no', 'watchers': '0', 'my_deployed': 'no',
           'evo_low': 'no', 'watch': 'absent', 'watch_phase': 'none', 'watch_alert': 'none', 'watch_err': 'none', 'watch_stale': 'no',
           'smoke_left': 'no', 'my_job': 'none', 'my_terminal': 'absent', 'my_stale': 'none'}  # M_X's two fixed PIDs do not exist in a namespace
WAITING = {'watchers': '1', 'watch': 'alive', 'watch_phase': 'waiting_mx_end', 'watch_err': 'empty'}
GATE_HELD = {'terminal': 'present', 'watch': 'held', 'watch_phase': 'held', 'watch_alert': 'present', 'watch_err': 'empty'}
DIED = {'terminal': 'present', 'watch': 'gone', 'watch_phase': 'smoke', 'watch_err': 'nonempty'}
UNREADABLE = {'watch': 'unreadable', 'watch_phase': 'unreadable', 'watch_alert': 'unreadable', 'watch_err': 'unreadable'}
LAUNCHED = {'terminal': 'present', 'my_deployed': 'yes', 'watch': 'done', 'watch_phase': 'launched', 'watch_err': 'empty', 'my_job': 'alive', 'my_stale': 'no'}
REAL = 'real installer and watcher'
DEAD = REAL + ', died; crafted '
STATES = (
    ('absent', 'nothing installed', {'watch': 'absent'}),
    ('waiting', REAL, WAITING),
    ('held_failed_record', REAL + ', record by the real job finish', GATE_HELD),
    ('held_malformed_record', REAL + ', half-written record', GATE_HELD),
    ('held_after_gate', REAL + ', start check ends run_failed', {'terminal': 'present', 'watch': 'held', 'watch_phase': 'held', 'watch_err': 'empty'}),
    ('held_still_alive', REAL + '; crafted held state while it lives', dict(WAITING, watch='held', watch_phase='held')),
    ('held_empty_alert', REAL + '; crafted empty alert', dict(WAITING, watch='held', watch_alert='present')),
    ('held_long_why', REAL + '; crafted long alert text', dict(WAITING, watch='held', watch_alert='present')),
    ('held_over_launched', 'crafted launched state with an alert', dict(LAUNCHED, watch='held', watch_alert='present')),
    ('died_pin_refusal', REAL + ', dies by its own pin refusal', DIED),
    ('install_no_pid', 'real installer, stopped by its dry run', {'watch': 'no_pid'}),
    ('no_pid_alive', 'real watcher, started without the installer, so no PID file', dict(WAITING, watch='no_pid')),
    ('watch_pid_garbage', REAL + '; crafted PID file', dict(WAITING, watch='unreadable')),
    ('watch_pid_empty_dead', DEAD + 'empty PID file', DIED),
    ('watch_pid_reused', DEAD + 'other process with its PID', DIED),
    ('watch_unreadable', REAL + '; crafted mode of its folder', dict(UNREADABLE, watchers='1')),
    ('watch_unreadable_dead', DEAD + 'mode of its folder', dict(UNREADABLE, terminal='present')),
    ('ctl_unreadable', 'crafted mode of the control folder', UNREADABLE),
    ('state_malformed', REAL + '; crafted state file', dict(WAITING, watch_phase='unreadable')),
    ('watch_age_below', REAL + '; crafted state time 2340 s', WAITING),
    ('watch_stale', REAL + '; crafted state time 2460 s', dict(WAITING, watch_stale='yes')),
    ('smoke_live_b2', REAL + '; crafted running start check b2', WAITING),
    ('smoke_live_b3', REAL + '; crafted running start check b3', WAITING),
    ('smoke_left_job', DEAD + 'start-check job', dict(DIED, smoke_left='yes')),
    ('smoke_left_b3', DEAD + 'start-check job b3', dict(DIED, smoke_left='yes')),
    ('smoke_left_child', DEAD + 'child of the start-check PID', dict(DIED, smoke_left='yes')),
    ('smoke_orphan', DEAD + 'job that ended and left its child', dict(DIED, smoke_left='unreadable')),
    ('smoke_wait_limit', DEAD + 'orphan with a wait-limit record', dict(DIED, smoke_left='unreadable')),
    ('smoke_unclean', DEAD + 'hold with processes left', dict(DIED, watch='held', watch_phase='held', smoke_left='unreadable')),
    ('smoke_stop_leftover', DEAD + 'card-stop record with its own leftovers', dict(DIED, smoke_left='unreadable')),
    ('smoke_card_stop', DEAD + 'card-stop record before any start', DIED),
    ('smoke_clean', DEAD + 'clean stop', DIED),
    ('smoke_other_tag', DEAD + 'clean stop of b2, ended job b3 without a record', dict(DIED, smoke_left='unreadable')),
    ('smoke_pid_garbage', DEAD + 'start-check PID file', dict(DIED, smoke_left='unreadable')),
    ('smoke_no_pid', DEAD + 'start-check deploy without a PID', dict(DIED, smoke_left='unreadable')),
    ('smoke_dir_unreadable', DEAD + 'mode of the start-check parent folder', dict(DIED, smoke_left='unreadable')),
    ('smoke_tag_dir_unreadable', DEAD + 'mode of the b2 folder', dict(DIED, smoke_left='unreadable')),
    ('arm_dir_unreadable', REAL + '; crafted mode of the arm folder', dict(WAITING, my_job='unreadable')),
    ('deploy_live', REAL + '; crafted deploy without a PID yet', dict(WAITING, my_deployed='yes')),
    ('deploy_dead', DEAD + 'deploy without a PID', dict(DIED, my_deployed='yes', my_job='unreadable')),
    ('launched', 'crafted', LAUNCHED),
    ('launched_after_check', 'crafted, with the start check stopped clean', LAUNCHED),
    ('launched_traceback', 'crafted, with text in watch.err', dict(LAUNCHED, watch_err='nonempty')),
    ('launched_no_log', 'crafted, no step log yet', dict(LAUNCHED, my_stale='none')),
    ('job_gone', 'crafted', dict(LAUNCHED, my_job='gone')),
    ('job_reused', 'crafted, the PID is another script', dict(LAUNCHED, my_job='gone')),
    ('job_pid_garbage', 'crafted', dict(LAUNCHED, my_job='unreadable')),
    ('job_no_pid', 'crafted', dict(LAUNCHED, my_job='unreadable')),
    ('job_code_absent', 'crafted, launched without a code folder', dict(LAUNCHED, my_deployed='no', my_job='unreadable', my_stale='none')),
    ('job_terminal', 'crafted', dict(LAUNCHED, my_job='gone', my_terminal='present')),
    ('job_age_below', 'crafted, log time 1740 s', LAUNCHED),
    ('job_stale', 'crafted, log time 1860 s', dict(LAUNCHED, my_stale='yes')),
    ('job_runtime_unreadable', 'crafted, mode of the runtime folder', dict(LAUNCHED, my_stale='unreadable')),
)
sha = lambda b: hashlib.sha256(b).hexdigest()
b64 = lambda b: base64.b64encode(b).decode('ascii')
KEEP = []  # the stand-ins end when their stdin closes, so their objects must live as long as the state
RESTORE = []  # modes changed inside the state's tmpfs, put back before the collector runs
FACTS = {}


def stop(text):
    print('STOP: %s' % text, flush=True)
    sys.exit(3)


def rd(path):
    with open(path, 'rb') as f:
        return f.read()


# ---------------------------------------------------------------- inside one namespace
def routes_outside():
    """(ok, text) for each mount and cgroup path looked at.  Reads mount tables and the modes of named paths, lists nothing."""
    own = {os.stat(p).st_dev for p in PRIVATE}
    out, cgroup_mounts = [], set()
    for row in rd('/proc/self/mountinfo').decode('utf-8', 'replace').splitlines():
        part = row.split()
        point = re.sub(r'\\([0-7]{3})', lambda m: chr(int(m.group(1), 8)), part[4])
        kind = part[part.index('-') + 1]
        try:
            device = os.stat(point).st_dev
        except (FileNotFoundError, NotADirectoryError, PermissionError):
            continue  # hidden under a private mount, or not reachable by this account
        if device in own:
            continue
        if kind in ('cgroup', 'cgroup2'):
            cgroup_mounts.add(point)
        ok = point in WRITABLE_LISTED or bool(os.statvfs(point).f_flag & os.ST_RDONLY) or not os.access(point, os.W_OK)
        out.append((ok, '%s (%s) is a writable mount outside the written list' % (point, kind)))
    rels = {USER_CGROUP}
    for row in rd('/proc/self/cgroup').decode('utf-8', 'replace').splitlines():
        rels.add(row.split(':', 2)[2].strip('/'))
    for mount in sorted(cgroup_mounts):
        folders = {mount}
        for rel in rels:
            parts = [x for x in rel.split('/') if x and x != '..']
            folders.update('/'.join([mount] + parts[:i]) for i in range(1, len(parts) + 1))
        for folder in sorted(folders):
            if not os.path.isdir(folder):
                continue
            read_only = bool(os.statvfs(folder).f_flag & os.ST_RDONLY)
            for path in [folder] + ['%s/%s' % (folder, n) for n in ('cgroup.kill', 'cgroup.freeze', 'cgroup.procs', 'freezer.state')]:
                if os.path.exists(path):
                    out.append((read_only or not os.access(path, os.W_OK), '%s is a cgroup route this account can write' % path))
    return out


def confinement_problems():
    """Read-only checks, before the first write.  -> count compared, every mismatch."""
    checks = []
    try:
        checks.append((os.getpid() == 1 and os.readlink('/proc/self') == '1', 'not the first process of a PID namespace with its own /proc'))
        checks.append((os.getuid() == 1000, 'uid %d' % os.getuid()))
        checks.append((not os.path.exists('/mnt/d'), '/mnt/d is visible'))
        for p in PRIVATE:
            checks.append((os.path.ismount(p), '%s is not a mount of its own' % p))
        checks.append((os.listdir('/home') == ['thsxw'] and not os.listdir('/home/thsxw'), '/home is not the empty private one'))
        checks.append((not os.listdir('/tmp'), '/tmp is not the empty private one'))
        checks.append((sorted(os.listdir('/mnt')) == ['evo', 'harness'], '/mnt is not the private one'))
        checks.append((os.stat('/home/thsxw').st_dev == os.stat('/home').st_dev, '/home/thsxw is on another mount'))
        checks.append((os.stat('/mnt/evo/thsxw').st_dev == os.stat('/mnt').st_dev, '/mnt/evo/thsxw is on another mount'))
        checks.append((os.stat('/home').st_dev != os.stat('/').st_dev, '/home is the root file system'))
        for p in ('/', HARNESS, FX):
            checks.append((bool(os.statvfs(p).f_flag & os.ST_RDONLY), '%s is writable' % p))
        checks.append((not os.access(HARNESS, os.W_OK), 'the copies are writable'))
        checks += routes_outside()
    except Exception as exc:
        checks.append((False, 'not checked: %r' % (exc,)))
    return len(checks), [text for ok, text in checks if not ok]


def sandbox_definitions():
    """sandbox_case_v2.py up to its top-level run: the world builder, the job's record writer and its isolation check."""
    path = HARNESS + '/sandbox_case_v2.py'
    tree = ast.parse(rd(path))
    cut = [i for i, n in enumerate(tree.body) if isinstance(n, ast.If) and ast.unparse(n.test) == 'not isolated()']
    if len(cut) != 1:
        sys.exit('STOP: the sandbox has another form')
    mod = types.ModuleType('sandbox_definitions')
    mod.__file__ = path
    keep = sys.argv
    world = {'job_end': {B2: 'run_failed', B3: 'run_failed'}}  # a record, so never a smoke stop
    sys.argv = [path, FX, json.dumps({'world': world})]
    try:
        exec(compile(ast.Module(body=tree.body[:cut[0]], type_ignores=[]), path, 'exec'), mod.__dict__)
    finally:
        sys.argv = keep
    return mod


def need(ok, what):
    if not ok:
        raise RuntimeError(what)


def until(test, limit, what):
    t0 = time.monotonic()
    while not test():
        need(time.monotonic() - t0 < limit, '%s: not within %d s' % (what, limit))
        time.sleep(0.25)


def ended(pid):
    """The process has ended and is reaped (this first process adopts what the installer leaves).  Sends nothing."""
    try:
        return os.waitpid(pid, os.WNOHANG)[0] == pid
    except ChildProcessError:
        return not os.path.exists('/proc/%d' % pid)


def shut(path):
    """A mode without any right, inside the state's tmpfs."""
    RESTORE.append((path, stat.S_IMODE(os.stat(path).st_mode)))
    os.chmod(path, 0)


def aged(path, seconds):
    then = time.time() - seconds
    os.utime(path, (then, then))


def install(S, record=None, change_when=None, dry_stops=False):
    KEEP.append(S.MX('alive'))
    if record:
        S.write_record(record)
    env = dict(S.BASE_ENV)
    if change_when:
        S.put(HOOK + '/nvidia-smi',
              '#!/usr/bin/python3 -IBS\n'
              'import os, sys\n'
              'mark, target, once = %r, %r, %r\n'
              'if os.path.exists(mark) and os.path.exists(target) and not os.path.exists(once):\n'
              '    os.chmod(target, 0o644)\n'
              '    with open(target, "ab") as f:\n'
              '        f.write(b"# changed\\n")\n'
              '    open(once, "x").close()\n'
              'real = %r\n'
              'os.execv(real, [real] + sys.argv[1:])\n' % (change_when, B2_SCRIPT, HOOK + '/once', S.SHIM + '/nvidia-smi'), 0o755)
        env['PATH'] = HOOK + ':' + env['PATH']
    r = subprocess.run(['/usr/bin/bash', '--noprofile', '--norc', '-s'], env=env, input=rd(HARNESS + '/package/install_watch4_241.sh'),
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    out = r.stdout.decode('utf-8', 'replace')
    FACTS.update(installer_rc=r.returncode, installer_stdout=out, installer_stderr=r.stderr.decode('utf-8', 'replace'))
    need('installed 6 files as bound' in out, 'the installer installed nothing')
    if dry_stops:
        need(r.returncode == 3 and 'STOP: dry run' in out, 'the installer did not stop at its dry run')
    else:
        need(r.returncode == 0, 'installer rc %d' % r.returncode)


def until_waiting(S):
    until(lambda: 'mx_checked' in (S.text_of(W + '/state.json') or ''), 30, 'the watcher waits')


def waiting(S):
    install(S)
    until_waiting(S)


def watcher_exited(S, limit=30):
    pid = int(S.text_of(W + '/watch.pid'))
    until(lambda: ended(pid), limit, 'the watcher exits')


def pin_refused(S):
    install(S, DONE, change_when=W + '/watch.log')  # the first card query after watch_start is the watcher's own
    watcher_exited(S)
    need('script SHA differs' in (S.text_of(W + '/watch.err') or ''), 'the watcher did not die by its pin refusal')


def watcher_without_pid_file(S):
    KEEP.append(S.MX('alive'))
    S.preinstall(4)
    S.put(W + '/watch.err', '')
    KEEP.append(subprocess.Popen(['/usr/bin/python3', '-B', '-I', W + '/watch_241_v4.py', W], env=dict(S.BASE_ENV), cwd=W,
                                 stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL))
    until_waiting(S)


def edit_state(S, **values):
    state = json.loads(S.text_of(W + '/state.json'))
    state['my'].update(values)
    S.rewrite(W + '/state.json', json.dumps(state, indent=1, sort_keys=True).encode())


def dead_pid():
    p = subprocess.Popen(['/usr/bin/true'], stdin=subprocess.DEVNULL)
    p.wait()
    return p.pid


def stand_in(S, script):
    S.put(script, STAND_IN)
    p = subprocess.Popen(['/usr/bin/python3', '-B', '-I', '-S', script], stdin=subprocess.PIPE, stdout=subprocess.DEVNULL)
    KEEP.append(p)
    until(lambda: script.encode() in rd('/proc/%d/cmdline' % p.pid).split(b'\0'), 10, 'the stand-in starts')
    return p.pid


def smoke_job(S, code):
    S.put(code + '/job/job.pid', '%d\n' % stand_in(S, code + '/job_formal_local.py'))


def smoke_child(S, code):
    """A process that is not the job has the PID in job.pid; a child of it carries a start-check path."""
    child, parent = code + '/entry_launcher.py', H + '/other/parent.py'
    S.put(child, STAND_IN)
    S.put(parent, 'import subprocess, sys\n'
                  'c = subprocess.Popen([sys.executable, "-B", "-I", "-S", %r], stdin=subprocess.PIPE, stdout=subprocess.DEVNULL)\n'
                  'print(c.pid, flush=True)\n'
                  'sys.stdin.read()\n'
                  'c.stdin.close()\n'
                  'c.wait()\n' % child)
    p = subprocess.Popen(['/usr/bin/python3', '-B', '-I', '-S', parent], stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    KEEP.append(p)
    need(p.stdout.readline().strip().isdigit(), 'the child did not start')
    S.put(code + '/job/job.pid', '%d\n' % p.pid)


def parent_of(pid):
    return int(rd('/proc/%d/stat' % pid).decode('ascii', 'replace').rsplit(')', 1)[1].split()[1])


def smoke_orphan(S, code):
    """As job_formal_local.py:483 and the end of its wait: the job starts the entry in a session of its own and ends; the entry lives."""
    child, job = code + '/entry_launcher.py', code + '/job_formal_local.py'
    S.put(child, STAND_IN)
    S.put(job, 'import subprocess, sys\n'
               'c = subprocess.Popen([sys.executable, "-B", "-I", "-S", %r], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)\n'
               'print(c.pid, flush=True)\n' % child)
    p = subprocess.Popen(['/usr/bin/python3', '-B', '-I', '-S', job], stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    KEEP.append(p)  # the child inherits this stdin, so it lives until the state ends
    line = p.stdout.readline().strip()
    need(line.isdigit(), 'the orphan did not start')
    entry = int(line)
    p.wait()
    until(lambda: parent_of(entry) == 1, 10, 'the child is orphaned')
    need(child.encode() in rd('/proc/%d/cmdline' % entry).split(b'\0'), 'the orphan is not the entry')
    FACTS['orphan'] = {'job': p.pid, 'entry': entry, 'entry_parent': 1}
    S.put(code + '/job/job.pid', '%d\n' % p.pid)


def smoke_dead(S, code, text=None):
    S.put(code + '/job/job.pid', '%d\n' % dead_pid() if text is None else text)


def smoke_record(S, code, state, started, **more):
    row = dict(dict({'reason': 'crafted', 'result': None}, **more), state=state, started_runs=list(started))
    S.put(code + '/job/terminal.json', json.dumps(row, sort_keys=True) + '\n', 0o444)


def real_smoke_pid(S):
    """The probe's path of the start check's PID, against what the real start script left."""
    said = [x.split('=', 1)[1] for x in (S.text_of('%s/start_%s.out' % (W, B2)) or '').splitlines() if x.startswith('job_pid=')]
    found = (S.text_of(SMOKE_B2 + '/job/job.pid') or '').strip()
    FACTS['real_smoke_pid'] = {'path': SMOKE_B2 + '/job/job.pid', 'start_script_said': said, 'file': found}
    need(said == [found], 'the real start script left its PID elsewhere')


def launched(S, job='alive', log=True, err=''):
    """What watcher v4 and the start script leave after a launch, in the watcher's own formats."""
    KEEP.append(S.MX('gone'))
    S.write_record(DONE)
    S.preinstall(4)
    code = Y + '/code'
    script = code + '/job_formal_local.py'
    if job == 'alive':
        pid = stand_in(S, script)
    elif job == 'no_code':
        pid = dead_pid()
    else:
        S.put(script, STAND_IN)
        pid = stand_in(S, script + '.copy/job_formal_local.py') if job == 'reused' else dead_pid()
    if job not in ('no_pid', 'no_code'):
        S.put(code + '/job/job.pid', 'garbage\n' if job == 'garbage' else '%d\n' % pid)
    if job != 'no_code':
        if log:
            S.put(MY_LOG, '{}\n' * 3)
        else:
            os.makedirs(Y + '/runtime/' + MY)
    stamp = time.strftime('%Y-%m-%dT%H:%M:%S%z')
    state = {'cards': {'00000000:04:00.0': {'free': 23453, 'own': [], 'others': [4321], 'mps': 0, 'qualifies': True}}, 'cards_t': stamp,
             'my': {'phase': 'launched', 'job_pid': str(pid), 'launched_at': stamp, 'bus': '00000000:04:00.0', 'run_id': MY,
                    'mx_terminal': json.loads(rd(X + '/code/job/terminal.json'))}}
    S.put(W + '/state.json', json.dumps(state, indent=1, sort_keys=True))
    S.put(W + '/watch.pid', '%d\n' % dead_pid())
    S.put(W + '/watch.err', err)


def make(S, name):
    if name == 'absent':
        return
    if name == 'ctl_unreadable':
        shut(H + '/ctl')
    elif name == 'waiting':
        waiting(S)
    elif name in ('held_failed_record', 'held_malformed_record'):
        install(S, FAILED if name == 'held_failed_record' else HALF_RECORD)
        watcher_exited(S)
    elif name == 'held_after_gate':
        install(S, DONE)
        watcher_exited(S, 180)  # the watcher's own 30 s look at the start check is real time here
        real_smoke_pid(S)
    elif name == 'held_still_alive':
        waiting(S)
        edit_state(S, phase='held', why='crafted: held while the process lives')
    elif name == 'held_empty_alert':
        waiting(S)
        S.put(W + '/ALERT_crafted', '')
    elif name == 'held_long_why':
        waiting(S)
        S.put(W + '/ALERT_crafted', time.strftime('%Y-%m-%dT%H:%M:%S%z') + ' crafted: long \u00e9\t' + 'x' * 300 + '\nsecond line\n')
    elif name == 'held_over_launched':
        launched(S)
        S.put(W + '/ALERT_crafted', time.strftime('%Y-%m-%dT%H:%M:%S%z') + ' crafted: an alert beside a launched state\n')
    elif name == 'died_pin_refusal':
        pin_refused(S)
    elif name == 'install_no_pid':
        install(S, change_when=W, dry_stops=True)  # the first card query after the folder exists is the dry run's
    elif name == 'no_pid_alive':
        watcher_without_pid_file(S)
    elif name == 'watch_pid_garbage':
        waiting(S)
        S.rewrite(W + '/watch.pid', b'garbage\n')
    elif name == 'watch_pid_empty_dead':
        pin_refused(S)
        S.rewrite(W + '/watch.pid', b'')
    elif name == 'watch_pid_reused':
        pin_refused(S)
        S.rewrite(W + '/watch.pid', b'%d\n' % stand_in(S, H + '/other/reused.py'))
    elif name == 'watch_unreadable':
        waiting(S)
        shut(W)
    elif name == 'watch_unreadable_dead':
        pin_refused(S)
        shut(W)
    elif name == 'state_malformed':
        waiting(S)
        S.rewrite(W + '/state.json', b'{\n "my": {\n')
    elif name in ('watch_age_below', 'watch_stale'):
        waiting(S)
        aged(W + '/state.json', 2340 if name == 'watch_age_below' else 2460)
    elif name in ('smoke_live_b2', 'smoke_live_b3'):
        waiting(S)
        smoke_job(S, SMOKE_B2 if name == 'smoke_live_b2' else SMOKE_B3)
    elif name in ('smoke_left_job', 'smoke_left_b3'):
        pin_refused(S)
        smoke_job(S, SMOKE_B2 if name == 'smoke_left_job' else SMOKE_B3)
    elif name == 'smoke_left_child':
        pin_refused(S)
        smoke_child(S, SMOKE_B2)
    elif name == 'smoke_orphan':
        pin_refused(S)
        smoke_orphan(S, SMOKE_B2)
    elif name == 'smoke_wait_limit':
        pin_refused(S)
        smoke_orphan(S, SMOKE_B2)
        smoke_record(S, SMOKE_B2, 'run_wait_limit_passed', [B2])
    elif name == 'smoke_unclean':
        pin_refused(S)
        smoke_orphan(S, SMOKE_B2)
        smoke_record(S, SMOKE_B2, 'run_failed', [B2])  # the saved unclean stop outweighs the record
        edit_state(S, phase='held', why='crafted: smoke processes left', smoke_tag='b2', smoke_stopped_clean=False)
    elif name == 'smoke_stop_leftover':
        pin_refused(S)
        smoke_dead(S, SMOKE_B2)
        smoke_record(S, SMOKE_B2, 'stopped_card', [B2], reason='own_process', stops={'own_process': ['crafted']})
    elif name == 'smoke_card_stop':
        pin_refused(S)
        smoke_dead(S, SMOKE_B2)
        smoke_record(S, SMOKE_B2, 'stopped_card', [], reason='own_process', stops={'own_process': ['crafted']})
    elif name == 'smoke_clean':
        pin_refused(S)
        edit_state(S, smoke_tag='b2', smoke_stopped_clean=True)
        smoke_dead(S, SMOKE_B2)
    elif name == 'smoke_other_tag':
        pin_refused(S)
        edit_state(S, smoke_tag='b2', smoke_stopped_clean=True)
        smoke_dead(S, SMOKE_B3)
    elif name == 'smoke_pid_garbage':
        pin_refused(S)
        edit_state(S, smoke_tag='b2', smoke_stopped_clean=True)
        smoke_dead(S, SMOKE_B2, 'garbage\n')
    elif name == 'smoke_no_pid':
        pin_refused(S)
        S.put(SMOKE_B2 + '/entry_launcher.py', STAND_IN)
    elif name in ('smoke_dir_unreadable', 'smoke_tag_dir_unreadable'):
        pin_refused(S)
        smoke_job(S, SMOKE_B2)
        shut(H + '/smoke' if name == 'smoke_dir_unreadable' else H + '/smoke/my_r2_b2')
    elif name == 'arm_dir_unreadable':
        waiting(S)
        shut(Y)
    elif name in ('deploy_live', 'deploy_dead'):
        if name == 'deploy_live':
            waiting(S)
        else:
            pin_refused(S)
        S.put(Y + '/code/train_entry.py', STAND_IN)
    elif name == 'launched':
        launched(S)
    elif name == 'launched_after_check':
        launched(S)
        edit_state(S, smoke_tag='b2', smoke_stopped_clean=True)
        smoke_dead(S, SMOKE_B2)
    elif name == 'launched_traceback':
        launched(S, err='Traceback (most recent call last):\n')
    elif name == 'launched_no_log':
        launched(S, log=False)
    elif name == 'job_gone':
        launched(S, 'gone')
    elif name == 'job_reused':
        launched(S, 'reused')
    elif name == 'job_pid_garbage':
        launched(S, 'garbage')
    elif name == 'job_no_pid':
        launched(S, 'no_pid')
    elif name == 'job_code_absent':
        launched(S, 'no_code')
    elif name == 'job_terminal':
        launched(S, 'gone')
        S.put(Y + '/code/job/terminal.json', json.dumps({'state': 'run_failed', 'reason': 'crafted', 'result': None}) + '\n', 0o444)
    elif name in ('job_age_below', 'job_stale'):
        launched(S)
        aged(MY_LOG, 1740 if name == 'job_age_below' else 1860)
    elif name == 'job_runtime_unreadable':
        launched(S)
        shut(Y + '/runtime')
    else:
        raise ValueError(name)


def probe_tools(S):
    """The probe's only PATH: each tool writes its argv down and becomes the real tool, or the world's shim."""
    for name in TOOLS:
        real = '%s/%s' % (S.SHIM, name) if name in ('nvidia-smi', 'df') else '/usr/bin/' + name
        S.put('%s/%s' % (ARGV_DIR, name),
              '#!/usr/bin/python3 -IBS\n'
              'import json, os, sys\n'
              'with open(%r, "a") as f:\n'
              '    f.write(json.dumps([%r] + sys.argv[1:]) + "\\n")\n'
              'os.execv(%r, [%r] + sys.argv[1:])\n' % (ARGV_LOG, name, real, name), 0o755)
    S.put(ARGV_LOG, '')


def private_tree():
    """Every entry of the private mounts by lstat only (the H5 stand-ins are sparse and huge); a write cannot keep the change time."""
    out = {}

    def note(path):
        try:
            s = os.lstat(path)
            out[path] = [s.st_mode, s.st_ino, s.st_size, s.st_mtime_ns, s.st_ctime_ns]
        except OSError as exc:
            out[path] = [type(exc).__name__]

    for root in PRIVATE:
        note(root)
        for base, dirs, names in os.walk(root):
            for n in dirs + names:
                note(os.path.join(base, n))
    out.pop(ARGV_LOG, None)
    return out


def changed_between(before, after):
    return sorted(k for k in set(before) | set(after) if before.get(k) != after.get(k))


def collect(S, name):
    for path, mode in reversed(RESTORE):
        os.chmod(path, mode)
    before = private_tree()
    c = subprocess.run(['/usr/bin/bash', '--noprofile', '--norc', '-s'], env=dict(S.BASE_ENV), input=rd(HARNESS + '/collector.sh'),
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    changed = changed_between(before, private_tree())
    end = any(ln.startswith(b'COLLECT_END|') for ln in c.stdout.splitlines())
    print('COLLECT|%s|%d|%d|%d|%s|%s' % (name, c.returncode, end, len(changed), b64(c.stdout), b64(c.stderr)), flush=True)
    for path in changed:
        print('COLLECT_CHANGED|%s|%s' % (name, path), flush=True)
    return c.returncode == 0 and end and not changed


def inner(name):
    found = [(how, want) for n, how, want in STATES if n == name]
    if name != PREFLIGHT and len(found) != 1:
        sys.exit('STOP: no state %r' % name)
    compared, problems = confinement_problems()
    if problems:
        sys.exit('STOP: not confined (compared %d, mismatches %d): %s' % (compared, len(problems), '; '.join(problems)))
    faulthandler.dump_traceback_later(BACKSTOP_S, exit=True)
    S = sandbox_definitions()
    if not S.isolated():
        sys.exit('STOP: not in the isolated namespace')
    if name == PREFLIGHT:
        print('CONFINED|%d|0|private mounts, reachable mounts at their tops, named cgroup paths; listed and not shut off: %s'
              % (compared + 1, ' '.join(WRITABLE_LISTED + ('/dev/pts', 'network', 'IPC', 'cgroup namespace'))), flush=True)
        return 0
    how, want = found[0]
    failed = False
    try:
        S.build_world()
        S.put(X + '/runtime/r/step_log_rank0.jsonl', '{}\n' * 3)
        probe_tools(S)
        make(S, name)
        before = private_tree()
        r = subprocess.run(['/usr/bin/bash', '--noprofile', '--norc', '-s'], env=dict(S.BASE_ENV, PATH=ARGV_DIR), input=rd(HARNESS + '/probe.sh'),
                           stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        changed = changed_between(before, private_tree())
        calls = [json.loads(x) for x in (S.text_of(ARGV_LOG) or '').splitlines()]
        smoke_named = [c for c in calls if any('/smoke/' in a or 'my_r2_b' in a for a in c)]
        watcher_named = [c for c in calls if any('watch_241' in a for a in c)]
        poll2 = subprocess.run(['/usr/bin/pgrep', '-u', 'thsxw', '-f', 'watch_241'], env=dict(S.BASE_ENV), stdin=subprocess.DEVNULL,
                               stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        fields = ','.join('%s=%s' % (k, want[k]) for k in sorted(want))
        print('STATE|%s|%s|%s|%s|%d|%s' % (name, want['watch'], fields, how, r.returncode, b64(r.stdout)), flush=True)
        print('PROBE_ERR|%s|%s' % (name, b64(r.stderr)), flush=True)
        print('OBSERVE|%s|%d|%d|%d|%d' % (name, len(calls), len(smoke_named), len(watcher_named), len(changed)), flush=True)
        lines = r.stdout.decode('utf-8', 'replace').splitlines()
        wanted = ['%s=%s' % (k, v) for k, v in dict(DEFAULT, **want).items() if k != 'gpu_query'] + ['probe_end']
        bad = [{'line': x, 'times': lines.count(x)} for x in wanted if lines.count(x) != 1]
        bad += [{'changed': p} for p in changed]
        bad += [{'start-check path on argv': c} for c in smoke_named]
        bad += [{'the installer would find this call': c} for c in watcher_named]
        if not calls:
            bad.append({'external calls': 0})
        if r.returncode:
            bad.append({'probe rc': r.returncode})
        if r.stderr:
            bad.append({'probe stderr': r.stderr.decode('utf-8', 'replace')})
        if poll2.returncode not in (0, 1) or 'watchers=%d' % len(poll2.stdout.split()) not in lines:
            bad.append({"poll2's own pattern": [poll2.returncode, len(poll2.stdout.split())]})
        failed = bool(bad)
        print('WORLD_CHECK|%s|%d|%d|%s|%s' % (name, len(wanted) + 7, len(bad),
                                              "printed fields, effects in the private mounts, argv of PATH lookups, rc, stderr, poll2's count",
                                              json.dumps(bad, sort_keys=True).replace('|', '/')), flush=True)
        kept = {'changed': changed, 'calls': calls}
        kept.update(FACTS)
        if os.path.isdir(W) and os.access(W, os.R_OK | os.X_OK):
            for n in sorted(os.listdir(W)):
                if n.startswith(('ALERT', 'state.json', 'watch.err', 'watch.log', 'watch.pid')):
                    kept[n] = S.text_of('%s/%s' % (W, n))
        print('PRODUCED|%s|%s' % (name, b64(json.dumps(kept, sort_keys=True).encode())), flush=True)
        if os.path.exists(HARNESS + '/collector.sh') and not collect(S, name):
            failed = True
    except Exception as exc:
        failed = True
        print('WORLD_FAIL|%s|%s' % (name, b64(json.dumps({'error': repr(exc), 'traceback': traceback.format_exc(), 'facts': FACTS}).encode())), flush=True)
    return 1 if failed else 0


# ---------------------------------------------------------------- the driver
def listed(data, what):
    out = {}
    for ln in data.decode('utf-8').splitlines():
        if not ln.strip():
            continue
        digest, name = ln.split(None, 1)
        name = name.lstrip('*').strip()
        if name.startswith('./'):
            name = name[2:]
        if name.startswith('/') or '..' in name.split('/') or name in out or not re.fullmatch('[0-9a-f]{64}', digest):
            stop('%s: bad or repeated line for %r' % (what, name))
        out[name] = digest
    return out


def planned_copies(package, sandbox, fixtures, probe, collector):
    """Every byte that will be copied, checked before the first write.  -> the copies, the three pins."""
    me = os.path.abspath(__file__)
    plan = {'wsl_watch_states.py': rd(me)}
    pins = listed(rd(os.path.join(os.path.dirname(me), 'REFERENCES.sha256')), 'REFERENCES.sha256')
    if sorted(pins) != sorted(REFERENCES):
        stop('REFERENCES.sha256 names %r, not %r' % (sorted(pins), sorted(REFERENCES)))

    def pinned(name, path):
        data = rd(path)
        if sha(data) != pins[name]:
            stop('%s is %s, not the pinned %s' % (path, sha(data), pins[name]))
        return data

    package, fixtures = (os.path.normpath(os.path.abspath(p)) for p in (package, fixtures))
    records = os.path.dirname(os.path.dirname(package))
    package_list = listed(pinned('package.sha256', os.path.join(records, 'rehearsal_01', 'package.sha256')), 'package.sha256')
    for name in PACKAGE_FILES:
        data = rd(os.path.join(package, name))
        if sha(data) != package_list.get(name):
            stop('package %s is %s, not %s' % (name, sha(data), package_list.get(name)))
        plan['package/' + name] = data
    frozen = pinned('frozen.sha256', os.path.join(os.path.dirname(fixtures), 'frozen.sha256')).decode('utf-8').splitlines()
    sandbox_pins = [m.group(1) for m in (re.fullmatch(r'([0-9a-f]{64}) [ *]sandbox_case_v2\.py', x.strip()) for x in frozen) if m]
    data = rd(sandbox)
    if sandbox_pins != [sha(data)]:
        stop('the sandbox %s is not the frozen one %r' % (sha(data), sandbox_pins))
    plan['sandbox_case_v2.py'] = data
    listing = pinned('FIXTURES.sha256', os.path.join(fixtures, 'FIXTURES.sha256'))
    plan['fixtures/FIXTURES.sha256'] = listing
    names = listed(listing, 'FIXTURES.sha256')
    for name, want in names.items():
        data = rd(os.path.join(fixtures, name))
        if sha(data) != want:
            stop('fixture %s differs from its list' % name)
        plan['fixtures/' + name] = data
    for name in ('watch_241_v4.py', 'cpu_probe.py', 'SCRIPT_SHA256.json', 'start_241_my_cl526.sh'):
        if names.get('package/' + name) != package_list[name]:
            stop('the fixture copy of %s is not the package' % name)
    for rel, path in (('probe.sh', probe), ('collector.sh', collector)):
        if path == '-' and rel == 'collector.sh':
            continue
        data = rd(path)
        if b'\r' in data:
            stop('%s has carriage returns' % path)
        plan[rel] = data
    return plan, pins


def in_namespace(work, name):
    """-> rc and stderr of one namespace; rc None: it did not end, and nothing was signalled."""
    chain = ('mount -t tmpfs tmpfs /home && mkdir -p /home/thsxw && mount -t tmpfs tmpfs /mnt && mkdir -p /mnt/evo/thsxw /mnt/harness && '
             'mount --bind "$0" /mnt/harness && mount -o remount,bind,ro /mnt/harness && '
             'mount -t tmpfs tmpfs /tmp && mount -t tmpfs tmpfs /var/tmp && mount -t tmpfs tmpfs /dev/shm && mount -t tmpfs tmpfs /run && '
             'mount -o remount,bind,ro / && cd / && '
             'exec unshare --user --map-user=1000 --map-group=1000 /usr/bin/python3 -I -B /mnt/harness/wsl_watch_states.py --inner "$1"')
    p = subprocess.Popen(['unshare', '-Urm', '--pid', '--fork', '--mount-proc', 'sh', '-c', chain, work, name],
                         stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE, start_new_session=True)
    try:
        out, err = p.communicate(timeout=DRIVER_WAIT_S)
    except subprocess.TimeoutExpired:
        print('WORLD_STOP|%s|no end within %d s; left to its own backstop, nothing signalled' % (name, DRIVER_WAIT_S), flush=True)
        return None, b''
    for ln in out.decode('utf-8', 'replace').splitlines():
        print(ln)
    print('SANDBOX|%s|%d|%s' % (name, p.returncode, b64(err)), flush=True)
    return p.returncode, err


def driver(args):
    if sys.platform != 'linux' or os.getuid() != 1000:
        stop('this runs in WSL as uid 1000, never as root')
    plan, pins = planned_copies(*args)
    work = tempfile.mkdtemp(prefix='cl417_watch_states.', dir='/tmp')
    for rel, data in plan.items():
        path = os.path.join(work, rel)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, 'xb') as f:
            f.write(data)
    if any(rd(os.path.join(work, rel)) != data for rel, data in plan.items()):
        stop('a copy differs')
    probe_sha = sha(plan['probe.sh'])
    print('WORLD|probe_sha256|%s' % probe_sha)
    print('WORLD|driver_sha256|%s' % sha(plan['wsl_watch_states.py']))
    print('WORLD|sandbox_sha256|%s' % sha(plan['sandbox_case_v2.py']))
    print('WORLD|collector_sha256|%s' % (sha(plan['collector.sh']) if 'collector.sh' in plan else '-'))
    for name in REFERENCES:
        print('WORLD|pin|%s|%s' % (name, pins[name]))
    print('WORLD|work|%s' % work, flush=True)
    rc, err = in_namespace(work, PREFLIGHT)
    if rc != 0:
        print('WORLD_STOP|%s|refused before any state: %s' % (PREFLIGHT, ' '.join(err.decode('utf-8', 'replace').split())), flush=True)
        return 3
    failed = 0
    for name, _, _ in STATES:
        rc, err = in_namespace(work, name)
        if rc is None:
            return 3
        failed += rc != 0
    if any(rd(os.path.join(work, rel)) != data for rel, data in plan.items()):
        stop('a copy changed during the run')
    print('WORLD_END|%d|%d|%s' % (len(STATES), failed, probe_sha), flush=True)
    return 1 if failed else 0


if __name__ == '__main__':
    if len(sys.argv) == 3 and sys.argv[1] == '--inner':
        sys.exit(inner(sys.argv[2]))
    if len(sys.argv) != 6:
        stop('usage: wsl_watch_states.py PACKAGE_DIR FROZEN_SANDBOX FIXTURE_DIR PROBE_SH COLLECTOR_SH')
    sys.exit(driver(sys.argv[1:]))
