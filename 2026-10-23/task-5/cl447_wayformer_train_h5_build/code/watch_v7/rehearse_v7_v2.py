#!/usr/bin/env python3
"""v2 of rehearse_v7_v1.py (by make_v2_drafts.py, before any run; see there for why).

CL447 watch v7: the rehearsal required before it is started (ruling 512128de, section 2 items 2 and 3).

EXPECT below is the expected result of every case, written before the run.
Each case runs the whole v7 script.  Only these lines are substituted: the wrapper call (the original ssh_log.py replayed on
stored bytes, see replay_wrapper_v1.py), the wrapper-log directory, the CL471 log (a snapshot or a substitute of it), the
output directory, and the sleep line.  No SSH, nothing on 243; every file written is new and under the run directory.

Groups: A the failed poll, complete; B substitutes longer than the old limit; C v6's four cases; D and E the ruling's two
additions and their variants; F behaviour kept from v6; P every v3, v5 and v6 poll that has a .flags file, bound to its real log entry.
argv: <cl447 dir> <task-5 dir> <bash.exe> <new run dir>
exit 0 every case as expected, 1 otherwise, 4 the rehearsal itself could not run
"""
import glob
import hashlib
import json
import locale
import os
import re
import subprocess
import sys

sys.dont_write_bytecode = True
H243 = '10.4.42.243'
FAILED = 'raw/watch_v3g_v6/state_20261122T212839'
EARLIER = 'raw/watch_v3g_v6/state_20261122T205831'
END0, END1 = 'SUBSTITUTE_POLL_END fails=0', 'SUBSTITUTE_POLL_END fails=1'
STOP7 = 'STATE_SOURCE_ERROR'
# case: (exit code, text the output must hold, wrapper mutation, relay log, state text of each round)
EXPECT = {
    'A_failed_poll':        (0, END0, 'none', 'clean', ['failed']),
    'B_long':               (0, END0, 'none', 'clean', ['long']),
    'B_long_buried_event':  (3, 'external_kill', 'none', 'clean', ['long_event']),
    'B_long_driver_absent': (2, 'DRIVER_GONE', 'none', 'clean', ['long_nodriver']),
    'B_long_non_ascii':     (0, END0, 'none', 'clean', ['long_nonascii']),
    'C_clean':              (0, END0, 'none', 'clean', ['earlier']),
    'C_slow':               (0, END0, 'none', 'slow', ['failed']),
    'C_unverified':         (5, 'HIT NO_VERIFIED_AFTER_2H 0012', 'none', 'unverified', ['failed']),
    'C_failed_chunk':       (5, 'HIT CHUNK_NOT_OK', 'none', 'failed', ['failed']),
    'D_entry_other_host':   (7, 'REFUSED E: no log entry', 'entry_other_host', 'clean', ['failed']),
    'D_line_other_host':    (7, 'REFUSED L: the line names host', 'line_other_host', 'clean', ['failed']),
    'D_meta_host':          (7, 'REFUSED E: meta.json host', 'meta_host', 'clean', ['failed']),
    'D_stderr_one_byte':    (7, 'REFUSED H: stderr.txt', 'stderr_byte', 'clean', ['failed']),
    'D_stdout_one_byte':    (7, 'REFUSED H: stdout.txt', 'stdout_byte', 'clean', ['failed']),
    'D_wrong_round':        (7, 'REFUSED R: this round', 'wrong_round', 'clean', ['failed']),
    'D_round_stdout':       (7, "REFUSED R: this round's stdout", 'round_stdout', 'clean', ['failed']),
    'D_round_stderr':       (7, "REFUSED R: this round's stderr", 'round_stderr', 'clean', ['failed']),
    'D_meta_n':             (7, 'REFUSED E: meta.json n', 'meta_n', 'clean', ['failed']),
    'D_meta_rc':            (7, 'REFUSED E: meta.json rc', 'meta_rc', 'clean', ['failed']),
    'D_meta_unreadable':    (7, 'REFUSED JSONDecodeError', 'meta_unreadable', 'clean', ['failed']),
    'D_entry_absent':       (7, 'REFUSED E: no log entry', 'entry_absent', 'clean', ['failed']),
    'E_no_line':            (7, 'REFUSED L: 0 ', 'no_line', 'clean', ['failed']),
    'E_wrapper_crash':      (7, 'REFUSED L: 0 ', 'wrapper_crash', 'clean', ['failed']),
    'E_two_lines':          (7, 'REFUSED L: 2 ', 'two_lines', 'clean', ['failed']),
    'F_ssh_failure':        (0, END1, 'none', 'clean', ['sshfail']),
    'F_timeout':            (0, END1, 'none', 'clean', ['timeout']),
    'F_ssh_then_recovered': (0, END0, 'none', 'clean', ['sshfail', 'failed']),
    'F_time_absent':        (6, 'RELAY_CASES_ERROR', 'none', 'clean', ['notime']),
    'F_new_progress':       (0, 'PROGRESS', 'none', 'clean', ['failed', 'newpass']),
    'F_no_progress_change': (0, END0, 'none', 'clean', ['failed', 'failed']),
}
TIME = re.compile(r'^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d\+08:00$', re.M)


