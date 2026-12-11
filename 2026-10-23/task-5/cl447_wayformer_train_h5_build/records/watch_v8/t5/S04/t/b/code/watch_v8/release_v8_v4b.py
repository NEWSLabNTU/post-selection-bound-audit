#!/usr/bin/env python3
"""CL447 watch v8 release for batch 0019 (ruling bb23d777 section 2).  Run once after v7 exited 3; never starts v8.

v3, from v2 by make_package_v3.py: only the names of the bound files changed.

v2, supersedes release_v8_v1.py (kept, never run).  Why changed (pre-run review, records/watch_v8/review):
  the task output's trailer line; poll bound to its log entry by the unchanged full_state_v1.py (the .b64 as well);
  (b) is the first 0019 row after the line; one attempt only, recorded; required pins printed; products and bash checked
  before anything is created; children are waited for, never terminated; the relay check says whose clock and which log.

Use: the last two batches stay watched, without letting any alert through except 0019's recorded WRITE exit 1.
  P  the bound files have their frozen bytes; no earlier attempt; the watch ended "exit 3" after one EVENT line; that poll
     is v7's newest, is the one of this run directory, and full_state_v1.py rebuilds its text from the ssh_log entry
  a  the only unacknowledged alert is "<time> 0019 shell_end WRITE   1 ": recomputed by the unchanged flag script and
     equal to what v7 saved and printed.  As v7 never reached its relay step at that poll, the unchanged relay script is
     run too (the poll's clock, the log as of now): an unreported HIT is also an alert.
  b  the first 0019 row after that line in the event list is "shell_start EXPECT"
  c  the driver v3g under config v5g is in the process list
Only if all hold:
  M  write records/watch_0019/watch_ack_v4.txt (v3's bytes plus that line's bytes as saved) and remote/watch_v3g_v8.sh
     (v7 with that path and comments changed); keep the diff
  R  rehearse once on the stored exit poll, with the expectations in EXPECT below (written before any event)
Any failure: "RELEASE STOP", exit not 0.  A child that runs too long is reported by pid and left running; nothing is signalled.
Not checked: 243's state after the exit poll; the receipt (at PASS, item R2); a relay wait that ended between the poll and
this run (first_poll prints its length); the final "bound files unchanged" branch has no test case.

argv: <cl447 dir> <task-5 dir> <absolute bash.exe> <watch output> <pins .sha256> <new run dir .../event_<poll stamp>>
exit 0 ready to start, 1 a condition or the rehearsal failed, 4 could not be completed
"""
import datetime as dt
import difflib
import glob
import hashlib
import json
import os
import re
import subprocess
import sys

sys.dont_write_bytecode = True
H243 = '10.4.42.243'
ACK3, ACK4 = 'records/s14/watch_ack_v3.txt', 'records/watch_0019/watch_ack_v4.txt'
V7, V8 = 'remote/watch_v3g_v7.sh', 'remote/watch_v3g_v8.sh'
DIFF = 'records/watch_0019/watch_v8.diff'
ATTEMPT = 'records/watch_v8/release_attempt_0019_second.txt'
SELF = 'code/watch_v8/release_v8_v4b.py'
# v4 (ruling CL545 1.2): the second attempt; where the docstring above describes (b), the block at (b) below holds
GATE, JUDGE = 'code/watch_v8/second_gate_v2.py', 'code/watch_v8/judge_five_v1.py'
REQUIRED = (
    V7, ACK3, SELF, 'remote/s_r25_state.sh', '../cl131_post_seed2_tools/phase_b/ssh_log.py', 'code/watch_flags_v2.py',
    'code/watch_0013/relay_rate_v1.py', 'code/watch_v6/relay_cases_v1.py', 'code/watch_v7/full_state_v1.py',
    'code/watch_v7/replay_wrapper_v2.py', 'code/wf_driver_v3g.py', 'deploy/wf_config_v5g.json',
    'code/watch_0013/verify_receipt_v1.py', 'code/s14/unpack_v1.py', 'code/cl471_rule_check.py',
    '../cl107_formal_v3/DEVIATION_TRAINING_ORDER_A.md', 'code/watch_v8/check_receipts_v2.py',
    'code/watch_v8/start_gate_v1.py', 'code/watch_v8/start_v8_v2.sh', 'code/watch_v8/steps_v8_v2.sh',
    'code/watch_v8/check_start_v5.py', 'code/watch_v8/first_poll_v3.py', 'code/watch_v8/f243_receipt_0020_v1.sh',
    'code/watch_v8/RUNBOOK_v3.md',
)
TS = r'\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d\+0800'
ALLOWED = re.compile(r'^%s 0019 shell_end WRITE   1 $' % TS)
ROW_0019 = re.compile(r'^%s 0019 ' % TS)
EXPECT_START = re.compile(r'^%s 0019 shell_start EXPECT\s*$' % TS)
DRIVER = re.compile(r'^\s*\d+\s+[0-9:-]+\s+python .*wf_driver_v3g\.py run wf_config_v5g\.json ff5603c240803457')
TRAILER = '[exited with code 0]'
POLL_END = 'SUBSTITUTE_POLL_END fails=0'
# rehearsal case: (watch, state, exit code, text in the output, the .new lines; None = the file must be absent)
EXPECT = {
    'K1_passes':     ('v8', 'event', 0, POLL_END, []),
    'K2_alert':      ('v8', 'other_alert', 3, 'external_kill', ['other_alert']),
    'K3_batch':      ('v8', 'other_batch', 3, '0020 shell_end WRITE', ['other_batch']),
    'K4_other_time': ('v8', 'other_time', 3, '0019 shell_end WRITE', ['other_time']),
    'K5_no_driver':  ('v8', 'no_driver', 2, 'DRIVER_GONE', None),
    'K6_v7_stops':   ('v7', 'event', 3, '0019 shell_end WRITE', ['event']),
}


