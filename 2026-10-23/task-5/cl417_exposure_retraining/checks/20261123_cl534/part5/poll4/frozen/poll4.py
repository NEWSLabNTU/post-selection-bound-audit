"""CL534 part 5 B: poll4 = poll3 (95c92e49) with watcher v4's and M_Y's fields, so that a hold or a silent death is an alert on the next probe.

Changed against poll3: the probe is poll4_probe_241.sh beside this file; nine further keys (WATCHED); the third word CHANGE; hold_why on
every event line; the wrapper runs under -I -B (and -X utf8, because -I ignores the environment's encoding setting); an event gets its
name by a hard link, so nothing is moved.  A further key that enters a value outside its quiet values is an ALERT, also as the first value
seen; a value that is missing or unknown counts as unreadable and is an alert.

Two deaths that no key's alarm value shows get an item of their own:
  ALERT watcher_ended   `watchers` falls to 0 while watch is no_pid or unreadable, or is absent after the installation was seen
  ALERT my_job_lost     my_job goes from alive to none

What is never announced as RECOVERED (one rule; such a return to a quiet value is a CHANGE):
  W_KEPT keys    (a) from the first probe of this run that shows a W_LATCH value or watcher_ended, until the run ends;
                 (b) on a probe whose watch is an alarm value, or is absent after the installation was seen in this run
                     (watch other than absent, or smoke_left other than no).
  MY_KEPT keys   (a) from the first probe of this run that shows a MY_LATCH value or my_job_lost, until the run ends;
                 (b) on a probe whose my_job is an alarm value, or is none after it was seen as anything else in this run.
Both lists hold one of the eight older keys (`watchers`, `my_deployed`): outside this rule those eight keep poll3's wording.

run   one long background task.  Per probe: tick_N.txt (raw), then done_N.txt (after its events are safely written; this is the
      liveness mark).  Per change: event_N.txt, written under another name and linked, never overwriting.  An event that cannot be
      written stays queued.  It ends only on a refusal or authentication failure (rule 8), a changed bound file, or after TICKS.
      Any other probe error is reported once; the same plain probe goes again at the next scheduled tick, with nothing changed.
wait  a second, disposable background task.  Its exit wakes the session: an event after the cursor, or a silent poll.
      Its exit never touches the poll.  A cursor is bound to the run's name.

usage: python -I -B poll4.py run RUN_DIR TICKS INTERVAL_S
       python -I -B poll4.py wait RUN_DIR RUN_NAME:AFTER_EVENT [SILENCE_ACK]
run rc: 0 ticks used; 3 bound file; 4 refused; 6 events left unwritten.  wait rc: 0 event; 2 bad cursor; 5 silent; 6 damaged event."""
import datetime, hashlib, os, re, subprocess, sys, time

T5 = 'D:/Codex/2026-10-23/task-5/'
PHASE_B = T5 + 'cl131_post_seed2_tools/phase_b'
WRAPPER = PHASE_B + '/ssh_log.py'
PROBE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'poll4_probe_241.sh').replace('\\', '/')
PROBE_SHA = '0041c0a4d0dc7e7edb7183a85c00d445c5ae904239299a850bcb190f5f3a3ee3'
WRAPPER_SHA = 'a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'
NORMAL = (('gpu_query', 'ok'), ('job', 'alive'), ('entry', 'alive'), ('terminal', 'absent'), ('steps_stale', 'no'),
          ('watchers', '0'), ('my_deployed', 'no'), ('evo_low', 'no'))
PARTIAL_ABNORMAL = {'job': 'gone', 'entry': 'gone', 'terminal': 'present', 'steps_stale': 'yes', 'my_deployed': 'yes', 'evo_low': 'yes'}
# key, quiet values (the first is the normal one), alarm values; 'unreadable' is an alarm for every key
WATCHED = (('watch', ('absent', 'alive', 'done'), ('held', 'gone', 'no_pid', 'unreadable')),
           ('watch_phase', ('none', 'waiting_mx_end', 'waiting_card', 'smoke', 'waiting_card_for_launch', 'launching', 'launched'), ('held', 'unreadable')),
           ('watch_alert', ('none',), ('present', 'unreadable')),
           ('watch_err', ('none', 'empty'), ('nonempty', 'unreadable')),
           ('watch_stale', ('no',), ('yes', 'unreadable')),
           ('smoke_left', ('no',), ('yes', 'unreadable')),
           ('my_job', ('none', 'alive'), ('gone', 'unreadable')),
           ('my_terminal', ('absent',), ('present', 'unreadable')),
           ('my_stale', ('none', 'no'), ('yes', 'unreadable')))
