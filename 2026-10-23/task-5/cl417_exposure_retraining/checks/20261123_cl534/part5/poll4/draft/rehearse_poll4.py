"""Rehearsal of poll4 (CL534 part 5 B) on stand-ins and on the states of WORLD_OUTPUT.  No ssh, nothing on a server, nothing deleted.
Expected outcomes are written below, before any run.  It is run on the frozen copy, whose probe SHA is filled in.

1 poll3's behaviours, with poll3's own cases and wording.
2 the table: each alarm value is an ALERT on the first probe that shows it (first value seen, from the normal state, from each phase before
  it, from another alarm value); it is in an event file written on that tick; a waiter that was already waiting returns it at its next 5 s look.
3 a hold or a silent death is never announced as RECOVERED.
4 the states of wsl_watch_states.py (real installer, real watcher v4) classify as written here, and the same holds for them.

Replaced: the probe transport (a stand-in, also as a real child process named ssh_log.py), the sleeps, the clocks, the bound paths where named.
Not covered: real ssh, the harness keeping a background task alive, sleep or restart of this PC, a hung df or nvidia-smi on 241.

usage: python -I -B rehearse_poll4.py POLL4_PY NEW_WORK_DIR WORLD_OUTPUT.txt"""
import base64, hashlib, io, json, os, re, subprocess, sys, threading, time, types

if len(sys.argv) != 4:
    sys.exit('usage: rehearse_poll4.py POLL4_PY NEW_WORK_DIR WORLD_OUTPUT.txt')
src, work, world_path = (os.path.abspath(a) for a in sys.argv[1:])
sys.stdout.reconfigure(newline='\n')


def load_source(name, path):
    mod = types.ModuleType(name)
    mod.__file__ = path
    with open(path, 'rb') as f:
        exec(compile(f.read(), path, 'exec'), mod.__dict__)
    return mod


P = load_source('poll4', src)
os.makedirs(work)
total = failed = 0


def verdict(name, ok, detail=''):
    global total, failed
    total += 1
    failed += not ok
    line = '%s %03d %s%s' % ('PASS' if ok else 'FAIL', total, name, (' | ' + str(detail)) if detail else '')
    print(line.encode('ascii', 'backslashreplace').decode('ascii'), flush=True)


# ================================================================ the expectations
NORMAL_NEW = {'watch': 'absent', 'watch_phase': 'none', 'watch_alert': 'none', 'watch_err': 'none', 'watch_stale': 'no',
              'smoke_left': 'no', 'my_job': 'none', 'my_terminal': 'absent', 'my_stale': 'none'}
# the specification's table
ALARM = [('watch', 'held'), ('watch', 'gone'), ('watch', 'no_pid'), ('watch', 'unreadable'), ('watch_phase', 'held'), ('watch_phase', 'unreadable'),
         ('watch_alert', 'present'), ('watch_err', 'nonempty'), ('watch_stale', 'yes'), ('smoke_left', 'yes'), ('my_job', 'gone'),
         ('my_job', 'unreadable'), ('my_terminal', 'present'), ('my_stale', 'yes')]
QUIET_OTHER = [('watch', 'alive'), ('watch', 'done'), ('watch_phase', 'waiting_mx_end'), ('watch_phase', 'waiting_card'), ('watch_phase', 'smoke'),
               ('watch_phase', 'waiting_card_for_launch'), ('watch_phase', 'launching'), ('watch_phase', 'launched'), ('watch_err', 'empty'),
               ('my_job', 'alive'), ('my_stale', 'no')]
HOLD_VALUES = (('watch', 'held'), ('watch', 'gone'), ('watch_phase', 'held'), ('watch_alert', 'present'))  # never left as RECOVERED

WAIT = {'watchers': '1', 'watch': 'alive', 'watch_phase': 'waiting_mx_end', 'watch_err': 'empty'}
MX_ENDED = {'job': 'gone', 'entry': 'gone', 'terminal': 'present'}
PHASES = [
    ('not installed', {}),
    ('watcher without a saved state', {'watchers': '1', 'watch': 'alive', 'watch_err': 'empty'}),
    ('waiting_mx_end', WAIT),
    ('waiting_card', dict(WAIT, watch_phase='waiting_card', **MX_ENDED)),
    ('smoke', dict(WAIT, watch_phase='smoke', **MX_ENDED)),
    ('waiting_card_for_launch', dict(WAIT, watch_phase='waiting_card_for_launch', **MX_ENDED)),
    ('launching', dict(WAIT, watch_phase='launching', my_deployed='yes', my_job='alive', **MX_ENDED)),
    ('launched, watcher still there', dict(WAIT, watch_phase='launched', my_deployed='yes', my_job='alive', my_stale='no', **MX_ENDED)),
    ('launched', dict(WAIT, watchers='0', watch='done', watch_phase='launched', my_deployed='yes', my_job='alive', my_stale='no', **MX_ENDED)),
]

# the states of wsl_watch_states.py; what a state does not name has the world's default
W_DEFAULT = dict({'gpu_query': 'ok', 'job': 'gone', 'entry': 'gone', 'terminal': 'absent', 'steps_stale': 'no', 'watchers': '0', 'my_deployed': 'no',
                  'evo_low': 'no'}, **NORMAL_NEW)
