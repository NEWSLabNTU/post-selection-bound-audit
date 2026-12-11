#!/usr/bin/env python3
"""CL447 watch v8 preparation: the bound release, start and step scripts on substitute data (note 02 A2: local, isolated).

test_second_v2, from test_second_v1.py by make_second_v2.py (after the review).
test_second_v1, from test_release_v3.py by make_test_second_v1.py (ruling CL545): the same 58 cases on pins_v3, and
the N cases of the second attempt.  argv gets two more: <saved pre-run of diagnostic v2> <its poll prefix>.

v3, from v2 by code/watch_v8/make_test_v3.py: no file is changed in place; same cases and expectations.

v2, supersedes test_release_v1.py (kept, never run).  Why changed (pre-run review): the recorded output shape with its
trailer; a failing rehearsal; every refusal by its own text; the release's real output fed to the start script; the pinned
bytes themselves are run.

This is not the rehearsal of ruling bb23d777 section 2, which runs once on the stored exit poll.
Each case is a stand-in task directory holding copies of the pinned files; only the B= and T5= lines of v7 and of
steps_v8_v1.sh differ.  The state is one real poll of 243 with substitute 0019 lines added.  The expectations are below,
written before the run.  No watch with a real wrapper call is run: the release replays stored bytes; the start cases run a
stub.  One case starts a stub named watch_v3g_v8.sh for some seconds (so it is local by note 02 A2).
Not covered: "bound files unchanged afterwards"; check_start's C4 when no other watch runs; a real SSH call.

argv: <cl447 dir> <task-5 dir> <bash.exe> <pins> <stored poll prefix> <new out dir>
exit 0 every case as expected, 1 otherwise, 4 could not run
"""
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import time

sys.dont_write_bytecode = True
B, T5, BASH, PINS, POLL, OUT, PRERUN, PREPOLL = (a.replace('\\', '/') for a in sys.argv[1:9])
OUT = os.path.abspath(OUT).replace('\\', '/')
ES_TIME = '2026-11-23T06:16:00+0800'
WS = '2026-11-23T04:06:00+0800 0019 shell_start WRITE    '
WE = ES_TIME + ' 0019 shell_end WRITE   1 '
ES = ES_TIME + ' 0019 shell_start EXPECT    '
WS2 = '2026-11-23T06:16:30+0800 0019 shell_start WRITE    '
WAIT = '2026-11-23T06:20:00+0800 0020 shell_start EXPECT    '
KILL = '2026-11-23T06:17:00+0800 0020 external_kill WRITE    '
W20 = '2026-11-23T06:18:00+0800 0020 shell_end WRITE   1 '
WE2 = ES_TIME + ' 0019 shell_end WRITE   2 '
WE9 = ES_TIME + ' 0019 shell_end WRITE   -9 '
CHUNK = 'chunk 9 attempt 1 FAILED rc=255 0 0 src=x dst=y'
GOOD = [WS, WE, ES]
S, BEFORE, AFTER = '20261123T063000', '20261123T060000', '20261123T063500'
ACK4, V8, DIFF = 'records/watch_0019/watch_ack_v4.txt', 'remote/watch_v3g_v8.sh', 'records/watch_0019/watch_v8.diff'
ONLY, B_RULE = 'a the only one is 0019', 'b the first 0019 row after that line'
# case: (added event lines, mutation, exit code, the check that must say STOP, the products: all / none / failed / kept)
EXPECT = {
    'T01_all_hold_trailer':    (GOOD, None, 0, None, 'all'),
    'T02_no_trailer':          (GOOD, 'no_trailer', 0, None, 'all'),
    'T03_other_trailing_line': (GOOD, 'trailing', 1, 'P nothing after the exit line', 'none'),
    'T04_trailer_other_code':  (GOOD, 'trailer1', 1, 'P nothing after the exit line', 'none'),
    'T05_lock_wait':           ([WS, WE], None, 1, B_RULE, 'none'),
    'T06_expect_only_before':  ([WS, ES, WE], None, 1, B_RULE, 'none'),
    'T07_other_batch_expect':  ([WS, WE, WAIT], None, 1, B_RULE, 'none'),
    'T08_second_write':        ([WS, WE, WS2, ES], None, 1, B_RULE, 'none'),
    'T09_second_alert':        (GOOD + [KILL], None, 1, ONLY, 'none'),
    'T10_other_batch_write':   (GOOD + [W20], None, 1, ONLY, 'none'),
    'T11_only_other_batch':    ([W20], None, 1, ONLY, 'none'),
    'T12_write_rc_2':          ([WS, WE2, ES], None, 1, ONLY, 'none'),
    'T13_write_killed':        ([WS, WE9, ES], None, 1, ONLY, 'none'),
    'T14_driver_absent':       (GOOD, 'no_driver', 1, 'c driver v3g under v5g', 'none'),
    'T15_driver_elsewhere':    (GOOD, 'driver_moved', 1, 'c driver v3g under v5g', 'none'),
    'T16_other_config':        (GOOD, 'driver_config', 1, 'c driver v3g under v5g', 'none'),
    'T17_other_config_sha':    (GOOD, 'driver_sha', 1, 'c driver v3g under v5g', 'none'),
    'T18_relay_chunk':         (GOOD, 'relay', 1, 'a no unreported relay case', 'none'),
    'T19_exit_2':              (GOOD, 'exit2', 1, 'P the watch ended with exit 3', 'none'),
    'T20_not_newest':          (GOOD, 'newer', 1, 'P the EVENT poll is the newest', 'none'),
    'T21_text_byte':           (GOOD, 'txt', 1, "P judged text = the entry", 'none'),
    'T22_entry_byte':          (GOOD, 'entry', 1, 'P the poll is bound to its log entry', 'none'),
    'T23_b64_other':           (GOOD, 'b64', 1, 'P the poll is bound to its log entry', 'none'),
    'T24_meta_rc':             (GOOD, 'meta_rc', 1, 'P the poll is bound to its log entry', 'none'),
    'T25_source_rc':           (GOOD, 'source', 1, 'P the poll names its log entry', 'none'),
    'T26_two_events':          (GOOD, 'two_events', 1, 'P one EVENT line', 'none'),
    'T27_pin_differs':         (GOOD, 'pin', 1, 'P bound files', 'none'),
    'T28_pin_missing':         (GOOD, 'pin_missing', 1, 'P every required file is pinned', 'none'),
    'T29_flags_differ':        (GOOD, 'flags', 1, 'a flags recomputed = saved', 'none'),
    'T30_printed_differs':     (GOOD, 'printed', 1, 'a unacknowledged = saved = printed', 'none'),
    'T31_v8_exists':           (GOOD, 'exists:' + V8, 1, 'M none of the three', 'kept'),
    'T32_ack_exists':          (GOOD, 'exists:' + ACK4, 1, 'M none of the three', 'kept'),
    'T33_diff_exists':         (GOOD, 'exists:' + DIFF, 1, 'M none of the three', 'kept'),
    'T34_earlier_attempt':     (GOOD, 'attempted', 1, 'P no earlier release attempt', 'none'),
    'T35_reported_unknown':    (GOOD, 'told_unknown', 1, 'a relay reported list', 'none'),
    'T36_reported_known':      (GOOD, 'told_known', 0, None, 'all'),
    'T37_bash_relative':       (GOOD, 'bash', 1, 'P bash is an absolute', 'none'),
    'T38_rehearsal_fails':     (GOOD, 'watch', 1, 'R rehearsal', 'failed'),
    'T39_wrong_stamp':         (GOOD, 'stamp', 1, 'P the run directory names that poll', 'none'),
}
# start case: (exit code, text in the output)
START = {
    'S01_real_release_output': (0, 'STUB_STARTED'),
    'S02_no_record':           (8, 'no release record'),
    'S03_not_ready':           (8, 'the release is not READY'),
    'S04_v8_byte':             (8, 'bytes differ from the release'),
    'S05_diff_byte':           (8, 'bytes differ from the release'),
    'S06_ack_byte':            (8, 'bytes differ from the release'),
    'S07_list_other':          (8, 'the list is not the one the release printed'),
    'S08_list_bak':            (8, 'the list is not the one the release printed'),
    'S09_pinned_file':         (8, 'a pinned file differs'),
    'S10_pins_file':           (8, 'the pins file is not the one of the release'),
    'S11_receipt_stop':        (8, 'a receipt check said STOP'),
    'S12_failed_rehearsal':    (8, 'the release is not READY'),
}
results = []


