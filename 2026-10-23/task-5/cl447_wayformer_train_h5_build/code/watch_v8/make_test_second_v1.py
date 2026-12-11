#!/usr/bin/env python3
"""CL447 watch v8: test_second_v1.py (ruling CL545, "tests, expectations written now"), derived from test_release_v3.py.

The 58 carried cases keep their expectations and run on the v3 package through steps_v8_v3.sh and pins_v3.
The 15 cases that test_release_v4.py adds are NOT here: that test has its own one run under ruling CL544 section 2.
The new N cases are the list of ruling CL545; their expectations are in the text below.
No SSH can be reached: in every stand-in the steps script's wrapper call is a substitute that runs a copy of the original
ssh_log.py with its process replaced by stored bytes.
argv: <test_release_v3.py> <test out>
"""
import sys

sys.dont_write_bytecode = True
s = open(sys.argv[1], encoding='utf-8').read()


def put(old, new, times=1):
    global s
    if s.count(old) != times:
        sys.exit('%d, expected %d: %s' % (s.count(old), times, old[:70]))
    s = s.replace(old, new)


put('v3, from v2 by code/watch_v8/make_test_v3.py',
    'test_second_v1, from test_release_v3.py by make_test_second_v1.py (ruling CL545): the same 58 cases on pins_v3, and\n'
    'the N cases of the second attempt.  argv gets two more: <saved pre-run of diagnostic v2> <its poll prefix>.\n\n'
    'v3, from v2 by code/watch_v8/make_test_v3.py')
put('code/watch_v8/steps_v8_v1.sh', 'code/watch_v8/steps_v8_v3.sh', 5)
put('code/watch_v8/release_v8_v2.py', 'code/watch_v8/release_v8_v3.py')
put('records/watch_v8/pins.sha256', 'records/watch_v8/pins_v3.sha256', 6)
put('B, T5, BASH, PINS, POLL, OUT = (a.replace(\'\\\\\', \'/\') for a in sys.argv[1:7])',
    'B, T5, BASH, PINS, POLL, OUT, PRERUN, PREPOLL = (a.replace(\'\\\\\', \'/\') for a in sys.argv[1:9])')
put("""            if mutation == 'watch' and rel.endswith('v7.sh'):""",
    """            if rel.endswith('steps_v8_v3.sh'):
                call = '  python -B "$T5/cl131_post_seed2_tools/phase_b/ssh_log.py" '
                if s.count(call) != 1:
                    sys.exit(4)
                s = s.replace(call, '  python -B "$B/substitute_query.py" ')
                if 'ssh_log.py"' in ''.join(x for x in s.split('\\n') if not x.startswith('#')):
                    sys.exit(4)
            if mutation == 'watch' and rel.endswith('v7.sh'):""")
put("""    new(b + '/records/watch_v8/pins_v3.sha256', ''.join(pins))
""", """    new(b + '/records/watch_v8/pins_v3.sha256', ''.join(pins))
    if mutation != 'disabled':
        new(b + '/records/watch_v8/pins_v3.enabled', 'ENABLED %s\\n' % sha(''.join(pins).encode()))
    new(b + '/substitute_query.py', SUBSTITUTE_QUERY)
""")
put("""def standin(short""", '''SUBSTITUTE_QUERY = """# the original wrapper, its ssh process replaced by stored bytes: nothing is connected
import importlib.util, json, os, subprocess, sys, types
B = os.path.dirname(os.path.abspath(__file__))
Q = json.load(open(os.path.join(B, 'substitute_query.json')))
open(os.path.join(B, 'substitute_query.called'), 'x').close()
spec = importlib.util.spec_from_file_location('w', os.path.join(B, '..', 'cl131_post_seed2_tools', 'phase_b', 'ssh_log.py'))
W = importlib.util.module_from_spec(spec)
spec.loader.exec_module(W)
done = types.SimpleNamespace(returncode=Q['rc'], stdout=Q['stdout'].encode('utf-8'), stderr=b'')
W.subprocess = types.SimpleNamespace(run=lambda *a, **k: done, DEVNULL=subprocess.DEVNULL, TimeoutExpired=subprocess.TimeoutExpired)
if Q.get('script'):
    sys.argv[sys.argv.index('--script') + 1] = os.path.join(B, Q['script'])
code = W.main()
if Q.get('extra'):
    print(Q['extra'])
sys.exit(code)
"""


def standin(short''')