class Stop(Exception):
    pass


def read(p):
    with open(p, 'rb') as f:
        return f.read()


def text(raw):
    return raw.decode('utf-8', 'replace').replace('\r', '')


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def new(p, data):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'xb') as f:
        f.write(data if isinstance(data, bytes) else data.encode('utf-8'))
    return p.replace(os.sep, '/')


def lines_of(raw):
    return [x for x in text(raw).split('\n') if x]


def section(all_lines, first, last):
    if all_lines.count(first) != 1 or all_lines.count(last) != 1:
        raise Stop('section marker not unique: %s' % first)
    return all_lines[all_lines.index(first) + 1:all_lines.index(last)]


def check(name, ok, info=''):
    print('%-62s %s %s' % (name, 'OK' if ok else 'STOP', info), flush=True)
    return bool(ok)


def need(name, ok, info=''):
    if not check(name, ok, info):
        raise Stop(name)


def child(args, prefix, seconds):
    """rc, stdout, stderr; the output goes to new files, and a child that runs too long is left alone"""
    os.makedirs(os.path.dirname(prefix), exist_ok=True)
    with open(prefix + '.stdout', 'xb') as o, open(prefix + '.stderr', 'xb') as e:
        p = subprocess.Popen(args, stdin=subprocess.DEVNULL, stdout=o, stderr=e)
        try:
            rc = p.wait(seconds)
        except subprocess.TimeoutExpired:
            raise Stop('child pid %d still runs after %d s; left running: %s' % (p.pid, seconds, prefix))
    return rc, read(prefix + '.stdout'), read(prefix + '.stderr')


def bound(b, rows):
    return [p for h, p in rows if not os.path.isfile(os.path.join(b, p)) or sha(read(os.path.join(b, p))) != h]


