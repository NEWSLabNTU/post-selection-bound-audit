"""CL534 part 5 B: the states of watcher v4 as poll4's probe sees them, produced inside WSL.

Each state has its own user, mount and PID namespace, with exactly rehearse_package_v2.py's mount chain: private tmpfs at /home, /mnt, /tmp,
/var/tmp, /dev/shm and /run; / read-only; the copies read-only at /mnt/harness.  This account has a real /home/thsxw: inside, it is hidden
under the tmpfs, and nothing is written before the confinement is verified (sandbox_case_v2.py's own check, and the ones added here).

Produced by the real installer and the real watcher v4, unedited, each as a process of its own:
  waiting; held by a failed M_X record; held by a malformed record; held after the gate; died by a pin refusal; installer stopped without a PID.
  For the last two an nvidia-smi shim in front of the world's changes one installed start-check script at the moment it is called.
Crafted, only where the real one cannot be had without a signal or days of waiting; each STATE line says how it was made.

No signal: no process is signalled by this script and none has a time limit that would signal it.  In every world a start check would end
run_failed with a record, so the watcher never reaches its smoke stop.  A state past the backstop ends itself (_exit); when a state's first
process ends, the kernel ends what is left in that namespace and discards its tmpfs.  If a state does not end, the driver reports it and stops.
Outside the namespaces the only writes are the copies in one new /tmp folder, which is left as it is.

Bound: the package by the pins of rehearsal_01/package.sha256; the sandbox by the frozen.sha256 beside FIXTURE_DIR; each fixture by its
FIXTURES.sha256.  The probe's and the collector's SHA are printed.

Output, one line each:
  WORLD|probe_sha256|SHA
  STATE|name|expected watch|expected fields that differ from the world's default|how it was made|probe rc|probe stdout as base64
  PROBE_ERR|name|base64      OBSERVE|name|external calls|calls naming a start-check path|changes below the task root during the probe
  WORLD_CHECK|name|ok or the differing fields      PRODUCED|name|base64 JSON      COLLECT|name|rc|stdout base64|stderr base64
  WORLD_END|states|failed|probe SHA

usage (in WSL): python3 -I -B wsl_watch_states.py PACKAGE_DIR FROZEN_SANDBOX FIXTURE_DIR PROBE_SH COLLECTOR_SH
                COLLECTOR_SH may be '-'; FIXTURE_DIR is rehearsal_02/fixtures, with frozen.sha256 in the folder above it"""
import ast, base64, faulthandler, hashlib, json, os, re, subprocess, sys, tempfile, time, traceback, types