put("""print('PREP_TEST %s cases""", r'''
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
DS = '2026-11-23T06:17:00+0800  driver_start     '
WAITING = [WS, WE]
diag = lambda rows: PRE + ''.join(x + '\n' for x in rows)
pid = re.search(r'^\s*(\d+) \w{3} .*wf_driver_v3g\.py run', PRE, re.M).group(1)
CLAUSE = {1: '1 unparsed_lines 0', 2: '2 one start, one end rc=1 at (a)', 3: '3 then write_accept ok',
          4: '4 no WRITE start after that end', 5: '5 driver pid = exit poll', 'L': 'L '}
# case: (exit-poll events, stand-in mutation, the query, expected: ready / stop / refuse / step, the judge items that say STOP)
SECOND = {
    'N01_five_hold':         (WAITING, None, {'stdout': diag(FIVE)}, 'ready', []),
    'N02_lock_taken_since':  (WAITING, None, {'stdout': diag(FIVE + [R_LOCK])}, 'ready', []),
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
    'N15_first_a_and_b':     (WAITING + [KILL], None, {'stdout': diag(FIVE)}, 'refuse', []),
    'N16_first_a_only':      (GOOD + [KILL], None, {'stdout': diag(FIVE)}, 'refuse', []),
    'N17_first_a_relay':     (WAITING, 'relay', {'stdout': diag(FIVE)}, 'refuse', []),
    'N18_first_c':           (WAITING, 'no_driver', {'stdout': diag(FIVE)}, 'refuse', []),
    'N19_first_p':           (WAITING, 'entry', {'stdout': diag(FIVE)}, 'refuse', []),
    'N20_first_was_ready':   (GOOD, None, {'stdout': diag(FIVE)}, 'refuse', []),
    'N21_no_first':          (WAITING, 'no_first', {'stdout': diag(FIVE)}, 'refuse', []),
    'N22_driver_start':      (WAITING + [DS], None, {'stdout': diag(FIVE)}, 'refuse', []),
    'N23_row_0019_after':    ([WS, WE, WS2], None, {'stdout': diag(FIVE)}, 'refuse', []),
    'N24_product_exists':    (WAITING, 'exists:' + DIFF, {'stdout': diag(FIVE)}, 'refuse', []),
    'N25_not_enabled':       (WAITING, 'disabled', {'stdout': diag(FIVE)}, 'step', []),
}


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
    steps = b + '/code/watch_v8/steps_v8_v3.sh'
    if mutation not in ('no_first', 'disabled'):
        release(short, b, t5, wout, mutation)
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
    if r.returncode != {'ready': 0, 'stop': 1, 'refuse': 1, 'step': 8}[want]:
        why.append('exit %s' % r.returncode)
    if (want == 'ready') != said.endswith('RELEASE READY_TO_START\n'):
        why.append('READY on the wrong side')
    if queried != (want in ('ready', 'stop')):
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
    elif os.path.exists(lst) or (any(made) if want == 'stop' else False):
        why.append('a product was created')
    if want in ('refuse', 'step'):
        if os.path.exists(out) or os.path.exists(b + '/records/watch_v8/release_attempt_0019_second.txt'):
            why.append('an attempt was made')
        allowed = 3 if short == 'N20' else 1 if short == 'N24' else 0
        if sum(made) != allowed:
            why.append('products changed')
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
    r = go([BASH, b + '/code/watch_v8/steps_v8_v3.sh', 'second', wout, S])
    d = go([sys.executable, '-B', b + '/code/watch_v8/release_v8_v4.py', b, t5, BASH, wout,
            b + '/records/watch_v8/pins_v3.sha256', b + '/records/watch_v8/event2_' + S])
    record(name, [] if r.returncode == 8 and read(out) == saved and d.returncode == 1
           and b'RELEASE STOP P no earlier release attempt' in d.stdout else ['not refused'])

t5, b, err, wout = second_roots['N21']
d = go([sys.executable, '-B', b + '/code/watch_v8/release_v8_v4.py', b, t5, BASH, wout,
        b + '/records/watch_v8/pins_v3.sha256', b + '/records/watch_v8/event2_' + S])
record('N28_release_alone_no_first', [] if d.returncode == 1 and b'RELEASE STOP P the first attempt stopped on (b) alone' in d.stdout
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
    steps = b + '/code/watch_v8/steps_v8_v3.sh'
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
got = {key: any(' STOP observed=' in x for x in judged if x.startswith(label)) for key, label in CLAUSE.items()}
record('N31_real_prerun', [] if r.returncode == 1 and got == {1: False, 2: True, 3: True, 4: True, 5: False, 'L': False}
       else ['not as expected'], 'exit=%s' % r.returncode)

print('PREP_TEST %s cases''')
compile(s, sys.argv[2], 'exec')
with open(sys.argv[2], 'x', encoding='utf-8', newline='\n') as f:
    f.write(s)
print('WRITTEN', sys.argv[2])