ALARMS = {key: alarms for key, _, alarms in WATCHED}
W_KEPT = ('watchers', 'watch', 'watch_phase', 'watch_alert', 'watch_err', 'watch_stale', 'smoke_left')
W_LATCH = (('watch', 'held'), ('watch', 'gone'), ('watch_phase', 'held'), ('watch_alert', 'present'), ('watch_err', 'nonempty'))
MY_KEPT = ('my_deployed', 'my_job', 'my_terminal', 'my_stale')
MY_LATCH = (('my_job', 'gone'), ('my_terminal', 'present'))
WHY_CAP = 200
AUTH_FAILED = ('Host key verification failed', 'Permission denied (publickey')
MAX_FAILED, FETCH_TIMEOUT_S, MIN_INTERVAL_S, AGE_FLOOR_S = 4, 180, 60, -120


def now():
    return datetime.datetime.now().astimezone().isoformat(timespec='seconds')


def sha(path):
    with open(path, 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()


def ascii_line(text):
    return ' '.join(str(text).split()).encode('ascii', 'backslashreplace').decode('ascii')


def bound_ok():
    """False: missing or different, so stop.  Any other read error raises: no probe is sent on that tick."""
    try:
        return sha(PROBE) == PROBE_SHA and sha(WRAPPER) == WRAPPER_SHA
    except FileNotFoundError:
        return False


def write_new(path, data):
    with open(path, 'xb') as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())


def publish(path, data, attempt):
    tmp = os.path.join(os.path.dirname(path), 'pending_%s_%d.tmp' % (os.path.basename(path), attempt))
    write_new(tmp, data)
    os.link(tmp, path)  # the whole file appears at once; an existing name is refused; the pending name stays


def fetch(path):
    """Output goes to the file, so a left-over ssh child cannot hold a pipe.  Returns the wrapper's exit code or 'outer_timeout'."""
    with open(path, 'xb') as f:
        try:
            return subprocess.run([sys.executable, '-I', '-B', '-X', 'utf8', 'ssh_log.py', '10.4.42.241', '--script', PROBE, '--timeout', '90'],
                                  cwd=PHASE_B, stdin=subprocess.DEVNULL, stdout=f, stderr=subprocess.STDOUT, timeout=FETCH_TIMEOUT_S).returncode
        except subprocess.TimeoutExpired:
            return 'outer_timeout'