def read(p):
    with open(p, 'rb') as f:
        return f.read()


def sha(b):
    return hashlib.sha256(b).hexdigest()


def new(p, data):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'xb') as f:
        f.write(data if isinstance(data, bytes) else data.encode('utf-8'))
    return p.replace(os.sep, '/')


def copy_changed(src, dst, changed):
    """a new tree: the changed files (paths under <tree>/b) are left out of the copy and created once"""
    skip = {os.path.normcase(os.path.normpath(os.path.join(src, 'b', rel))) for rel in changed}

    def leave_out(d, names):
        return [n for n in names if os.path.normcase(os.path.normpath(os.path.join(d, n))) in skip]
    shutil.copytree(src, dst, ignore=leave_out)
    for rel, data in changed.items():
        new('%s/b/%s' % (dst, rel), data)


def text(b):
    return b.decode('utf-8', 'replace').replace('\r', '')


def windows(t):
    return t.replace('\r', '').replace('\n', '\r\n').encode('utf-8')


def record(name, why, info=''):
    results.append(not why)
    print('%-28s %s %s %s' % (name, 'OK' if not why else 'BAD', info, '; '.join(why)), flush=True)


def go(args):
    return subprocess.run(args, stdin=subprocess.DEVNULL, capture_output=True)


BOUND = []
for row in [x for x in text(read(PINS)).split('\n') if x]:
    h, rel = row.split(None, 1)
    rel = rel.lstrip('*')
    if sha(read('%s/%s' % (B, rel))) != h:
        print('PREP_TEST ERROR not the pinned bytes: ' + rel)
        sys.exit(4)
    BOUND.append(rel)
print('SCOPE pins %s, %d files; poll %s' % (sha(read(PINS)), len(BOUND), os.path.basename(POLL)))
m = re.match(r'STATE_SOURCE ssh#(\d+) ', read(POLL + '.source').decode())
REAL = '%s/cl131_post_seed2_tools/phase_b/ssh_log/%04d_10.4.42.243' % (T5, int(m.group(1)))
REAL_OUT, REAL_ERR = read(REAL + '/stdout.txt'), read(REAL + '/stderr.txt')
pin = re.match(r'log_sha256 ([0-9a-f]{64}) bytes (\d+)', read(POLL + '.relay').decode('utf-8', 'replace'))
LOG = read(T5 + '/cl471_wayformer_training/raw/pipeline_local.log')[:int(pin.group(2))]
if sha(LOG) != pin.group(1) or not LOG.endswith(b'\n'):
    print('PREP_TEST ERROR the relay log prefix is not the one that poll judged')
    sys.exit(4)
HIT = 'HIT CHUNK_NOT_OK line=%d %s' % (LOG.count(b'\n') + 1, CHUNK[:160])
os.makedirs(OUT)


def put_poll(b, phb, stamp, n, err, mutation=None):
    """one poll as v7 saves it, and its log entry"""
    entry = '%s/ssh_log/%04d_10.4.42.243' % (phb, n)
    new(entry + '/stdout.txt', REAL_OUT)
    new(entry + '/stderr.txt', err[:-1] + b'x' if mutation == 'entry' else err)
    new(entry + '/meta.json', json.dumps({'n': n, 'host': '10.4.42.243', 'rc': 255 if mutation == 'meta_rc' else 0,
                                          'stdout_sha256': sha(REAL_OUT), 'stderr_sha256': sha(err)}))
    p = '%s/raw/watch_v3g_v7/state_%s' % (b, stamp)
    out = text(REAL_OUT)
    new(p + '.b64', windows(('X' + out[1:] if mutation == 'b64' else out) + '\n[ssh_log] #%d host=10.4.42.243 rc=0\n' % n))
    new(p + '.tail', windows(err.decode('utf-8', 'replace')[-4000:]))
    new(p + '.txt', err[:-1] + b'x' if mutation == 'txt' else err)
    new(p + '.source', 'STATE_SOURCE ssh#%d host=10.4.42.243 rc=%d bytes=%d passed_on=0 sha256=%s\n'
        % (n, 255 if mutation == 'source' else 0, len(err), sha(err)))
    flags = go([sys.executable, '-B', b + '/code/watch_flags_v2.py', p + '.txt']).stdout
    new(p + '.flags', flags + (b'2026-11-23T06:19:00+0800 0020 refuse    \r\n' if mutation == 'flags' else b''))
    known = text(read(b + '/records/s14/watch_ack_v3.txt')).split('\n')
    fresh = [x for x in text(flags).split('\n') if x and x not in known]
    new(p + '.new', ''.join(x + '\n' for x in fresh))
    return p, fresh