HARNESS = '/mnt/harness'
FX = HARNESS + '/fixtures'
H = '/home/thsxw/cl417_exposure'
X, Y, W = H + '/mx_r2', H + '/my_r2', H + '/ctl/watch4'
BUS = '00000000_04_00.0'
MY, B2, B3 = 'cl417-my-s20261007-v1', 'cl417-my-smokeb2-s20261007-v1', 'cl417-my-smokeb3-s20261007-v1'
B2_SCRIPT = '%s/scripts/%s/%s/start_241.sh' % (W, BUS, B2)
SMOKE_B2 = H + '/smoke/my_r2_b2/code'
BACKSTOP_S, DRIVER_WAIT_S = 300, 360
PACKAGE = {'watch_241_v4.py': 'ce7cacdd8eadd7ac42b0068a1307ba52259c49751dac111862dff81515b87fb4',
           'install_watch4_241.sh': 'cd256a0e750cc78e1fb0b34f6170e140481c28a9532ab236d8d9261aa953ad0d',
           'cpu_probe.py': '3454b2a147f80ef95103e78af9ea32d957f1bfaf9486a665eb28208a263e168d',
           'SCRIPT_SHA256.json': 'ee8c0720a65ed23693b5c65d418eb8bc30975dec03530a840dd2ac3e016f8e64',
           'start_241_my_cl526.sh': 'fd95500e61211271b5fca61d307656300a1d72bf92863b0ef5ab682b3e6b4119'}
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
LAUNCHED = {'terminal': 'present', 'my_deployed': 'yes', 'watch': 'done', 'watch_phase': 'launched', 'watch_err': 'empty', 'my_job': 'alive', 'my_stale': 'no'}
REAL = 'real installer and watcher'
STATES = (
    ('absent', 'nothing installed', {'watch': 'absent'}),
    ('waiting', REAL, WAITING),
    ('held_failed_record', REAL + ', record by the real job finish', GATE_HELD),
    ('held_malformed_record', REAL + ', half-written record', GATE_HELD),
    ('held_after_gate', REAL + ', start check ends run_failed', {'terminal': 'present', 'watch': 'held', 'watch_phase': 'held', 'watch_err': 'empty'}),
    ('held_still_alive', REAL + '; crafted held state while it lives', dict(WAITING, watch='held', watch_phase='held')),
    ('held_empty_alert', REAL + '; crafted empty alert', dict(WAITING, watch='held', watch_alert='present')),
    ('held_over_launched', 'crafted launched state with an alert', dict(LAUNCHED, watch='held', watch_alert='present')),
    ('died_pin_refusal', REAL + ', dies by its own pin refusal', DIED),
    ('install_no_pid', 'real installer, stopped by its dry run', {'watch': 'no_pid'}),
    ('watch_pid_garbage', REAL + '; crafted PID file', dict(WAITING, watch='unreadable')),
    ('state_malformed', REAL + '; crafted state file', dict(WAITING, watch_phase='unreadable')),
    ('watch_stale', REAL + '; crafted state time', dict(WAITING, watch_stale='yes')),
    ('smoke_left_job', REAL + ', died; crafted start-check job', dict(DIED, smoke_left='yes')),
    ('smoke_left_child', REAL + ', died; crafted child of the start-check PID', dict(DIED, smoke_left='yes')),
    ('launched', 'crafted', LAUNCHED),
    ('job_gone', 'crafted', dict(LAUNCHED, my_job='gone')),
    ('job_reused', 'crafted, the PID is another script', dict(LAUNCHED, my_job='gone')),
    ('job_pid_garbage', 'crafted', dict(LAUNCHED, my_job='unreadable')),
    ('job_no_pid', 'crafted', dict(LAUNCHED, my_job='unreadable')),
    ('job_terminal', 'crafted', dict(LAUNCHED, my_job='gone', my_terminal='present')),
    ('job_stale', 'crafted', dict(LAUNCHED, my_stale='yes')),
)
sha = lambda b: hashlib.sha256(b).hexdigest()
b64 = lambda b: base64.b64encode(b).decode('ascii')
KEEP = []  # the stand-ins end when their stdin closes, so their objects must live as long as the state
FACTS = {}


def stop(text):
    print('STOP: %s' % text, flush=True)
    sys.exit(3)


def rd(path):
    with open(path, 'rb') as f:
        return f.read()


# ---------------------------------------------------------------- inside one namespace
def confinement_problems():
    """Read-only checks, before the first write."""
    bad = []
    try:
        if os.getpid() != 1 or os.readlink('/proc/self') != '1':
            bad.append('not the first process of a PID namespace with its own /proc')
        if os.getuid() != 1000:
            bad.append('uid %d' % os.getuid())
        if os.path.exists('/mnt/d'):
            bad.append('/mnt/d is visible')
        for p in ('/home', '/mnt', '/tmp', '/var/tmp', '/dev/shm', '/run'):
            if not os.path.ismount(p):
                bad.append('%s is not a mount of its own' % p)
        if os.listdir('/home') != ['thsxw'] or os.listdir('/home/thsxw') or os.listdir('/tmp'):
            bad.append('/home or /tmp is not the empty private one')
        if sorted(os.listdir('/mnt')) != ['evo', 'harness']:
            bad.append('/mnt is not the private one')
        if os.stat('/home/thsxw').st_dev != os.stat('/home').st_dev or os.stat('/mnt/evo/thsxw').st_dev != os.stat('/mnt').st_dev:
            bad.append('a task path is on another mount')
        if os.stat('/home').st_dev == os.stat('/').st_dev:
            bad.append('/home is the root file system')
        for p in ('/', HARNESS, FX):
            if not os.statvfs(p).f_flag & os.ST_RDONLY:
                bad.append('%s is writable' % p)
        if os.access(HARNESS, os.W_OK):
            bad.append('the copies are writable')
    except Exception as exc:
        bad.append('not checked: %r' % (exc,))
    return bad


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