def classify(text, rc):
    """-> (kind, seen, fields, why); kind is stop, complete or incomplete."""
    lines = [ln.rstrip('\r') for ln in text.split('\n')]
    refused = [ln for ln in lines if ln.startswith('REFUSED')]
    trailer = [m.group(1) for m in (re.match(r'\[ssh_log\] #\d+ host=\S+ rc=(\S+)$', ln) for ln in lines) if m]
    if refused:
        return 'stop', {}, {}, refused[0]
    if rc == 2 and not trailer:
        return 'stop', {}, {}, 'the wrapper returned 2 without sending: ' + next((ln for ln in reversed(lines) if ln.strip()), '')
    if 'probe_end' not in lines:
        if trailer[-1:] == ['255']:
            auth = [ln for ln in lines if any(m in ln for m in AUTH_FAILED)]
            if auth:
                return 'stop', {}, {}, auth[0]
        seen = {k: v for k, v in PARTIAL_ABNORMAL.items() if '%s=%s' % (k, v) in lines}  # only exact abnormal answers count
        for key, _, alarms in WATCHED:
            for value in alarms:
                if '%s=%s' % (key, value) in lines:
                    seen[key] = value
        partial = {'hold_why': ln.partition('=')[2] for ln in lines if ln.startswith('hold_why=')}
        partial.update(('watch', v) for v in ('alive', 'done') if 'watch=%s' % v in lines)  # no change by itself: only that it is installed
        return 'incomplete', seen, partial, 'wrapper_rc=%s ssh_rc=%s' % (rc, trailer[-1] if trailer else 'none')
    fields = {}
    for ln in lines:
        key, sep, value = ln.partition('=')
        if sep and re.fullmatch(r'[a-z_]+', key):
            fields[key] = value
    seen = {key: fields.get(key, 'unreadable') for key, _ in NORMAL}
    before = lines[:next((i for i, ln in enumerate(lines) if ln.startswith('time=')), 0)]
    seen['gpu_query'] = 'ok' if any(re.match(r'\d+, \d+ MiB', ln) for ln in before) else 'unreadable'
    age = fields.get('step_log_age_s', '')
    if not fields.get('steps', '').isdigit() or not re.fullmatch(r'-?\d+', age) or int(age) < AGE_FLOOR_S:
        seen['steps_stale'] = 'unreadable'  # the probe answers "no" when its numbers are empty
    if not fields.get('evo_free', '').isdigit():
        seen['evo_low'] = 'unreadable'
    for key, quiet, alarms in WATCHED:
        seen[key] = fields[key] if fields.get(key) in quiet + alarms else 'unreadable'
    return 'complete', seen, fields, ''


class Poll:
    def __init__(self, run_dir, out=None):
        self.dir, self.out = run_dir, sys.stdout if out is None else out
        self.last = dict(NORMAL, **{key: quiet[0] for key, quiet, _ in WATCHED})
        self.w_latched, self.installed, self.my_latched, self.job_seen = False, False, False, False
        self.hold_why = 'none'
        self.failed, self.failing, self.error, self.started = 0, False, None, False
        self.queue, self.written, self.attempt = [], 0, 0

    def say(self, text):
        try:
            print(text, file=self.out, flush=True)
        except Exception:  # stdout is only a copy
            self.out = open(os.devnull, 'w')

    def emit(self, text):
        line = ascii_line('at=%s %s hold_why=%s' % (now(), text, self.hold_why))
        self.queue.append(line)
        self.say(line)

    def flush(self):
        while self.queue:
            n = self.written + 1
            self.attempt += 1
            try:
                publish(os.path.join(self.dir, 'event_%05d.txt' % n), ('event=%d %s\n' % (n, self.queue[0])).encode('ascii'), self.attempt)
            except Exception as e:
                self.say('event %d not written yet: %s' % (n, ascii_line(repr(e))[:200]))
                return False
            self.written = n
            self.queue.pop(0)
        return True

    def judge(self, seen, fields):
        """The rule in the docstring, before self.last moves.  -> the keys that are no recovery on this probe; the items for unshown deaths."""
        watch, job = seen.get('watch'), seen.get('my_job')
        deaths = []
        if watch not in (None, 'absent') or fields.get('watch') in ('alive', 'done') or seen.get('smoke_left') not in (None, 'no'):
            self.installed = True
        if job not in (None, 'none'):
            self.job_seen = True
        if any(seen.get(key) == value for key, value in W_LATCH):
            self.w_latched = True
        if any(seen.get(key) == value for key, value in MY_LATCH):
            self.my_latched = True
        if seen.get('watchers') == '0' and self.last['watchers'] != '0' and (watch in ('no_pid', 'unreadable') or (watch == 'absent' and self.installed)):
            self.w_latched = True
            deaths.append('ALERT watcher_ended (watch=%s, count was %s)' % (watch, self.last['watchers']))
        if job == 'none' and self.last['my_job'] == 'alive':
            self.my_latched = True
            deaths.append('ALERT my_job_lost (the job was alive, now it has no PID file)')
        kept = ()
        if self.w_latched or watch in ALARMS['watch'] or (watch == 'absent' and self.installed):
            kept += W_KEPT
        if self.my_latched or job in ALARMS['my_job'] or (job == 'none' and self.job_seen):
            kept += MY_KEPT
        return kept, deaths

    def step(self, kind, seen, fields, why, error, tick):
        changes = []
        if kind == 'complete':
            if self.failing:
                changes.append('RECOVERED probe_failing')
            if self.error is not None:
                changes.append('RECOVERED probe_error')
            self.failed, self.failing, self.error = 0, False, None
        else:
            self.failed += 1
            if error is not None and error != self.error:
                changes.append('ALERT probe_error (%s)' % error)
                self.error = error
            if self.failed >= MAX_FAILED and not self.failing:
                changes.append('ALERT probe_failing (failed=%d, %s)' % (self.failed, why))
                self.failing = True
        if kind == 'complete' or 'hold_why' in fields:
            self.hold_why = ascii_line(fields.get('hold_why', ''))[:WHY_CAP] or 'unreadable'
        kept, deaths = self.judge(seen, fields)
        for key, normal in NORMAL:
            if key in seen and seen[key] != self.last[key]:
                word = 'ALERT' if seen[key] != normal else 'CHANGE' if key in kept else 'RECOVERED'
                changes.append('%s %s=%s (was %s)' % (word, key, seen[key], self.last[key]))
                self.last[key] = seen[key]
        for key, quiet, _ in WATCHED:
            if key in seen and seen[key] != self.last[key]:
                if seen[key] not in quiet:
                    word = 'ALERT'
                elif self.last[key] not in quiet and key not in kept:
                    word = 'RECOVERED'
                else:
                    word = 'CHANGE'
                changes.append('%s %s=%s (was %s)' % (word, key, seen[key], self.last[key]))
                self.last[key] = seen[key]
        changes.extend(deaths)
        if kind == 'complete' and not self.started:
            self.started = True
            changes.insert(0, 'STARTED first complete probe')
        if changes:
            self.emit('; '.join(changes) + ' | file=%s probe_time=%s steps=%s evo_free=%s' % (tick, fields.get('time'), fields.get('steps'), fields.get('evo_free')))