SUBSTITUTE_QUERY = """# the original wrapper, its ssh process replaced by stored bytes: nothing is connected
import importlib.util, json, os, subprocess, sys, types
B = os.path.dirname(os.path.abspath(__file__))
Q = json.load(open(os.path.join(B, 'substitute_query.json')))
open(os.path.join(B, 'substitute_query.called'), 'x').close()
spec = importlib.util.spec_from_file_location('w', os.path.join(B, '..', 'cl131_post_seed2_tools', 'phase_b', 'ssh_log.py'))
W = importlib.util.module_from_spec(spec)
spec.loader.exec_module(W)
done = types.SimpleNamespace(returncode=Q['rc'], stdout=Q['stdout'].encode('utf-8'), stderr=b'')
W.subprocess = types.SimpleNamespace(run=lambda *a, **k: done, DEVNULL=subprocess.DEVNULL, TimeoutExpired=subprocess.TimeoutExpired)
if Q.get('host'):
    sys.argv[sys.argv.index('10.4.42.243')] = Q['host']
if Q.get('script'):
    sys.argv[sys.argv.index('--script') + 1] = os.path.join(B, Q['script'])
code = W.main()
if Q.get('extra'):
    print(Q['extra'])
sys.exit(code)
"""


def standin(short, events, mutation):
    t5 = '%s/%s/t' % (OUT, short)
    b, phb = t5 + '/b', t5 + '/cl131_post_seed2_tools/phase_b'
    pins = []
    for rel in BOUND:
        data = read('%s/%s' % (B, rel))
        if rel in ('remote/watch_v3g_v7.sh', 'code/watch_v8/steps_v8_v3b.sh'):
            s = data.decode('utf-8')
            for old, value in (('\nB=%s\n' % B, '\nB=%s\n' % b), ('\nT5=%s\n' % T5, '\nT5=%s\n' % t5)):
                if s.count(old) != 1:
                    sys.exit(4)
                s = s.replace(old, value)
            if rel.endswith('steps_v8_v3b.sh'):
                call = '  python -B "$T5/cl131_post_seed2_tools/phase_b/ssh_log.py" '
                if s.count(call) != 1:
                    sys.exit(4)
                s = s.replace(call, '  python -B "$B/substitute_query.py" ')
                if 'ssh_log.py"' in ''.join(x for x in s.split('\n') if not x.startswith('#')):
                    sys.exit(4)
            if mutation == 'watch' and rel.endswith('v7.sh'):
                cut = 'grep -Fxv -f <(tr -d \'\\r\' < "$ACK")'
                if s.count(cut) != 1:
                    sys.exit(4)
                s = s.replace(cut, 'cat')
            data = s.encode('utf-8')
        new(os.path.normpath('%s/%s' % (b, rel)), data)
        if mutation == 'pin_missing' and rel == 'code/watch_flags_v2.py':
            continue
        pins.append('%s *%s\n' % ('0' * 64 if mutation == 'pin' and rel == 'code/watch_flags_v2.py' else sha(data), rel))
    new(b + '/records/watch_v8/pins_v3.sha256', ''.join(pins))
    if mutation != 'disabled':
        new(b + '/records/watch_v8/pins_v3.enabled', 'ENABLED %s\nAT %s\n' % (sha(''.join(pins).encode()),
            '2026-11-23T06:20:00+0800' if mutation == 'late' else '2026-11-23T02:30:00+0800'))
    new(b + '/substitute_query.py', SUBSTITUTE_QUERY)
    told = {'told_unknown': HIT + '\n', 'told_known': HIT + '\n'}.get(mutation, '')
    new(b + '/records/watch_v6/relay_reported.txt', told)
    chunk = CHUNK + '\n' if mutation in ('relay', 'told_unknown', 'told_known') else ''
    new(t5 + '/cl471_wayformer_training/raw/pipeline_local.log', LOG + chunk.encode())
    err = REAL_ERR.replace(b'=== progress\n', ''.join(x + '\n' for x in events).encode() + b'=== progress\n')
    driver = [x for x in err.splitlines(True) if b'wf_driver_v3g.py run' in x]
    if len(driver) != 1:
        sys.exit(4)
    if mutation == 'no_driver':
        err = err.replace(driver[0], b'')
    elif mutation == 'driver_moved':
        err = err.replace(driver[0], b'').replace(b'=== control\n', b'=== control\n' + driver[0])
    elif mutation == 'driver_config':
        err = err.replace(driver[0], driver[0].replace(b'wf_config_v5g', b'wf_config_v5f'))
    elif mutation == 'driver_sha':
        err = err.replace(driver[0], driver[0].replace(b'ff5603c2', b'ff5603c3'))
    before = '%s/raw/watch_v3g_v7/state_%s' % (b, BEFORE)
    new(before + '.source', read(POLL + '.source'))
    new(before + '.cases', read(POLL + '.cases'))
    new(before + '.cases_new', HIT + '\n' if mutation == 'told_known' else '')
    poll, fresh = put_poll(b, phb, S, 9001, err, mutation)
    if mutation == 'newer':
        new(b + '/raw/watch_v3g_v7/state_20261123T070000.source', read(POLL + '.source'))
    if mutation == 'attempted':
        new(b + '/records/watch_v8/release_attempt_0019.txt', 'an earlier attempt\n')
    if mutation and mutation.startswith('exists:'):
        new('%s/%s' % (b, mutation[7:]), 'already here\n')
    printed = fresh[:-1] if mutation == 'printed' else fresh
    tail = {'no_trailer': '', 'trailing': '\nsomething else\n', 'trailer1': '\n[exited with code 1]\n'}.get(mutation, '\n[exited with code 0]\n')
    head = 'EVENT %s\n' % poll
    wout = new('%s/%s/watch.output' % (OUT, short), (head + head if mutation == 'two_events' else head)
               + ''.join(x + '\n' for x in printed) + 'exit %d\n' % (2 if mutation == 'exit2' else 3) + tail)
    return t5, b, err, wout