W_GATE_HELD = {'terminal': 'present', 'watch': 'held', 'watch_phase': 'held', 'watch_alert': 'present', 'watch_err': 'empty'}
W_DIED = {'terminal': 'present', 'watch': 'gone', 'watch_phase': 'smoke', 'watch_err': 'nonempty'}
W_LAUNCHED = {'terminal': 'present', 'my_deployed': 'yes', 'watch': 'done', 'watch_phase': 'launched', 'watch_err': 'empty', 'my_job': 'alive', 'my_stale': 'no'}
W_STATES = {
    'absent': {'watch': 'absent'},
    'waiting': WAIT,
    'held_failed_record': W_GATE_HELD,
    'held_malformed_record': W_GATE_HELD,
    'held_after_gate': {'terminal': 'present', 'watch': 'held', 'watch_phase': 'held', 'watch_err': 'empty'},
    'held_still_alive': dict(WAIT, watch='held', watch_phase='held'),
    'held_empty_alert': dict(WAIT, watch='held', watch_alert='present'),
    'held_over_launched': dict(W_LAUNCHED, watch='held', watch_alert='present'),
    'died_pin_refusal': W_DIED,
    'install_no_pid': {'watch': 'no_pid'},
    'watch_pid_garbage': dict(WAIT, watch='unreadable'),
    'state_malformed': dict(WAIT, watch_phase='unreadable'),
    'watch_stale': dict(WAIT, watch_stale='yes'),
    'smoke_left_job': dict(W_DIED, smoke_left='yes'),
    'smoke_left_child': dict(W_DIED, smoke_left='yes'),
    'launched': W_LAUNCHED,
    'job_gone': dict(W_LAUNCHED, my_job='gone'),
    'job_reused': dict(W_LAUNCHED, my_job='gone'),
    'job_pid_garbage': dict(W_LAUNCHED, my_job='unreadable'),
    'job_no_pid': dict(W_LAUNCHED, my_job='unreadable'),
    'job_terminal': dict(W_LAUNCHED, my_job='gone', my_terminal='present'),
    'job_stale': dict(W_LAUNCHED, my_stale='yes'),
}
W_WHY = {  # the start of hold_why; every other state: exactly none
    'held_failed_record': "M_X ended 'run_failed', not 'completed_finished'",
    'held_malformed_record': 'terminal record unreadable or malformed: JSONDecodeError(',
    'held_after_gate': 'smoke ended before 50 steps: run_failed',
    'held_still_alive': 'crafted: held while the process lives',
    'held_over_launched': 'crafted: an alert beside a launched state',
}


# ================================================================ the stand-ins
def probe(gpu=True, end=True, **kw):
    f = dict(time='2026-11-23T02:00:00+08:00', watchers='0', hold_why='none', **NORMAL_NEW)
    f.update(job='alive', entry='alive', terminal='absent', steps='140000', steps_stale='no', step_log_age_s='-2', my_deployed='no',
             evo_low='no', evo_free='143700000000')
    f.update(kw)
    s = ('0, 13714 MiB, 53 %\n' if gpu else '') + ''.join('%s=%s\n' % (k, v) for k, v in f.items() if v is not None)
    return s + ('probe_end\n\n[ssh_log] #1 host=10.4.42.241 rc=0\n' if end else '\n[ssh_log] #1 host=10.4.42.241 rc=timeout\n')


def answer(*states, **kw):
    d = {}
    for s in states:
        d.update(s)
    d.update(kw)
    return probe(**d), 0


def cut(*lines):
    return ''.join(x + '\n' for x in lines) + '\n[ssh_log] #1 host=10.4.42.241 rc=timeout\n', 0


OK = (probe(), 0)
LOW = (probe(evo_low='yes', evo_free='49999999999'), 0)
LOWER = (probe(evo_low='yes', evo_free='12000000000'), 0)
DEAD = (probe(job='gone', entry='gone', terminal='present'), 0)
PART = ('0, 13714 MiB\n\n[ssh_log] #1 host=10.4.42.241 rc=timeout\n', 0)
PART_GONE = ('job=gone\n\n[ssh_log] #1 host=10.4.42.241 rc=timeout\n', 0)
CUT = (probe(end=False, evo_free='49'), 0)
TRACE = ('Traceback\nFileExistsError: [WinError 183]\n', 1)
OUTER = ('', 'outer_timeout')
R13, R5 = ('raise', 13), ('raise', 5)
END = 'ALERT poll_end'
F, RF, E, RE_ = 'ALERT probe_failing', 'RECOVERED probe_failing', 'ALERT probe_error', 'RECOVERED probe_error'
A_LOW, R_LOW = 'ALERT evo_low=yes', 'RECOVERED evo_low=no'


def one(k, abnormal, normal):
    return [OK, (probe(**{k: abnormal}), 0), (probe(**{k: abnormal}), 0), OK], ['STARTED', 'ALERT %s=%s' % (k, abnormal), 'RECOVERED %s=%s' % (k, normal), END]


# ================================================================ 1 poll3's cases
# name, probe answers in order, expected rc, expected events, expected probes sent
CASES = [
    ('ruled case: below 50 GB, then back', [OK, LOW, LOWER, LOW, OK, OK], 0, ['STARTED', A_LOW, R_LOW, END], 6),
    ('all normal', [OK] * 4, 0, ['STARTED', END], 4),
    ('low twice', [OK, LOW, OK, LOW, OK], 0, ['STARTED', A_LOW, R_LOW, A_LOW, R_LOW, END], 5),
    ('already low at the first probe', [LOW, LOW], 0, ['STARTED+' + A_LOW, END], 2),
    ('job ends', [OK, DEAD, DEAD, DEAD], 0, ['STARTED', 'ALERT job=gone+ALERT entry=gone+ALERT terminal=present', END], 4),
    ('job gone first, record later', [OK, (probe(job='gone'), 0), (probe(job='gone', terminal='present'), 0)], 0, ['STARTED', 'ALERT job=gone', 'ALERT terminal=present', END], 3),
    ('watcher count changes', [OK, (probe(watchers='1'), 0), (probe(watchers='1'), 0), (probe(watchers='2'), 0)], 0, ['STARTED', 'ALERT watchers=1', 'ALERT watchers=2', END], 4),
    ('low while stale', [OK, LOW, (probe(evo_low='yes', evo_free='1', steps_stale='yes'), 0)], 0, ['STARTED', A_LOW, 'ALERT steps_stale=yes', END], 3),
]
for key, bad, good in (('job', 'gone', 'alive'), ('entry', 'gone', 'alive'), ('terminal', 'present', 'absent'), ('steps_stale', 'yes', 'no'),
                       ('watchers', '1', '0'), ('my_deployed', 'yes', 'no'), ('evo_low', 'yes', 'no')):
    seq, want = one(key, bad, good)
    CASES.append(('alert once and recovery: ' + key, seq, 0, want, 4))
