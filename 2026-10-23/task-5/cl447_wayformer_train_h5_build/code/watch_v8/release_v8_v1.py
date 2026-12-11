#!/usr/bin/env python3
"""CL447 watch v8 release for batch 0019 (ruling bb23d777 section 2).  Run by the executor after v7 exited 3; never starts v8.

Use: the last two batches stay watched, without letting any alert through except 0019's recorded WRITE exit 1.

  P  the bound files have their frozen bytes; the watch output ends in "exit 3"; its EVENT poll is v7's newest poll and is
     bound to its ssh_log entry (stdout, stderr, host, rc 0)
  a  the only unacknowledged alert is "<time> 0019 shell_end WRITE   1 ": recomputed by the unchanged flag script and equal
     to what v7 saved and printed.  v7 stops before its relay step at an EVENT, so the unchanged relay script is run on a
     snapshot of the log; an unreported HIT is an alert as well.
  b  "0019 shell_start EXPECT" stands after that line in the event list
  c  the driver v3g under config v5g is in the process list
Only if all hold:
  M  write records/watch_0019/watch_ack_v4.txt (the bytes of v3's list plus that line's bytes as saved) and
     remote/watch_v3g_v8.sh (v7 with that path and comments changed); keep the diff
  R  rehearse once on the stored exit poll, with the expectations in EXPECT below (written before any event)
Any failure: "RELEASE STOP", exit not 0, nothing is repaired and nothing already written is replaced.
No SSH, no process signalled.  Not checked here: 243's state after the exit poll; the receipt (checked at PASS, item R2).

argv: <cl447 dir> <task-5 dir> <bash.exe> <watch output> <pins .sha256> <new run dir>
exit 0 ready to start, 1 a condition or the rehearsal failed, 4 could not be completed
"""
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
TS = r'\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d\+0800'
ALLOWED = re.compile(r'^%s 0019 shell_end WRITE   1 $' % TS)
EXPECT_START = re.compile(r'^%s 0019 shell_start EXPECT\s*$' % TS)
DRIVER = re.compile(r'^\s*\d+\s+[0-9:-]+\s+python .*wf_driver_v3g\.py run wf_config_v5g\.json ff5603c240803457')
POLL_END = 'SUBSTITUTE_POLL_END fails=0'
# rehearsal case: (watch, state, exit code, text in the output, the .new lines; None = the file must be absent)
EXPECT = {
    'K1_v8_line_passes':      ('v8', 'event', 0, POLL_END, []),
    'K2_v8_other_alert':      ('v8', 'other_alert', 3, 'external_kill', ['other_alert']),
    'K3_v8_other_batch':      ('v8', 'other_batch', 3, '0020 shell_end WRITE', ['other_batch']),
    'K4_v8_same_line_other_time': ('v8', 'other_time', 3, '0019 shell_end WRITE', ['other_time']),
    'K5_v8_driver_absent':    ('v8', 'no_driver', 2, 'DRIVER_GONE', None),
    'K6_v7_still_stops':      ('v7', 'event', 3, '0019 shell_end WRITE', ['event']),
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
    print('%-58s %s %s' % (name, 'OK' if ok else 'STOP', info))
    return bool(ok)


def need(name, ok, info=''):
    if not check(name, ok, info):
        raise Stop(name)


def pins_hold(b, pins):
    rows = [x.split(None, 1) for x in lines_of(read(pins))]
    if not rows:
        raise Stop('no pins')
    bad = [p for h, p in rows if sha(read(os.path.join(b, p.lstrip('*')))) != h]
    return len(rows), bad


def scripted(args):
    r = subprocess.run([sys.executable, '-B'] + args, stdin=subprocess.DEVNULL, capture_output=True, timeout=120)
    if r.returncode:
        raise Stop('%s returned %s' % (os.path.basename(args[0]), r.returncode))
    return r.stdout


def main(argv):
    b, t5, bash, wout, pins, run = (a.replace('\\', '/') for a in argv[1:7])
    phb = t5 + '/cl131_post_seed2_tools/phase_b'
    need('P run directory is new', not os.path.exists(run), run)
    os.makedirs(run)
    n, bad = pins_hold(b, pins)
    need('P bound files', not bad, '%d files %s' % (n, bad))

    said = lines_of(read(wout))
    new(run + '/watch_output.txt', read(wout))
    need('P the watch ended with exit 3', said and said[-1] == 'exit 3', said[-1:] or '')
    at = [i for i, x in enumerate(said) if x.startswith('EVENT ')]
    need('P one EVENT line', len(at) == 1, len(at))
    poll = said[at[0]][len('EVENT '):].replace('\\', '/')
    reported = said[at[0] + 1:-1]
    folder = b + '/raw/watch_v3g_v7'
    polls = sorted(p[:-len('.source')].replace('\\', '/') for p in glob.glob(glob.escape(folder) + '/state_*.source'))
    need('P the EVENT poll is the newest poll of v7', polls and poll == polls[-1], poll)
    m = re.match(r'^STATE_SOURCE ssh#(\d+) host=10\.4\.42\.243 rc=0 .* sha256=([0-9a-f]{64})$', text(read(poll + '.source')).strip())
    need('P the poll names its log entry', m)
    entry = '%s/ssh_log/%04d_%s' % (phb, int(m.group(1)), H243)
    meta = json.loads(read(entry + '/meta.json'))
    out, err, txt = read(entry + '/stdout.txt'), read(entry + '/stderr.txt'), read(poll + '.txt')
    need('P entry: host, rc', meta.get('host') == H243 and meta.get('rc') == 0, 'ssh#%s' % m.group(1))
    need('P entry: stdout and stderr SHA', sha(out) == meta['stdout_sha256'] and sha(err) == meta['stderr_sha256'])
    need('P judged text = the entry\'s stderr', txt == err and sha(txt) == m.group(2), m.group(2)[:8])
    clean = [p for p in polls[:-1] if os.path.isfile(p + '.cases') and os.path.isfile(p + '.cases_new')]
    print('LAST_CLEAN %s' % (clean[-1] if clean else 'none'))

    held = []
    known = set(lines_of(read('%s/%s' % (b, ACK3))))
    flags = lines_of(scripted([b + '/code/watch_flags_v2.py', poll + '.txt']))
    fresh = [x for x in flags if x not in known]
    held.append(check('a flags recomputed = saved', flags == lines_of(read(poll + '.flags'))))
    held.append(check('a unacknowledged = saved = printed by v7', fresh == lines_of(read(poll + '.new')) == reported))
    held.append(check('a the only one is 0019 shell_end WRITE 1', len(fresh) == 1 and bool(ALLOWED.match(fresh[0])), repr(fresh)))
    snap = new(run + '/pipeline_snapshot.log', read(t5 + '/cl471_wayformer_training/raw/pipeline_local.log'))
    cases = scripted([b + '/code/watch_v6/relay_cases_v1.py', poll + '.txt', poll + '.b64', snap])
    new(run + '/relay_cases.txt', cases)
    told = set(lines_of(read(b + '/records/watch_v6/relay_reported.txt')))
    hits = [x for x in lines_of(cases) if x.startswith('HIT ') and x not in told]
    held.append(check('a no unreported relay case at the exit poll', b'SUMMARY ' in cases and not hits, repr(hits)))

    state = text(txt).split('\n')
    events = section(state, '=== events', '=== progress')
    line = fresh[0] if len(fresh) == 1 else None
    after = []
    if line is not None and events.count(line) == 1:
        after = [x for x in events[events.index(line) + 1:] if EXPECT_START.match(x)]
    held.append(check('b 0019 shell_start EXPECT after that line', bool(after), repr(after[:1])))
    driver = [x for x in section(state, '=== processes', '=== control') if DRIVER.match(x)]
    held.append(check('c driver v3g under v5g is present', len(driver) == 1, len(driver)))
    if not all(held):
        raise Stop('a condition of the ruling does not hold; nothing was created')

    ack4, v8 = '%s/%s' % (b, ACK4), '%s/%s' % (b, V8)
    need('M neither new file exists', not os.path.exists(ack4) and not os.path.exists(v8))
    old = read('%s/%s' % (b, ACK3))
    raw = [x for x in read(poll + '.flags').splitlines(True) if x.rstrip(b'\r\n') == line.encode('utf-8')]
    need('M the line once in the saved flags, whole', old.endswith(b'\n') and len(raw) == 1 and raw[0].endswith(b'\n'))
    src = read('%s/%s' % (b, V7)).decode('utf-8')
    src_lines = src.split('\n')
    ack_line, ack_new = 'ACK=$B/' + ACK3, 'ACK=$B/' + ACK4
    need('M one ACK line in v7', src_lines.count(ack_line) == 1 and src_lines[0].startswith('#!'))
    need('M v7 is the watch of these directories', src_lines.count('B=' + b) == 1 and src_lines.count('T5=' + t5) == 1)
    comments = ['# v8 (from v7 by code/watch_v8/release_v8, ruling bb23d777 section 2): the ack list is ' + ACK4,
                '#   = v3\'s line plus 0019\'s one "WRITE exit 1" line; every other alert still exits (the older notes below predate this).']
    out_lines = [src_lines[0]] + comments + [ack_new if x == ack_line else x for x in src_lines[1:]]
    code = lambda ls: [x for x in ls if not x.startswith('#')]
    changed = [(x, y) for x, y in zip(code(src_lines), code(out_lines)) if x != y]
    need('M v8 differs from v7 only in the ACK line and comments',
         len(code(src_lines)) == len(code(out_lines)) and changed == [(ack_line, ack_new)])
    v8_text = '\n'.join(out_lines)
    new(ack4, old + raw[0])
    new(v8, v8_text)
    new(b + '/records/watch_0019/watch_v8.diff',
        '\n'.join(difflib.unified_diff(src_lines, out_lines, V7, V8, lineterm='')) + '\n')

    passed = rehearse(b, t5, phb, bash, run, out, err, line, snap)
    n, bad = pins_hold(b, pins)
    need('P bound files unchanged afterwards', not bad, '%d files %s' % (n, bad))
    need('R rehearsal', passed)
    listed = ''.join('%s *%s\n' % (sha(read('%s/%s' % (b, p))), p) for p in (ACK4, V8, 'records/watch_0019/watch_v8.diff'))
    new(run + '/release.sha256', listed)
    sys.stdout.write(listed)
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
    so = new(run + '/rehearsal/inputs/stdout', out)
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
        try:
            r = subprocess.run([bash, script], stdin=subprocess.DEVNULL, capture_output=True, timeout=180)
            got, shown_text = r.returncode, (r.stdout + b'\n' + r.stderr).decode('utf-8', 'replace')
        except subprocess.TimeoutExpired:
            got, shown_text = 'timeout', ''
        new(d + '/run_output.txt', shown_text)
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
        print('%-32s %s want=%s got=%s %s' % (name, 'OK' if not why else 'BAD', want, got, '; '.join(why)))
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