def stop(why):
    print('REHEARSAL_ERROR', why)
    sys.exit(4)


def read(p):
    with open(p, 'rb') as f:
        return f.read()


def new(p, data):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'xb') as f:
        f.write(data if isinstance(data, bytes) else data.encode('utf-8'))
    return p.replace(os.sep, '/')


B, T5, BASH, X = (a.replace(os.sep, '/') for a in sys.argv[1:5])
if os.path.exists(X):
    stop('the run directory exists')
os.makedirs(X)
PHB = T5 + '/cl131_post_seed2_tools/phase_b'
results = []


def record(name, ok, info=''):
    results.append(ok)
    print('%-34s %s %s' % (name, 'OK' if ok else 'BAD', info))


def entry_of(prefix):
    out = read('%s/%s.b64' % (B, prefix)).decode('ascii', 'replace').replace('\r', '')
    n = re.findall(r'^\[ssh_log\] #(\d+) host=10\.4\.42\.243 rc=0$', out, re.M)
    if len(n) != 1:
        stop('no log number in ' + prefix)
    d = '%s/ssh_log/%04d_%s' % (PHB, int(n[0]), H243)
    meta = json.loads(read(d + '/meta.json'))
    for k in ('stdout', 'stderr'):
        if hashlib.sha256(read('%s/%s.txt' % (d, k))).hexdigest() != meta[k + '_sha256']:
            stop('stored entry does not match its meta: ' + prefix)
    return d


fe, ee = entry_of(FAILED), entry_of(EARLIER)
failed = read(fe + '/stderr.txt')
earlier = read(ee + '/stderr.txt')
if len(failed.decode('utf-8', 'replace')) <= 4000 or len(earlier.decode('utf-8', 'replace')) > 4000:
    stop('the stored polls are not the long and the short one')
for marker in (b'=== events\n', b'=== progress\n'):
    if failed.count(marker) != 1:
        stop('section marker not unique')