for label, text, tag, back in (
        ('free number empty', probe(evo_free=''), 'evo_low', 'no'),
        ('step count empty', probe(steps=''), 'steps_stale', 'no'),
        ('age empty', probe(step_log_age_s=''), 'steps_stale', 'no'),
        ('age hugely negative', probe(step_log_age_s='-1764000000'), 'steps_stale', 'no'),
        ('field missing', probe(job=None), 'job', 'alive'),
        ('nvidia-smi line missing', probe(gpu=False), 'gpu_query', 'ok')):
    CASES.append(('unreadable once, then back: ' + label, [OK, (text, 0), (text, 0), OK], 0,
                  ['STARTED', 'ALERT %s=unreadable' % tag, 'RECOVERED %s=%s' % (tag, back), END], 4))
CASES += [
    ('age -10 is normal', [OK, (probe(step_log_age_s='-10'), 0)], 0, ['STARTED', END], 2),
    ('three failures only', [OK, PART, PART, PART, OK], 0, ['STARTED', END], 5),
    ('counter resets', [OK, PART, PART, PART, OK, PART, PART, PART, OK], 0, ['STARTED', END], 9),
    ('failing exactly at the fourth', [OK, PART, PART, PART, PART], 0, ['STARTED', F, END], 5),
    ('outer timeouts', [OK, OUTER, OUTER, OUTER, OUTER, OK], 0, ['STARTED', F, RF, END], 6),
    ('long failure twice', [OK] + [PART] * 6 + [OK] + [PART] * 4 + [OK, OK], 0, ['STARTED', F, RF, F, RF, END], 14),
    ('change at the end of an outage', [OK] + [PART] * 4 + [LOW], 0, ['STARTED', F, RF + '+' + A_LOW, END], 6),
    ('low, cut answer, still low', [OK, LOW, CUT, LOW], 0, ['STARTED', A_LOW, END], 4),
    ('partial answer with job gone', [OK, PART_GONE, PART_GONE, OK], 0, ['STARTED', 'ALERT job=gone', 'RECOVERED job=alive', END], 4),
    ('wrapper error once, then back', [OK, TRACE, TRACE, OK, TRACE, OK], 0, ['STARTED', E, RE_, E, RE_, END], 6),
    ('a different error is reported', [OK, R13, R13, R5, OK], 0, ['STARTED', E, E, RE_, END], 5),
    ('errors also count as failures', [OK, R13, R13, R13, R13, OK], 0, ['STARTED', E, F, RF + '+' + RE_, END], 6),
    ('unrelated permission text is no refusal', [OK, (probe() + 'grep: /proc/1: Permission denied\n', 0)], 0, ['STARTED', END], 2),
    ('refused word, first probe', [('REFUSED: denied word\n', 2), OK], 4, ['ALERT probe_refused'], 1),
    ('refused host', [OK, ('REFUSED host\n', 2), OK], 4, ['STARTED', 'ALERT probe_refused'], 2),
    ('refused rm', [OK, ('REFUSED: rm outside CL131 dirs: rm x\n', 2), OK], 4, ['STARTED', 'ALERT probe_refused'], 2),
    ('wrapper usage error', [OK, ('usage: ssh_log.py\n', 2), OK], 4, ['STARTED', 'ALERT probe_refused'], 2),
    ('host key failure', [('Host key verification failed.\n\n[ssh_log] #1 host=10.4.42.241 rc=255\n', 0), OK], 4, ['ALERT probe_refused'], 1),
    ('key refused', [('x@y: Permission denied (publickey).\n\n[ssh_log] #1 host=10.4.42.241 rc=255\n', 0), OK], 4, ['ALERT probe_refused'], 1),
]

# ================================================================ 2 the table
for key, value in ALARM:
    CASES.append(('first value seen: %s=%s' % (key, value), [answer({key: value})], 0, ['STARTED+ALERT %s=%s' % (key, value), END], 1))
FIRST_WAIT = 'STARTED+ALERT watchers=1+CHANGE watch=alive+CHANGE watch_phase=waiting_mx_end+CHANGE watch_err=empty'
for label, base, first in (('the normal state', {}, 'STARTED'), ('waiting', WAIT, FIRST_WAIT)):
    for key, value in ALARM:
        back = dict(NORMAL_NEW, **base)[key]
        word = 'CHANGE' if (key, value) in HOLD_VALUES else 'RECOVERED'
        CASES.append(('from %s and back: %s=%s' % (label, key, value), [answer(base), answer(base, {key: value}), answer(base, {key: value}), answer(base)], 0,
                      [first, 'ALERT %s=%s' % (key, value), '%s %s=%s' % (word, key, back), END], 4))
for key, value in ALARM:
    for key2, value2 in ALARM:
        if key == key2 and value != value2:
            CASES.append(('from alarm to alarm: %s %s to %s' % (key, value, value2), [answer({key: value}), answer({key: value2})], 0,
                          ['STARTED+ALERT %s=%s' % (key, value), 'ALERT %s=%s' % (key, value2), END], 2))
for key, value in QUIET_OTHER:
    CASES.append(('quiet change: %s=%s' % (key, value), [OK, answer({key: value})], 0, ['STARTED', 'CHANGE %s=%s' % (key, value), END], 2))
for key, normal in NORMAL_NEW.items():
    for label, value in (('missing', None), ('unknown', 'strange')):
        CASES.append(('%s value fails closed: %s' % (label, key), [OK, answer({key: value}), OK], 0,
                      ['STARTED', 'ALERT %s=unreadable' % key, 'RECOVERED %s=%s' % (key, normal), END], 3))
for key, value in ALARM + [('watch_alert', 'unreadable'), ('watch_err', 'unreadable')]:
    CASES.append(('incomplete probe still reports %s=%s' % (key, value), [OK, cut('0, 13714 MiB', '%s=%s' % (key, value))], 0,
                  ['STARTED', 'ALERT %s=%s' % (key, value), END], 2))
CASES += [
    ('a cut word is no answer', [OK, cut('watch=hel'), OK], 0, ['STARTED', END], 3),
    ('quiet words of an incomplete probe are ignored', [OK, cut('watch=alive', 'watch_phase=smoke', 'my_job=alive'), OK], 0, ['STARTED', END], 3),
]