def release(short, b, t5, wout, mutation):
    steps = b + '/code/watch_v8/steps_v8_v3b.sh'
    if mutation == 'bash':
        r = go([sys.executable, '-B', b + '/code/watch_v8/release_v8_v3.py', b, t5, 'bash', wout,
                b + '/records/watch_v8/pins_v3.sha256', b + '/records/watch_v8/event_' + S])
        return r.returncode, r.stdout + r.stderr
    stamp = '20261123T063001' if mutation == 'stamp' else S
    r = go([BASH, steps, 'release', wout, stamp])
    new('%s/%s/steps.txt' % (OUT, short), r.stdout + r.stderr)
    out = '%s/records/watch_v8/event_%s.txt' % (b, stamp)
    return r.returncode, read(out) if os.path.exists(out) else b''


roots = {}
for name, (events, mutation, want, stop, products) in EXPECT.items():
    short = name.split('_')[0]
    t5, b, err, wout = standin(short, events, mutation)
    roots[short] = (t5, b, err, wout)
    got, raw = release(short, b, t5, wout, mutation)
    said, why = text(raw), []
    if got != want:
        why.append('exit %s, expected %s' % (got, want))
    stops = [x for x in said.split('\n') if re.search(r'\sSTOP(\s|$)', x) and not x.startswith('RELEASE STOP')]
    if stop and not any(x.startswith(stop) for x in stops):
        why.append('"%s" did not say STOP' % stop)
    if not stop and stops:
        why.append('a STOP line')
    if (want == 0) != said.endswith('RELEASE READY_TO_START\n'):
        why.append('READY on the wrong side')
    made = [os.path.exists('%s/%s' % (b, p)) for p in (ACK4, V8, DIFF)]
    lst = '%s/records/watch_v8/event_%s/release.sha256' % (b, S)
    if products == 'none' and (any(made) or os.path.exists(lst)):
        why.append('a product was created')
    elif products == 'failed' and (not all(made) or os.path.exists(lst) or 'REHEARSAL FAIL' not in said):
        why.append('the failed rehearsal is not as expected')
    elif products == 'kept':
        kept = mutation[7:]
        if sum(made) != 1 or read('%s/%s' % (b, kept)) != b'already here\n' or os.path.exists(lst):
            why.append('an existing file was touched, or a product was created')
    elif products == 'all':
        if not all(made) or not os.path.exists(lst):
            why.append('products absent')
        else:
            if read('%s/%s' % (b, ACK4)) != read(b + '/records/s14/watch_ack_v3.txt') + WE.encode() + b'\r\n':
                why.append('ack v4 bytes')
            v7 = read(b + '/remote/watch_v3g_v7.sh').decode().split('\n')
            v8 = read('%s/%s' % (b, V8)).decode().split('\n')
            wanted = [x.replace('ACK=$B/records/s14/watch_ack_v3.txt', 'ACK=$B/' + ACK4) for x in v7]
            if len(v8) != len(v7) + 2 or v8[:1] + v8[3:] != wanted or not all(x.startswith('# ') for x in v8[1:3]):
                why.append('v8 differs elsewhere')
            rows = ''.join('%s *%s\n' % (sha(read('%s/%s' % (b, p))), p) for p in (ACK4, V8, DIFF))
            if text(read(lst)) != rows or rows not in said:
                why.append('the list is not the three files')
            if 'REHEARSAL PASS cases=6 bad=0\n' not in said:
                why.append('rehearsal')
            if 'LAST_CLEAN %s/raw/watch_v3g_v7/state_%s\n' % (b, BEFORE) not in said:
                why.append('LAST_CLEAN')
    record(name, why, 'exit=%s' % got)

# one attempt, and no overwrite of its record
t5, b, err, wout = roots['T05']
saved = read('%s/records/watch_v8/event_%s.txt' % (b, S))
r = go([BASH, b + '/code/watch_v8/steps_v8_v3b.sh', 'release', wout, S])
record('R01_same_stamp_again', [] if r.returncode == 8 and read('%s/records/watch_v8/event_%s.txt' % (b, S)) == saved
       else ['not refused, or the record changed'], 'exit=%s' % r.returncode)
r = go([BASH, b + '/code/watch_v8/steps_v8_v3b.sh', 'release', wout, '20261123T070000'])
second = read('%s/records/watch_v8/event_20261123T070000.txt' % b)
record('R02_second_attempt', [] if r.returncode == 1 and b'P no earlier release attempt' in second and b' STOP' in second
       else ['not refused'], 'exit=%s' % r.returncode)

# the start script on the release's real output, always with a stub in place of v8
STUB = b'#!/usr/bin/env bash\necho STUB_STARTED\nexit 3\n'


REL_REC, REL_LIST = 'records/watch_v8/event_%s.txt' % S, 'records/watch_v8/event_%s/release.sha256' % S


def stubbed(b, stub):
    """the files that differ when the stub stands in for the released v8"""
    old, changed = sha(read('%s/%s' % (b, V8))).encode(), {V8: stub}
    for rel in (REL_REC, REL_LIST):
        raw = read('%s/%s' % (b, rel))
        if raw.count(old) != 1:
            sys.exit(4)
        changed[rel] = raw.replace(old, sha(stub).encode())
    return changed