def waiting(S):
    install(S)
    until(lambda: 'mx_checked' in (S.text_of(W + '/state.json') or ''), 30, 'the watcher waits')


def watcher_exited(S, limit=30):
    pid = int(S.text_of(W + '/watch.pid'))
    until(lambda: ended(pid), limit, 'the watcher exits')


def pin_refused(S):
    install(S, DONE, change_when=W + '/watch.log')  # the first card query after watch_start is the watcher's own
    watcher_exited(S)
    need('script SHA differs' in (S.text_of(W + '/watch.err') or ''), 'the watcher did not die by its pin refusal')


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


def launched(S, job='alive'):
    """What watcher v4 and the start script leave after a launch, in the watcher's own formats."""
    KEEP.append(S.MX('gone'))
    S.write_record(DONE)
    S.preinstall(4)
    code = Y + '/code'
    script = code + '/job_formal_local.py'
    if job == 'alive':
        pid = stand_in(S, script)
    else:
        S.put(script, STAND_IN)
        pid = stand_in(S, script + '.copy/job_formal_local.py') if job == 'reused' else dead_pid()
    if job != 'no_pid':
        S.put(code + '/job/job.pid', 'garbage\n' if job == 'garbage' else '%d\n' % pid)
    S.put(Y + '/runtime/%s/runs/r/step_log_rank0.jsonl' % MY, '{}\n' * 3)
    stamp = time.strftime('%Y-%m-%dT%H:%M:%S%z')
    state = {'cards': {'00000000:04:00.0': {'free': 23453, 'own': [], 'others': [4321], 'mps': 0, 'qualifies': True}}, 'cards_t': stamp,
             'my': {'phase': 'launched', 'job_pid': str(pid), 'launched_at': stamp, 'bus': '00000000:04:00.0', 'run_id': MY,
                    'mx_terminal': json.loads(rd(X + '/code/job/terminal.json'))}}
    S.put(W + '/state.json', json.dumps(state, indent=1, sort_keys=True))
    S.put(W + '/watch.pid', '%d\n' % dead_pid())
    S.put(W + '/watch.err', '')


def make(S, name):
    if name == 'absent':
        return
    if name == 'waiting':
        waiting(S)
    elif name in ('held_failed_record', 'held_malformed_record'):
        install(S, FAILED if name == 'held_failed_record' else HALF_RECORD)
        watcher_exited(S)
    elif name == 'held_after_gate':
        install(S, DONE)
        watcher_exited(S, 180)  # the watcher's own 30 s look at the start check is real time here
    elif name == 'held_still_alive':
        waiting(S)
        state = json.loads(S.text_of(W + '/state.json'))
        state['my'].update(phase='held', why='crafted: held while the process lives')
        S.rewrite(W + '/state.json', json.dumps(state, indent=1, sort_keys=True).encode())
    elif name == 'held_empty_alert':
        waiting(S)
        S.put(W + '/ALERT_crafted', '')
    elif name == 'held_over_launched':
        launched(S)
        S.put(W + '/ALERT_crafted', time.strftime('%Y-%m-%dT%H:%M:%S%z') + ' crafted: an alert beside a launched state\n')
    elif name == 'died_pin_refusal':
        pin_refused(S)
    elif name == 'install_no_pid':
        install(S, change_when=W, dry_stops=True)  # the first card query after the folder exists is the dry run's
    elif name == 'watch_pid_garbage':
        waiting(S)
        S.rewrite(W + '/watch.pid', b'garbage\n')
    elif name == 'state_malformed':
        waiting(S)
        S.rewrite(W + '/state.json', b'{\n "my": {\n')
    elif name == 'watch_stale':
        waiting(S)
        then = time.time() - 2500
        os.utime(W + '/state.json', (then, then))
    elif name == 'smoke_left_job':
        pin_refused(S)
        S.put(SMOKE_B2 + '/job/job.pid', '%d\n' % stand_in(S, SMOKE_B2 + '/job_formal_local.py'))
    elif name == 'smoke_left_child':
        pin_refused(S)
        child, parent = SMOKE_B2 + '/entry_launcher.py', H + '/other/parent.py'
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
        S.put(SMOKE_B2 + '/job/job.pid', '%d\n' % p.pid)
    elif name == 'launched':
        launched(S)
    elif name == 'job_gone':
        launched(S, 'gone')
    elif name == 'job_reused':
        launched(S, 'reused')
    elif name == 'job_pid_garbage':
        launched(S, 'garbage')
    elif name == 'job_no_pid':
        launched(S, 'no_pid')
    elif name == 'job_terminal':
        launched(S, 'gone')
        S.put(Y + '/code/job/terminal.json', json.dumps({'state': 'run_failed', 'reason': 'crafted', 'result': None}) + '\n', 0o444)
    elif name == 'job_stale':
        launched(S)
        then = time.time() - 2000
        os.utime(Y + '/runtime/%s/runs/r/step_log_rank0.jsonl' % MY, (then, then))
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