def read_tick(path, pause):
    for k in range(5):
        try:
            with open(path, 'rb') as f:
                return f.read().decode('utf-8', 'replace')
        except OSError:
            if k == 4:
                return None
            pause(1)


def run(run_dir, ticks, interval, fetch_one=None, pause=time.sleep, check=None, out=None):
    fetch_one, check = fetch_one or fetch, check or bound_ok
    os.makedirs(run_dir)  # an existing name fails here, before any probe
    write_new(os.path.join(run_dir, 'START.txt'), ('interval_s=%s\nticks=%d\npid=%d\nat=%s\npoll4_sha256=%s\nprobe_sha256=%s\nwrapper_sha256=%s\n'
              % (interval, ticks, os.getpid(), now(), sha(__file__), PROBE_SHA, WRAPPER_SHA)).encode('ascii'))
    poll = Poll(run_dir, out)

    def stop(code, text):
        try:
            poll.emit(text)
            poll.flush()
        except Exception:
            pass
        return code

    for i in range(1, ticks + 1):
        tick = 'tick_%05d.txt' % i
        path = os.path.join(run_dir, tick)
        kind, seen, fields, why, error, rc = 'incomplete', {}, {}, '', None, None
        try:
            ok = check()
        except Exception as e:
            ok = None
            error = why = 'binding read: %s errno=%s' % (type(e).__name__, getattr(e, 'errno', None))
        if ok is False:
            return stop(3, 'ALERT bound_file_changed: no probe sent; poll stopped')
        if ok:
            sent = False
            try:
                rc = fetch_one(path)
                sent = True
            except Exception as e:
                error = why = 'fetch: %s errno=%s' % (type(e).__name__, getattr(e, 'errno', None))
            if sent:
                text = read_tick(path, pause)
                if text is None:
                    return stop(4, 'ALERT probe_unclassified: %s cannot be read, so no further probe is sent' % tick)
                try:
                    kind, seen, fields, why = classify(text, rc)
                except Exception as e:
                    error = why = 'classify: %s' % type(e).__name__
                if kind == 'stop':
                    return stop(4, 'ALERT probe_refused: [%s] | file=%s script=%s sha256=%s; poll stopped (rule 8)' % (why[:200], tick, PROBE, PROBE_SHA))
                if kind == 'incomplete' and error is None and rc not in (0, 'outer_timeout'):
                    error = 'wrapper exit %s' % rc
        try:
            poll.step(kind, seen, fields, why, error, tick)
            if poll.flush():
                write_new(os.path.join(run_dir, 'done_%05d.txt' % i), ('%s rc=%s %s %s\n' % (now(), rc, kind, ascii_line(why))).encode('ascii'))
        except Exception as e:
            poll.say('tick %d not closed: %s' % (i, ascii_line(repr(e))[:200]))  # no done mark, so the waiter reports silence
        if i < ticks:
            pause(interval)
    poll.emit('ALERT poll_end: all %d ticks used, start a successor' % ticks)
    return 0 if poll.flush() else 6