# ================================================================ 3 holds and deaths
WHY = "M_X ended 'run_failed', not 'completed_finished'"
HELD_ALIVE = dict(WAIT, watch='held', watch_phase='held', watch_alert='present', hold_why=WHY)
HELD_EXITED = dict(HELD_ALIVE, watchers='0')
GONE = dict(WAIT, watchers='0', watch='gone')
STALE = dict(WAIT, watch_stale='yes')
LAUNCHING = dict(WAIT, watch_phase='launching', my_deployed='yes', my_job='alive')
A_HELD = 'ALERT watch=held+ALERT watch_phase=held+ALERT watch_alert=present'
CASES += [
    ('held, then the watcher exits', [answer(WAIT), answer(HELD_ALIVE), answer(HELD_EXITED), answer(HELD_EXITED)], 0, [FIRST_WAIT, A_HELD, 'CHANGE watchers=0', END], 4),
    ('held and exited within one interval', [answer(WAIT), answer(HELD_EXITED)], 0, [FIRST_WAIT, 'CHANGE watchers=0+' + A_HELD, END], 2),
    ('held at the first probe', [answer(HELD_EXITED)], 0, ['STARTED+' + A_HELD + '+CHANGE watch_err=empty', END], 1),
    ('held at the first probe, CRLF', [(probe(**HELD_EXITED).replace('\n', '\r\n'), 0)], 0, ['STARTED+' + A_HELD + '+CHANGE watch_err=empty', END], 1),
    ('silent death', [answer(WAIT), answer(GONE), answer(GONE)], 0, [FIRST_WAIT, 'CHANGE watchers=0+ALERT watch=gone', END], 3),
    ('death between the count and the liveness', [answer(WAIT), answer(WAIT, watch='gone'), answer(GONE)], 0, [FIRST_WAIT, 'ALERT watch=gone', 'CHANGE watchers=0', END], 3),
    ('death with a traceback', [answer(WAIT), answer(GONE, watch_err='nonempty')], 0, [FIRST_WAIT, 'CHANGE watchers=0+ALERT watch=gone+ALERT watch_err=nonempty', END], 2),
    ('stale, then dead: no recovery', [answer(WAIT), answer(STALE), answer(GONE)], 0,
     [FIRST_WAIT, 'ALERT watch_stale=yes', 'CHANGE watchers=0+ALERT watch=gone+CHANGE watch_stale=no', END], 3),
    ('stale, then held: no recovery', [answer(WAIT), answer(STALE), answer(HELD_EXITED)], 0,
     [FIRST_WAIT, 'ALERT watch_stale=yes', 'CHANGE watchers=0+' + A_HELD + '+CHANGE watch_stale=no', END], 3),
    ('unreadable PID, then the process ends', [answer(WAIT), answer(WAIT, watch='unreadable'), answer(WAIT, watch='unreadable', watchers='0')], 0,
     [FIRST_WAIT, 'ALERT watch=unreadable', 'CHANGE watchers=0', END], 3),
    ('held, then the folder is removed', [answer(HELD_EXITED), OK], 0,
     ['STARTED+' + A_HELD + '+CHANGE watch_err=empty', 'CHANGE watch=absent+CHANGE watch_phase=none+CHANGE watch_alert=none+CHANGE watch_err=none', END], 2),
    ('alive, then folder and process vanish', [answer(WAIT), OK], 0,
     [FIRST_WAIT, 'CHANGE watchers=0+CHANGE watch=absent+CHANGE watch_phase=none+CHANGE watch_err=none', END], 2),
    ('cut answer with a hold, then the watcher has exited', [answer(WAIT), cut('watch=held'), answer(HELD_EXITED)], 0,
     [FIRST_WAIT, 'ALERT watch=held', 'CHANGE watchers=0+ALERT watch_phase=held+ALERT watch_alert=present', END], 3),
    ('a hold at the end of an outage', [answer(WAIT)] + [PART] * 4 + [answer(HELD_EXITED)], 0, [FIRST_WAIT, F, RF + '+CHANGE watchers=0+' + A_HELD, END], 6),
    ('install window, then alive', [OK, answer(watch='no_pid'), answer(WAIT)], 0,
     ['STARTED', 'ALERT watch=no_pid', 'ALERT watchers=1+RECOVERED watch=alive+CHANGE watch_phase=waiting_mx_end+CHANGE watch_err=empty', END], 3),
    ('stale, then saving again', [answer(WAIT), answer(STALE), answer(WAIT)], 0, [FIRST_WAIT, 'ALERT watch_stale=yes', 'RECOVERED watch_stale=no', END], 3),
    ('successful launch, the watcher exits', [answer(LAUNCHING), answer(LAUNCHING, watch_phase='launched'),
                                              answer(LAUNCHING, watch_phase='launched', watchers='0', watch='done', my_stale='no')], 0,
     ['STARTED+ALERT watchers=1+ALERT my_deployed=yes+CHANGE watch=alive+CHANGE watch_phase=launching+CHANGE watch_err=empty+CHANGE my_job=alive',
      'CHANGE watch_phase=launched', 'RECOVERED watchers=0+CHANGE watch=done+CHANGE my_stale=no', END], 3),
]


def bodies(d):
    out = []
    for n in sorted(os.listdir(d)):
        if n.startswith('event_'):
            with open(os.path.join(d, n), encoding='ascii') as f:
                out.append(f.read())
    return out


def tags(body):
    return '+'.join(re.findall(r'STARTED|(?:ALERT|RECOVERED|CHANGE) [a-z_]+(?:=[a-z0-9_]+)?', body.split(' hold_why=', 1)[0]))


def play(d, seq, interval=7, out=None, check=lambda: True, pause=None):
    it, sent, pauses = iter(seq), [], []

    def fake(path):
        sent.append(1)
        a, b = next(it)
        with open(path, 'xb') as f:
            f.write(b'' if a == 'raise' else a.encode('utf-8'))
        if a == 'raise':
            raise OSError(b, 'stand-in')
        return b

    rc = P.run(d, len(seq), interval, fetch_one=fake, pause=pause or pauses.append, check=check, out=io.StringIO() if out is None else out)
    return rc, len(sent), pauses