def inner(name):
    found = [(how, want) for n, how, want in STATES if n == name]
    if len(found) != 1:
        sys.exit('STOP: no state %r' % name)
    problems = confinement_problems()
    if problems:
        sys.exit('STOP: not confined: %s' % '; '.join(problems))
    faulthandler.dump_traceback_later(BACKSTOP_S, exit=True)
    S = sandbox_definitions()
    if not S.isolated():
        sys.exit('STOP: not in the isolated namespace')
    how, want = found[0]
    failed = False
    try:
        S.build_world()
        S.put(X + '/runtime/r/step_log_rank0.jsonl', '{}\n' * 3)
        probe_tools(S)
        make(S, name)
        before = S.snapshot()
        r = subprocess.run(['/usr/bin/bash', '--noprofile', '--norc', '-s'], env=dict(S.BASE_ENV, PATH=ARGV_DIR), input=rd(HARNESS + '/probe.sh'),
                           stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        after = S.snapshot()
        changed = sorted(k for k in set(before) | set(after) if before.get(k) != after.get(k))
        calls = [json.loads(x) for x in (S.text_of(ARGV_LOG) or '').splitlines()]
        naming = [c for c in calls if any('/smoke/' in a or 'my_r2_b' in a for a in c)]
        fields = ','.join('%s=%s' % (k, want[k]) for k in sorted(want))
        print('STATE|%s|%s|%s|%s|%d|%s' % (name, want['watch'], fields, how, r.returncode, b64(r.stdout)), flush=True)
        print('PROBE_ERR|%s|%s' % (name, b64(r.stderr)), flush=True)
        print('OBSERVE|%s|%d|%d|%d' % (name, len(calls), len(naming), len(changed)), flush=True)
        lines = r.stdout.decode('utf-8', 'replace').splitlines()
        wanted = ['%s=%s' % (k, v) for k, v in dict(DEFAULT, **want).items() if k != 'gpu_query']
        differ = [x for x in wanted + ['probe_end'] if x not in lines]
        failed = bool(differ or changed or naming or not calls or r.returncode)
        print('WORLD_CHECK|%s|%s' % (name, ','.join(differ) or 'ok'), flush=True)
        kept = {'changed': changed, 'calls': calls}
        kept.update(FACTS)
        if os.path.isdir(W):
            for n in sorted(os.listdir(W)):
                if n.startswith(('ALERT', 'state.json', 'watch.err', 'watch.log', 'watch.pid')):
                    kept[n] = S.text_of('%s/%s' % (W, n))
        print('PRODUCED|%s|%s' % (name, b64(json.dumps(kept, sort_keys=True).encode())), flush=True)
        if os.path.exists(HARNESS + '/collector.sh'):
            c = subprocess.run(['/usr/bin/bash', '--noprofile', '--norc', '-s'], env=dict(S.BASE_ENV), input=rd(HARNESS + '/collector.sh'),
                               stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            print('COLLECT|%s|%d|%s|%s' % (name, c.returncode, b64(c.stdout), b64(c.stderr)), flush=True)
    except Exception as exc:
        failed = True
        print('WORLD_FAIL|%s|%s' % (name, b64(json.dumps({'error': repr(exc), 'traceback': traceback.format_exc(), 'facts': FACTS}).encode())), flush=True)
    return 1 if failed else 0


# ---------------------------------------------------------------- the driver
def listed(data):
    out = {}
    for ln in data.decode('utf-8').splitlines():
        if not ln.strip():
            continue
        digest, name = ln.split(None, 1)
        name = name.lstrip('*').strip()
        if name.startswith('./'):
            name = name[2:]
        if name.startswith('/') or '..' in name.split('/'):
            stop('fixture name %r' % name)
        out[name] = digest
    return out


def planned_copies(package, sandbox, fixtures, probe, collector):
    """Every byte that will be copied, checked before the first write."""
    plan = {'wsl_watch_states.py': rd(os.path.abspath(__file__))}
    for name, want in PACKAGE.items():
        data = rd(os.path.join(package, name))
        if sha(data) != want:
            stop('package %s is %s, not %s' % (name, sha(data), want))
        plan['package/' + name] = data
    fixtures = os.path.normpath(os.path.abspath(fixtures))
    frozen = rd(os.path.join(os.path.dirname(fixtures), 'frozen.sha256')).decode('utf-8').splitlines()
    pins = [m.group(1) for m in (re.fullmatch(r'([0-9a-f]{64}) [ *]sandbox_case_v2\.py', x.strip()) for x in frozen) if m]
    data = rd(sandbox)
    if pins != [sha(data)]:
        stop('the sandbox %s is not the frozen one %r' % (sha(data), pins))
    plan['sandbox_case_v2.py'] = data
    listing = rd(os.path.join(fixtures, 'FIXTURES.sha256'))
    plan['fixtures/FIXTURES.sha256'] = listing
    names = listed(listing)
    for name, want in names.items():
        data = rd(os.path.join(fixtures, name))
        if sha(data) != want:
            stop('fixture %s differs from its list' % name)
        plan['fixtures/' + name] = data
    for name in ('watch_241_v4.py', 'cpu_probe.py', 'SCRIPT_SHA256.json', 'start_241_my_cl526.sh'):
        if names.get('package/' + name) != PACKAGE[name]:
            stop('the fixture copy of %s is not the package' % name)
    for rel, path in (('probe.sh', probe), ('collector.sh', collector)):
        if path == '-' and rel == 'collector.sh':
            continue
        data = rd(path)
        if b'\r' in data:
            stop('%s has carriage returns' % path)
        plan[rel] = data
    return plan


def driver(args):
    if sys.platform != 'linux' or os.getuid() != 1000:
        stop('this runs in WSL as uid 1000, never as root')
    plan = planned_copies(*args)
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
    for rel in ('wsl_watch_states.py', 'sandbox_case_v2.py', 'fixtures/FIXTURES.sha256', 'collector.sh'):
        if rel in plan:
            print('WORLD|copy %s|%s' % (rel, sha(plan[rel])))
    print('WORLD|work|%s' % work, flush=True)
    chain = ('mount -t tmpfs tmpfs /home && mkdir -p /home/thsxw && mount -t tmpfs tmpfs /mnt && mkdir -p /mnt/evo/thsxw /mnt/harness && '
             'mount --bind "$0" /mnt/harness && mount -o remount,bind,ro /mnt/harness && '
             'mount -t tmpfs tmpfs /tmp && mount -t tmpfs tmpfs /var/tmp && mount -t tmpfs tmpfs /dev/shm && mount -t tmpfs tmpfs /run && '
             'mount -o remount,bind,ro / && cd / && '
             'exec unshare --user --map-user=1000 --map-group=1000 /usr/bin/python3 -I -B /mnt/harness/wsl_watch_states.py --inner "$1"')
    failed = 0
    for name, _, _ in STATES:
        p = subprocess.Popen(['unshare', '-Urm', '--pid', '--fork', '--mount-proc', 'sh', '-c', chain, work, name],
                             stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE, start_new_session=True)
        try:
            out, err = p.communicate(timeout=DRIVER_WAIT_S)
        except subprocess.TimeoutExpired:
            print('WORLD_STOP|%s|no end within %d s; left to its own backstop, nothing signalled' % (name, DRIVER_WAIT_S), flush=True)
            return 3
        for ln in out.decode('utf-8', 'replace').splitlines():
            print(ln)
        print('SANDBOX|%s|%d|%s' % (name, p.returncode, b64(err)), flush=True)
        failed += p.returncode != 0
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