def main(argv):
    b, t5, bash, wout, pins, run = (a.replace('\\', '/') for a in argv[1:7])
    phb = t5 + '/cl131_post_seed2_tools/phase_b'
    py = [sys.executable, '-B']
    need('P no earlier release attempt for 0019', not os.path.exists('%s/%s' % (b, ATTEMPT)))
    need('P run directory is new', not os.path.exists(run), run)
    os.makedirs(run)
    pins_raw = read(pins)
    rows = [(x.split(None, 1)[0], x.split(None, 1)[1].lstrip('*')) for x in lines_of(pins_raw)]
    new(run + '/pins.sha256', pins_raw)
    for h, p in rows:
        print('BOUND %s %s' % (h, p))
    absent = sorted(set(REQUIRED) - {p for _, p in rows})
    need('P every required file is pinned', not absent, repr(absent))
    bad = bound(b, rows)
    need('P bound files', not bad, '%d files %r' % (len(rows), bad))
    need('P this script is the pinned one', sha(read(os.path.abspath(__file__))) == dict((p, h) for h, p in rows)[SELF])
    need('P bash is an absolute existing bash.exe',
         os.path.isabs(bash) and os.path.isfile(bash) and os.path.basename(bash).lower() == 'bash.exe', bash)
    # v4 precondition: a first attempt that stopped on (b) alone, and none of the three products
    second = os.path.basename(run.rstrip('/'))[len('event2_'):]
    rc, got, _ = child(py + [b + '/' + GATE, b, second, pins], run + '/children/second_gate', 120)
    need('P the first attempt stopped on (b) alone', rc == 0 and text(got).rstrip('\n').endswith('SECOND_GATE CHECKS_PASS'),
         text(got).strip().split('\n')[-1])

    raw_out = read(wout)
    new(run + '/watch_output.txt', raw_out)
    said = lines_of(raw_out)
    at = [i for i, x in enumerate(said) if x.startswith('EVENT ')]
    need('P one EVENT line', len(at) == 1, len(at))
    ends = [i for i, x in enumerate(said) if re.match(r'^exit \d+$', x)]
    need('P the watch ended with exit 3', len(ends) == 1 and ends[0] > at[0] and said[ends[0]] == 'exit 3',
         repr([said[i] for i in ends]))
    need('P nothing after the exit line but the task trailer', said[ends[0] + 1:] in ([], [TRAILER]), repr(said[ends[0] + 1:]))
    reported = said[at[0] + 1:ends[0]]
    poll = said[at[0]][len('EVENT '):].replace('\\', '/')
    folder = b + '/raw/watch_v3g_v7'
    polls = sorted(p[:-len('.source')].replace('\\', '/') for p in glob.glob(glob.escape(folder) + '/state_*.source'))
    need('P the EVENT poll is the newest poll of v7', bool(polls) and poll == polls[-1], poll)
    stamp = os.path.basename(poll)[len('state_'):]
    need('P the run directory names that poll', os.path.basename(run.rstrip('/')) == 'event2_' + stamp, stamp)
    m = re.match(r'^STATE_SOURCE ssh#(\d+) host=10\.4\.42\.243 rc=0 .* sha256=([0-9a-f]{64})$', text(read(poll + '.source')).strip())
    need('P the poll names its log entry', m)
    rc, got, _ = child(py + [b + '/code/watch_v7/full_state_v1.py', phb, poll + '.b64', poll + '.tail', run + '/full_state.txt'],
                       run + '/children/full_state', 60)
    need('P the poll is bound to its log entry',
         rc == 0 and text(got).startswith('STATE_SOURCE ssh#%s host=%s rc=0 ' % (m.group(1), H243)), text(got).strip()[:120])
    entry = '%s/ssh_log/%04d_%s' % (phb, int(m.group(1)), H243)
    out, err, txt = read(entry + '/stdout.txt'), read(run + '/full_state.txt'), read(poll + '.txt')
    need('P judged text = the entry\'s stderr', txt == err and sha(txt) == m.group(2), m.group(2)[:8])
    clean = [p for p in polls[:-1] if os.path.isfile(p + '.cases') and os.path.isfile(p + '.cases_new')]
    print('LAST_CLEAN %s' % (clean[-1] if clean else 'none'))

    known = set(lines_of(read('%s/%s' % (b, ACK3))))
    rc, got, _ = child(py + [b + '/code/watch_flags_v2.py', poll + '.txt'], run + '/children/flags', 120)
    need('P the flag script ran', rc == 0, rc)
    flags = lines_of(got)
    fresh = [x for x in flags if x not in known]
    if any(ALLOWED.match(x) for x in fresh):
        new('%s/%s' % (b, ATTEMPT), 'poll %s\nrun %s\nat %s\nonly a new ruling, with its own script, gives another attempt\n'
            % (poll, run, dt.datetime.now().astimezone().isoformat(timespec='seconds')))
    held = []
    held.append(check('a flags recomputed = saved', flags == lines_of(read(poll + '.flags'))))
    held.append(check('a unacknowledged = saved = printed by v7', fresh == lines_of(read(poll + '.new')) == reported))
    held.append(check('a the only one is 0019 shell_end WRITE 1', len(fresh) == 1 and bool(ALLOWED.match(fresh[0])), repr(fresh)))
    snap = new(run + '/pipeline_snapshot.log', read(t5 + '/cl471_wayformer_training/raw/pipeline_local.log'))
    raw_snap = read(snap)
    print('RELAY_LOG snapshot at %s bytes=%d sha256=%s (judged with the poll\'s clock)'
          % (dt.datetime.now().astimezone().isoformat(timespec='seconds'), len(raw_snap), sha(raw_snap)))
    rc, cases, _ = child(py + [b + '/code/watch_v6/relay_cases_v1.py', poll + '.txt', poll + '.b64', snap],
                         run + '/children/relay_cases', 120)
    told = set(lines_of(read(b + '/records/watch_v6/relay_reported.txt')))
    seen = set()
    for p in glob.glob(glob.escape(folder) + '/state_*.cases_new'):
        seen.update(lines_of(read(p)))
    held.append(check('a relay reported list holds only cases this watch printed', told <= seen, repr(sorted(told - seen))))
    hits = [x for x in lines_of(cases) if x.startswith('HIT ') and x not in told]
    held.append(check('a no unreported relay case (poll clock, log as of now)', rc == 0 and b'SUMMARY ' in cases and not hits, repr(hits)))

    state = text(txt).split('\n')
    events = section(state, '=== events', '=== progress')
    line = fresh[0] if len(fresh) == 1 else None
    # v4 (b), ruling CL544 section 1: nothing of 0019 and no driver_start after the line, and the five clauses
    after, five = None, False
    if line is not None and events.count(line) == 1:
        after = [x for x in events[events.index(line) + 1:] if re.match(r'^\S+ +0019 |^\S+ +driver_start(\s|$)', x)]
        rc, got, _ = child(py + [b + '/' + JUDGE, '%s/records/watch_v8/query2_%s.txt' % (b, stamp), phb,
                                 run + '/full_state.txt', line], run + '/children/judge_five', 120)
        five = rc == 0 and lines_of(got)[-1:] == ['FIVE CHECKS_PASS']
    held.append(check('b no driver_start and no 0019 row after that line', after == [], repr(after)))
    held.append(check('b the five clauses hold (judge_five_v1)', five))
    driver = [x for x in section(state, '=== processes', '=== control') if DRIVER.match(x)]
    held.append(check('c driver v3g under v5g is present', len(driver) == 1, len(driver)))
    if not all(held):
        raise Stop('a condition of the ruling does not hold; ack v4 and v8 were not created')

    made = [rel for rel in (ACK4, V8, DIFF) if os.path.lexists('%s/%s' % (b, rel))]
    need('M none of the three new files exists', not made, repr(made))
    old = read('%s/%s' % (b, ACK3))
    raw = [x for x in read(poll + '.flags').splitlines(True) if x.rstrip(b'\r\n') == line.encode('utf-8')]
    need('M the line once in the saved flags, whole', old.endswith(b'\n') and len(raw) == 1 and raw[0].endswith(b'\n'))
    src_lines = read('%s/%s' % (b, V7)).decode('utf-8').split('\n')
    ack_line, ack_new = 'ACK=$B/' + ACK3, 'ACK=$B/' + ACK4
    need('M one ACK line in v7', src_lines.count(ack_line) == 1 and src_lines[0].startswith('#!'))
    need('M v7 is the watch of these directories', src_lines.count('B=' + b) == 1 and src_lines.count('T5=' + t5) == 1)
    comments = ['# v8 (from v7 by %s, ruling bb23d777 section 2): the ack list is %s' % (SELF, ACK4),
                '#   = v3\'s line plus 0019\'s one "WRITE exit 1" line; every other alert still exits (the notes below are older).']
    out_lines = [src_lines[0]] + comments + [ack_new if x == ack_line else x for x in src_lines[1:]]
    code_of = lambda ls: [x for x in ls if not x.startswith('#')]
    changed = [(x, y) for x, y in zip(code_of(src_lines), code_of(out_lines)) if x != y]
    need('M v8 differs from v7 only in the ACK line and comments',
         len(code_of(src_lines)) == len(code_of(out_lines)) and changed == [(ack_line, ack_new)])
    new('%s/%s' % (b, ACK4), old + raw[0])
    new('%s/%s' % (b, V8), '\n'.join(out_lines))
    new('%s/%s' % (b, DIFF), '\n'.join(difflib.unified_diff(src_lines, out_lines, V7, V8, lineterm='')) + '\n')

    passed = rehearse(b, t5, phb, bash, run, out, err, line, snap)
    bad = bound(b, rows)
    need('P bound files unchanged afterwards', not bad, '%d files %r' % (len(rows), bad))
    need('R rehearsal', passed)
    listed = ''.join('%s *%s\n' % (sha(read('%s/%s' % (b, p))), p) for p in (ACK4, V8, DIFF))
    new(run + '/release.sha256', listed)
    sys.stdout.write(listed)
    print('PINS %s' % sha(pins_raw))
    print('RELEASE READY_TO_START')
    return 0


