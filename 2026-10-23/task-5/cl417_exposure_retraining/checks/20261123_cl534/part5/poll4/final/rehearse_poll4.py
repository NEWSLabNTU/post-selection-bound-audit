"""Rehearsal of poll4 (CL534 part 5 B) on stand-ins and on the states of WORLD_OUTPUT.  No ssh, nothing on a server, nothing deleted.
Expected outcomes are written below, before any run.  It is run on the frozen copy, whose probe SHA is filled in.

P poll3's behaviours, with poll3's own cases and wording.
T the table and its additions: each alarm value is an ALERT on the first probe that shows it (first value seen, from the normal state, from each
  phase before it, from another alarm value); it is in an event file written on that tick; a waiter that was already waiting returns it at its next 5 s look.
H a hold or a silent death is never announced as RECOVERED; the one rule of poll4.py's docstring, case by case.
B the bound files, the probe as plain text, write-once.    L real processes.
W the states of wsl_watch_states.py (real installer, real watcher v4) classify as written here, the same holds for them, and they are bound:
  REFERENCES.sha256 beside poll4.py, the driver beside it, the probe beside it.

Every check prints id, compared count, mismatch count, scope, and every mismatch.  A check that compared 0 items fails.
Replaced: the probe transport (a stand-in, also as a real child process named ssh_log.py), the sleeps, the clocks, the bound paths where named.
Not covered: real ssh, the harness keeping a background task alive, sleep or restart of this PC, a hung df, pgrep or nvidia-smi on 241, the
probe's owner test [ -O /proc/PID ], a failing pgrep on 241.

usage: python -I -B rehearse_poll4.py POLL4_PY NEW_WORK_DIR WORLD_OUTPUT.txt"""
import base64, hashlib, io, json, os, re, subprocess, sys, threading, time, types

if len(sys.argv) != 4:
    sys.exit('usage: rehearse_poll4.py POLL4_PY NEW_WORK_DIR WORLD_OUTPUT.txt')
src, work, world_path = (os.path.abspath(a) for a in sys.argv[1:])
HERE = os.path.dirname(src)
FROZEN_LIST = 'D:/Codex/2026-10-23/task-5/cl417_exposure_retraining/checks/20261123_cl534/records/rehearsal_02/frozen.sha256'  # pinned by REFERENCES.sha256
REFERENCES = ('package.sha256', 'frozen.sha256', 'FIXTURES.sha256')
sys.stdout.reconfigure(newline='\n')
digest = lambda data: hashlib.sha256(data).hexdigest()


def file_bytes(path):
    try:
        with open(path, 'rb') as f:
            return f.read()
    except OSError as e:
        print('NOT READ %s: %r' % (os.path.basename(path), type(e).__name__))
        return b''


def load_bytes(name, path, data):
    mod = types.ModuleType(name)
    mod.__file__ = path
    exec(compile(data, path, 'exec'), mod.__dict__)
    return mod


with open(src, 'rb') as f:
    poll_bytes = f.read()
beside = os.path.join(HERE, 'poll4_probe_241.sh')
beside_bytes = file_bytes(beside)
P = load_bytes('poll4', src, poll_bytes)
os.makedirs(work)
print('EXERCISED poll4.py sha256=%s' % digest(poll_bytes))
print('EXERCISED poll4_probe_241.sh sha256=%s' % digest(beside_bytes))
total = failed = items = 0


def plain(text):
    return str(text).replace('\r', ' ').replace('\n', ' ').encode('ascii', 'backslashreplace').decode('ascii')


def verdict(group, title, compared, bad, scope, note=''):
    """As cl417_lib.Report.check: nothing compared is a failure, and every mismatch is printed."""
    global total, failed, items
    ok = compared > 0 and not bad
    total += 1
    failed += not ok
    items += compared
    print('%s %s.%04d compared=%-4d mismatches=%-3d %s [%s]%s' % ('PASS' if ok else 'FAIL', group, total, compared, len(bad), plain(title), plain(scope),
                                                                  (' | ' + plain(note)) if note else ''), flush=True)
    for b in bad:
        print('      ! %s' % plain(json.dumps(b, sort_keys=True, default=repr)), flush=True)


def same(group, title, pairs, scope, note=''):
    verdict(group, title, len(pairs), [{'item': n, 'expected': w, 'found': g} for n, w, g in pairs if w != g], scope, note)


# ================================================================ the expectations
NORMAL_NEW = {'watch': 'absent', 'watch_phase': 'none', 'watch_alert': 'none', 'watch_err': 'none', 'watch_stale': 'no',
              'smoke_left': 'no', 'my_job': 'none', 'my_terminal': 'absent', 'my_stale': 'none'}
# the specification's table
TABLE = [('watch', 'held'), ('watch', 'gone'), ('watch', 'no_pid'), ('watch', 'unreadable'), ('watch_phase', 'held'), ('watch_phase', 'unreadable'),
         ('watch_alert', 'present'), ('watch_err', 'nonempty'), ('watch_stale', 'yes'), ('smoke_left', 'yes'), ('my_job', 'gone'),
         ('my_job', 'unreadable'), ('my_terminal', 'present'), ('my_stale', 'yes')]
# values the probe prints beyond the table, where it cannot judge; all are alarms
ADDED = [('watch_alert', 'unreadable'), ('watch_err', 'unreadable'), ('smoke_left', 'unreadable'), ('my_stale', 'unreadable')]
ALARM = TABLE + ADDED
QUIET_OTHER = [('watch', 'alive'), ('watch', 'done'), ('watch_phase', 'waiting_mx_end'), ('watch_phase', 'waiting_card'), ('watch_phase', 'smoke'),
               ('watch_phase', 'waiting_card_for_launch'), ('watch_phase', 'launching'), ('watch_phase', 'launched'), ('watch_err', 'empty'),
               ('my_job', 'alive'), ('my_stale', 'no')]
# the rule: which alarm, when left for the state before it, is a CHANGE and not RECOVERED
LATCHING = (('watch', 'held'), ('watch', 'gone'), ('watch_phase', 'held'), ('watch_alert', 'present'), ('watch_err', 'nonempty'),  # (a), watcher
            ('my_job', 'gone'), ('my_terminal', 'present'))  # (a), M_Y
BACK_IS_CHANGE = {
    'the normal state': LATCHING + (('watch', 'no_pid'), ('watch', 'unreadable'), ('smoke_left', 'yes'), ('smoke_left', 'unreadable'),  # (b): absent after the installation was seen
                                    ('my_job', 'unreadable')),  # (b): none after it was seen as something else
    'waiting': LATCHING + (('my_job', 'unreadable'),)}