PAD = ''.join('2026-11-22T15:%02d:%02d+0800 0014 shell_start SUBSTITUTE_PADDING    \n' % (41 + i // 60, i % 60)
              for i in range(120)).encode()
KILL = b'2026-11-22T15:40:30+0800 0015 external_kill WRITE    \n'
drop = lambda data, word: b''.join(x for x in data.splitlines(True) if word not in x)
long_ = failed.replace(b'=== events\n', b'=== events\n' + PAD)
state = {
    'failed': failed, 'earlier': earlier, 'long': long_,
    'long_event': failed.replace(b'=== events\n', b'=== events\n' + KILL + PAD),
    'long_nodriver': drop(long_, b'wf_driver_v3g'),
    'long_nonascii': long_.replace(b'=== progress\n', '999 00:01 构建 ✓ note\n=== progress\n'.encode('utf-8')),
    'notime': b''.join(x for x in failed.splitlines(True) if not TIME.match(x.decode('utf-8', 'replace').strip())),
    'newpass': failed.rstrip(b'\n') + b'\n{"attempt": 1, "batch": "train-s02-batch-0015", "status": "PASS", '
                                      b'"t": "2026-11-22T21:25:00+0800"}\n',
    'sshfail': b'ssh: connect to host 10.4.42.243 port 22: Connection timed out\r\n',
    'timeout': b'',
}
outs = {'failed': read(fe + '/stdout.txt'), 'earlier': read(ee + '/stdout.txt'), 'sshfail': b'', 'timeout': b''}
paths = {k: (new('%s/inputs/%s.stdout' % (X, k), outs.get(k, outs['failed'])), new('%s/inputs/%s.stderr' % (X, k), v))
         for k, v in state.items()}
rcs = {'sshfail': 255, 'timeout': 'timeout'}
pin = re.match(r'log_sha256 ([0-9a-f]{64}) bytes (\d+)', read('%s/%s.relay' % (B, EARLIER)).decode('utf-8', 'replace'))
if not pin:
    stop('the last clean poll recorded no log SHA')
live = read(T5 + '/cl471_wayformer_training/raw/pipeline_local.log')[:int(pin.group(2))]
if hashlib.sha256(live).hexdigest() != pin.group(1):
    stop('the log prefix is not the one the last clean poll judged')
print('SCOPE relay log = the first %s bytes, sha256 %s, as the last clean poll judged' % (pin.group(2), pin.group(1)))
snapshot = new(X + '/inputs/pipeline_snapshot.log', live)
os.makedirs(X + '/logs')
r = subprocess.run([sys.executable, '-B', B + '/code/watch_v6/make_substitute_logs_v1.py', snapshot, X + '/logs'],
                   stdin=subprocess.DEVNULL, capture_output=True)
if r.returncode:
    stop('substitute logs')

v7 = read(B + '/remote/watch_v3g_v7.sh').decode('utf-8')
v7_lines = v7.split('\n')
enc = locale.getpreferredencoding(False)

for name, (want, marker, mutation, log, rounds) in EXPECT.items():
    d = '%s/%s' % (X, name)
    spec = new(d + '/spec.json', json.dumps({
        'wrapper': PHB + '/ssh_log.py', 'dir': d, 'mutation': mutation, 'other': ee,
        'rounds': [{'stdout': paths[k][0], 'stderr': paths[k][1], 'rc': rcs.get(k, 0)} for k in rounds]}, indent=1))
    subs = {
        '  python -B "$T5/cl131_post_seed2_tools/phase_b/ssh_log.py"':
            lambda s: s.replace('"$T5/cl131_post_seed2_tools/phase_b/ssh_log.py"',
                                '"%s/code/watch_v7/replay_wrapper_v2.py" "%s"' % (B, spec)),
        'PHB=': lambda s: 'PHB="%s/phb"' % d,
        'CLLOG=': lambda s: 'CLLOG="%s/logs/%s.log"' % (X, log),
        'OUT=': lambda s: 'OUT="%s/out"; mkdir -p "$OUT"' % d,
        '  if [ "$FAILS" -ge 3 ]':
            lambda s: '  POLLS=$((${POLLS:-0}+1)); [ "$POLLS" -ge %d ] && { echo "SUBSTITUTE_POLL_END fails=$FAILS"; exit 0; }; sleep 2'
                      % len(rounds),
    }
    lines = list(v7_lines)
    for head, change in subs.items():
        at = [i for i, x in enumerate(v7_lines) if x.startswith(head)]
        if len(at) != 1:
            stop('substitution line not unique: ' + head)
        lines[at[0]] = change(v7_lines[at[0]])
    text = '\n'.join(lines)
    code_only = '\n'.join(x for x in lines if not x.lstrip().startswith('#'))
    if 'ssh_log.py' in code_only or sum(a != b for a, b in zip(v7_lines, lines)) != len(subs):
        stop('the substitute could reach SSH, or differs elsewhere')
    script = new(d + '/watch_substitute.sh', text)
    try:
        run = subprocess.run([BASH, script], stdin=subprocess.DEVNULL, capture_output=True, timeout=180)
        got, said = run.returncode, (run.stdout + b'\n' + run.stderr).decode('utf-8', 'replace')
    except subprocess.TimeoutExpired as exc:
        got, said = 'timeout', ((exc.stdout or b'') + (exc.stderr or b'')).decode('utf-8', 'replace')
    new(d + '/run_output.txt', said)
    why = []
    if got != want:
        why.append('exit %s, expected %s' % (got, want))
    if marker not in said:
        why.append('no "%s" in the output' % marker)
    if re.search(r'Traceback|command not found|unbound variable|cannot overwrite|syntax error|No such file', said):
        why.append('an error text in the output')
    made = sorted(glob.glob(d + '/out/*'))
    if want == 7:
        judged = [x for x in made if x.endswith(('.txt', '.flags', '.new', '.relay', '.cases', '.cases_new'))]
        if judged or END0 in said or 'PROGRESS' in said:
            why.append('something was judged after a refusal')
    else:
        texts = sorted(x for x in made if x.endswith('.txt'))
        if len(texts) != len(rounds) or any(read(p) != state[k] for p, k in zip(texts, rounds)):
            why.append('the judged text is not the complete stderr of each round')
        if rounds[0] in ('failed', 'long', 'long_event', 'long_nonascii'):
            old = read(sorted(x for x in made if x.endswith('.tail'))[0]).decode(enc, 'replace').replace('\r', '')
            if TIME.search(old):
                why.append('the substitute is not one the old tail would cut at the time line')
            if rounds[0].startswith('long') and 'wf_driver_v3g' in old:
                why.append('the old tail still has the driver line')
            if rounds[0] == 'long_event' and 'external_kill' in old:
                why.append('the old tail still has the buried event')
    if name == 'A_failed_poll':
        cases = [x for x in made if x.endswith('.cases')]
        summary = read(cases[0]).decode('utf-8', 'replace') if cases else ''
        now = TIME.search(failed.decode('utf-8', 'replace')).group(0)
        if not re.search(r'SUMMARY now_243=%s passed=14 .*hits=0' % re.escape(now), summary):
            why.append('relay summary of the failed poll')
    if name in ('F_new_progress', 'F_no_progress_change', 'F_ssh_then_recovered'):
        if len([x for x in made if x.endswith('.source')]) != 2:
            why.append('not two polls')
    record(name, not why, 'want=%s got=%s %s' % (want, got, '; '.join(why)))

polls = sorted(p[:-len('.flags')].replace(os.sep, '/')
               for v in ('v3', 'v5', 'v6') for p in glob.glob('%s/raw/watch_v3g_%s/*.flags' % (B, v)))
every = sorted(p[:-len('.b64')].replace(os.sep, '/') for p in glob.glob('%s/raw/watch_v3g*/*.b64' % B))
skipped = [p for p in every if p not in polls]
print('SCOPE stored polls compared=%d (v3, v5, v6 with a .flags file); present but not compared=%d %s'
      % (len(polls), len(skipped), ['/'.join(p.split('/')[-2:]) for p in skipped]))
if not polls:
    stop('no stored poll')
for p in polls:
    short = '/'.join(p.split('/')[-2:])
    dst = '%s/stored/%s.txt' % (X, short.replace('/', '_'))
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    r = subprocess.run([sys.executable, '-B', B + '/code/watch_v7/full_state_v1.py', PHB, p + '.b64', p + '.txt', dst],
                       stdin=subprocess.DEVNULL, capture_output=True)
    said = r.stdout.decode('utf-8', 'replace').strip()
    m = re.match(r'STATE_SOURCE ssh#(\d+) ', said)
    ok = r.returncode == 0 and m and read(dst) == read('%s/ssh_log/%04d_%s/stderr.txt' % (PHB, int(m.group(1)), H243))
    record('P ' + short, bool(ok), said[:90])

passed = all(results)
print('REHEARSAL %s cases=%d stored_polls=%d bad=%d'
      % ('PASS' if passed else 'FAIL', len(EXPECT), len(polls), results.count(False)))
sys.exit(0 if passed else 1)