def at_once(d, before, shown):
    """A waiter already waits when `shown` is probed.  -> problems, events."""
    name = os.path.basename(d)
    looked, written = threading.Event(), threading.Event()
    w = {'pauses': [], 'text': ''}
    at_tick = []
    between_calls = []

    def waiter_pause(s):
        w['pauses'].append(s)
        looked.set()
        if len(w['pauses']) > 1:
            raise RuntimeError('not returned at the next look')
        written.wait(20)

    def waiter():
        buf = io.StringIO()
        try:
            w['rc'] = P.wait(d, name + ':1', pause=waiter_pause, out=buf)
        except Exception as e:
            w['error'] = repr(e)
        w['text'] = buf.getvalue()
        looked.set()

    thread = threading.Thread(target=waiter, daemon=True)

    def between(s):
        between_calls.append(s)
        if len(between_calls) == 1:  # after tick 1
            thread.start()
            looked.wait(20)
        elif len(between_calls) == 2:  # after tick 2, the first that shows it
            at_tick.extend(os.listdir(d))
            written.set()
            thread.join(20)

    rc, sent, _ = play(d, [before, shown, shown], pause=between)
    b = bodies(d)
    bad = []
    if rc != 0 or sent != 3 or len(b) != 3:
        bad.append('rc=%s sent=%s events=%d' % (rc, sent, len(b)))
    if 'event_00002.txt' not in at_tick or 'done_00002.txt' not in at_tick or 'tick_00003.txt' in at_tick:
        bad.append('not written on that tick')
    if len(b) > 1 and ('file=tick_00002.txt' not in b[1] or P.ascii_line(b[1]) not in w['text']):
        bad.append('not the event the waiter returned')
    if w.get('rc') != 0 or w['pauses'] != [5] or 'next=%s:2' % name not in w['text']:
        bad.append('waiter %r' % {k: v for k, v in w.items() if k != 'text'})
    return bad, [tags(x) for x in b]


for k, (name, seq, want_rc, want, want_sent) in enumerate(CASES, 1):
    d = os.path.join(work, 'case_%02d' % k)
    rc, sent, pauses = play(d, seq)
    got = [tags(b) for b in bodies(d)]
    done = len([x for x in os.listdir(d) if x.startswith('done_')])
    want_done = want_sent - (1 if want_rc == 4 else 0)
    ok = rc == want_rc and got == want and sent == want_sent and pauses == [7] * (sent - 1) and done == want_done
    if name == 'failing exactly at the fourth':
        ok = ok and 'failed=4' in bodies(d)[1] and 'file=tick_00005.txt' in bodies(d)[1]
    if name == CASES[0][0]:
        ok = ok and 'evo_free=49999999999' in bodies(d)[1] and 'evo_free=143700000000' in bodies(d)[2]
    verdict(name, ok, 'rc=%s sent=%d done=%d events=%s%s' % (rc, sent, done, got, '' if ok else ' expected=%s' % want))

# each alarm value, from each phase before it, with a waiter already waiting
for i, (label, base) in enumerate(PHASES):
    for j, (key, value) in enumerate(ALARM):
        problems, got = at_once(os.path.join(work, 'phase_%02d_%02d' % (i, j)), answer(base), answer(base, {key: value}))
        ok = not problems and got[1:] == ['ALERT %s=%s' % (key, value), END]
        verdict('from %s: %s=%s at once, waiter returns it' % (label, key, value), ok, '' if ok else '%s %s' % (problems, got))

# each way to a hold or a death, from each phase, with and without a stale watcher before it
ENDINGS = [('gate hold', {'watch': 'held', 'watch_phase': 'held', 'watch_alert': 'present'}), ('hold after the gate', {'watch': 'held', 'watch_phase': 'held'}),
           ('alert only', {'watch': 'held', 'watch_alert': 'present'}), ('silent death', {'watch': 'gone'}),
           ('death with a traceback', {'watch': 'gone', 'watch_err': 'nonempty'})]
k = 0
for label, phase in PHASES:
    for stale in ('no', 'yes'):
        base = dict(phase, watch_stale=stale)
        for end_label, change in ENDINGS:
            still = dict(base, **change)
            exited = dict(still, watchers='0', watch_stale='no')
            removed = dict(exited, watch='absent', watch_phase='none', watch_alert='none', watch_err='none')
            for how, states in (('seen, then exited', (base, still, exited, removed)), ('exited at once', (base, exited, removed))):
                k += 1
                d = os.path.join(work, 'hold_%03d' % k)
                rc, sent, _ = play(d, [answer(s) for s in states])
                got = [tags(b) for b in bodies(d)]
                ok = rc == 0 and len(got) > 2 and 'ALERT watch=%s' % change['watch'] in got[1].split('+') and not any('RECOVERED' in x for x in got)
                ok = ok and 'file=tick_00002.txt' in bodies(d)[1]
                verdict('never recovered: %s, %s, from %s, stale=%s' % (end_label, how, label, stale), ok, '' if ok else got)

# hold_why
LONG = 'x' * 300
d = os.path.join(work, 'why')
rc, sent, _ = play(d, [answer(WAIT), answer(HELD_ALIVE, hold_why=LONG), answer(HELD_ALIVE, hold_why='other words'), answer(HELD_EXITED, hold_why='other words')])
b = [x.rstrip('\n') for x in bodies(d)]
tails = [' hold_why=none', ' hold_why=' + 'x' * 200, ' hold_why=other words', ' hold_why=other words']
verdict('hold_why ends every event line, at most 200 characters, and triggers nothing', rc == 0 and [tags(x) for x in b] == [FIRST_WAIT, A_HELD, 'CHANGE watchers=0', END]
        and all(x.endswith(t) for x, t in zip(b, tails)), [x[-60:] for x in b])
d = os.path.join(work, 'why_refused')
rc, sent, _ = play(d, [answer(HELD_EXITED), ('REFUSED: denied word\n', 2)])
b = [x.rstrip('\n') for x in bodies(d)]
verdict('hold_why is on the stop event too', rc == 4 and len(b) == 2 and all(x.endswith(' hold_why=' + WHY) for x in b))
d = os.path.join(work, 'why_partial')
rc, sent, _ = play(d, [answer(WAIT), cut('hold_why=' + WHY, 'watch=held')])
b = [x.rstrip('\n') for x in bodies(d)]
verdict('hold_why of an incomplete probe', rc == 0 and len(b) == 3 and b[1].endswith(' hold_why=' + WHY))