def rehearse(b, t5, phb, bash, run, out, err, line, snap):
    marker = b'=== progress\n'
    if err.count(marker) != 1 or err.count(line.encode('utf-8') + b'\n') != 1:
        raise Stop('the exit poll cannot be turned into substitutes')
    added = {'event': line,
             'other_alert': '2026-11-23T23:58:58+0800 0020 external_kill WRITE    ',
             'other_batch': '2026-11-23T23:58:59+0800 0020 shell_end WRITE   1 ',
             'other_time': re.sub('^' + TS, '2026-11-23T23:59:59+0800', line)}
    if added['other_time'] == line:
        raise Stop('the other-time substitute equals the line')
    states = {'event': err,
              'other_alert': err.replace(marker, added['other_alert'].encode() + b'\n' + marker),
              'other_batch': err.replace(marker, added['other_batch'].encode() + b'\n' + marker),
              'other_time': err.replace(line.encode(), added['other_time'].encode()),
              'no_driver': b''.join(x for x in err.splitlines(True) if b'wf_driver_v3g' not in x)}
    so = new(run + '/rehearsal/stdout', out)
    results = []
    for name, (watch, state, want, shown, new_lines) in EXPECT.items():
        d = '%s/rehearsal/%s' % (run, name)
        se = new(d + '/state.stderr', states[state])
        spec = new(d + '/spec.json', json.dumps({'wrapper': phb + '/ssh_log.py', 'dir': d, 'mutation': 'none', 'other': None,
                                                 'rounds': [{'stdout': so, 'stderr': se, 'rc': 0}]}, indent=1))
        src = read('%s/%s' % (b, {'v7': V7, 'v8': V8}[watch])).decode('utf-8').split('\n')
        subs = {
            '  python -B "$T5/cl131_post_seed2_tools/phase_b/ssh_log.py"':
                lambda s: s.replace('"$T5/cl131_post_seed2_tools/phase_b/ssh_log.py"',
                                    '"%s/code/watch_v7/replay_wrapper_v2.py" "%s"' % (b, spec)),
            'PHB=': lambda s: 'PHB="%s/phb"' % d,
            'CLLOG=': lambda s: 'CLLOG="%s"' % snap,
            'OUT=': lambda s: 'OUT="%s/out"; mkdir -p "$OUT"' % d,
            '  if [ "$FAILS" -ge 3 ]': lambda s: '  echo "SUBSTITUTE_POLL_END fails=$FAILS"; exit 0',
        }
        sub = list(src)
        for head, change in subs.items():
            at = [i for i, x in enumerate(src) if x.startswith(head)]
            if len(at) != 1:
                raise Stop('substitution line not unique: ' + head)
            sub[at[0]] = change(src[at[0]])
        if any('ssh_log.py' in x for x in sub if not x.lstrip().startswith('#')) or sum(x != y for x, y in zip(src, sub)) != len(subs):
            raise Stop('the substitute could reach SSH, or differs elsewhere')
        script = new(d + '/watch_substitute.sh', '\n'.join(sub))
        got, o, e = child([bash, script], d + '/run', 180)
        shown_text = (o + b'\n' + e).decode('utf-8', 'replace')
        why = []
        if got != want:
            why.append('exit %s, expected %s' % (got, want))
        if shown not in shown_text:
            why.append('no "%s"' % shown)
        if re.search(r'Traceback|command not found|unbound variable|cannot overwrite|syntax error|No such file', shown_text):
            why.append('error text')
        made = glob.glob(glob.escape(d) + '/out/*.new')
        if new_lines is None:
            if made:
                why.append('flags judged without a driver')
        elif len(made) != 1 or lines_of(read(made[0])) != [added[k] for k in new_lines]:
            why.append('.new is not as expected')
        judged = glob.glob(glob.escape(d) + '/out/*.txt')
        if len(judged) != 1 or read(judged[0]) != states[state]:
            why.append('judged text is not the substitute state')
        results.append(not why)
        print('%-20s %s want=%s got=%s %s' % (name, 'OK' if not why else 'BAD', want, got, '; '.join(why)), flush=True)
    ok = all(results)
    print('REHEARSAL %s cases=%d bad=%d' % ('PASS' if ok else 'FAIL', len(results), results.count(False)))
    return ok


if __name__ == '__main__':
    try:
        code = main(sys.argv)
    except Stop as exc:
        print('RELEASE STOP %s' % exc)
        code = 1
    except Exception as exc:
        print('RELEASE STOP could not be completed: %s: %s' % (type(exc).__name__, exc))
        code = 4
    sys.exit(code)
