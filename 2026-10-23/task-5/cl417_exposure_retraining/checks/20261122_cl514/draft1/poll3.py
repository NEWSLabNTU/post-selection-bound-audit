"""CL514 section 4: poll3.  It keeps polling after an alert.  Each condition is reported once, and again only when it changes.

The probe is unchanged: checks/20261122_supp09_s1/poll2_probe.sh, sent as plain text through the original ssh_log.py; both SHA-bound.
  run  : one long background task.  One tick file per probe, one event file per change.  It ends only if the wrapper refuses the
         probe (rule 8: stop and report), if a bound file changes, or after TICKS.
  wait : a second, disposable background task.  It exits, and so wakes the session, when an event after AFTER exists or when the
         poll has written no tick for too long.  Its exit does not touch the poll.

usage: python -I -B poll3.py run RUN_DIR TICKS INTERVAL_S
       python -I -B poll3.py wait RUN_DIR AFTER_EVENT INTERVAL_S"""
import datetime, hashlib, os, re, subprocess, sys, time

T5 = 'D:/Codex/2026-10-23/task-5/'
PHASE_B = T5 + 'cl131_post_seed2_tools/phase_b'
WRAPPER = PHASE_B + '/ssh_log.py'
PROBE = T5 + 'cl417_exposure_retraining/checks/20261122_supp09_s1/poll2_probe.sh'
BOUND_RECORD = T5 + 'cl417_exposure_retraining/checks/20261122_supp09_s1/records/poll_02/scripts.sha256'
WRAPPER_SHA = 'a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'
NORMAL = (('job', 'alive'), ('entry', 'alive'), ('terminal', 'absent'), ('steps_stale', 'no'), ('watchers', '0'), ('my_deployed', 'no'), ('evo_low', 'no'))
DEPENDS_ON_NUMBER = {'steps_stale': 'steps', 'evo_low': 'evo_free'}  # the probe answers "no" when the number itself is empty
MAX_FAILED = 4


def now():
    return datetime.datetime.now().astimezone().isoformat(timespec='seconds')