# event writes fail for a while: alert and what follows it are both kept, in order, and no done mark is written meanwhile
real_publish = P.publish
count = [0]


def flaky(path, data, attempt):
    count[0] += 1
    if 2 <= count[0] <= 3:
        raise PermissionError(13, 'stand-in')
    real_publish(path, data, attempt)


for label, seq, want in (('alert and recovery', [OK, LOW, OK, OK], ['STARTED', A_LOW, R_LOW, END]),
                         ('hold and exit', [answer(WAIT), answer(HELD_ALIVE), answer(HELD_EXITED), answer(HELD_EXITED)], [FIRST_WAIT, A_HELD, 'CHANGE watchers=0', END])):
    count[0] = 0
    P.publish = flaky
    d = os.path.join(work, 'write_fails_' + label.replace(' ', '_'))
    rc, sent, _ = play(d, seq)
    P.publish = real_publish
    got = [tags(b) for b in bodies(d)]
    done = sorted(x for x in os.listdir(d) if x.startswith('done_'))
    verdict('failed event write keeps ' + label, rc == 0 and got == want and done == ['done_00001.txt', 'done_00004.txt'], '%s %s' % (got, done))


def never(path, data, attempt):
    raise PermissionError(13, 'stand-in')


P.publish = never
rc, sent, _ = play(os.path.join(work, 'refused_unwritable'), [('REFUSED: denied word\n', 2), OK])
verdict('a refusal stops even if its event cannot be written', rc == 4 and sent == 1)
rc, sent, _ = play(os.path.join(work, 'end_unwritable'), [OK])
verdict('events left unwritten at the end: rc 6', rc == 6 and sent == 1)
P.publish = real_publish


class Closed:
    def write(self, s):
        raise OSError(22, 'closed')

    def flush(self):
        raise OSError(22, 'closed')


d = os.path.join(work, 'stdout_closed')
rc, sent, _ = play(d, [OK, LOW, OK], out=Closed())
verdict('closed stdout changes nothing', rc == 0 and [tags(b) for b in bodies(d)] == ['STARTED', A_LOW, R_LOW, END])

calls = []
try:
    P.run(os.path.join(work, 'case_01'), 1, 7, fetch_one=lambda p: calls.append(p), check=lambda: True, out=io.StringIO())
    ok = False
except FileExistsError:
    ok = not calls
verdict('an existing run name fails before any probe', ok)

# the bound-file check that production uses (check=None), on copies
saved = P.PROBE, P.WRAPPER
beside = os.path.join(os.path.dirname(src), 'poll4_probe_241.sh')
verdict('the probe is the one beside poll4.py', os.path.normcase(os.path.normpath(P.PROBE)) == os.path.normcase(beside), P.PROBE)
verdict('the probe SHA is filled in', re.fullmatch('[0-9a-f]{64}', P.PROBE_SHA) is not None)
bound = P.bound_ok()
verdict('the real bound files verify', bound)
with open(P.PROBE, 'rb') as f:
    probe_bytes = f.read()
with open(P.WRAPPER, 'rb') as f:
    wrapper_bytes = f.read()
if bound:
    SSH = load_source('ssh_log_rules', P.WRAPPER)  # its definitions only; nothing is sent
    text = probe_bytes.decode('utf-8', 'replace')
    hits = [m.group(0) for m in SSH.DENY.finditer(text)] + SSH.RM.findall(text)
    verdict("the probe passes ssh_log.py's rules as plain text", not hits, hits)
    plain = [ln for ln in text.split('\n') if ln.strip() and not ln.startswith('#')]
    verdict('the probe: ASCII, LF, no here-document, nvidia-smi first, probe_end last',
            all(c < 128 and c != 13 for c in probe_bytes) and '<<' not in text and plain[0].startswith('nvidia-smi ') and plain[1] == 'export LC_ALL=C'
            and plain[-1] == 'echo probe_end')
else:
    verdict("the probe passes ssh_log.py's rules as plain text", False, 'the bound files do not verify, so the rules were not loaded')
for label, change_at, data, want_rc, want_sent in (('unchanged', None, None, 0, 3), ('altered before start', 0, b'x', 3, 0),
                                                   ('altered after tick 1', 1, b'x', 3, 1), ('missing', 0, None, 3, 0)):
    base = os.path.join(work, 'bound_' + label.replace(' ', '_'))
    os.makedirs(base)
    a, b = os.path.join(base, 'probe.sh'), os.path.join(base, 'ssh_log.py')
    with open(a, 'xb') as f:
        f.write(probe_bytes)
    with open(b, 'xb') as f:
        f.write(wrapper_bytes)
    P.PROBE, P.WRAPPER = a, b
    n = []

    def alter():
        if data is None:
            P.PROBE = os.path.join(base, 'no_such_file')
        else:
            other = os.path.join(base, 'altered.sh')
            with open(other, 'xb') as f:
                f.write(probe_bytes + data)
            P.PROBE = other

    if change_at == 0:
        alter()

    def fake_bound(path):
        n.append(1)
        with open(path, 'xb') as f:
            f.write(OK[0].encode())
        if change_at == len(n):
            alter()
        return 0

    rc = P.run(os.path.join(base, 'run'), 3, 7, fetch_one=fake_bound, pause=lambda s: None, out=io.StringIO())
    verdict('production binding check: ' + label, rc == want_rc and len(n) == want_sent, 'rc=%s sent=%d' % (rc, len(n)))
P.PROBE, P.WRAPPER = saved

n = []
answers = iter([True, OSError(13, 'locked'), True])


def check_locked():
    a = next(answers)
    if a is not True:
        raise a
    return True


def fake_locked(path):
    n.append(1)
    with open(path, 'xb') as f:
        f.write(OK[0].encode())
    return 0


d = os.path.join(work, 'binding_read_error')
rc = P.run(d, 3, 7, fetch_one=fake_locked, pause=lambda s: None, check=check_locked, out=io.StringIO())
verdict('binding read error: nothing sent on that tick', rc == 0 and len(n) == 2 and [tags(b) for b in bodies(d)] == ['STARTED', E, RE_, END])