BACK_AFTER_MISSING_IS_CHANGE = ('watch', 'smoke_left', 'my_job')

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
W_UNREAD = {'watch': 'unreadable', 'watch_phase': 'unreadable', 'watch_alert': 'unreadable', 'watch_err': 'unreadable'}
W_LAUNCHED = {'terminal': 'present', 'my_deployed': 'yes', 'watch': 'done', 'watch_phase': 'launched', 'watch_err': 'empty', 'my_job': 'alive', 'my_stale': 'no'}
W_STATES = {
    'absent': {'watch': 'absent'},
    'waiting': WAIT,
    'held_failed_record': W_GATE_HELD,
    'held_malformed_record': W_GATE_HELD,
    'held_after_gate': {'terminal': 'present', 'watch': 'held', 'watch_phase': 'held', 'watch_err': 'empty'},
    'held_still_alive': dict(WAIT, watch='held', watch_phase='held'),
    'held_empty_alert': dict(WAIT, watch='held', watch_alert='present'),
    'held_long_why': dict(WAIT, watch='held', watch_alert='present'),
    'held_over_launched': dict(W_LAUNCHED, watch='held', watch_alert='present'),
    'died_pin_refusal': W_DIED,
    'install_no_pid': {'watch': 'no_pid'},
    'no_pid_alive': dict(WAIT, watch='no_pid'),
    'watch_pid_garbage': dict(WAIT, watch='unreadable'),
    'watch_pid_empty_dead': W_DIED,
    'watch_pid_reused': W_DIED,
    'watch_unreadable': dict(W_UNREAD, watchers='1'),
    'watch_unreadable_dead': dict(W_UNREAD, terminal='present'),
    'ctl_unreadable': W_UNREAD,
    'state_malformed': dict(WAIT, watch_phase='unreadable'),
    'watch_age_below': WAIT,
    'watch_stale': dict(WAIT, watch_stale='yes'),
    'smoke_live_b2': WAIT,
    'smoke_live_b3': WAIT,
    'smoke_left_job': dict(W_DIED, smoke_left='yes'),
    'smoke_left_b3': dict(W_DIED, smoke_left='yes'),
    'smoke_left_child': dict(W_DIED, smoke_left='yes'),
    'smoke_orphan': dict(W_DIED, smoke_left='unreadable'),
    'smoke_wait_limit': dict(W_DIED, smoke_left='unreadable'),
    'smoke_unclean': dict(W_DIED, watch='held', watch_phase='held', smoke_left='unreadable'),
    'smoke_stop_leftover': dict(W_DIED, smoke_left='unreadable'),
    'smoke_card_stop': W_DIED,
    'smoke_clean': W_DIED,
    'smoke_other_tag': dict(W_DIED, smoke_left='unreadable'),
    'smoke_pid_garbage': dict(W_DIED, smoke_left='unreadable'),
    'smoke_no_pid': dict(W_DIED, smoke_left='unreadable'),
    'smoke_dir_unreadable': dict(W_DIED, smoke_left='unreadable'),
    'smoke_tag_dir_unreadable': dict(W_DIED, smoke_left='unreadable'),
    'arm_dir_unreadable': dict(WAIT, my_job='unreadable'),
    'deploy_live': dict(WAIT, my_deployed='yes'),
    'deploy_dead': dict(W_DIED, my_deployed='yes', my_job='unreadable'),
    'launched': W_LAUNCHED,
    'launched_after_check': W_LAUNCHED,
    'launched_traceback': dict(W_LAUNCHED, watch_err='nonempty'),
    'launched_no_log': dict(W_LAUNCHED, my_stale='none'),
    'job_gone': dict(W_LAUNCHED, my_job='gone'),
    'job_reused': dict(W_LAUNCHED, my_job='gone'),
    'job_pid_garbage': dict(W_LAUNCHED, my_job='unreadable'),
    'job_no_pid': dict(W_LAUNCHED, my_job='unreadable'),
    'job_code_absent': dict(W_LAUNCHED, my_deployed='no', my_job='unreadable', my_stale='none'),
    'job_terminal': dict(W_LAUNCHED, my_job='gone', my_terminal='present'),
    'job_age_below': W_LAUNCHED,
    'job_stale': dict(W_LAUNCHED, my_stale='yes'),
    'job_runtime_unreadable': dict(W_LAUNCHED, my_stale='unreadable'),
}
W_WHY = {  # the start of hold_why; every other state: exactly none
    'held_failed_record': "M_X ended 'run_failed', not 'completed_finished'",
    'held_malformed_record': 'terminal record unreadable or malformed: JSONDecodeError(',
    'held_after_gate': 'smoke ended before 50 steps: run_failed',
    'held_still_alive': 'crafted: held while the process lives',
    'held_long_why': 'crafted: long ???' + 'x' * 183,
    'held_over_launched': 'crafted: an alert beside a launched state',
    'smoke_unclean': 'crafted: smoke processes left',
}
W_SEQUENCES = [  # states in order; what event k (from 1) must hold; no event of these may say RECOVERED
    ('held while alive, then exited', ['waiting', 'held_empty_alert', 'held_failed_record'], {2: ['ALERT watch=held'], 3: ['CHANGE watchers=0']}),
    ('a smoke job left, then only its orphan', ['waiting', 'smoke_left_job', 'smoke_orphan'],
     {2: ['ALERT watch=gone', 'ALERT smoke_left=yes'], 3: ['ALERT smoke_left=unreadable']}),
    ('a running start check, then the watcher dead beside it', ['smoke_live_b2', 'smoke_left_job'], {2: ['ALERT watch=gone', 'ALERT smoke_left=yes']}),
    ('unreadable folder, then dead', ['waiting', 'watch_unreadable', 'watch_unreadable_dead'],
     {2: ['ALERT watch=unreadable'], 3: ['CHANGE watchers=0', 'ALERT watcher_ended']}),
    ('no PID file, then dead, then removed', ['no_pid_alive', 'install_no_pid', 'absent'],
     {1: ['ALERT watch=no_pid'], 2: ['CHANGE watchers=0', 'ALERT watcher_ended'], 3: ['CHANGE watch=absent']}),
    ('bad PID file, then dead', ['waiting', 'watch_pid_garbage', 'watch_pid_empty_dead'], {2: ['ALERT watch=unreadable'], 3: ['ALERT watch=gone']}),
]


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


# ================================================================ P poll3's cases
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
for key, bad_value, good in (('job', 'gone', 'alive'), ('entry', 'gone', 'alive'), ('terminal', 'present', 'absent'), ('steps_stale', 'yes', 'no'),
                             ('watchers', '1', '0'), ('my_deployed', 'yes', 'no'), ('evo_low', 'yes', 'no')):
    seq, want = one(key, bad_value, good)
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
LAST_P = len(CASES)

