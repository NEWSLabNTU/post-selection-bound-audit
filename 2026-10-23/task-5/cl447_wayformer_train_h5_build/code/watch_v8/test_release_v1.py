#!/usr/bin/env python3
"""CL447 watch v8 preparation: the release and start scripts on substitute data (note 02 A2: local, isolated).

This is not the rehearsal of ruling bb23d777 section 2, which runs once on the stored exit poll.  It shows beforehand that
those scripts run through and refuse.  Every case is a stand-in task directory with copies of the bound files; only the
B= and T5= lines of the copied v7 differ.  The state is one real poll of 243 with substitute 0019 lines added.
No watch with a real wrapper call is ever run: the release replays stored bytes, the start cases use a stub watch.

argv: <cl447 dir> <task-5 dir> <bash.exe> <release script> <start script> <pins> <stored poll prefix> <new out dir>
exit 0 every case as expected, 1 otherwise
"""
import hashlib
import json
import os
import re
import subprocess
import sys

sys.dont_write_bytecode = True
B, T5, BASH, RELEASE, START, PINS, POLL, OUT = (a.replace('\\', '/') for a in sys.argv[1:9])
WS = '2026-11-23T04:06:00+0800 0019 shell_start WRITE    '
WE = '2026-11-23T06:16:00+0800 0019 shell_end WRITE   1 '
ES = '2026-11-23T06:16:00+0800 0019 shell_start EXPECT    '
WAIT = '2026-11-23T06:20:00+0800 0020 shell_start EXPECT    '
KILL = '2026-11-23T06:17:00+0800 0020 external_kill WRITE    '
W20 = '2026-11-23T06:18:00+0800 0020 shell_end WRITE   1 '
WE2 = '2026-11-23T06:16:00+0800 0019 shell_end WRITE   2 '
WE9 = '2026-11-23T06:16:00+0800 0019 shell_end WRITE   -9 '
CHUNK = 'chunk 9 attempt 1 FAILED rc=255 0 0 src=x dst=y\n'
# case: (added event lines, mutation, exit code, text in the output, products expected)
EXPECT = {
    'T01_all_hold':            ([WS, WE, ES], None, 0, 'RELEASE READY_TO_START', True),
    'T02_no_expect_lock_wait': ([WS, WE], None, 1, 'b 0019 shell_start EXPECT after that line', False),
    'T03_expect_only_before':  ([WS, ES, WE], None, 1, 'b 0019 shell_start EXPECT after that line', False),
    'T04_other_batch_expect':  ([WS, WE, WAIT], None, 1, 'b 0019 shell_start EXPECT after that line', False),
    'T05_second_alert':        ([WS, WE, ES, KILL], None, 1, 'a the only one', False),
    'T06_other_batch_write':   ([WS, WE, ES, W20], None, 1, 'a the only one', False),
    'T07_only_other_batch':    ([W20], None, 1, 'a the only one', False),
    'T08_write_rc_2':          ([WS, WE2, ES], None, 1, 'a the only one', False),
    'T09_write_killed':        ([WS, WE9, ES], None, 1, 'a the only one', False),
    'T10_driver_absent':       ([WS, WE, ES], 'no_driver', 1, 'c driver v3g under v5g is present', False),
    'T11_relay_failed_chunk':  ([WS, WE, ES], 'relay', 1, 'a no unreported relay case', False),
    'T12_watch_exit_2':        ([WS, WE, ES], 'exit2', 1, 'P the watch ended with exit 3', False),
    'T13_not_newest_poll':     ([WS, WE, ES], 'newer', 1, 'P the EVENT poll is the newest', False),
    'T14_text_one_byte':       ([WS, WE, ES], 'txt', 1, "P judged text = the entry", False),
    'T15_entry_one_byte':      ([WS, WE, ES], 'entry', 1, 'P entry: stdout and stderr SHA', False),
    'T16_pin_differs':         ([WS, WE, ES], 'pin', 1, 'P bound files', False),
    'T17_printed_differs':     ([WS, WE, ES], 'printed', 1, 'a unacknowledged = saved = printed', False),
    'T18_v8_exists':           ([WS, WE, ES], 'exists', 1, 'M neither new file exists', None),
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


def record(name, why, info=''):
    results.append(not why)
    print('%-30s %s %s %s' % (name, 'OK' if not why else 'BAD', info, '; '.join(why)))


def python(args):
    return subprocess.run([sys.executable, '-B'] + args, stdin=subprocess.DEVNULL, capture_output=True, timeout=600)


m = re.match(r'STATE_SOURCE ssh#(\d+) ', read(POLL + '.source').decode())
REAL = '%s/cl131_post_seed2_tools/phase_b/ssh_log/%04d_10.4.42.243' % (T5, int(m.group(1)))
REAL_OUT, REAL_ERR = read(REAL + '/stdout.txt'), read(REAL + '/stderr.txt')
pin = re.match(r'log_sha256 ([0-9a-f]{64}) bytes (\d+)', read(POLL + '.relay').decode('utf-8', 'replace'))
LOG = read(T5 + '/cl471_wayformer_training/raw/pipeline_local.log')[:int(pin.group(2))]
if sha(LOG) != pin.group(1):
    sys.exit('the relay log prefix is not the one that poll judged')
BOUND = [x.split(None, 1)[1].lstrip('*') for x in read(PINS).decode().replace('\r', '').split('\n') if x]
os.makedirs(OUT)


def standin(name, events, mutation):
    t5 = '%s/%s/task' % (OUT, name)
    b = t5 + '/cl447_wayformer_train_h5_build'
    phb = t5 + '/cl131_post_seed2_tools/phase_b'
    pins = []
    for rel in BOUND:
        data = read('%s/%s' % (B, rel))
        if rel == 'remote/watch_v3g_v7.sh':
            s = data.decode('utf-8')
            for old, value in (('\nB=%s\n' % B, '\nB=%s\n' % b), ('\nT5=%s\n' % T5, '\nT5=%s\n' % t5)):
                if s.count(old) != 1:
                    sys.exit('v7 root line')
                s = s.replace(old, value)
            data = s.encode('utf-8')
        new(os.path.normpath('%s/%s' % (b, rel)), data)
        h = sha(data)
        if mutation == 'pin' and rel == 'code/watch_flags_v2.py':
            h = '0' * 64
        pins.append('%s *%s\n' % (h, rel))
    pins = new('%s/%s/pins.sha256' % (OUT, name), ''.join(pins))
    new(b + '/records/watch_v6/relay_reported.txt', read(B + '/records/watch_v6/relay_reported.txt'))
    new(t5 + '/cl471_wayformer_training/raw/pipeline_local.log', LOG + (CHUNK.encode() if mutation == 'relay' else b''))
    err = REAL_ERR.replace(b'=== progress\n', ''.join(x + '\n' for x in events).encode() + b'=== progress\n')
    if mutation == 'no_driver':
        err = b''.join(x for x in err.splitlines(True) if b'wf_driver_v3g' not in x)
        err = err.replace(b'=== control\n', b'=== control\nNOTE wf_driver_v3g named outside the process list\n')
    entry = phb + '/ssh_log/9001_10.4.42.243'
    new(entry + '/stdout.txt', REAL_OUT)
    new(entry + '/stderr.txt', err[:-1] + b'x' if mutation == 'entry' else err)
    new(entry + '/meta.json', json.dumps({'n': 9001, 'host': '10.4.42.243', 'rc': 0, 'stdout_sha256': sha(REAL_OUT),
                                          'stderr_sha256': sha(err)}))
    poll = b + '/raw/watch_v3g_v7/state_20261123T063000'
    before = b + '/raw/watch_v3g_v7/state_20261123T060000'
    for ext in ('.source', '.cases', '.cases_new'):
        new(before + ext, read(POLL + ext))
    new(poll + '.txt', err[:-1] + b'x' if mutation == 'txt' else err)
    new(poll + '.b64', read(POLL + '.b64'))
    new(poll + '.source', 'STATE_SOURCE ssh#9001 host=10.4.42.243 rc=0 bytes=%d passed_on=0 sha256=%s\n' % (len(err), sha(err)))
    flags = python([b + '/code/watch_flags_v2.py', poll + '.txt']).stdout
    new(poll + '.flags', flags)
    known = read(b + '/records/s14/watch_ack_v3.txt').decode().replace('\r', '').split('\n')
    fresh = [x for x in flags.decode().replace('\r', '').split('\n') if x and x not in known]
    new(poll + '.new', ''.join(x + '\n' for x in fresh))
    if mutation == 'newer':
        new(b + '/raw/watch_v3g_v7/state_20261123T070000.source', read(POLL + '.source'))
    printed = fresh[:-1] if mutation == 'printed' else fresh
    wout = new('%s/%s/watch.output' % (OUT, name),
               'EVENT %s\n%sexit %s\n' % (poll, ''.join(x + '\n' for x in printed), 2 if mutation == 'exit2' else 3))
    if mutation == 'exists':
        new(b + '/remote/watch_v3g_v8.sh', 'already here\n')
    return b, t5, wout, pins, '%s/%s/run' % (OUT, name)


for name, (events, mutation, want, shown, products) in EXPECT.items():
    b, t5, wout, pins, run = standin(name, events, mutation)
    r = python([RELEASE, b, t5, BASH, wout, pins, run])
    said = (r.stdout + r.stderr).decode('utf-8', 'replace').replace('\r', '')
    rel = new('%s/%s/release.txt' % (OUT, name), said)
    why = []
    if r.returncode != want:
        why.append('exit %s, expected %s' % (r.returncode, want))
    shown_lines = [x for x in said.split('\n') if shown in x]
    if not shown_lines or (want and not any(' STOP' in x for x in shown_lines)):
        why.append('no "%s"' % shown)
    if (want != 0) == ('RELEASE READY_TO_START' in said):
        why.append('READY on the wrong side')
    made = [os.path.exists('%s/%s' % (b, p)) for p in ('remote/watch_v3g_v8.sh', 'records/watch_0019/watch_ack_v4.txt')]
    if products is True:
        if not all(made):
            why.append('products absent')
        elif read(b + '/records/watch_0019/watch_ack_v4.txt') != read(B + '/records/s14/watch_ack_v3.txt') + WE.encode() + b'\r\n':
            why.append('ack v4 bytes')
        if 'REHEARSAL PASS cases=6 bad=0' not in said:
            why.append('rehearsal')
    elif products is False and any(made):
        why.append('a product was created')
    elif products is None and (made[1] or read(b + '/remote/watch_v3g_v8.sh') != b'already here\n'):
        why.append('an existing file was touched, or the ack was created')
    record(name, why, 'exit=%s' % r.returncode)

# start script: never run with a watch that could reach SSH
good = OUT + '/T01_all_hold'
good_list = read(good + '/run/release.sha256').decode() if os.path.exists(good + '/run/release.sha256') else ''
STUB = '#!/usr/bin/env bash\necho STUB_STARTED\n'
START_EXPECT = {'S1_no_record': 8, 'S2_not_ready': 8, 'S3_bytes_differ': 8, 'S4_list_not_printed': 8, 'S5_ready': 0}
for name, want in START_EXPECT.items():
    b = '%s/%s/cl447' % (OUT, name)
    ack = 'line\n'
    new(b + '/records/watch_0019/watch_ack_v4.txt', ack + ('x' if name == 'S3_bytes_differ' else ''))
    new(b + '/remote/watch_v3g_v8.sh', STUB)
    lst = '%s *records/watch_0019/watch_ack_v4.txt\n%s *remote/watch_v3g_v8.sh\n' % (sha(ack.encode()), sha(STUB.encode()))
    rel_path, list_path = '%s/%s/release.txt' % (OUT, name), '%s/%s/release.sha256' % (OUT, name)
    if name != 'S1_no_record':
        printed = lst.replace(sha(ack.encode()), '1' * 64) if name == 'S4_list_not_printed' else lst
        new(rel_path, printed + ('RELEASE STOP R rehearsal\n' if name == 'S2_not_ready' else 'RELEASE READY_TO_START\n'))
        new(list_path, lst)
    r = subprocess.run([BASH, START, b, rel_path, list_path], stdin=subprocess.DEVNULL, capture_output=True, timeout=60)
    said = (r.stdout + r.stderr).decode('utf-8', 'replace')
    new('%s/%s/start.txt' % (OUT, name), said)
    why = []
    if r.returncode != want:
        why.append('exit %s, expected %s' % (r.returncode, want))
    if ('STUB_STARTED' in said) != (want == 0):
        why.append('started on the wrong side')
    record(name, why, 'exit=%s' % r.returncode)

print('PREP_TEST %s cases=%d bad=%d' % ('PASS' if all(results) else 'FAIL', len(results), results.count(False)))
sys.exit(0 if all(results) else 1)
