"""r3 (supersedes world_watch5_cl612_r2.py, which stays with its record watch5_local_02): rehearses watch_241_v5r2.py (the review's
changes, records/review_01) with cases_watch5_cl612_r2.json.  Changes: the watcher file name; the cases file name; five more scenario
events, each fired only after the watcher shows it is in the state the event tests:
  token_mx_partial     release/mx holds the first 20 characters of the expected line, no newline (a write in progress);
  token_mx_complete    after the watcher recorded release_partial_bytes: the full line, written to a temporary name and renamed;
  step_rows_raises     while M_Y's start check runs: the watcher's step_rows is replaced by a function that raises;
  timing_partial       while M_Y's start check runs: its timing_rank0.jsonl gets two complete rows, a garbage row and an unended row;
  blocker_exits        a 'tail -f <mx_r2 deploy folder>/job/job.out' process, started before the watcher when this event is in the case,
                       is terminated after the watcher listed it in gate_blockers;
  v2_partial_record    while v2's stand-in job is alive: an empty job/terminal.json (a write in progress);
  v2_record_completes  after the watcher recorded gate_record 'malformed': the success record, written to a temporary name and renamed;
  v2_die_after_record  then v2's stand-in job exits without writing a record.
The OBS line also carries smoke_left (pids whose command line names a start-check folder, after main returned), smoke_timing_rows and
gate_blocked_logged.  Everything else as r2.

r2, reason first (note 02 B; supersedes world_watch5_cl612.py, which stays with its record watch5_local_01): in that run the two scenarios
that stop a start check held with 'smoke processes left'.  The diagnostics (records watch5_diag_01 and _02, diag_world_watch5_cl612*.py)
printed the raw cause: the stand-in start check (pid 15) was still sleeping after the watcher's SIGTERM, with SigIgn 0x1005007, i.e.
SIGTERM (0x4000) ignored, inherited from this world process, PID 1 of the namespace, whose SigIgn 0x1005002 already had SIGTERM ignored
when WSL started it.  That is the rehearsal's launch chain, not the watcher: on 241 the watcher is started by nohup setsid from an
ordinary bash, where SIGTERM keeps its default.  r2 makes one change: before anything is started it puts SIGTERM back to its default
(signal.SIG_DFL) in this process, so every stand-in inherits the default disposition.  The cases, their expectations, the watcher, the
fake job and the checker are unchanged.

CL612 local rehearsal of watch_241_v5.py: one scenario inside its own user, mount and PID namespace (WSL only; nothing runs on 241).
Started by wsl_run_watch5_cl612.sh with private tmpfs at /home and /tmp and the harness bound read-only at /mnt/harness.  Builds the watch
folder at its server path with stand-in start scripts (pinned by their own SHA-256 in SCRIPT_SHA256.json), the M_X v2 deploy folder with a
running stand-in job (its job.pid), loads the frozen watcher as a module (sys.argv = [watcher, W]) and replaces only time (a virtual clock
whose sleep fires the scenario's events and lets real time pass 0.02 s) and smi (GPU1 with 20000 MiB free, no process), then runs main().
The scenario ends when main returns, or after 3000 sleeps (ScenarioLimit, a BaseException the watcher does not catch).  Prints one OBS line.

usage: python3 -I -B world_watch5_cl612.py CASE   (inside the namespace)   |   python3 -I -B world_watch5_cl612.py --list"""
import hashlib, importlib.util, json, os, signal, subprocess, sys, time as real_time

signal.signal(signal.SIGTERM, signal.SIG_DFL)  # r2: the default disposition, as on 241 (see the docstring)
HARNESS = os.path.dirname(os.path.abspath(__file__))
CASES = json.load(open(os.path.join(HARNESS, 'cases_watch5_cl612_r2.json'), encoding='utf-8'))['cases']  # r3
WATCHER = 'watch_241_v5r2.py'  # r3
if sys.argv[1] == '--list':
    print('\n'.join(c['name'] for c in CASES))
    sys.exit(0)
case = [c for c in CASES if c['name'] == sys.argv[1]][0]
H = '/home/thsxw/cl417_exposure'
W = H + '/ctl/watch5'
CTL = '/home/ctl_rehearsal'
BUSDIR = '00000000_04_00.0'
RUNS = {'cl417-mx-s20261007-v3': ('formal', H + '/mx_r3'), 'cl417-my-smokeb2-s20261007-v3': ('smoke', H + '/smoke/my_r3_b2'),
        'cl417-my-smokeb3-s20261007-v3': ('smoke', H + '/smoke/my_r3_b3'), 'cl417-my-s20261007-v3': ('formal', H + '/my_r3')}