for name, (want, shown) in START.items():
    short = name.split('_')[0]
    src = roots['T38' if short == 'S12' else 'T01'][0]
    dst = '%s/%s/t' % (OUT, short)
    if not os.path.exists('%s/b/%s' % (src, V8)):
        record(name, ['no release products to start from'])
        continue
    b = dst + '/b'
    rel = '%s/records/watch_v8/event_%s.txt' % (b, S)
    lst = '%s/records/watch_v8/event_%s/release.sha256' % (b, S)
    pins = b + '/records/watch_v8/pins_v3.sha256'
    changed = {V8: STUB, REL_LIST: b'a list\n'} if short == 'S12' else stubbed(src + '/b', STUB)
    if short == 'S02':
        rel += '.absent'
    elif short == 'S03':
        changed[REL_REC] = changed[REL_REC].replace(b'RELEASE READY_TO_START', b'RELEASE STOP substitute')
    elif short in ('S04', 'S05', 'S06'):
        p = {'S04': V8, 'S05': DIFF, 'S06': ACK4}[short]
        changed[p] = (changed[p] if p in changed else read('%s/b/%s' % (src, p))) + b'\n'
    elif short == 'S07':
        changed[REL_LIST] = b'1' * 64 + changed[REL_LIST][64:]
    elif short == 'S08':
        changed[REL_LIST] = changed[REL_LIST].replace(b'watch_ack_v4.txt\n', b'watch_ack_v4.txt.bak\n')
    elif short == 'S09':
        p = 'code/watch_flags_v2.py'
        changed[p] = read('%s/b/%s' % (src, p)) + b'\n'
    elif short == 'S10':
        changed['records/watch_v8/pins_v3.sha256'] = read(src + '/b/records/watch_v8/pins_v3.sha256') + b'\n'
    elif short == 'S11':
        changed['records/watch_v8/receipts_substitute.txt'] = b'RECEIPTS STOP\n'
    copy_changed(src, dst, changed)
    r = go([BASH, b + '/code/watch_v8/start_v8_v2.sh', b, rel, lst, pins])
    said = text(r.stdout + r.stderr)
    new('%s/%s/start.txt' % (OUT, short), said)
    why = []
    if r.returncode != want:
        why.append('exit %s, expected %s' % (r.returncode, want))
    if shown not in said or ('STUB_STARTED' in said) != (want == 0):
        why.append('not for its own reason')
    if want == 0 and not said.endswith('exit 3\n'):
        why.append('the exit code is not reported')
    record(name, why, 'exit=%s' % r.returncode)

# the whole chain: steps start -> start script -> gate -> bash v8; seen by the gate and by check_start's C4
t5, b, err, wout = standin('C01', GOOD, None)
done = roots['T01'][1]
if not os.path.exists('%s/%s' % (done, V8)):
    record('C01_chain', ['no release'])
else:
    changed = stubbed(done, b'#!/usr/bin/env bash\necho STUB_STARTED\nsleep 25\nexit 3\n')
    for p in (ACK4, DIFF):
        changed[p] = read('%s/%s' % (done, p))
    was, now = [sha(read(x + '/records/watch_v8/pins_v3.sha256')).encode() for x in (done, b)]
    if changed[REL_REC].count(b'PINS ' + was) != 1:
        sys.exit(4)
    changed[REL_REC] = changed[REL_REC].replace(b'PINS ' + was, b'PINS ' + now)
    for p, data in changed.items():
        new('%s/%s' % (b, p), data)
    steps = b + '/code/watch_v8/steps_v8_v3b.sh'
    live = '%s/C01/v8.output' % OUT
    with open(live, 'xb') as f:
        proc = subprocess.Popen([BASH, steps, 'start', S], stdin=subprocess.DEVNULL, stdout=f, stderr=subprocess.STDOUT)
        for _ in range(60):
            if b'STUB_STARTED' in read(live) or proc.poll() is not None:
                break
            time.sleep(0.5)
        none_yet = go([BASH, steps, 'poststart', S, S, live])
        record('C01_not_ready_yet', [] if none_yet.returncode == 3 and b'NOT_READY_YET' in none_yet.stdout else ['not exit 3'])
        second = go([BASH, steps, 'start', S])
        record('C02_second_instance', [] if second.returncode == 8 and b'already running' in second.stdout else ['not refused'],
               text(second.stdout).strip()[:120])
        p, _ = put_poll(b, t5 + '/cl131_post_seed2_tools/phase_b', AFTER, 9002, err)
        new(p + '.cases', read(POLL + '.cases'))
        new(p + '.cases_new', '')
        post = go([BASH, steps, 'poststart', S, S, live])
        why = []
        checked = '%s/records/watch_v8/poststart_%s_check.txt' % (b, AFTER)
        first = '%s/records/watch_v8/poststart_%s_first_poll.txt' % (b, AFTER)
        info = ''
        if not os.path.exists(checked) or not os.path.exists(first):
            why.append('no post-start output: %s' % text(post.stdout + post.stderr)[:120])
        else:
            rows = text(read(checked)).split('\n')
            c4 = [x for x in rows if x.startswith('C4 only v8 is running')]
            info = c4[0][56:].strip() if c4 else ''
            if not c4 or ":v8'" not in c4[0]:
                why.append('C4 did not see v8 through the start script')
            others = [x for x in rows if re.match(r'^C\d ', x) and not x.startswith('C4 only v8') and not re.search(r' OK( |$)', x)]
            if others:
                why.append('another start check stopped: %s' % others[:2])
            if sum(x.startswith('C') for x in rows) < 10:
                why.append('too few start checks')
            if 'FIRST_POLL COMPLETE' not in text(read(first)):
                why.append('first poll not complete')
        record('C03_poststart', why, info)
        proc.wait()
    record('C04_exit_line', [] if text(read(live)).endswith('exit 3\n') and proc.returncode == 0 else ['no exit line'])
    ended = new('%s/C01/v8_ended.output' % OUT, 'EVENT %s\n%s\nexit 3\n\n[exited with code 0]\n' % (p, KILL))
    alone = go([sys.executable, '-B', b + '/code/watch_v8/first_poll_v3.py', p, '%s/raw/watch_v3g_v7/state_%s' % (b, BEFORE),
                t5 + '/cl471_wayformer_training/raw/pipeline_local.log', '3', b + '/code/watch_v6/relay_cases_v1.py'])
    record('C05_first_poll_exit_3', [] if alone.returncode == 0 and b'watch: 3' in alone.stdout else ['not complete'])