# ================================================================ T the table
for key, value in ALARM:
    CASES.append(('first value seen: %s=%s' % (key, value), [answer({key: value})], 0, ['STARTED+ALERT %s=%s' % (key, value), END], 1))
FIRST_WAIT = 'STARTED+ALERT watchers=1+CHANGE watch=alive+CHANGE watch_phase=waiting_mx_end+CHANGE watch_err=empty'
for label, base, first in (('the normal state', {}, 'STARTED'), ('waiting', WAIT, FIRST_WAIT)):
    for key, value in ALARM:
        back = dict(NORMAL_NEW, **base)[key]
        word = 'CHANGE' if (key, value) in BACK_IS_CHANGE[label] else 'RECOVERED'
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
    word = 'CHANGE' if key in BACK_AFTER_MISSING_IS_CHANGE else 'RECOVERED'
    for label, value in (('missing', None), ('unknown', 'strange')):
        CASES.append(('%s value fails closed: %s' % (label, key), [OK, answer({key: value}), OK], 0,
                      ['STARTED', 'ALERT %s=unreadable' % key, '%s %s=%s' % (word, key, normal), END], 3))
for key, value in ALARM:
    CASES.append(('incomplete probe still reports %s=%s' % (key, value), [OK, cut('0, 13714 MiB', '%s=%s' % (key, value))], 0,
                  ['STARTED', 'ALERT %s=%s' % (key, value), END], 2))
CASES += [
    ('a cut word is no answer', [OK, cut('watch=hel'), OK], 0, ['STARTED', END], 3),
    ('quiet words of an incomplete probe are no change', [OK, cut('watch=alive', 'watch_phase=smoke', 'my_job=alive'), OK], 0, ['STARTED', END], 3),
]
LAST_T = len(CASES)

# ================================================================ H holds and deaths
WHY = "M_X ended 'run_failed', not 'completed_finished'"
HELD_ALIVE = dict(WAIT, watch='held', watch_phase='held', watch_alert='present', hold_why=WHY)
HELD_EXITED = dict(HELD_ALIVE, watchers='0')
GONE = dict(WAIT, watchers='0', watch='gone')
STALE = dict(WAIT, watch_stale='yes')
NO_PID = {'watchers': '1', 'watch': 'no_pid', 'watch_err': 'empty'}
BAD_PID = {'watchers': '1', 'watch': 'unreadable', 'watch_err': 'empty'}
LAUNCHING = dict(WAIT, watch_phase='launching', my_deployed='yes', my_job='alive')
JUST_LAUNCHED = dict(LAUNCHING, watch_phase='launched')
RUNNING = dict(JUST_LAUNCHED, watchers='0', watch='done', my_stale='no')
MOVED = dict(RUNNING, my_deployed='no', my_job='none', my_stale='none')
A_HELD = 'ALERT watch=held+ALERT watch_phase=held+ALERT watch_alert=present'
FIRST_LAUNCHING = ('STARTED+ALERT watchers=1+ALERT my_deployed=yes+CHANGE watch=alive+CHANGE watch_phase=launching+CHANGE watch_err=empty'
                   '+CHANGE my_job=alive')
FIRST_RUNNING = ('STARTED+ALERT my_deployed=yes+CHANGE watch=done+CHANGE watch_phase=launched+CHANGE watch_err=empty+CHANGE my_job=alive'
                 '+CHANGE my_stale=no')