FAKE = os.path.join(HARNESS, 'fake_job_cl612.py')
SUCCESS = {'state': 'completed_finished', 'result': {'terminal_state': 'finished'}}
os.makedirs(CTL)
os.makedirs(W + '/release')
pins = {}
for rid, (mode, base) in RUNS.items():
    d = '%s/scripts/%s/%s' % (W, BUSDIR, rid)
    os.makedirs(d)
    text = ('#!/usr/bin/env bash\n# CL612 rehearsal stand-in start script for %s (not the real one)\n'
            'mkdir -p "%s/code/job" "%s/runtime"\n'
            'nohup setsid /usr/bin/python3 %s "%s/code/job_formal_local.py" %s %s "%s/runtime" %s > /dev/null 2>&1 < /dev/null &\n'
            'echo "job_pid=$!"; echo "$!" > "%s/code/job/job.pid"\n') % (rid, base, base, FAKE, base, mode, CTL, base, rid, base)
    open(d + '/start_241.sh', 'w').write(text)
    pins['%s/%s/start_241.sh' % (BUSDIR, rid)] = hashlib.sha256(text.encode()).hexdigest()
open(W + '/SCRIPT_SHA256.json', 'w').write(json.dumps(pins, indent=1, sort_keys=True) + '\n')
os.makedirs(H + '/mx_r2/code/job')
v2 = subprocess.Popen(['/usr/bin/python3', FAKE, H + '/mx_r2/code/job_formal_local.py', 'formal', CTL, H + '/mx_r2/runtime', 'v2'],
                      stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)
open(H + '/mx_r2/code/job/job.pid', 'w').write('%d\n' % v2.pid)
EVENTS = case['events']
if 'b2_card_stop' in EVENTS:
    open(CTL + '/card_stop_cl417-my-smokeb2-s20261007-v3', 'w').write('1')
release_line = lambda arm: ' '.join(['RELEASE', arm] + [x for rid in RUNS if ('-%s-' % arm) in rid for x in (rid, pins['%s/%s/start_241.sh' % (BUSDIR, rid)])]) + '\n'
if 'token_mx_before_start' in EVENTS:
    open(W + '/release/mx', 'w').write(release_line('mx'))
    real_time.sleep(1.2)
blocker = None
if 'blocker_exits' in EVENTS:  # r3: a process of this account naming v2's deploy folder
    open(H + '/mx_r2/code/job/job.out', 'w').write('{}\n')
    blocker = subprocess.Popen(['/usr/bin/tail', '-f', H + '/mx_r2/code/job/job.out'], stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                               stderr=subprocess.DEVNULL)

spec = importlib.util.spec_from_file_location('watch5', os.path.join(HARNESS, WATCHER))
mod = importlib.util.module_from_spec(spec)
sys.argv = [os.path.join(HARNESS, WATCHER), W]
spec.loader.exec_module(mod)


class ScenarioLimit(BaseException):
    pass


fired, log_starts_at_fire = [], {}
clock = {'t': real_time.time(), 'sleeps': 0}


def starts_now():
    p = os.path.join(W, 'watch.log')
    return [json.loads(l).get('run_id') for l in open(p) if '"start_script"' in l] if os.path.exists(p) else []


def fire(name, action):
    if name in EVENTS and name not in fired:
        action()
        fired.append(name)
        log_starts_at_fire[name] = starts_now()


def finish(key, rec):
    open(os.path.join(CTL, key + '.finish.tmp'), 'w').write(json.dumps(rec))
    os.replace(os.path.join(CTL, key + '.finish.tmp'), os.path.join(CTL, key + '.finish'))


def replace_with(path, text):  # r3: written to a temporary name, then renamed (one step for the reader)
    open(path + '.tmp', 'w').write(text)
    os.replace(path + '.tmp', path)


def raiser(*a, **k):
    raise RuntimeError('rehearsal: step_rows raised')


def timing_rows():
    d = H + '/smoke/my_r3_b2/runtime/runs/r'
    os.makedirs(d, exist_ok=True)
    row = json.dumps({'epoch': 1, 'batch_idx': 0, 'samples': 128, 'before_batch_s': 0.01, 'batch_s': 0.5, 'end_s': 1.0})
    open(d + '/timing_rank0.jsonl', 'w').write(row + '\n' + row + '\n' + '{not json\n' + row[:30])