# ---- CL545: the second attempt
m = re.search(r'^\[ssh_log\] #(\d+) host=10\.4\.42\.243 rc=0$', text(read(PRERUN)), re.M)
PRE = text(read('%s/cl131_post_seed2_tools/phase_b/ssh_log/%04d_10.4.42.243/stdout.txt' % (T5, int(m.group(1)))))
END_T = ES_TIME
R_START = 'ROW 2026-11-23T04:06:00+0800 1795377960000000000 0019 shell_start WRITE rc=None ok=None attempt=None'
R_END = 'ROW %s 1795385760000000000 0019 shell_end WRITE rc=1 ok=None attempt=None' % END_T
R_ACC = 'ROW %s 1795385760100000000 0019 step write_accept rc=None ok=True attempt=1' % END_T
R_AGAIN = 'ROW 2026-11-23T06:16:30+0800 1795385790000000000 0019 shell_start WRITE rc=None ok=None attempt=None'
R_LOCK = 'ROW 2026-11-23T06:40:00+0800 1795387200000000000 0019 step serial_lock_acquired rc=None ok=None attempt=1'
FIVE = [R_START, R_END, R_ACC]
R_0020 = 'ROW %s 1795385760050000000 0020 shell_end WRITE rc=0 ok=None attempt=None' % END_T
R_EXPECT = 'ROW 2026-11-23T06:40:00+0800 1795387200100000000 0019 shell_start EXPECT rc=None ok=None attempt=None'
OTHER_PID = PRE.replace('unparsed_lines 0\n', re.search(r'(?m)^\s*\d+ \w{3} .*wf_driver_v3g\.py run.*\n', PRE).group(0).replace(re.search(r'(?m)^\s*(\d+) \w{3} .*wf_driver_v3g\.py run', PRE).group(1), '4242') + 'unparsed_lines 0\n')
DS = '2026-11-23T06:17:00+0800  driver_start     '
WAITING = [WS, WE]
diag = lambda rows: PRE + ''.join(x + '\n' for x in rows)
pid = re.search(r'^\s*(\d+) \w{3} .*wf_driver_v3g\.py run', PRE, re.M).group(1)
CLAUSE = {1: '1 unparsed_lines 0', 2: '2 one start, one end rc=1 at (a)', 3: '3 then write_accept ok',
          4: '4 no WRITE start after that end', 5: '5 driver pid = exit poll', 'L': 'L '}
# case: (exit-poll events, stand-in mutation, the query, expected: ready / stop / refuse / step, the judge items that say STOP)
SECOND = {
    'N01_five_hold':         (WAITING, None, {'stdout': diag(FIVE)}, 'ready', []),
    'N02_lock_taken_since':  (WAITING, None, {'stdout': diag([R_START, R_END, R_0020, R_ACC, R_LOCK, R_EXPECT])}, 'ready', []),
    'N03_clause1':           (WAITING, None, {'stdout': diag(FIVE).replace('unparsed_lines 0\n', 'unparsed_lines 1\n')}, 'stop', [1]),
    'N04_clause2_time':      (WAITING, None, {'stdout': diag([R_START, R_END.replace('06:16:00', '06:16:01'), R_ACC])}, 'stop', [2]),
    'N05_clause2_rc':        (WAITING, None, {'stdout': diag([R_START, R_END.replace('rc=1', 'rc=2'), R_ACC])}, 'stop', [2]),
    'N06_clause2_two':       (WAITING, None, {'stdout': diag([R_START] + FIVE)}, 'stop', [2]),
    'N07_clause3_false':     (WAITING, None, {'stdout': diag([R_START, R_END, R_ACC.replace('ok=True', 'ok=False')])}, 'stop', [3]),
    'N08_clause3_attempt':   (WAITING, None, {'stdout': diag([R_START, R_END, R_ACC.replace('attempt=1', 'attempt=10')])}, 'stop', [3]),
    'N09_clause3_absent':    (WAITING, None, {'stdout': diag([R_START, R_END])}, 'stop', [3]),
    'N10_clause4':           (WAITING, None, {'stdout': diag([R_END, R_ACC, R_AGAIN])}, 'stop', [4]),
    'N11_clause5':           (WAITING, None, {'stdout': diag(FIVE).replace('\n%s ' % pid, '\n%d ' % (int(pid) + 1))}, 'stop', [5]),
    'N12_rc_255':            (WAITING, None, {'stdout': diag(FIVE), 'rc': 255}, 'stop', ['L', 1, 2, 3, 4, 5]),
    'N13_other_request':     (WAITING, None, {'stdout': diag(FIVE), 'script': 'code/watch_v8/f243_receipt_0020_v1.sh'}, 'stop', ['L']),
    'N14_output_not_entry':  (WAITING, None, {'stdout': diag(FIVE), 'extra': 'one more line'}, 'stop', ['L']),
    'N15_first_a_and_b': # gate: G4 P, (a), (c) OK and (b) alone STOP
            (WAITING + [KILL], None, {'stdout': diag(FIVE)}, 'refuse', []),
    'N16_first_a_only': # gate: G4 P, (a), (c) OK and (b) alone STOP
             (GOOD, 'relay', {'stdout': diag(FIVE)}, 'refuse', []),
    'N17_first_a_relay': # gate: G4 P, (a), (c) OK and (b) alone STOP
            (WAITING, 'relay', {'stdout': diag(FIVE)}, 'refuse', []),
    'N18_first_c': # gate: G4 P, (a), (c) OK and (b) alone STOP
                  (WAITING, 'no_driver', {'stdout': diag(FIVE)}, 'refuse', []),
    'N19_first_p': # gate: G3 the first attempt left its record
                  (WAITING, 'entry', {'stdout': diag(FIVE)}, 'refuse', []),
    'N20_first_was_ready': # gate: G4 P, (a), (c) OK and (b) alone STOP
          (GOOD, None, {'stdout': diag(FIVE)}, 'refuse', []),
    'N21_no_first': # gate: G3 the first attempt left its record
                 (WAITING, 'no_first', {'stdout': diag(FIVE)}, 'refuse', []),
    'N22_driver_start': # gate: G5 no driver_start, no 0019 row after it
             (WAITING + [DS], None, {'stdout': diag(FIVE)}, 'refuse', []),
    'N23_row_0019_after': # gate: G5 no driver_start, no 0019 row after it
           ([WS, WE, WS2], None, {'stdout': diag(FIVE)}, 'refuse', []),
    'N24_product_exists': # gate: G2 none of the three products
           (WAITING, 'exists:' + DIFF, {'stdout': diag(FIVE)}, 'refuse', []),
    'N25_not_enabled':       (WAITING, 'disabled', {'stdout': diag(FIVE)}, 'step', []),
    'N32_enabled_late':      (WAITING, 'late', {'stdout': diag(FIVE)}, 'refuse', []),
    'N33_other_host':        (WAITING, None, {'stdout': diag(FIVE), 'host': '10.4.42.241'}, 'stop', ['L', 1, 2, 3, 4, 5]),
    'N34_two_drivers':       (WAITING, None, {'stdout': OTHER_PID + ''.join(x + '\n' for x in FIVE)}, 'stop', [5]),
    'N35_row_before_accept': (WAITING, None, {'stdout': diag([R_START, R_END, R_LOCK, R_ACC])}, 'stop', [3]),
    'N36_newer_poll':        (WAITING, 'newer_after', {'stdout': diag(FIVE)}, 'p_stop', []),
    'N37_rehearsal_fails':   (WAITING, 'watch', {'stdout': diag(FIVE)}, 'r_stop', []),
}
REFUSED_BY = {'N15': 'G4 P, (a), (c) OK and (b) alone STOP', 'N16': 'G4 P, (a), (c) OK and (b) alone STOP', 'N17': 'G4 P, (a), (c) OK and (b) alone STOP', 'N18': 'G4 P, (a), (c) OK and (b) alone STOP', 'N19': 'G3 the first attempt left its record', 'N20': 'G4 P, (a), (c) OK and (b) alone STOP', 'N21': 'G3 the first attempt left its record', 'N22': 'G5 no driver_start, no 0019 row after it', 'N23': 'G5 no driver_start, no 0019 row after it',
              'N24': 'G2 none of the three products', 'N32': 'G6 enabled before line (a)'}