def wait(run_dir, cursor, ack=None, pause=time.sleep, clock=time.time, out=None):
    out = sys.stdout if out is None else out
    name = os.path.basename(os.path.normpath(run_dir))
    run_name, _, after = cursor.rpartition(':')

    def say(text):
        print(ascii_line(text), file=out, flush=True)

    if run_name != name or not after.isdigit():
        say('BAD_CURSOR %s for run %s' % (cursor, name))
        return 2
    after = int(after)
    began = seen_at = clock()
    grace = 0
    graced = False
    while True:
        names = os.listdir(run_dir) if os.path.isdir(run_dir) else []
        events = sorted(int(n[6:11]) for n in names if re.fullmatch(r'event_\d{5}\.txt', n))
        if after > (events[-1] if events else 0):
            say('BAD_CURSOR %d is above the last event' % after)
            return 2
        good = after
        for n in [e for e in events if e > after]:
            path = os.path.join(run_dir, 'event_%05d.txt' % n)
            try:
                with open(path, 'rb') as f:
                    body = f.read().decode('ascii')
            except (OSError, ValueError):
                body = ''
            if not body.endswith('\n') or not body.startswith('event=%d ' % n):
                say('ALERT damaged_event %s' % path)
                say('waiter_exit next=%s:%d' % (name, good))
                return 6
            say(body)
            good = n
        if good > after:
            say('waiter_exit next=%s:%d' % (name, good))
            return 0
        interval = 300
        if 'START.txt' in names:
            with open(os.path.join(run_dir, 'START.txt'), encoding='ascii') as f:
                interval = float(re.search(r'^interval_s=(\S+)$', f.read(), re.M).group(1))
        limit = 3 * interval + FETCH_TIMEOUT_S
        marks = [os.path.getmtime(os.path.join(run_dir, n)) for n in names if re.fullmatch(r'done_\d{5}\.txt', n)]
        last = '%.3f' % max(marks) if marks else 'none'
        since = max(marks) if marks and last != ack else began
        t = clock()
        if t - seen_at > 120 and not graced:  # this PC slept; one bounded grace for the poll's next probe
            graced, grace = True, t + interval + FETCH_TIMEOUT_S
        seen_at = t
        if t - since > limit and t > grace:
            say('ALERT poll_silent: no finished probe for more than %d s, last=%s; check the poll task' % (limit, last))
            say('waiter_exit next=%s:%d silence_ack=%s' % (name, after, last))
            return 5
        pause(5)


def main(argv):
    if len(argv) in (3, 4) and argv[0] == 'wait' and os.path.isabs(argv[1]):
        return wait(argv[1], argv[2], argv[3] if len(argv) == 4 else None)
    if len(argv) == 4 and argv[0] == 'run' and os.path.isabs(argv[1]) and argv[2].isdigit() and argv[3].isdigit() and int(argv[2]) >= 1 and int(argv[3]) >= MIN_INTERVAL_S:
        return run(argv[1], int(argv[2]), int(argv[3]))
    print('bad arguments')
    return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