ok = all(P.main(a) == 2 for a in (['run', os.path.join(work, 'x'), '0', '300'], ['run', os.path.join(work, 'x'), '5', '0'], ['run', 'relative', '5', '300']))
verdict('bad arguments are refused', ok and not os.path.exists(os.path.join(work, 'x')))


# the waiter
def stepped(values):
    it = iter(values)
    last = [0.0]

    def clock():
        for v in it:
            last[0] = v
            return v
        last[0] += 100.0
        return last[0]
    return clock


def waited(d, cursor, ack=None, clock=None):
    out, pauses = io.StringIO(), []
    rc = P.wait(d, cursor, ack, pause=pauses.append, clock=clock or time.time, out=out)
    return rc, out.getvalue(), len(pauses)


w = os.path.join(work, 'case_01')  # four events
rc, text, _ = waited(w, 'case_01:1')
verdict('waiter returns only events after the cursor', rc == 0 and 'event=1 ' not in text and 'event=2 ' in text and 'next=case_01:4' in text)
marks = max(os.path.getmtime(os.path.join(w, x)) for x in os.listdir(w) if x.startswith('done_'))
limit = 3 * 7 + P.FETCH_TIMEOUT_S
rc, text, pauses = waited(w, 'case_01:4', clock=stepped([marks, marks + 1, marks + limit - 1, marks + limit + 1]))
verdict('waiter at the last event waits, then reports silence', rc == 5 and pauses >= 2 and 'next=case_01:4' in text and 'event=' not in text, 'rc=%s pauses=%d' % (rc, pauses))
found = re.search(r'silence_ack=(\S+)', text)
ack = found.group(1) if found else 'none'
late = marks + 10000
rc, text, pauses = waited(w, 'case_01:4', ack, clock=stepped([late, late + 50, late + 100]))
verdict('an acknowledged silence does not fire at once, and fires after one more limit', rc == 5 and pauses >= 2, 'pauses=%d' % pauses)
slept = [marks, marks + 1, marks + 1000, marks + 1100, marks + 1150, marks + 1200]
rc, text, pauses = waited(w, 'case_01:4', clock=stepped(slept))
verdict('one bounded grace after this PC sleeps', rc == 5 and pauses >= 3, 'pauses=%d' % pauses)
verdict('cursor of another run refused', waited(w, 'poll_02:1')[0] == 2)
verdict('cursor above the last event refused', waited(w, 'case_01:5')[0] == 2)
rc, text, _ = waited(os.path.join(work, 'absent'), 'absent:0', clock=stepped([0, 100, 10 ** 5]))
verdict('a poll that never started is reported', rc == 5 and 'last=none' in text)
bad_dir = os.path.join(work, 'damaged')
os.makedirs(bad_dir)
open(os.path.join(bad_dir, 'event_00001.txt'), 'xb').close()
rc, text, _ = waited(bad_dir, 'damaged:0')
verdict('a damaged event wakes and is not skipped', rc == 6 and 'next=damaged:0' in text)