def first_files(b):
    top = b + '/records/watch_v8/event_' + S
    found = [b + '/records/watch_v8/release_attempt_0019.txt', top + '.txt']
    for d, _, names in os.walk(top):
        found += [os.path.join(d, n) for n in names]
    return {p: sha(read(p)) for p in found if os.path.isfile(p)}


second_roots = {}
for name, (events, mutation, query, want, wrong) in SECOND.items():
    short = name.split('_')[0]
    t5, b, err, wout = standin(short, events, mutation)
    second_roots[short] = (t5, b, err, wout)
    steps = b + '/code/watch_v8/steps_v8_v3b.sh'
    if mutation not in ('no_first', 'disabled'):
        release(short, b, t5, wout, mutation)
    if mutation == 'newer_after':
        new(b + '/raw/watch_v3g_v7/state_20261123T070000.source', read(POLL + '.source'))
    before = first_files(b)
    new(b + '/substitute_query.json', json.dumps(dict({'rc': 0}, **query)))
    r = go([BASH, steps, 'second', wout, S])
    new('%s/%s/second.txt' % (OUT, short), r.stdout + r.stderr)
    out = '%s/records/watch_v8/event2_%s.txt' % (b, S)
    said = text(read(out)) if os.path.exists(out) else ''
    queried = os.path.exists(b + '/substitute_query.called')
    made = [os.path.exists('%s/%s' % (b, p)) for p in (ACK4, V8, DIFF)]
    lst = '%s/records/watch_v8/event2_%s/release.sha256' % (b, S)
    why = []
    if r.returncode != {'ready': 0, 'stop': 1, 'refuse': 1, 'step': 8, 'p_stop': 1, 'r_stop': 1}[want]:
        why.append('exit %s' % r.returncode)
    if (want == 'ready') != said.endswith('RELEASE READY_TO_START\n'):
        why.append('READY on the wrong side')
    if queried != (want in ('ready', 'stop', 'p_stop', 'r_stop')):
        why.append('queried on the wrong side')
    if first_files(b) != before:
        why.append('a file of the first attempt changed')
    if want == 'ready':
        if not all(made) or not os.path.exists(lst) or 'REHEARSAL PASS cases=6 bad=0\n' not in said:
            why.append('products or rehearsal')
        else:
            if read('%s/%s' % (b, ACK4)) != read(b + '/records/s14/watch_ack_v3.txt') + WE.encode() + b'\r\n':
                why.append('ack v4 bytes')
            v7, v8 = [read('%s/%s' % (b, p)).decode().split('\n') for p in ('remote/watch_v3g_v7.sh', V8)]
            wanted = [x.replace('ACK=$B/records/s14/watch_ack_v3.txt', 'ACK=$B/' + ACK4) for x in v7]
            if len(v8) != len(v7) + 2 or v8[:1] + v8[3:] != wanted:
                why.append('v8 differs elsewhere')
    elif os.path.exists(lst) or (any(made) if want in ('stop', 'p_stop') else False):
        why.append('a product was created')
    if want in ('refuse', 'step'):
        if os.path.exists(out) or os.path.exists(b + '/records/watch_v8/release_attempt_0019_second.txt'):
            why.append('an attempt was made')
        allowed = 3 if short == 'N20' else 1 if short == 'N24' else 0
        if sum(made) != allowed:
            why.append('products changed')
    if want == 'refuse':
        gate = text(read('%s/records/watch_v8/second_gate_%s.txt' % (b, S))).split('\n')
        if not any(x.startswith('%-52s STOP' % REFUSED_BY[short]) for x in gate) or any(x.startswith('not readable') for x in gate):
            why.append('not refused by %s' % REFUSED_BY[short])
    if want == 'p_stop' and 'RELEASE STOP P the EVENT poll is the newest poll of v7\n' not in said:
        why.append('not stopped by P newest')
    if want == 'r_stop' and not (all(made) and 'REHEARSAL FAIL' in said and 'RELEASE STOP R rehearsal\n' in said):
        why.append('not stopped by the rehearsal')
    if want == 'stop':
        stops = [x for x in said.split('\n') if re.search(r'\sSTOP(\s|$)', x) and not x.startswith('RELEASE STOP')]
        if len(stops) != 1 or not stops[0].startswith('b the five clauses hold'):
            why.append('not stopped by the five clauses alone')
        judged = text(read('%s/records/watch_v8/event2_%s/children/judge_five.stdout' % (b, S))).split('\n')
        for key, label in CLAUSE.items():
            items = [x for x in judged if x.startswith(label)]
            stopped = any(' STOP observed=' in x for x in items)
            if not items or stopped != (key in wrong):
                why.append('judge item %s' % key)
    record(name, why, 'exit=%s query=%s' % (r.returncode, queried))