CASES += [
    ('held, then the watcher exits', [answer(WAIT), answer(HELD_ALIVE), answer(HELD_EXITED), answer(HELD_EXITED)], 0, [FIRST_WAIT, A_HELD, 'CHANGE watchers=0', END], 4),
    ('held and exited within one interval', [answer(WAIT), answer(HELD_EXITED)], 0, [FIRST_WAIT, 'CHANGE watchers=0+' + A_HELD, END], 2),
    ('held at the first probe', [answer(HELD_EXITED)], 0, ['STARTED+' + A_HELD + '+CHANGE watch_err=empty', END], 1),
    ('held at the first probe, CRLF', [(probe(**HELD_EXITED).replace('\n', '\r\n'), 0)], 0, ['STARTED+' + A_HELD + '+CHANGE watch_err=empty', END], 1),
    ('silent death', [answer(WAIT), answer(GONE), answer(GONE)], 0, [FIRST_WAIT, 'CHANGE watchers=0+ALERT watch=gone', END], 3),
    ('death between the count and the liveness', [answer(WAIT), answer(WAIT, watch='gone'), answer(GONE)], 0, [FIRST_WAIT, 'ALERT watch=gone', 'CHANGE watchers=0', END], 3),
    ('death with a traceback', [answer(WAIT), answer(GONE, watch_err='nonempty')], 0, [FIRST_WAIT, 'CHANGE watchers=0+ALERT watch=gone+ALERT watch_err=nonempty', END], 2),
    ('crash just after saving launched', [answer(LAUNCHING), answer(JUST_LAUNCHED), answer(JUST_LAUNCHED, watchers='0', watch='done', watch_err='nonempty')], 0,
     [FIRST_LAUNCHING, 'CHANGE watch_phase=launched', 'CHANGE watchers=0+CHANGE watch=done+ALERT watch_err=nonempty', END], 3),
    ('stale, then dead: no recovery', [answer(WAIT), answer(STALE), answer(GONE)], 0,
     [FIRST_WAIT, 'ALERT watch_stale=yes', 'CHANGE watchers=0+ALERT watch=gone+CHANGE watch_stale=no', END], 3),
    ('stale, then held: no recovery', [answer(WAIT), answer(STALE), answer(HELD_EXITED)], 0,
     [FIRST_WAIT, 'ALERT watch_stale=yes', 'CHANGE watchers=0+' + A_HELD + '+CHANGE watch_stale=no', END], 3),
    ('bad PID file, then the process ends', [answer(WAIT), answer(WAIT, watch='unreadable'), answer(GONE)], 0,
     [FIRST_WAIT, 'ALERT watch=unreadable', 'CHANGE watchers=0+ALERT watch=gone', END], 3),
    ('bad PID file at the first probe, dead, then removed', [answer(BAD_PID), answer(BAD_PID, watchers='0', watch='gone'), OK], 0,
     ['STARTED+ALERT watchers=1+ALERT watch=unreadable+CHANGE watch_err=empty', 'CHANGE watchers=0+ALERT watch=gone',
      'CHANGE watch=absent+CHANGE watch_err=none', END], 3),
    ('unreadable folder, then the process ends', [answer(WAIT), answer(WAIT, watch='unreadable'), answer(WAIT, watch='unreadable', watchers='0')], 0,
     [FIRST_WAIT, 'ALERT watch=unreadable', 'CHANGE watchers=0+ALERT watcher_ended', END], 3),
    ('no PID file at the first probe, dead, then removed', [answer(NO_PID), answer(NO_PID, watchers='0'), OK], 0,
     ['STARTED+ALERT watchers=1+ALERT watch=no_pid+CHANGE watch_err=empty', 'CHANGE watchers=0+ALERT watcher_ended',
      'CHANGE watch=absent+CHANGE watch_err=none', END], 3),
    ('no PID file, then dead and removed within one interval', [answer(NO_PID), OK], 0,
     ['STARTED+ALERT watchers=1+ALERT watch=no_pid+CHANGE watch_err=empty',
      'CHANGE watchers=0+CHANGE watch=absent+CHANGE watch_err=none+ALERT watcher_ended', END], 2),
    ('failed install, then the folder is removed', [answer(watch='no_pid'), OK], 0, ['STARTED+ALERT watch=no_pid', 'CHANGE watch=absent', END], 2),
    ('held, then the folder is removed', [answer(HELD_EXITED), OK], 0,
     ['STARTED+' + A_HELD + '+CHANGE watch_err=empty', 'CHANGE watch=absent+CHANGE watch_phase=none+CHANGE watch_alert=none+CHANGE watch_err=none', END], 2),
    ('alive, then folder and process vanish', [answer(WAIT), OK], 0,
     [FIRST_WAIT, 'CHANGE watchers=0+CHANGE watch=absent+CHANGE watch_phase=none+CHANGE watch_err=none+ALERT watcher_ended', END], 2),
    ('folder vanishes, then the process ends', [answer(WAIT), answer(watchers='1'), OK], 0,
     [FIRST_WAIT, 'CHANGE watch=absent+CHANGE watch_phase=none+CHANGE watch_err=none', 'CHANGE watchers=0+ALERT watcher_ended', END], 3),
    ('installed seen only in a cut answer, then absent', [OK, cut('watch=alive', 'watch_stale=yes'), OK], 0,
     ['STARTED', 'ALERT watch_stale=yes', 'CHANGE watch_stale=no', END], 3),
    ('cut answer with a hold, then the watcher has exited', [answer(WAIT), cut('watch=held'), answer(HELD_EXITED)], 0,
     [FIRST_WAIT, 'ALERT watch=held', 'CHANGE watchers=0+ALERT watch_phase=held+ALERT watch_alert=present', END], 3),
    ('a hold at the end of an outage', [answer(WAIT)] + [PART] * 4 + [answer(HELD_EXITED)], 0, [FIRST_WAIT, F, RF + '+CHANGE watchers=0+' + A_HELD, END], 6),
    ('smoke job left, then its orphan, then gone: no recovery',
     [answer(WAIT), answer(GONE, smoke_left='yes'), answer(GONE, smoke_left='unreadable'), answer(GONE)], 0,
     [FIRST_WAIT, 'CHANGE watchers=0+ALERT watch=gone+ALERT smoke_left=yes', 'ALERT smoke_left=unreadable', 'CHANGE smoke_left=no', END], 4),
    ('a failing count is no exit', [answer(WAIT), answer(WAIT, watchers='unreadable'), answer(WAIT)], 0,
     [FIRST_WAIT, 'ALERT watchers=unreadable', 'ALERT watchers=1', END], 3),
    ('install window, then alive', [OK, answer(watch='no_pid'), answer(WAIT)], 0,
     ['STARTED', 'ALERT watch=no_pid', 'ALERT watchers=1+RECOVERED watch=alive+CHANGE watch_phase=waiting_mx_end+CHANGE watch_err=empty', END], 3),
    ('stale, then saving again', [answer(WAIT), answer(STALE), answer(WAIT)], 0, [FIRST_WAIT, 'ALERT watch_stale=yes', 'RECOVERED watch_stale=no', END], 3),
    ('successful launch, the watcher exits', [answer(LAUNCHING), answer(JUST_LAUNCHED), answer(RUNNING)], 0,
     [FIRST_LAUNCHING, 'CHANGE watch_phase=launched', 'RECOVERED watchers=0+CHANGE watch=done+CHANGE my_stale=no', END], 3),
    ('M_Y dead, then its folder is moved', [answer(RUNNING), answer(RUNNING, my_job='gone'), answer(MOVED)], 0,
     [FIRST_RUNNING, 'ALERT my_job=gone', 'CHANGE my_deployed=no+CHANGE my_job=none+CHANGE my_stale=none', END], 3),
    ('M_Y ended with a record, then its folder is moved', [answer(RUNNING), answer(RUNNING, my_job='gone', my_terminal='present'), answer(MOVED)], 0,
     [FIRST_RUNNING, 'ALERT my_job=gone+ALERT my_terminal=present',
      'CHANGE my_deployed=no+CHANGE my_job=none+CHANGE my_terminal=absent+CHANGE my_stale=none', END], 3),
    ('M_Y alive, then nothing of it', [answer(RUNNING), answer(MOVED)], 0,
     [FIRST_RUNNING, 'CHANGE my_deployed=no+CHANGE my_job=none+CHANGE my_stale=none+ALERT my_job_lost', END], 2),
    ('M_Y stale, then dead: no recovery', [answer(RUNNING), answer(RUNNING, my_stale='yes'), answer(RUNNING, my_job='gone')], 0,
     [FIRST_RUNNING, 'ALERT my_stale=yes', 'ALERT my_job=gone+CHANGE my_stale=no', END], 3),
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


def item(events, n):
    """The items of event n (from 1); none if there is no such event."""
    return events[n - 1].split('+') if len(events) >= n else []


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
    """A waiter already waits when `shown` is probed.  -> pairs to compare, events."""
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
    second = b[1] if len(b) > 1 else ''
    pairs = [('rc', 0, rc), ('probes sent', 3, sent), ('events', 3, len(b)),
             ('event 2 is written on tick 2', True, 'event_00002.txt' in at_tick and 'done_00002.txt' in at_tick and 'tick_00003.txt' not in at_tick),
             ('event 2 is the one of tick 2', True, 'file=tick_00002.txt' in second),
             ('the waiter returned that event', True, bool(second) and P.ascii_line(second) in w['text']),
             ('waiter error', None, w.get('error')), ('waiter rc', 0, w.get('rc')), ('waiter looks before it returned', [5], list(w['pauses'])),
             ('waiter cursor', True, 'next=%s:2' % name in w['text'])]
    return pairs, [tags(x) for x in b]


S_STAND_IN = 'poll4 on stand-in probe answers'
for k, (name, seq, want_rc, want, want_sent) in enumerate(CASES, 1):
    d = os.path.join(work, 'case_%02d' % k)
    rc, sent, pauses = play(d, seq)
    texts_seen = bodies(d)
    got = [tags(b) for b in texts_seen]
    done = len([x for x in os.listdir(d) if x.startswith('done_')])
    pairs = [('rc', want_rc, rc), ('events', want, got), ('probes sent', want_sent, sent), ('pauses', [7] * (want_sent - 1), pauses),
             ('done marks', want_sent - (1 if want_rc == 4 else 0), done)]
    second, third = (texts_seen + ['', '', ''])[1:3]
    if name == 'failing exactly at the fourth':
        pairs += [('failed=4', True, 'failed=4' in second), ('on tick 5', True, 'file=tick_00005.txt' in second)]
    if name == CASES[0][0]:
        pairs += [('free at the alert', True, 'evo_free=49999999999' in second), ('free at the recovery', True, 'evo_free=143700000000' in third)]
    same('P' if k <= LAST_P else 'T' if k <= LAST_T else 'H', name, pairs, S_STAND_IN, 'events=%s' % got)

# each alarm value, from each phase before it, with a waiter already waiting
for i, (label, base) in enumerate(PHASES):
    for j, (key, value) in enumerate(ALARM):
        pairs, got = at_once(os.path.join(work, 'phase_%02d_%02d' % (i, j)), answer(base), answer(base, {key: value}))
        pairs.append(('events', ['ALERT %s=%s' % (key, value), END], got[1:]))
        same('T', 'from %s: %s=%s at once, waiter returns it' % (label, key, value), pairs, S_STAND_IN + ', a waiter already waiting')

# each way to a hold or a death, from each phase, with and without a stale watcher before it
ENDINGS = [  # label, what changes, the alert of the first probe that shows it
    ('gate hold', {'watch': 'held', 'watch_phase': 'held', 'watch_alert': 'present'}, 'ALERT watch=held'),
    ('hold after the gate', {'watch': 'held', 'watch_phase': 'held'}, 'ALERT watch=held'),
    ('alert only', {'watch': 'held', 'watch_alert': 'present'}, 'ALERT watch=held'),
    ('silent death', {'watch': 'gone'}, 'ALERT watch=gone'),
    ('death with a traceback', {'watch': 'gone', 'watch_err': 'nonempty'}, 'ALERT watch=gone'),
    ('traceback after launched', {'watch': 'done', 'watch_phase': 'launched', 'watch_err': 'nonempty'}, 'ALERT watch_err=nonempty'),
    ('no PID file', {'watch': 'no_pid'}, 'ALERT watch=no_pid'),
    ('unreadable', {'watch': 'unreadable'}, 'ALERT watch=unreadable')]
k = 0
for label, phase in PHASES:
    for stale in ('no', 'yes'):
        base = dict(phase, watch_stale=stale)
        for end_label, change, alert in ENDINGS:
            still = dict(base, **change)
            exited = dict(still, watchers='0', watch_stale='no')
            removed = dict(exited, watch='absent', watch_phase='none', watch_alert='none', watch_err='none')
            for how, states, exit_event in (('seen, then exited', (base, still, exited, removed), 3), ('exited at once', (base, exited, removed), 2)):
                k += 1
                d = os.path.join(work, 'hold_%03d' % k)
                rc, sent, _ = play(d, [answer(s) for s in states])
                texts_seen = bodies(d)
                got = [tags(b) for b in texts_seen]
                pairs = [('rc', 0, rc), ('probes sent', len(states), sent), ('the alert is in event 2', True, alert in item(got, 2)),
                         ('event 2 is of tick 2', True, len(texts_seen) > 1 and 'file=tick_00002.txt' in texts_seen[1]),
                         ('events that say RECOVERED', [], [x for x in got if 'RECOVERED' in x])]
                if change.get('watch') in ('no_pid', 'unreadable') and base.get('watchers') == '1':
                    pairs += [('the death has its own alert', True, 'ALERT watcher_ended' in item(got, exit_event)),
                              ('on the tick of the death', True, len(texts_seen) >= exit_event and 'file=tick_%05d.txt' % exit_event in texts_seen[exit_event - 1])]
                same('H', 'never recovered: %s, %s, from %s, stale=%s' % (end_label, how, label, stale), pairs, S_STAND_IN)

# hold_why
LONG = 'x' * 300
d = os.path.join(work, 'why')
rc, sent, _ = play(d, [answer(WAIT), answer(HELD_ALIVE, hold_why=LONG), answer(HELD_ALIVE, hold_why='other words'), answer(HELD_EXITED, hold_why='other words')])
b = [x.rstrip('\n') for x in bodies(d)]
tails = [' hold_why=none', ' hold_why=' + 'x' * 200, ' hold_why=other words', ' hold_why=other words']
same('H', 'hold_why ends every event line, at most 200 characters, and triggers nothing',
     [('rc', 0, rc), ('events', [FIRST_WAIT, A_HELD, 'CHANGE watchers=0', END], [tags(x) for x in b]),
      ('line ends', tails, [x[x.rfind(' hold_why='):] for x in b])], S_STAND_IN)
d = os.path.join(work, 'why_refused')
rc, sent, _ = play(d, [answer(HELD_EXITED), ('REFUSED: denied word\n', 2)])
b = [x.rstrip('\n') for x in bodies(d)]
same('H', 'hold_why is on the stop event too', [('rc', 4, rc), ('line ends', [' hold_why=' + WHY] * 2, [x[x.rfind(' hold_why='):] for x in b])], S_STAND_IN)
d = os.path.join(work, 'why_partial')
rc, sent, _ = play(d, [answer(WAIT), cut('hold_why=' + WHY, 'watch=held')])
b = [x.rstrip('\n') for x in bodies(d)]
same('H', 'hold_why of an incomplete probe',
     [('rc', 0, rc), ('events', 3, len(b)), ('end of event 2', True, len(b) > 1 and b[1].endswith(' hold_why=' + WHY))], S_STAND_IN)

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
    same('P', 'failed event write keeps ' + label, [('rc', 0, rc), ('events', want, got), ('done marks', ['done_00001.txt', 'done_00004.txt'], done)], S_STAND_IN)


def never(path, data, attempt):
    raise PermissionError(13, 'stand-in')


P.publish = never
rc, sent, _ = play(os.path.join(work, 'refused_unwritable'), [('REFUSED: denied word\n', 2), OK])
same('P', 'a refusal stops even if its event cannot be written', [('rc', 4, rc), ('probes sent', 1, sent)], S_STAND_IN)
rc, sent, _ = play(os.path.join(work, 'end_unwritable'), [OK])
same('P', 'events left unwritten at the end: rc 6', [('rc', 6, rc), ('probes sent', 1, sent)], S_STAND_IN)
P.publish = real_publish

d = os.path.join(work, 'write_once')
os.makedirs(d)
event = os.path.join(d, 'event_00001.txt')
try:
    P.publish(event, b'event=1 first\n', 1)
    try:
        P.publish(event, b'event=1 second\n', 2)
        refused = 'not refused'
    except FileExistsError:
        refused = 'FileExistsError'
except OSError as e:
    refused = repr(e)
same('P', 'an event is written once and nothing is moved',
     [('second write', 'FileExistsError', refused), ('content', b'event=1 first\n', file_bytes(event)),
      ('names left', ['event_00001.txt', 'pending_event_00001.txt_1.tmp', 'pending_event_00001.txt_2.tmp'], sorted(os.listdir(d))),
      ('calls in poll4.py that move, replace or delete', [], re.findall(rb'\bos\.(?:rename|replace|remove|unlink|rmdir)\b|\bshutil\b', poll_bytes))],
     'publish on this file system; poll4.py as text')


class Closed:
    def write(self, s):
        raise OSError(22, 'closed')

    def flush(self):
        raise OSError(22, 'closed')


d = os.path.join(work, 'stdout_closed')
rc, sent, _ = play(d, [OK, LOW, OK], out=Closed())
same('P', 'closed stdout changes nothing', [('rc', 0, rc), ('events', ['STARTED', A_LOW, R_LOW, END], [tags(b) for b in bodies(d)])], S_STAND_IN)

calls = []
try:
    P.run(os.path.join(work, 'case_01'), 1, 7, fetch_one=lambda p: calls.append(p), check=lambda: True, out=io.StringIO())
    raised = 'none'
except FileExistsError:
    raised = 'FileExistsError'
same('P', 'an existing run name fails before any probe', [('raised', 'FileExistsError', raised), ('probes sent', [], calls)], S_STAND_IN)

# ================================================================ B the bound-file check that production uses (check=None), on copies
saved = P.PROBE, P.WRAPPER
S_FILES = 'the files beside poll4.py and the pinned wrapper'
same('B', 'the probe is the one beside poll4.py', [('path', os.path.normcase(os.path.normpath(beside)), os.path.normcase(os.path.normpath(P.PROBE)))], S_FILES)
same('B', 'the probe SHA is filled in', [('64 hex digits', True, re.fullmatch('[0-9a-f]{64}', P.PROBE_SHA) is not None),
                                         ('the probe beside', P.PROBE_SHA, digest(beside_bytes))], S_FILES)
try:
    bound = P.bound_ok()
except OSError as e:
    bound = repr(e)
same('B', 'the real bound files verify', [('bound_ok', True, bound)], S_FILES)
probe_bytes = beside_bytes
wrapper_bytes = file_bytes(P.WRAPPER)
text = probe_bytes.decode('utf-8', 'replace')
if digest(wrapper_bytes) == P.WRAPPER_SHA and probe_bytes:
    SSH = load_bytes('ssh_log_rules', P.WRAPPER, wrapper_bytes)  # its definitions only; nothing is sent
    same('B', "the probe passes ssh_log.py's rules as plain text",
         [('DENY hits', [], [m.group(0) for m in SSH.DENY.finditer(text)]), ('RM hits', [], SSH.RM.findall(text))], 'the whole text, comments included')
else:
    verdict('B', "the probe passes ssh_log.py's rules as plain text", 0, ['the wrapper or the probe does not verify, so the rules were not loaded'], S_FILES)
code_lines = [ln for ln in text.split('\n') if ln.strip() and not ln.lstrip().startswith('#')]
# a word at a command position that is a path or a substitution would escape the world's PATH shims
AT_COMMAND = re.compile(r'(?:^|[;&|{!`]|\$\(|\b(?:then|do|else|elif|if)\b)[ \t]*["\']?(?:/|\./|\$)')
same('B', 'the probe as text',
     [('bytes that are not ASCII or are CR', [], sorted({c for c in probe_bytes if c > 127 or c == 13})),
      ('here-documents', 0, text.count('<<')),
      ('first command', True, bool(code_lines) and code_lines[0].startswith('nvidia-smi ')),
      ('second command', 'export LC_ALL=C', code_lines[1] if len(code_lines) > 1 else None),
      ('last command', 'echo probe_end', code_lines[-1] if code_lines else None),
      ('commands by path or substitution', [], [ln for ln in code_lines if AT_COMMAND.search(ln.strip())])],
     'the code lines of the probe; commands named by word are observed in the world')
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
    same('B', 'production binding check: ' + label, [('rc', want_rc, rc), ('probes sent', want_sent, len(n))], 'copies of the bound files')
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
same('B', 'binding read error: nothing sent on that tick',
     [('rc', 0, rc), ('probes sent', 2, len(n)), ('events', ['STARTED', E, RE_, END], [tags(x) for x in bodies(d)])], S_STAND_IN)

codes = [P.main(a) for a in (['run', os.path.join(work, 'x'), '0', '300'], ['run', os.path.join(work, 'x'), '5', '0'], ['run', 'relative', '5', '300'])]
same('P', 'bad arguments are refused', [('rcs', [2, 2, 2], codes), ('folder made', False, os.path.exists(os.path.join(work, 'x')))], S_STAND_IN)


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


S_WAITER = 'the waiter, on stand-in clocks'
w = os.path.join(work, 'case_01')  # four events
rc, text, _ = waited(w, 'case_01:1')
same('P', 'waiter returns only events after the cursor',
     [('rc', 0, rc), ('event 1', False, 'event=1 ' in text), ('event 2', True, 'event=2 ' in text), ('cursor', True, 'next=case_01:4' in text)], S_WAITER)
marks = max(os.path.getmtime(os.path.join(w, x)) for x in os.listdir(w) if x.startswith('done_'))
limit = 3 * 7 + P.FETCH_TIMEOUT_S
rc, text, pauses = waited(w, 'case_01:4', clock=stepped([marks, marks + 1, marks + limit - 1, marks + limit + 1]))
same('P', 'waiter at the last event waits, then reports silence',
     [('rc', 5, rc), ('two looks at least', True, pauses >= 2), ('cursor', True, 'next=case_01:4' in text), ('an event', False, 'event=' in text)],
     S_WAITER, 'pauses=%d' % pauses)
found = re.search(r'silence_ack=(\S+)', text)
ack = found.group(1) if found else 'none'
late = marks + 10000
rc, text, pauses = waited(w, 'case_01:4', ack, clock=stepped([late, late + 50, late + 100]))
same('P', 'an acknowledged silence does not fire at once, and fires after one more limit',
     [('rc', 5, rc), ('two looks at least', True, pauses >= 2)], S_WAITER, 'pauses=%d' % pauses)
slept = [marks, marks + 1, marks + 1000, marks + 1100, marks + 1150, marks + 1200]
rc, text, pauses = waited(w, 'case_01:4', clock=stepped(slept))
same('P', 'one bounded grace after this PC sleeps', [('rc', 5, rc), ('three looks at least', True, pauses >= 3)], S_WAITER, 'pauses=%d' % pauses)
same('P', 'cursor of another run refused', [('rc', 2, waited(w, 'poll_02:1')[0])], S_WAITER)
same('P', 'cursor above the last event refused', [('rc', 2, waited(w, 'case_01:5')[0])], S_WAITER)
rc, text, _ = waited(os.path.join(work, 'absent'), 'absent:0', clock=stepped([0, 100, 10 ** 5]))
same('P', 'a poll that never started is reported', [('rc', 5, rc), ('last', True, 'last=none' in text)], S_WAITER)
bad_dir = os.path.join(work, 'damaged')
os.makedirs(bad_dir)
open(os.path.join(bad_dir, 'event_00001.txt'), 'xb').close()
rc, text, _ = waited(bad_dir, 'damaged:0')
same('P', 'a damaged event wakes and is not skipped', [('rc', 6, rc), ('cursor', True, 'next=damaged:0' in text)], S_WAITER)


# ================================================================ L real processes: poll4's main, its real fetch, a stand-in wrapper, a real waiter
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
                'with open(os.path.join(d, "calls", "%d" % n), "x") as f:\n'
                '    f.write("%d %d %d" % (sys.flags.isolated, sys.flags.dont_write_bytecode, sys.flags.utf8_mode))\n'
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
    pairs, returned_after = [], []
    try:
        for after, (present, absent) in enumerate(needles, 1):
            p = subprocess.run([sys.executable, '-I', '-B', src, 'wait', rd, '%s:%d' % (name, after)], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=100)
            returned = time.time()
            text = p.stdout.decode('ascii', 'replace')
            pairs += [('waiter %d rc' % after, 0, p.returncode), ('waiter %d shows %s' % (after, present), True, present in text),
                      ('waiter %d shows %s' % (after, absent), False, absent in text), ('waiter %d cursor' % after, True, 'next=%s:%d' % (name, after + 1) in text)]
            if p.returncode != 0:
                pairs.append(('waiter %d output' % after, '', text[-300:]))
                break
            event_path = os.path.join(rd, 'event_%05d.txt' % (after + 1))
            if os.path.exists(event_path):
                returned_after.append(round(returned - os.path.getmtime(event_path), 1))
        time.sleep(1)
        alive = proc.poll() is None
        rc = proc.wait(timeout=180)
        names = os.listdir(os.path.join(fake_pb, 'calls'))
        flags = sorted({file_bytes(os.path.join(fake_pb, 'calls', x)).decode('ascii', 'replace') for x in names})
        pairs += [('the poll lives after the waiters', True, alive), ('rc', 0, rc), ('events', want, [tags(b) for b in bodies(rd)]),
                  ('probes sent', len(texts), len(names)), ('wrapper flags: isolated, no bytecode, utf-8', ['1 1 1'], flags)]
    except (OSError, subprocess.TimeoutExpired) as e:
        pairs.append(('finished', 'no exception', repr(e)))
    return pairs, 'waiters returned %s s after the event (a reading, not judged; the 5 s look is judged exactly on stand-in pauses)' % returned_after


S_LIVE = 'real child processes, stand-in wrapper'
pairs, note = live('poll_live', [OK[0]] * 3 + [LOW[0]] * 13 + [OK[0]] * 16, [(A_LOW, R_LOW), (R_LOW, A_LOW)], ['STARTED', A_LOW, R_LOW, END])
same('L', 'real processes: one alert, one recovery, poll still running after it', pairs, S_LIVE, note)
pairs, note = live('poll_hold', [probe(**WAIT)] * 3 + [probe(**HELD_ALIVE)] * 10 + [probe(**HELD_EXITED)] * 19,
                   [('ALERT watch=held', 'RECOVERED'), ('CHANGE watchers=0', 'RECOVERED')], [FIRST_WAIT, A_HELD, 'CHANGE watchers=0', END])
same('L', 'real processes: a hold, then the exit, never recovered', pairs, S_LIVE, note)

# ================================================================ W the states made inside WSL
world_bytes = file_bytes(world_path)
print('WORLD_OUTPUT sha256=%s bytes=%d' % (digest(world_bytes), len(world_bytes)))
rows = {}
for ln in world_bytes.decode('utf-8', 'replace').replace('\r', '').split('\n'):
    parts = ln.split('|')
    rows.setdefault(parts[0], []).append(parts)
head = {}
for p in rows.get('WORLD', []):
    if len(p) >= 3:
        head.setdefault('|'.join(p[1:-1]), []).append(p[-1])


def listing(data):
    out = {}
    for ln in data.decode('utf-8', 'replace').splitlines():
        m = re.fullmatch(r'([0-9a-f]{64}) [ *](?:\./)?(.+)', ln.strip())
        if m:
            out[m.group(2)] = m.group(1)
    return out


refs = listing(file_bytes(os.path.join(HERE, 'REFERENCES.sha256')))
frozen_bytes = file_bytes(FROZEN_LIST)
pairs = [('the pinned references', sorted(REFERENCES), sorted(refs)),
         ('probe the world ran', [digest(beside_bytes)], head.get('probe_sha256')),
         ('probe poll4 is bound to', [P.PROBE_SHA], head.get('probe_sha256')),
         ('driver', [digest(file_bytes(os.path.join(HERE, 'wsl_watch_states.py')))], head.get('driver_sha256'))]
pairs += [('pin of ' + name, [refs.get(name)], head.get('pin|' + name)) for name in REFERENCES]
pairs += [('the sandbox list read here', refs.get('frozen.sha256'), digest(frozen_bytes)),
          ('sandbox', [listing(frozen_bytes).get('sandbox_case_v2.py')], head.get('sandbox_sha256')),
          ('collector named once', 1, len(head.get('collector_sha256', [])))]
same('W', 'the world ran these scripts on the pinned references', pairs, 'SHA-256 of probe, driver, sandbox and the three lists',
     'collector=%s' % head.get('collector_sha256'))
with_collector = head.get('collector_sha256', ['-']) != ['-']
confined = rows.get('CONFINED', [])
same('W', 'the world was confined before any state',
     [('lines', 1, len(confined)), ('mismatches', ['0'], [p[2] for p in confined if len(p) == 4]),
      ('something compared', [True], [p[1].isdigit() and int(p[1]) > 0 for p in confined if len(p) == 4])],
     confined[0][3] if confined and len(confined[0]) == 4 else 'no confinement line')
same('W', 'the world is whole, no state failed',
     [('WORLD_END', [['WORLD_END', str(len(W_STATES)), '0', P.PROBE_SHA]], rows.get('WORLD_END', [])),
      ('WORLD_FAIL', [], rows.get('WORLD_FAIL', [])), ('WORLD_STOP', [], rows.get('WORLD_STOP', [])),
      ('namespaces that ended rc 0', sorted(list(W_STATES) + ['confinement']), sorted(p[1] for p in rows.get('SANDBOX', []) if len(p) == 4 and p[2] == '0'))],
     'every namespace of WORLD_OUTPUT')
names = sorted(p[1] for p in rows.get('STATE', []) if len(p) == 7)
same('W', 'the world has exactly the expected states', [('count', len(W_STATES), len(names)), ('names', sorted(W_STATES), names)], 'STATE lines')

texts = {}
for name, want in W_STATES.items():
    pairs = []
    try:
        one_line = {}
        for tag, size in (('STATE', 7), ('PROBE_ERR', 3), ('OBSERVE', 6), ('WORLD_CHECK', 6)):
            found = [p for p in rows.get(tag, []) if len(p) == size and p[1] == name]
            if len(found) != 1:
                raise ValueError('%s lines: %d' % (tag, len(found)))
            one_line[tag] = found[0]
        state, observed, checked = one_line['STATE'], one_line['OBSERVE'], one_line['WORLD_CHECK']
        declared = dict(x.split('=', 1) for x in state[3].split(','))
        pairs += [('what the world expected', want, declared), ('expected watch', want['watch'], state[2]), ('probe rc', '0', state[5]),
                  ('external calls seen', True, int(observed[2]) > 0), ('start-check paths on argv', '0', observed[3]),
                  ("calls the installer's search would find", '0', observed[4]), ('changes in the private mounts', '0', observed[5]),
                  ('WORLD_CHECK compared something', True, int(checked[2]) > 0), ('WORLD_CHECK mismatches', '0', checked[3]),
                  ('WORLD_CHECK detail', '[]', checked[5])]
        stderr = base64.b64decode(one_line['PROBE_ERR'][2]).decode('utf-8', 'replace')
        stdout = base64.b64decode(state[6]).decode('utf-8', 'replace')
        pairs.append(('probe stderr', '', stderr))
        # as the wrapper delivers it: stderr, stdout, trailer
        text = stderr + stdout + '\n[ssh_log] #1 host=10.4.42.241 rc=0\n'
        kind, seen, fields, why = P.classify(text, 0)
        pairs.append(('kind', 'complete', kind))
        full = dict(W_DEFAULT, **want)
        pairs += [('field ' + key, full.get(key), seen.get(key)) for key in sorted(set(seen) | set(full))]
        reason = fields.get('hold_why', '')
        expected_why = W_WHY.get(name, 'none')
        pairs += [('hold_why', expected_why, reason[:len(expected_why)] if name in W_WHY else reason), ('hold_why at most 200', True, len(reason) <= 200),
                  ('hold_why printable ASCII', [], sorted({c for c in reason if not ' ' <= c <= '~'}))]
        if want['watch'] == 'held':
            out_lines = stdout.splitlines()
            at = [i for i, ln in enumerate(out_lines) if ln == 'watch=held' or ln.startswith('watchers=')]
            pairs.append(('the hold is printed before the count', 'watch=held', out_lines[at[0]] if at else None))
        collected = [p for p in rows.get('COLLECT', []) if len(p) == 7 and p[1] == name]
        if with_collector:
            pairs.append(('collector: rc, end marker, changes', [['0', '1', '0']], [p[2:5] for p in collected]))
        else:
            pairs.append(('collector lines without a collector', 0, len(collected)))
        texts[name] = (text, 0)
    except (ValueError, IndexError, KeyError) as e:
        pairs.append(('readable', 'yes', repr(e)))
    same('W', 'world state classifies: ' + name, pairs, 'the saved probe text, through poll4.classify')

covered = set()
for text, rc in texts.values():
    covered.update(P.classify(text, rc)[1].items())
same('W', 'the states cover every alarm value of the table and of its additions',
     [('%s=%s' % pair, True, pair in covered) for pair in ALARM], 'what poll4.classify makes of the saved probe texts; not the owner test')

for name, want in W_STATES.items():
    alarms = {'ALERT %s=%s' % (key, value) for key, value in want.items() if (key, value) in ALARM}
    if not alarms:
        continue
    watcher_alarm = ('watch', want.get('watch')) in ALARM or want.get('watch_err') == 'nonempty'
    if name in texts:
        d = os.path.join(work, 'world_first_' + name)
        rc, sent, _ = play(d, [texts[name]])
        got = [tags(b) for b in bodies(d)]
        same('W', 'world, first value seen: ' + name,
             [('rc', 0, rc), ('events', 2, len(got)), ('alerts missing', [], sorted(alarms - set(item(got, 1)))),
              ('RECOVERED', [], [x for x in item(got, 1) if 'RECOVERED' in x])], 'a saved world answer as the first probe')
    else:
        verdict('W', 'world, first value seen: ' + name, 0, ['no such state'], 'a saved world answer as the first probe')
    if name in texts and 'waiting' in texts:
        pairs, got = at_once(os.path.join(work, 'world_next_' + name), texts['waiting'], texts[name])
        pairs.append(('alerts missing', [], sorted(alarms - set(item(got, 2)))))
        if watcher_alarm:
            pairs.append(('RECOVERED', [], [x for x in item(got, 2) if 'RECOVERED' in x]))
        same('W', 'world, from waiting, waiter returns it: ' + name, pairs, 'saved world answers, a waiter already waiting')
    else:
        verdict('W', 'world, from waiting, waiter returns it: ' + name, 0, ['no such state'], 'saved world answers, a waiter already waiting')

for k, (label, order, musts) in enumerate(W_SEQUENCES, 1):
    if set(order) <= set(texts):
        d = os.path.join(work, 'world_sequence_%d' % k)
        rc, sent, _ = play(d, [texts[x] for x in order])
        got = [tags(b) for b in bodies(d)]
        pairs = [('rc', 0, rc), ('events', len(order) + 1, len(got)), ('events that say RECOVERED', [], [x for x in got if 'RECOVERED' in x])]
        pairs += [('event %d: %s' % (at, must), True, must in item(got, at)) for at, wanted in sorted(musts.items()) for must in wanted]
        same('W', 'world sequence: ' + label, pairs, 'saved world answers in order', 'events=%s' % got)
    else:
        verdict('W', 'world sequence: ' + label, 0, sorted(set(order) - set(texts)), 'saved world answers in order')

print('items_compared=%d' % items)
print('REHEARSAL cases=%d failed=%d' % (total, failed))
sys.exit(1 if failed else 0)