def on_sleep():
    st = mod.STATE
    mx, my = st['mx'].get('phase'), st['my'].get('phase')
    if mx == 'waiting_gate':
        fire('v2_success_job_alive', lambda: open(H + '/mx_r2/code/job/terminal.json', 'x').write(json.dumps(SUCCESS)))
        fire('v2_success_exits', lambda: finish('v2', SUCCESS))
        fire('v2_failed_exits', lambda: finish('v2', {'state': 'completed_controlled_stopped', 'result': {'terminal_state': 'controlled_stopped'}}))
        fire('v2_job_dies', lambda: open(os.path.join(CTL, 'v2.die'), 'w').write('1'))
        fire('v2_partial_record', lambda: open(H + '/mx_r2/code/job/terminal.json', 'x').close())  # r3
        if st['mx'].get('gate_record') == 'malformed' and st['mx'].get('gate_job_alive'):  # r3
            fire('v2_record_completes', lambda: replace_with(H + '/mx_r2/code/job/terminal.json', json.dumps(SUCCESS)))
        if 'v2_record_completes' in fired:  # r3
            fire('v2_die_after_record', lambda: open(os.path.join(CTL, 'v2.die'), 'w').write('1'))
        if st['mx'].get('gate_blockers') and blocker is not None:  # r3
            fire('blocker_exits', lambda: (blocker.terminate(), blocker.wait(10)))
    if any(e in fired for e in ('v2_success_job_alive', 'v2_success_exits', 'v2_record_completes')):
        fire('token_mx', lambda: open(W + '/release/mx', 'w').write(release_line('mx')))
        fire('token_mx_wrong', lambda: open(W + '/release/mx', 'w').write('RELEASE mx cl417-mx-s20261007-v3 ' + '0' * 64 + '\n'))
        fire('token_mx_partial', lambda: open(W + '/release/mx', 'w').write(release_line('mx')[:20]))  # r3
    if 'token_mx_partial' in fired and st['mx'].get('release_partial_bytes'):  # r3: the watcher saw the partial line and waited
        fire('token_mx_complete', lambda: replace_with(W + '/release/mx', release_line('mx')))
    if my == 'smoke' and st['my'].get('smoke_tag') == 'b2':  # r3
        fire('step_rows_raises', lambda: setattr(mod, 'step_rows', raiser))
        fire('timing_partial', timing_rows)
    if 'v2_success_job_alive' in fired and 'token_mx' in fired and clock['sleeps'] > 3:
        fire('v2_job_exits', lambda: open(os.path.join(CTL, 'v2.die'), 'w').write('1'))
    if mx == 'launched':
        fire('v3_success_exits', lambda: finish('cl417-mx-s20261007-v3', SUCCESS))
        fire('v3_failed_exits', lambda: finish('cl417-mx-s20261007-v3', {'state': 'run_failed', 'result': None}))
    if my == 'waiting_release':
        fire('token_my', lambda: open(W + '/release/my', 'w').write(release_line('my')))


class FakeTime:
    def time(self):
        return clock['t']

    def strftime(self, fmt, *a):
        return real_time.strftime(fmt, *a)

    def sleep(self, s):
        clock['sleeps'] += 1
        if clock['sleeps'] > 3000:
            raise ScenarioLimit()
        clock['t'] += s
        real_time.sleep(0.02)
        on_sleep()


mod.time = FakeTime()
mod.smi = lambda args: ('1, 00000000:04:00.0, 12000, 32607\n' if args else 'no process table\n')
ended_by_limit, error = False, None
try:
    mod.main()
except ScenarioLimit:
    ended_by_limit = True
except BaseException as exc:
    error = repr(exc)[:300]
logp = os.path.join(W, 'watch.log')
log = [json.loads(l) for l in open(logp)] if os.path.exists(logp) else []
smoke_left = []  # r3: start-check processes still alive after main returned
for p in os.listdir('/proc'):
    if p.isdigit() and int(p) != os.getpid():
        try:
            cmd = open('/proc/%s/cmdline' % p, 'rb').read().replace(b'\0', b' ').decode(errors='replace')
        except OSError:
            continue
        if '/smoke/' in cmd:
            smoke_left.append(int(p))
if blocker is not None and blocker.poll() is None:
    blocker.terminate()
alerts = sorted(n for n in os.listdir(W) if n.startswith('ALERT_'))
smoke = [r.get('steps') for r in log if r.get('event') == 'smoke_passed']
print('OBS ' + json.dumps({'case': case['name'], 'starts': [r.get('run_id') for r in log if r.get('event') == 'start_script'], 'alerts': alerts,
                           'phases': {a: mod.STATE[a].get('phase') for a in ('mx', 'my')}, 'whys': {a: mod.STATE[a].get('why') for a in ('mx', 'my')},
                           'fired': fired, 'starts_at_fire': log_starts_at_fire, 'watch_end': any(r.get('event') == 'watch_end' for r in log),
                           'ended_by_limit': ended_by_limit, 'error': error, 'sleeps': clock['sleeps'], 'smoke_passed_steps': smoke,
                           'smoke_left': smoke_left, 'smoke_timing_rows': mod.STATE['my'].get('smoke_timing_rows'),
                           'gate_blocked_logged': any(r.get('event') == 'gate_blocked' for r in log),
                           'events': [r.get('event') for r in log]}, sort_keys=True), flush=True)