# real processes: poll4's main, its real fetch, a stand-in wrapper, a real waiter, the poll alive afterwards
def live(name, texts, needles, want):
    base = os.path.join(work, 'live_' + name)
    fake_pb = os.path.join(base, 'phase_b')
    os.makedirs(os.path.join(fake_pb, 'calls'))
    with open(os.path.join(base, 'probe.sh'), 'xb') as f:
        f.write(b'# stand-in probe\n')
    with open(os.path.join(fake_pb, 'answers.json'), 'x', newline='\n') as f:
        json.dump(texts, f)
    with open(os.path.join(fake_pb, 'ssh_log.py'), 'x', newline='\n') as f:
        f.write('import json, os, sys\n'
                'd = os.path.dirname(os.path.abspath(__file__))\n'
                'n = len(os.listdir(os.path.join(d, "calls"))) + 1\n'
                'open(os.path.join(d, "calls", "%d" % n), "x").close()\n'
                'with open(os.path.join(d, "answers.json")) as f:\n'
                '    a = json.load(f)\n'
                'sys.stdout.write(a[min(n, len(a)) - 1])\n')
    child = os.path.join(base, 'child.py')
    with open(child, 'x', newline='\n') as f:
        f.write('import sys, types\n'
                'src, base, rd, ticks = sys.argv[1:]\n'
                'P = types.ModuleType("poll4")\n'
                'P.__file__ = src\n'
                'with open(src, "rb") as f:\n'
                '    exec(compile(f.read(), src, "exec"), P.__dict__)\n'
                'P.PHASE_B = base + "/phase_b"; P.WRAPPER = P.PHASE_B + "/ssh_log.py"; P.PROBE = base + "/probe.sh"\n'
                'P.PROBE_SHA, P.WRAPPER_SHA = P.sha(P.PROBE), P.sha(P.WRAPPER); P.MIN_INTERVAL_S = 1\n'
                'sys.exit(P.main(["run", rd, ticks, "1"]))\n')
    rd = os.path.join(base, name)
    proc = subprocess.Popen([sys.executable, '-I', '-B', child, src, base, rd, str(len(texts))], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    t0 = time.time()
    while not os.path.exists(os.path.join(rd, 'event_00001.txt')) and time.time() - t0 < 30:
        time.sleep(0.2)
    try:
        bad, late_by = [], []
        for after, (present, absent) in enumerate(needles, 1):
            p = subprocess.run([sys.executable, '-I', '-B', src, 'wait', rd, '%s:%d' % (name, after)], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=100)
            returned = time.time()
            text = p.stdout.decode('ascii', 'replace')
            if p.returncode != 0 or present not in text or (absent and absent in text) or 'next=%s:%d' % (name, after + 1) not in text:
                bad.append('waiter %d: rc=%s %s' % (after, p.returncode, text[-300:]))
                break
            late_by.append(round(returned - os.path.getmtime(os.path.join(rd, 'event_%05d.txt' % (after + 1))), 1))
        time.sleep(1)
        alive = proc.poll() is None
        rc = proc.wait(timeout=180)
        got = [tags(b) for b in bodies(rd)]
        sent = len(os.listdir(os.path.join(fake_pb, 'calls')))
        ok = not bad and alive and rc == 0 and got == want and sent == len(texts) and all(x <= 15 for x in late_by)  # 5 s look, plus process time
        return ok, 'alive_after=%s rc=%s returned_after_s=%s events=%s %s' % (alive, rc, late_by, got, bad)
    except (OSError, subprocess.TimeoutExpired) as e:
        return False, repr(e)


ok, detail = live('poll_live', [OK[0]] * 3 + [LOW[0]] * 13 + [OK[0]] * 16, [(A_LOW, R_LOW), (R_LOW, A_LOW)], ['STARTED', A_LOW, R_LOW, END])
verdict('real processes: one alert, one recovery, poll still running after it', ok, detail)
ok, detail = live('poll_hold', [probe(**WAIT)] * 3 + [probe(**HELD_ALIVE)] * 10 + [probe(**HELD_EXITED)] * 19,
                  [('ALERT watch=held', 'RECOVERED'), ('CHANGE watchers=0', 'RECOVERED')], [FIRST_WAIT, A_HELD, 'CHANGE watchers=0', END])
verdict('real processes: a hold, then the exit, never recovered', ok, detail)

# ================================================================ 4 the states made inside WSL
try:
    with open(world_path, 'rb') as f:
        world_bytes = f.read()
except OSError as e:
    world_bytes = b''
    print('WORLD_OUTPUT not read: %r' % (e,))
print('WORLD_OUTPUT sha256=%s bytes=%d' % (hashlib.sha256(world_bytes).hexdigest(), len(world_bytes)))
rows = {}
for ln in world_bytes.decode('utf-8', 'replace').replace('\r', '').split('\n'):
    parts = ln.split('|')
    rows.setdefault(parts[0], []).append(parts)
headers = [p[2] for p in rows.get('WORLD', []) if len(p) == 3 and p[1] == 'probe_sha256']
verdict('the world ran this probe', headers == [P.PROBE_SHA], headers)
ends = rows.get('WORLD_END', [])
verdict('the world is whole, no state failed', ends == [['WORLD_END', str(len(W_STATES)), '0', P.PROBE_SHA]], ends)
names = sorted(p[1] for p in rows.get('STATE', []) if len(p) == 7)
verdict('the world has exactly the expected states', names == sorted(W_STATES), names)
covered = {(key, value) for want in W_STATES.values() for key, value in want.items()}
verdict('the states cover every alarm value of the table', not set(ALARM) - covered, sorted(set(ALARM) - covered))

texts = {}
for name, want in W_STATES.items():
    problems = []
    try:
        state = [p for p in rows.get('STATE', []) if len(p) == 7 and p[1] == name]
        err = [p for p in rows.get('PROBE_ERR', []) if len(p) == 3 and p[1] == name]
        observed = [p for p in rows.get('OBSERVE', []) if len(p) == 5 and p[1] == name]
        if len(state) != 1 or len(err) != 1 or len(observed) != 1:
            raise ValueError('lines missing or repeated')
        declared = dict(x.split('=', 1) for x in state[0][3].split(','))
        if declared != want or state[0][2] != want['watch']:
            problems.append('the world expected %r' % declared)
        if state[0][5] != '0':
            problems.append('probe rc %s' % state[0][5])
        stderr = base64.b64decode(err[0][2]).decode('utf-8', 'replace')
        if stderr:
            problems.append('probe stderr %r' % stderr[-300:])
        if int(observed[0][2]) < 1 or observed[0][3] != '0' or observed[0][4] != '0':
            problems.append('externals, start-check paths on argv, changes: %r' % observed[0][2:])
        # as the wrapper delivers it: stderr, stdout, trailer
        text = stderr + base64.b64decode(state[0][6]).decode('utf-8', 'replace') + '\n[ssh_log] #1 host=10.4.42.241 rc=0\n'
        kind, seen, fields, why = P.classify(text, 0)
        full = dict(W_DEFAULT, **want)
        if kind != 'complete' or seen != full:
            problems.append('classified %s %r' % (kind, sorted((key, seen.get(key), full.get(key)) for key in set(seen) | set(full) if seen.get(key) != full.get(key))))
        reason = fields.get('hold_why', '')
        if not (reason.startswith(W_WHY[name]) if name in W_WHY else reason == 'none') or len(reason) > 200:
            problems.append('hold_why %r' % reason)
        texts[name] = (text, 0)
    except (ValueError, IndexError, KeyError) as e:
        problems.append(repr(e))
    verdict('world state classifies: ' + name, not problems, problems or '')

for name, want in W_STATES.items():
    alarms = {'ALERT %s=%s' % (key, value) for key, value in want.items() if (key, value) in ALARM}
    if not alarms:
        continue
    watcher_alarm = ('watch', want.get('watch')) in ALARM
    if name in texts:
        d = os.path.join(work, 'world_first_' + name)
        rc, sent, _ = play(d, [texts[name]])
        got = [tags(b) for b in bodies(d)]
        ok = rc == 0 and len(got) == 2 and alarms <= set(got[0].split('+')) and 'RECOVERED' not in got[0]
        verdict('world, first value seen: ' + name, ok, got)
    else:
        verdict('world, first value seen: ' + name, False, 'no such state')
    if name in texts and 'waiting' in texts:
        problems, got = at_once(os.path.join(work, 'world_next_' + name), texts['waiting'], texts[name])
        ok = not problems and alarms <= set(got[1].split('+')) and not (watcher_alarm and 'RECOVERED' in got[1])
        verdict('world, from waiting, waiter returns it: ' + name, ok, '%s %s' % (problems, got))
    else:
        verdict('world, from waiting, waiter returns it: ' + name, False, 'no such state')

if {'waiting', 'held_empty_alert', 'held_failed_record'} <= set(texts):
    d = os.path.join(work, 'world_held_then_exited')
    rc, sent, _ = play(d, [texts['waiting'], texts['held_empty_alert'], texts['held_failed_record']])
    got = [tags(b) for b in bodies(d)]
    ok = rc == 0 and len(got) == 4 and 'ALERT watch=held' in got[1] and 'CHANGE watchers=0' in got[2] and not any('RECOVERED' in x for x in got)
    verdict('world: held while alive, then exited, never recovered', ok, got)
else:
    verdict('world: held while alive, then exited, never recovered', False, 'states missing')

print('REHEARSAL cases=%d failed=%d' % (total, failed))
sys.exit(1 if failed else 0)