for name, short in (('N26_again_after_ready', 'N01'), ('N27_again_after_stop', 'N03')):
    t5, b, err, wout = second_roots[short]
    out = '%s/records/watch_v8/event2_%s.txt' % (b, S)
    saved = read(out)
    r = go([BASH, b + '/code/watch_v8/steps_v8_v3b.sh', 'second', wout, S])
    d = go([sys.executable, '-B', b + '/code/watch_v8/release_v8_v4b.py', b, t5, BASH, wout,
            b + '/records/watch_v8/pins_v3.sha256', b + '/records/watch_v8/event2_' + S])
    record(name, [] if r.returncode == 8 and read(out) == saved and d.returncode == 1
           and b'RELEASE STOP P no earlier release attempt' in d.stdout else ['not refused'])

t5, b, err, wout = second_roots['N21']
d = go([sys.executable, '-B', b + '/code/watch_v8/release_v8_v4b.py', b, t5, BASH, wout,
        b + '/records/watch_v8/pins_v3.sha256', b + '/records/watch_v8/event2_' + S])
record('N28_release_alone_no_first', [] if d.returncode == 1 and b'RELEASE STOP P the first attempt stopped on (b) alone' in d.stdout
       and not any(os.path.exists('%s/%s' % (b, p)) for p in (ACK4, V8, DIFF)) else ['not refused'])

# before the query: a pins list that differs (the gate alone, as steps calls it)
t5, b, err, wout = second_roots['N09']
good_pins = text(read(b + '/records/watch_v8/pins_v3.sha256'))
for name, rel, label in (('N38_diag_differs', 'code/watch_v8/d243_write_to_expect_v2.sh', "G1 the second attempt's files are pinned"),
                         ('N39_pinned_differs', 'code/watch_flags_v2.py', 'G1 pinned files'),
                         ('N40_first_other_pins', None, 'G1 the first attempt used these pins')):
    rows = [x for x in good_pins.split('\n') if x]
    rows = ['%s *%s' % ('0' * 64, rel) if rel and x.endswith(' *' + rel) else x for x in rows]
    rows = rows if rel else rows[::-1]
    other = new('%s/%s/other.sha256' % (OUT, name.split('_')[0]), ''.join(x + '\n' for x in rows))
    g = go([sys.executable, '-B', b + '/code/watch_v8/second_gate_v2.py', b, S, other])
    said = text(g.stdout).split('\n')
    record(name, [] if g.returncode == 1 and any(x.startswith('%-52s STOP' % label) for x in said) else ['not by its own item'])
t5, b, err, wout = second_roots['N22']
d = go([sys.executable, '-B', b + '/code/watch_v8/release_v8_v4b.py', b, t5, BASH, wout,
        b + '/records/watch_v8/pins_v3.sha256', b + '/records/watch_v8/event2_' + S])
record('N41_release_alone_driver_start', [] if d.returncode == 1 and b'RELEASE STOP P the first attempt stopped on (b) alone' in d.stdout
       and not any(os.path.exists('%s/%s' % (b, p)) for p in (ACK4, V8, DIFF)) else ['not refused'])

# the second attempt's real output through steps, start script, gate and post-start, with a stub for v8
done = second_roots['N01'][1]
REC2, LIST2 = 'records/watch_v8/event2_%s.txt' % S, 'records/watch_v8/event2_%s/release.sha256' % S
if not os.path.exists('%s/%s' % (done, LIST2)):
    record('N29_start_second', ['no second release'])
else:
    t5, b, err, wout = standin('N29', WAITING, None)
    stub = b'#!/usr/bin/env bash\necho STUB_STARTED\nexit 3\n'
    was = sha(read('%s/%s' % (done, V8))).encode()
    files = {V8: stub, ACK4: read('%s/%s' % (done, ACK4)), DIFF: read('%s/%s' % (done, DIFF)),
             LIST2: read('%s/%s' % (done, LIST2)).replace(was, sha(stub).encode()),
             REC2: read('%s/%s' % (done, REC2)).replace(was, sha(stub).encode()).replace(
                 b'PINS ' + sha(read(done + '/records/watch_v8/pins_v3.sha256')).encode(),
                 b'PINS ' + sha(read(b + '/records/watch_v8/pins_v3.sha256')).encode())}
    for p, data in files.items():
        new('%s/%s' % (b, p), data)
    steps = b + '/code/watch_v8/steps_v8_v3b.sh'
    r = go([BASH, steps, 'start', 'second:' + S])
    said = text(r.stdout + r.stderr)
    live = new('%s/N29/v8.output' % OUT, said)
    record('N29_start_second', [] if r.returncode == 0 and 'START_GATE OK' in said and 'STUB_STARTED' in said
           and said.endswith('exit 3\n') else ['not started from the second record'])
    p, _ = put_poll(b, t5 + '/cl131_post_seed2_tools/phase_b', AFTER, 9002, err)
    new(p + '.cases', read(POLL + '.cases'))
    new(p + '.cases_new', '')
    go([BASH, steps, 'poststart', 'second:' + S, S, live])
    checked = '%s/records/watch_v8/poststart_%s_check.txt' % (b, AFTER)
    rows = text(read(checked)).split('\n') if os.path.exists(checked) else []
    ok = ['C2 watch_v3g_v8.sh', 'C3 release READY', 'C3 rehearsal', 'C5 first poll was judged']
    record('N30_poststart_second', [] if all(any(x.startswith(k) and re.search(r' OK( |$)', x) for x in rows) for k in ok)
           else ['the second record was not read'])

# the real pre-run: 0019's WRITE has not ended, so the five cannot all hold
hypothetical = END_T + ' 0019 shell_end WRITE   1 '
r = go([sys.executable, '-B', B + '/code/watch_v8/judge_five_v1.py', PRERUN, T5 + '/cl131_post_seed2_tools/phase_b',
        PREPOLL + '.txt', hypothetical])
new('%s/N31/judge.txt' % OUT, r.stdout + r.stderr)
judged = text(r.stdout).split('\n')
items = {key: [x for x in judged if x.startswith(label)] for key, label in CLAUSE.items()}
got = {key: any(' STOP observed=' in x for x in v) if v else None for key, v in items.items()}
record('N31_real_prerun', [] if r.returncode == 1 and got == {1: False, 2: True, 3: True, 4: True, 5: False, 'L': False}
       else ['not as expected'], 'exit=%s' % r.returncode)

print('PREP_TEST %s cases=%d bad=%d' % ('PASS' if all(results) else 'FAIL', len(results), results.count(False)))
sys.exit(0 if all(results) else 1)