def sha(path):
    with open(path, 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()


def bound_probe_sha():
    with open(BOUND_RECORD, encoding='utf-8') as f:
        found = [ln.split()[0] for ln in f if ln.rstrip().endswith('poll2_probe.sh')]
    return found[0] if len(found) == 1 else None


def bound_ok(probe_sha):
    return probe_sha is not None and sha(PROBE) == probe_sha and sha(WRAPPER) == WRAPPER_SHA


def fetch(path):
    """Output goes to the file directly, so a left-over ssh child cannot hold a pipe open."""
    with open(path, 'xb') as f:
        try:
            subprocess.run([sys.executable, 'ssh_log.py', '10.4.42.241', '--script', PROBE, '--timeout', '90'],
                           cwd=PHASE_B, stdin=subprocess.DEVNULL, stdout=f, stderr=subprocess.STDOUT, timeout=110)
        except subprocess.TimeoutExpired:
            pass


def parse(text):
    """-> 'refused', 'incomplete' or 'complete', with the observed conditions and the probe's fields."""
    lines = [ln.rstrip('\r') for ln in text.split('\n')]
    if any(ln.startswith('REFUSED') for ln in lines):
        return 'refused', {}, {}
    if 'probe_end' not in lines:
        return 'incomplete', {}, {}
    fields = {}
    for ln in lines:
        key, sep, value = ln.partition('=')
        if sep and re.fullmatch(r'[a-z_]+', key):
            fields[key] = value
    seen = {key: fields.get(key, 'unreadable') for key, _ in NORMAL}
    for key, number in DEPENDS_ON_NUMBER.items():
        if not fields.get(number, '').isdigit():
            seen[key] = 'unreadable'
    return 'complete', seen, fields


class Poll:
    def __init__(self, run_dir, out=None):
        self.dir, self.out = run_dir, out or sys.stdout
        self.last = dict(NORMAL)
        self.failed, self.failing, self.started, self.n_event = 0, False, False, 0

    def emit(self, text):
        self.n_event += 1
        line = 'event=%d at=%s %s' % (self.n_event, now(), text)
        try:
            tmp = os.path.join(self.dir, 'event_%05d.txt' % self.n_event)
            with open(tmp, 'x', encoding='utf-8', newline='\n') as f:
                f.write(line + '\n')
        finally:
            print(line, file=self.out, flush=True)

    def step(self, text):
        kind, seen, fields = parse(text)
        if kind == 'refused':
            self.emit('ALERT probe_refused: the wrapper refused the probe; stopping as rule 8 requires')
            return False
        if kind == 'incomplete':
            self.failed += 1
            if self.failed >= MAX_FAILED and not self.failing:
                self.failing = True
                self.emit('ALERT probe_failing: %d probes in a row without a complete answer' % self.failed)
            return True
        where = 'probe_time=%s steps=%s evo_free=%s' % (fields.get('time'), fields.get('steps'), fields.get('evo_free'))
        changes = []
        if self.failing:
            changes.append('RECOVERED probe_failing')
        self.failed, self.failing = 0, False
        for key, normal in NORMAL:
            if seen[key] != self.last[key]:
                changes.append(('RECOVERED %s=%s' if seen[key] == normal else 'ALERT %s=%s') % (key, seen[key]) + ' (was %s)' % self.last[key])
        self.last = seen
        if not self.started:
            self.started = True
            changes.insert(0, 'STARTED first complete probe')
        if changes:
            self.emit('; '.join(changes) + ' | ' + where)
        return True


def run(run_dir, ticks, interval, fetch_one=fetch, pause=time.sleep, check=None, out=None):
    os.makedirs(run_dir)  # fails if it exists: a restart takes a new run name
    poll = Poll(run_dir, out)
    if check is None:
        probe_sha = bound_probe_sha()
        check = lambda: bound_ok(probe_sha)
    errors = False
    for i in range(1, ticks + 1):
        try:
            if not check():
                poll.emit('ALERT bound_file_changed: poll stopped')
                return 3
            path = os.path.join(run_dir, 'tick_%05d.txt' % i)
            fetch_one(path)
            with open(path, 'rb') as f:
                text = f.read().decode('utf-8', 'replace')
            if not poll.step(text):
                return 4
            if errors:
                errors = False
                poll.emit('RECOVERED poll_error')
        except Exception as e:
            if not errors:
                errors = True
                try:
                    poll.emit('ALERT poll_error: %s %s' % (type(e).__name__, str(e)[:200]))
                except Exception:
                    pass
        if i < ticks:
            pause(interval)
    poll.emit('ALERT poll_end: all %d ticks used; start a successor' % ticks)
    return 0


def wait(run_dir, after, interval, pause=time.sleep, clock=time.time, out=None):
    out = out or sys.stdout
    limit = 3 * interval + 180
    began = clock()
    while True:
        names = sorted(os.listdir(run_dir)) if os.path.isdir(run_dir) else []
        fresh = [n for n in names if re.fullmatch(r'event_\d{5}\.txt', n) and int(n[6:11]) > after]
        if fresh:
            for n in fresh:
                with open(os.path.join(run_dir, n), encoding='utf-8') as f:
                    print(f.read().strip(), file=out, flush=True)
            print('waiter_exit after=%d next_after=%d' % (after, int(fresh[-1][6:11])), file=out, flush=True)
            return 0
        ticks = [os.path.getmtime(os.path.join(run_dir, n)) for n in names if re.fullmatch(r'tick_\d{5}\.txt', n)]
        last = max(ticks) if ticks else began
        if clock() - last > limit:
            print('ALERT poll_silent: no tick for more than %d s; check the poll task' % limit, file=out, flush=True)
            return 5
        pause(5)


if __name__ == '__main__':
    mode, d, a, b = sys.argv[1:]
    sys.exit(run(d, int(a), int(b)) if mode == 'run' else wait(d, int(a), int(b)) if mode == 'wait' else 2)
