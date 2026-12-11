"""DIAGNOSTIC (note 02 B, before any fix): world_watch5_cl612.py unchanged in its scenario logic, plus, at the end, every watch.log row in full
and, for each pid the smoke_stopped rows list as left, /proc/<pid>/status (Name, State, PPid) and its command line.  Prints DIAG lines.

CL612 local rehearsal of watch_241_v5.py: one scenario inside its own user, mount and PID namespace (WSL only; nothing runs on 241).
Started by wsl_run_watch5_cl612.sh with private tmpfs at /home and /tmp and the harness bound read-only at /mnt/harness.  Builds the watch
folder at its server path with stand-in start scripts (pinned by their own SHA-256 in SCRIPT_SHA256.json), the M_X v2 deploy folder with a
running stand-in job (its job.pid), loads the frozen watcher as a module (sys.argv = [watcher, W]) and replaces only time (a virtual clock
whose sleep fires the scenario's events and lets real time pass 0.02 s) and smi (GPU1 with 20000 MiB free, no process), then runs main().
The scenario ends when main returns, or after 3000 sleeps (ScenarioLimit, a BaseException the watcher does not catch).  Prints one OBS line.

usage: python3 -I -B world_watch5_cl612.py CASE   (inside the namespace)   |   python3 -I -B world_watch5_cl612.py --list"""
import hashlib, importlib.util, json, os, subprocess, sys, time as real_time

HARNESS = os.path.dirname(os.path.abspath(__file__))
CASES = json.load(open(os.path.join(HARNESS, 'cases_watch5_cl612.json'), encoding='utf-8'))['cases']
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

spec = importlib.util.spec_from_file_location('watch5', os.path.join(HARNESS, 'watch_241_v5.py'))
mod = importlib.util.module_from_spec(spec)
sys.argv = [os.path.join(HARNESS, 'watch_241_v5.py'), W]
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


def on_sleep():
    st = mod.STATE
    mx, my = st['mx'].get('phase'), st['my'].get('phase')
    if mx == 'waiting_gate':
        fire('v2_success_job_alive', lambda: open(H + '/mx_r2/code/job/terminal.json', 'x').write(json.dumps(SUCCESS)))
        fire('v2_success_exits', lambda: finish('v2', SUCCESS))
        fire('v2_failed_exits', lambda: finish('v2', {'state': 'completed_controlled_stopped', 'result': {'terminal_state': 'controlled_stopped'}}))
        fire('v2_job_dies', lambda: open(os.path.join(CTL, 'v2.die'), 'w').write('1'))
    if any(e in fired for e in ('v2_success_job_alive', 'v2_success_exits')):
        fire('token_mx', lambda: open(W + '/release/mx', 'w').write(release_line('mx')))
        fire('token_mx_wrong', lambda: open(W + '/release/mx', 'w').write('RELEASE mx cl417-mx-s20261007-v3 ' + '0' * 64 + '\n'))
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
alerts = sorted(n for n in os.listdir(W) if n.startswith('ALERT_'))
smoke = [r.get('steps') for r in log if r.get('event') == 'smoke_passed']
for r in log:
    print('DIAG log %s' % json.dumps(r, sort_keys=True))
for r in log:
    for pid in (r.get('left') or []) if r.get('event') == 'smoke_stopped' else []:
        try:
            status = dict(l.split(':', 1) for l in open('/proc/%d/status' % pid).read().splitlines() if ':' in l)
            cmd = open('/proc/%d/cmdline' % pid, 'rb').read().replace(b'\0', b' ').decode(errors='replace')
            print('DIAG left pid %d Name=%s State=%s PPid=%s cmdline=%r' % (pid, status.get('Name', '').strip(), status.get('State', '').strip(),
                                                                              status.get('PPid', '').strip(), cmd))
            print('DIAG left pid %d SigBlk=%s SigIgn=%s SigCgt=%s (SIGTERM is bit 14: mask 0x4000)' % (
                pid, status.get('SigBlk', '').strip(), status.get('SigIgn', '').strip(), status.get('SigCgt', '').strip()))
            for q in (1, os.getpid()):
                st = dict(l.split(':', 1) for l in open('/proc/%d/status' % q).read().splitlines() if ':' in l)
                print('DIAG pid %d (world/watcher) SigBlk=%s SigIgn=%s SigCgt=%s' % (q, st.get('SigBlk', '').strip(), st.get('SigIgn', '').strip(),
                                                                                    st.get('SigCgt', '').strip()))
        except OSError as exc:
            print('DIAG left pid %d unreadable now: %r' % (pid, exc))
for p in sorted(os.listdir('/proc'), key=lambda x: int(x) if x.isdigit() else 0):
    if p.isdigit():
        try:
            cmd = open('/proc/%s/cmdline' % p, 'rb').read().replace(b'\0', b' ').decode(errors='replace')
            state = [l for l in open('/proc/%s/status' % p).read().splitlines() if l.startswith('State:')]
            print('DIAG proc %s %s %r' % (p, state, cmd[:200]))
        except OSError:
            pass
print('OBS ' + json.dumps({'case': case['name'], 'starts': [r.get('run_id') for r in log if r.get('event') == 'start_script'], 'alerts': alerts,
                           'phases': {a: mod.STATE[a].get('phase') for a in ('mx', 'my')}, 'whys': {a: mod.STATE[a].get('why') for a in ('mx', 'my')},
                           'fired': fired, 'starts_at_fire': log_starts_at_fire, 'watch_end': any(r.get('event') == 'watch_end' for r in log),
                           'ended_by_limit': ended_by_limit, 'error': error, 'sleeps': clock['sleeps'], 'smoke_passed_steps': smoke,
                           'events': [r.get('event') for r in log]}, sort_keys=True), flush=True)
