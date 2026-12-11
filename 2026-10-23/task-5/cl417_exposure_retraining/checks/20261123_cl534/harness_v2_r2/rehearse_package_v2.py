"""Step-4 rehearsal driver, harness v2 (CL534 section 2).  Each case runs in a fresh namespace through sandbox_case_v2.py.

Supersedes ../../20261122_cl526/rehearse_package.py.  The cases, their specifications and every expectation of v1 stay; each hold, refusal and
exception case now also carries its reason, written here before the run with the code line it comes from.  These reasons were written after
rehearsal_01's output had been seen.  Every case's specification, expectation and full observation is saved in its own file.

Where the cited lines are: watch = package/watch_241_v4.py, start = package/start_241_my_cl526.sh, install = package/install_watch4_241.sh,
job = job/job_formal_local.py, v3 = v3/watch_241_v3.py.  The last record, a static check that is not a case, checks that every cited line holds the quoted text, and that a quoted
STOP text occurs only on the cited line, so the printed text identifies the line.

usage: python3 -I -B rehearse_package_v2.py FIXTURE_DIR NEW_OBSERVATION_DIR     run
       python  -I -B rehearse_package_v2.py FIXTURE_DIR --table                 print the table of cases; nothing is run"""
import ast, hashlib, json, os, subprocess, sys

FX, OUT = sys.argv[1:]
TABLE = OUT == '--table'
HERE = os.path.dirname(os.path.abspath(__file__))
H = '/home/thsxw/cl417_exposure'
B2, B3, MY = 'cl417-my-smokeb2-s20261007-v1', 'cl417-my-smokeb3-s20261007-v1', 'cl417-my-s20261007-v1'
MX_ID = 'cl417-mx-s20261007-v2'
BUS = '00000000_04_00.0'
ALERT = 'ALERT_mx_not_successful'
with open(FX + '/TODAY.json') as f:
    TODAY = json.load(f)
DONE = {'kind': 'main', 'terminal': 'finished'}
FAILED = {'kind': 'finish', 'state': 'run_failed'}
# states the job can write, with the line that writes each (job_formal_local.py a85d4d20)
JOB_STATES = [(317, 'stopped_card'), (321, 'never_started'), (904, 'stopped_precheck'), (916, 'stopped_local_budget'), (963, 'run_wait_limit_passed'),
              (963, 'stopped_oom'), (963, 'run_failed'), (963, 'stopped_step'), (966, 'stopped_card'), (969, 'stopped_disturbed'), (1003, 'stopped_step')]
COMPLETED = ('finished', 'controlled_stopped')
if not TABLE:
    if not OUT.endswith('/records/rehearsal_02/observations') or os.path.realpath(FX) != os.path.realpath(HERE + '/fixtures'):
        sys.exit('STOP: the one run writes records/rehearsal_02/observations and reads the fixtures beside this driver')
    os.makedirs(OUT)

count = {'n': 0, 'failed': 0, 'reasons': 0}
seen_obs = {}
table = []
all_cites = []


def dumps(x):
    return json.dumps(x, sort_keys=True)


def record(name, bad, note='', kept=None):
    count['n'] += 1
    count['failed'] += bool(bad)
    if TABLE:
        return
    with open('%s/%03d.json' % (OUT, count['n']), 'x') as f:
        json.dump(dict(kept or {}, n=count['n'], name=name, verdict='FAIL' if bad else 'PASS', mismatches=[str(b) for b in bad]), f, indent=1, sort_keys=True)
    print('%s %03d %s%s' % ('FAIL' if bad else 'PASS', count['n'], name, ' | ' + note if note else ''), flush=True)
    for b in bad:
        print('       ! %s' % (str(b)[:2000],), flush=True)


def run(spec):
    inner = ('mount -t tmpfs tmpfs /home && mkdir -p /home/thsxw && mount -t tmpfs tmpfs /mnt && mkdir -p /mnt/evo/thsxw /mnt/harness && '
             'mount --bind "$0" /mnt/harness && mount -o remount,bind,ro /mnt/harness && '
             'mount -t tmpfs tmpfs /tmp && mount -t tmpfs tmpfs /var/tmp && mount -t tmpfs tmpfs /dev/shm && mount -t tmpfs tmpfs /run && '
             'mount -o remount,bind,ro / && cd / && '
             'exec unshare --user --map-user=1000 --map-group=1000 /usr/bin/python3 -I -B /mnt/harness/sandbox_case_v2.py /mnt/harness/fixtures "$1"')
    cmd = ['unshare', '-Urm', '--pid', '--fork', '--mount-proc', 'sh', '-c', inner, HERE, json.dumps(spec)]
    try:
        r = subprocess.run(cmd, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=420, start_new_session=True)
    except subprocess.TimeoutExpired as e:
        return {'case_error': 'the case passed 420 s', 'raw_stdout': (e.stdout or b'').decode('utf-8', 'replace'), 'raw_stderr': (e.stderr or b'').decode('utf-8', 'replace')}
    out, err = r.stdout.decode('utf-8', 'replace'), r.stderr.decode('utf-8', 'replace')
    lines = [x for x in out.splitlines() if x.startswith('OBS ')]
    if r.returncode != 0 or len(lines) != 1:
        return {'case_error': 'rc=%s %s' % (r.returncode, err[-500:]), 'raw_stdout': out, 'raw_stderr': err}
    return dict(json.loads(lines[0][4:]), sandbox_stderr=err, sandbox_stdout=[x for x in out.splitlines() if not x.startswith('OBS ')])


def compare(want, o):
    if 'case_error' in o:
        return [o['case_error']]
    return ['%s: expected %r, found %r' % (k, v, o.get(k)) for k, v in want.items() if k not in o or dumps(o[k]) != dumps(v)]


def filled(v, o):
    """The only value known at run time: the PID of the case's M_X stand-in."""
    if isinstance(v, str):
        return v.replace('{mx_pid}', str(o.get('mx_pid')))
    return [filled(x, o) for x in v] if isinstance(v, list) else v


def case(name, spec, want, reason=None, extra=None):
    needs = want.get('phase') == 'held' or want.get('rc') == 3 or want.get('end') in ('raised', 'still_waiting')
    cites, expect = reason or ((), {})
    all_cites.extend([name] + [list(c) for c in cites])
    clash = sorted(k for k in expect if k in want and dumps(expect[k]) != dumps(want[k]))
    table.append({'name': name, 'spec': spec, 'want': want, 'cites': [list(c) for c in cites], 'reason': expect, 'extra': extra is not None,
                  'needs_reason': needs})
    if TABLE:
        count['n'] += 1
        seen_obs[name] = {'case_error': 'table only'}
        return
    o = run(spec)
    bad = compare(want, o)
    if clash:
        bad.append('a reason contradicts the expectation: %r' % clash)
    if needs and not expect:
        bad.append('no reason written for a hold, refusal or exception case')
    if 'case_error' not in o:
        bad += ['reason ' + b for b in compare({k: filled(v, o) for k, v in expect.items()}, o)]
        if extra:
            try:
                bad += extra(o)
            except Exception as e:
                bad.append('the extra check failed: %r' % e)
    count['reasons'] += bool(expect)
    note = str(o.get('why') or ' '.join(o.get('stops') or '') or (o.get('raised') or {}).get('message') or '')
    record(name, bad, note.replace('\n', ' '), {'spec': spec, 'want': want, 'reason': expect, 'cites': [list(c) for c in cites], 'observation': o})
    seen_obs[name] = o


HOLD = {'end': 'returned', 'phase': 'held', 'saved_phase': 'held', 'calls': [], 'starts': [], 'signals': [], 'alerts': [ALERT], 'jobs': [], 'code': False, 'prestart': False}
LAUNCH = {'end': 'returned', 'phase': 'launched', 'saved_phase': 'launched', 'starts': [B2, MY], 'signals': [[90001, 15], [90002, 15]], 'alerts': [],
          'jobs': ['smoke/my_r2_b2/code/job_formal_local.py', 'my_r2/code/job_formal_local.py'], 'code': True, 'prestart': True}


def w(**kw):
    return dict({'type': 'watcher'}, **kw)


# ================================================================ the reasons
def held_by_gate(why, exit_line, record_line, alive, cites, **more):
    """A hold of the gate: the same reason in the state, the saved state, the alert and the log; the returns that decided."""
    e = {'why': why, 'saved_why': why, 'alert_why': why, 'logged_why': [why], 'watcher_stderr': '', 'exit': ['main', exit_line],
         'record_line': record_line, 'alive': alive, 'gate_error': None}
    e.update(more)
    return cites, e


NONSUCCESS = (('watch', 153, "return 'hold', 'M_X ended %r, not %r'"), ('watch', 337, 'hold_mx(why, rec)'), ('watch', 338, 'return'))


def ended(state, alive=(), **more):
    return held_by_gate("M_X ended %r, not 'completed_finished'" % state[:80], 338, 153, list(alive), NONSUCCESS, **more)


def unreadable(exc, *extra_cite, **more):
    return held_by_gate('terminal record unreadable or malformed: ' + exc, 338, 149, more.pop('alive', []),
                        (('watch', 149, "'terminal record unreadable or malformed: %s' % repr(exc)[:200]"), ('watch', 337, 'hold_mx(why, rec)')) + extra_cite, **more)


NO_STATE = held_by_gate('terminal record malformed: no state', 338, 151, [],
                        (('watch', 150, "not isinstance(rec.get('state'), str)"), ('watch', 151, "'terminal record malformed: no state'")))
NO_RESULT = held_by_gate('terminal record malformed: completed_finished without result.terminal_state finished', 338, 156, [],
                         (('watch', 155, "result.get('terminal_state') != 'finished'"), ('watch', 156, 'without result.terminal_state finished')))
NOT_REGULAR = held_by_gate('terminal record is not a regular file', 338, 144, [],
                           (('watch', 143, 'stat.S_ISREG'), ('watch', 144, "'terminal record is not a regular file'")))
ALIVE_CITE = {164: ('watch', 164, 'return False'), 167: ('watch', 167, 'return False'), 168: ('watch', 168, "job_formal_local.py' % H).encode() in argv")}


def gone(alive, **more):
    return held_by_gate('M_X job {mx_pid} gone without an end record', 343, 140, alive,
                        (('watch', 342, "'M_X job %d gone without an end record'"), ('watch', 343, 'return'), ('watch', 140, "return 'absent'"), ALIVE_CITE[alive[-1][0]]), **more)


def gate_failed(exc, lines, filename, kind, message, cites, **more):
    return held_by_gate('the gate failed: ' + exc, 346, None, [],
                        (('watch', 344, 'except Exception as exc'), ('watch', 345, "'the gate failed: %s' % repr(exc)[:200]")) + cites,
                        gate_error={'type': kind, 'message': message, 'filename': filename, 'lines': lines}, **more)


PID_FILE_CITE = (('watch', 331, "job.pid' % H"),)
DECODE_EMPTY = "JSONDecodeError('Expecting value: line 1 column 1 (char 0)')"


def arm_held(why, line, cites=(), **more):
    e = {'why': why, 'saved_why': why, 'exit': ['do_arm', line], 'watcher_stderr': '', 'alerts': [], 'gate_error': None}
    e.update(more)
    return tuple(cites) + (('watch', line, 'return None'),), e


CARD_STOP = ('watch', 293, "('stopped_card', 'never_started')")


def retried(state):
    return (CARD_STOP, ('watch', 294, "event='smoke_card_stop'")), {'card_stops': [['b2', state, 'stand-in']], 'exit': ['do_arm', 318]}


def card(used, own, others, mps):
    free = 32607 - used
    return {'free': free, 'own': own, 'others': others, 'mps': mps, 'qualifies': free >= 16384 and not mps and not own}


WAIT_CITE = (('watch', 91, "v['free'] >= MIN_FREE and v['mps'] == 0 and not v['own']"), ('watch', 260, 'time.sleep(POLL_CARD_S)'))
WAITING_CARD = {'phase': 'waiting_card', 'raised': {'type': 'Stuck', 'lines': [349, 267, 260]}, 'watcher_stderr': '', 'alerts': [], 'calls': []}
PIN_CITE = (('watch', 99, '!= SHAS[rel]'), ('watch', 100, "raise RuntimeError('script SHA differs: ' + rel)"), ('watch', 349, "do_arm('my'"), ('watch', 105, 'path, rel = script(bus, run_id)'))


def pin_refused(rid, do_arm_line):
    return PIN_CITE + (('watch', do_arm_line, 'run_start(bus, run_id)'),), {
        'raised': {'type': 'RuntimeError', 'message': 'script SHA differs: %s/%s/start_241.sh' % (BUS, rid), 'lines': [349, do_arm_line, 105, 100]},
        'jobs': [] if rid == B2 else ['smoke/my_r2_b2/code/job_formal_local.py'], 'alerts': []}


# the start script
DIAG = TODAY['diag']
RB_KEYS = ('param_bytes_sha256', 'initial_model_state_sha256', 'file_sha256', 'seeded_torch_state_sha256', 'cpu_capability', 'torch', 'num_threads')
RB_BASE = {'param_bytes_sha256': DIAG['param_bytes_sha256'], 'initial_model_state_sha256': DIAG['initial_model_state_sha256'],
           'file_sha256': DIAG['initial_model_state_sha256'], 'seeded_torch_state_sha256': DIAG['seeded']['torch_state_sha256'],
           'cpu_capability': DIAG['cpu_capability'], 'torch': str(DIAG['torch']), 'num_threads': str(DIAG['num_threads'])}


def rb_line(changed):
    v = dict(RB_BASE, **changed)
    return ' '.join('%s=%s' % (k, v[k]) for k in RB_KEYS)


EARLY, AT_PROBE, AT_REBUILD = [], ['cpu_probe.py'], ['cpu_probe.py', 'diag_init.py']
STOP_LINES = {
    'target': (16, 'STOP: target directory already exists'), 'bus': (25, 'STOP: card $idx is on bus $bus, not $want'), 'space': (28, 'STOP: space"'),
    'h5': (54, 'STOP: formal H5 size or mtime differs'), 'link': (79, 'STOP: a symlink differs'), 'list': (128, 'STOP: a file_list.pkl differs'),
    'manifest': (130, 'STOP: arm manifest differs'), 'pre': (154, 'STOP: a pre-start program or input differs'),
    'prestart': (155, 'STOP: prestart directory exists or cannot be made'), 'probe_rc': (160, 'STOP: CPU probe rc'),
    'cpu': (161, 'STOP: CPU state differs from the 11-22 rebuild'), 'rebuild_rc': (163, 'STOP: rebuild rc'),
    'rebuild': (170, 'STOP: the M_Y rebuild differs from 11-22')}


def refused_at(which, progs, mismatch=(), **more):
    line, text = STOP_LINES[which]
    e = {'progs': progs, 'mismatch': list(mismatch), 'jobs': [], 'runtime': False}
    e.update(more)
    return (('start', line, text, 'once'),), e


def rebuild_differs(changed):
    return refused_at('rebuild', AT_REBUILD, rebuild_got=rb_line(changed))


def cpu_line(cap='AVX2', torch='2.11.0+cu128', empty=False):
    head = 'cl526_cpu inherited_ATEN_CPU_CAPABILITY=unset inherited_MKL_CBWR=unset at_entry: '
    return head if empty else head + 'ATEN_CPU_CAPABILITY=unset MKL_CBWR=unset cpu_capability=%s torch=%s' % (cap, torch)


# the installer
INSTALL_LINES = {'smi': (5, 'STOP: nvidia-smi'), 'priority': (14, 'stop "priority is not 0"'), 'exists': (15, 'stop "$W exists"'),
                 'watcher': (16, 'stop "a watcher is running"'), 'path': (17, 'stop "$p exists"'), 'v3': (24, 'stop "v3\'s installed scripts differ"')}


def install_refused(which, **more):
    line, text = INSTALL_LINES[which]
    e = {'failed_lines': [], 'installed': False, 'dry': False, 'log_events': []}
    e.update(more)
    return (('install', line, text, 'once'),), e


# ---------------------------------------------------------------- 0 the state list against the job's source
with open(FX + '/job/job_formal_local.py', encoding='utf-8') as f:
    src = f.read()
found = []


def values_of(node, line):
    if isinstance(node, ast.Constant):
        found.append((line, node.value))
    elif isinstance(node, ast.IfExp):
        values_of(node.body, line)
        values_of(node.orelse, line)
    elif isinstance(node, ast.Name) and node.id == 'state' and line > 1000:
        found.append((line, '<completed_ + terminal_state>'))
    else:
        raise ValueError('unresolved state at line %d' % line)


for n in ast.walk(ast.parse(src)):
    ends = []
    if isinstance(n, ast.Assign) and len(n.targets) == 1 and isinstance(n.targets[0], ast.Subscript) and ast.unparse(n.targets[0]) == "ctx['end']":
        ends = [n.value]
    elif isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == 'finish':
        ends = [x for a in n.args[1:] for x in ast.walk(a) if isinstance(x, ast.Dict)]
    for d in ends:
        if isinstance(d, ast.Dict):
            for k, v in zip(d.keys, d.values):
                if isinstance(k, ast.Constant) and k.value == 'state':
                    values_of(v, d.lineno)
            continue
        raise ValueError('unresolved end at line %d' % n.lineno)
want = sorted(JOB_STATES + [(1006, '<completed_ + terminal_state>')])
record("the rehearsed states are every state the job's source can write", [] if sorted(found) == want else ['found %r' % sorted(found)], '%d writes' % len(found),
       {'found': sorted(found), 'expected': want})

# ---------------------------------------------------------------- 1 success starts
case('success state, written by the real job main: starts', w(record=DONE, mx='gone'), dict(LAUNCH, gate_sleeps=0))
case('success state while the job process is still there: starts', w(record=DONE, mx='alive'), dict(LAUNCH, gate_sleeps=0))
case('record appears during a sleep: started on the next poll', w(actions={'1': [DONE]}), dict(LAUNCH, gate_sleeps=1))
case('record appears during the third sleep', w(actions={'3': [DONE]}), dict(LAUNCH, gate_sleeps=3))
case('record appears and the job exits in the same sleep: starts', w(actions={'1': [DONE, 'end_mx']}), dict(LAUNCH, gate_sleeps=1))
case('record appears, job gone, other account has the PID: starts', w(actions={'1': [DONE]}, other_uid=True), dict(LAUNCH, gate_sleeps=1))

# ---------------------------------------------------------------- 2 every non-success state holds
for line, state in JOB_STATES:
    case('non-success %s (job line %d): holds' % (state, line), w(record={'kind': 'finish', 'state': state}, mx='gone'), HOLD, ended(state))
    case('non-success %s (line %d) appearing during a sleep: holds' % (state, line), w(actions={'1': [{'kind': 'finish', 'state': state}, 'end_mx']}), dict(HOLD, gate_sleeps=1),
         ended(state, alive=[[167, False]]))
case('completed_controlled_stopped, by the real job main: holds', w(record={'kind': 'main', 'terminal': 'controlled_stopped'}, mx='gone'), HOLD,
     ended('completed_controlled_stopped'))
case('completed_controlled_stopped during a sleep: holds', w(actions={'1': [{'kind': 'main', 'terminal': 'controlled_stopped'}]}), dict(HOLD, gate_sleeps=1),
     ended('completed_controlled_stopped', alive=[[168, True]]))


def job_caught_the_exception(o):
    bad = []
    writes = o['job_writes']
    if [x.get('caught') for x in writes] != ["RuntimeError('rehearsal')"]:
        bad.append('reason job line 999-1000 did not report the injected error: %r' % writes)
    rec = json.loads(o['terminal_record'] or '{}')
    if rec.get('reason') != 'step %s did not give an accepted result' % MX_ID:
        bad.append('reason the record is not the one of job line 1003: %r' % rec)
    return bad


case('exception inside the real job main (line 1003): holds', w(record={'kind': 'main', 'terminal': 'raise'}, mx='gone'), HOLD,
     (NONSUCCESS + (('job', 999, 'except Exception as exc'), ('job', 1000, "emit('step_result', err(exc)"), ('job', 1003, "'stopped_step', 'reason': 'step %s did not give an accepted result'")),
      ended('stopped_step')[1]),
     job_caught_the_exception)


def job_failed_at_1005(o):
    got = [x.get('error') for x in o['job_writes']]
    want = [{'type': 'TypeError', 'message': 'can only concatenate str (not "NoneType") to str', 'lines': [1005]}]
    return [] if got == want else ['reason the TypeError did not arise at job line 1005: %r' % got]


r = gone([[167, False]], terminal_record=None)
case('job main without a terminal state writes nothing, job gone: holds', w(record={'kind': 'main', 'terminal': None}, mx='gone'), dict(HOLD, gate_sleeps=1),
     (r[0] + (('job', 1005, "state = 'completed_' + ctx['result']['terminal_state']"),), r[1]), job_failed_at_1005)
case('a state the code cannot write: holds', w(record={'kind': 'finish', 'state': 'anything_else'}), HOLD, ended('anything_else'))

# ---------------------------------------------------------------- 3 unreadable or malformed holds
GOOD = '{"state":"completed_finished","result":{"terminal_state":"finished"}}'
MALFORMED = {
    'empty': unreadable(DECODE_EMPTY), 'half written': unreadable("JSONDecodeError('Unterminated string starting at: line 1 column 10 (char 9)')"),
    'not JSON': unreadable(DECODE_EMPTY), 'list': NO_STATE, 'null': NO_STATE, 'empty object': NO_STATE, 'false': NO_STATE, 'string': NO_STATE, 'number': NO_STATE,
    'no state': NO_STATE, 'state not text': NO_STATE, 'state null': NO_STATE, 'other case': ended('Completed_Finished'),
    'trailing space': ended('completed_finished '), 'prefix only': ended('completed_finished_x'),
    'duplicate state': unreadable("ValueError('duplicate key')", ('watch', 126, "raise ValueError('duplicate key')")),
    'NaN': unreadable("ValueError('not JSON: NaN')", ('watch', 131, "raise ValueError('not JSON: %s' % name)")),
    'two documents': unreadable("JSONDecodeError('Extra data: line 1 column 70 (char 69)')"),
    'success without result': NO_RESULT, 'success with null result': NO_RESULT, 'success with list result': NO_RESULT,
    'success with controlled_stopped inside': NO_RESULT,
    'too deep': unreadable("RecursionError('maximum recursion depth exceeded while decoding a JSON array from a unicode string')")}
for label, data in (('empty', ''), ('half written', GOOD[:20]), ('not JSON', 'completed_finished'), ('list', '[%s]' % GOOD), ('null', 'null'), ('empty object', '{}'),
                    ('false', 'false'), ('string', '"completed_finished"'), ('number', '1'), ('no state', '{"result":{"terminal_state":"finished"}}'),
                    ('state not text', '{"state":1}'), ('state null', '{"state":null}'), ('other case', GOOD.replace('completed_finished', 'Completed_Finished')),
                    ('trailing space', GOOD.replace('completed_finished', 'completed_finished ')), ('prefix only', GOOD.replace('completed_finished', 'completed_finished_x')),
                    ('duplicate state', '{"state":"run_failed","state":"completed_finished","result":{"terminal_state":"finished"}}'),
                    ('NaN', GOOD[:-1] + ',"elapsed_s":NaN}'), ('two documents', GOOD + GOOD), ('success without result', '{"state":"completed_finished"}'),
                    ('success with null result', '{"state":"completed_finished","result":null}'), ('success with list result', '{"state":"completed_finished","result":[]}'),
                    ('success with controlled_stopped inside', GOOD.replace('"finished"', '"controlled_stopped"')), ('too deep', '[' * 100000 + ']' * 100000)):
    if label == 'too deep':  # too long for an argv; the same shape, short enough
        data = '[' * 30000 + ']' * 30000
    case('malformed, %s: holds' % label, w(record={'kind': 'raw', 'data': data}), HOLD, MALFORMED[label])
case('malformed, not UTF-8: holds', w(record={'kind': 'bytes', 'data': [255, 254, 123, 125]}), HOLD,
     unreadable("UnicodeDecodeError('utf-8', b'\\xff\\xfe{}', 0, 1, 'invalid start byte')"))
case('unreadable, mode 000: holds', w(record={'kind': 'raw', 'data': GOOD, 'mode': 0}), HOLD, unreadable("PermissionError(13, 'Permission denied')"))
case('being written (empty, mode 600): holds', w(record={'kind': 'raw', 'data': '', 'mode': 0o600}), HOLD, unreadable(DECODE_EMPTY))
for kind in ('dir', 'fifo', 'dangling', 'link_to_success'):
    case('not a regular file, %s: holds' % kind, w(record={'kind': kind}), HOLD, NOT_REGULAR)
case('malformed record appearing during a sleep: holds', w(actions={'1': [{'kind': 'raw', 'data': '{'}]}), dict(HOLD, gate_sleeps=1),
     unreadable("JSONDecodeError('Expecting property name enclosed in double quotes: line 1 column 2 (char 1)')", alive=[[168, True]]))

# ---------------------------------------------------------------- 4 job gone without a record holds
GONE_AS = {'gone': [[167, False]], 'zombie': [[168, False]], 'reused': [[168, False]], 'reused_substring': [[168, False]]}
for label, kind in (('job gone', 'gone'), ('job a zombie', 'zombie'), ('PID reused by another job script', 'reused'), ('PID reused, path only as a prefix', 'reused_substring')):
    case('no record, %s: holds' % label, w(mx=kind), dict(HOLD, gate_sleeps=1), gone(GONE_AS[kind]))
case('no record, job exits during the second sleep: holds', w(actions={'2': ['end_mx']}), dict(HOLD, gate_sleeps=2), gone([[168, True], [167, False]]))
case("no record, the PID is another account's: holds", w(other_uid=True), dict(HOLD, gate_sleeps=1), gone([[164, False]]))
NO_PID_FILE = gate_failed("FileNotFoundError(2, 'No such file or directory')", [331], H + '/mx_r2/code/job/job.pid', 'FileNotFoundError',
                          "[Errno 2] No such file or directory: '%s/mx_r2/code/job/job.pid'" % H, PID_FILE_CITE)
case('no job.pid: holds', w(mx='no_pid_file'), HOLD, NO_PID_FILE)
case('garbage job.pid: holds', w(mx='bad_pid_file'), HOLD,
     gate_failed('ValueError("invalid literal for int() with base 10: \'garbage\'")', [331], None, 'ValueError',
                 "invalid literal for int() with base 10: 'garbage'", PID_FILE_CITE))
case('no job.pid although the record says success: holds', w(mx='no_pid_file', record=DONE), HOLD, NO_PID_FILE)
case('no record, job alive: keeps waiting, starts nothing',
     w(max_sleeps=20), {'end': 'still_waiting', 'calls': [], 'starts': [], 'signals': [], 'alerts': [], 'jobs': [], 'code': False, 'prestart': False},
     ((('watch', 340, 'time.sleep(POLL_CARD_S)'), ALIVE_CITE[168], ('watch', 140, "return 'absent'")),
      {'raised': {'type': 'Stuck', 'lines': [340]}, 'alive': [[168, True]], 'record_line': 140, 'phase': 'waiting_mx_end', 'saved_phase': 'waiting_mx_end',
       'why': None, 'watcher_stderr': '', 'logged_why': [], 'gate_sleeps': 21, 'exit': None}))
case('alert name already taken: still holds', w(record=FAILED, before=['alert_exists']), HOLD,
     (NONSUCCESS + (('watch', 175, "'ALERT_mx_not_successful'), 'x')"), ('watch', 178, "'alert not written: %r; %s'")),
      dict(ended('run_failed')[1], alert_why=None, alert_text='old\n',
           watcher_stderr="alert not written: FileExistsError(17, 'File exists'); M_X ended 'run_failed', not 'completed_finished'\n")))
case('state file cannot be saved: holds, nothing starts', w(record=DONE, before=['state_is_dir']), dict(HOLD, saved_phase=None),
     gate_failed("IsADirectoryError(21, 'Is a directory')", [330, 56], H + '/ctl/watch4/state.json.tmp', 'IsADirectoryError',
                 "[Errno 21] Is a directory: '%s/ctl/watch4/state.json.tmp' -> '%s/ctl/watch4/state.json'" % (H, H),
                 (('watch', 330, 'save()'), ('watch', 56, 'os.replace('), ('watch', 183, "'record not written: %r; %s'")),
                 saved_why=None,
                 watcher_stderr="record not written: IsADirectoryError(21, 'Is a directory'); the gate failed: IsADirectoryError(21, 'Is a directory')\n"))

# ---------------------------------------------------------------- 5 after the gate, as v3
case('first start check stopped on the card: b3, then M_Y', w(record=DONE, world={'job_end': {B2: 'stopped_card'}}),
     dict(LAUNCH, starts=[B2, B3, MY], jobs=['smoke/my_r2_b2/code/job_formal_local.py', 'smoke/my_r2_b3/code/job_formal_local.py', 'my_r2/code/job_formal_local.py']),
     retried('stopped_card'))
case('first start check never started: b3, then M_Y', w(record=DONE, world={'job_end': {B2: 'never_started'}}),
     dict(LAUNCH, starts=[B2, B3, MY], jobs=['smoke/my_r2_b2/code/job_formal_local.py', 'smoke/my_r2_b3/code/job_formal_local.py', 'my_r2/code/job_formal_local.py']),
     retried('never_started'))
case('start check failed: M_Y held', w(record=DONE, world={'job_end': {B2: 'run_failed'}}),
     {'end': 'returned', 'phase': 'held', 'starts': [B2], 'signals': [], 'code': False, 'prestart': False},
     arm_held('smoke ended before 50 steps: run_failed', 299, [('watch', 298, "'smoke ended before %d steps: %s'")], card_stops=[], smoke_seen=[0, None, None]))
case('both start checks stopped on the card: M_Y held', w(record=DONE, world={'job_end': {B2: 'stopped_card', B3: 'stopped_card'}}),
     {'end': 'returned', 'phase': 'held', 'starts': [B2, B3], 'code': False, 'prestart': False},
     arm_held('three smoke attempts stopped on the card', 302, [CARD_STOP, ('watch', 301, "'three smoke attempts stopped on the card'")],
              card_stops=[['b2', 'stopped_card', 'stand-in'], ['b3', 'stopped_card', 'stand-in']]))
case('start-check peak above 16384 MiB: M_Y held', w(record=DONE, world={'peak': 20000}),
     {'end': 'returned', 'phase': 'held', 'starts': [B2], 'code': False, 'prestart': False},
     arm_held('smoke processes left or peak 20000 above 16384', 291, [('watch', 289, 'if not clean or peak is None or peak > MIN_FREE'), ('watch', 290, "'smoke processes left or peak %r above %d'")],
              smoke_seen=[60, 20000, True]))
case('rebuild digest differs inside the arm script: M_Y held, no arm job', w(record=DONE, world={'diag': {'param_bytes_sha256': '0'}}),
     {'end': 'returned', 'phase': 'held', 'starts': [B2, MY], 'jobs': ['smoke/my_r2_b2/code/job_formal_local.py'], 'code': False, 'prestart': True},
     arm_held("arm start script stopped: ['STOP: the M_Y rebuild differs from 11-22']", 310,
              [('watch', 309, "'arm start script stopped: %s'"), ('start', 170, STOP_LINES['rebuild'][1], 'once')],
              rebuild_got=rb_line({'param_bytes_sha256': '0'}), start_rcs=[[B2, 0], [MY, 3]]))
case('arm job ended at start: held', w(record=DONE, world={'job_end': {MY: 'stopped_card'}}), {'end': 'returned', 'phase': 'held', 'starts': [B2, MY]},
     arm_held('arm job ended at start: stopped_card', 315, [('watch', 314, "'arm job ended at start: %s'")], start_rcs=[[B2, 0], [MY, 0]]))
case('card has too little free memory, then enough: waits, then starts', w(record=DONE, world={'used': 19412}, actions={'3': [{'world': {'used': 9154}}]}), LAUNCH,
     (WAIT_CITE, {'wait_cards': [card(19412, [], [], 0)], 'exit': ['do_arm', 318]}))
case('MPS on the card: waits, starts nothing', w(record=DONE, world={'apps': [[4321, 'M', 'nvidia-cuda-mps-server']]}, max_sleeps=12),
     {'end': 'still_waiting', 'starts': [], 'jobs': [], 'code': False, 'prestart': False},
     (WAIT_CITE + (('watch', 80, "if 'M' in typ or MPS_NAME in name"),), dict(WAITING_CARD, wait_cards=[card(9154, [], [4321], 1)])))
case('own process on the card: waits, starts nothing', w(record=DONE, world={'apps': [[1, 'C', '/usr/bin/python3']]}, max_sleeps=12, own_app=True),
     {'end': 'still_waiting', 'starts': [], 'jobs': [], 'code': False, 'prestart': False},
     (WAIT_CITE + (('watch', 88, "(out[bus]['own'] if uid == UID"),), dict(WAITING_CARD, wait_cards=[card(9154, [1], [], 0)])))
case('arm script changed after install: refused by its pin', w(record=DONE, before=['tamper_arm_script']),
     {'end': 'raised', 'starts': [B2], 'code': False, 'prestart': False}, pin_refused(MY, 307))
case('start-check script changed after install: refused by its pin', w(record=DONE, before=['tamper_smoke_script']),
     {'end': 'raised', 'starts': [], 'jobs': [], 'code': False, 'prestart': False}, pin_refused(B2, 271))

# ---------------------------------------------------------------- 6 control: the defect in v3
case('control, v3: a failed M_X still starts the M_Y sequence', w(version=3, record={'kind': 'finish', 'state': 'run_failed'}, mx='gone'),
     {'starts': [B2, MY], 'jobs': ['smoke/my_r2_b2/code/job_formal_local.py', 'my_r2/code/job_formal_local.py'], 'alerts': []})
case('control, v3: a controlled stop starts the M_Y sequence', w(version=3, record={'kind': 'main', 'terminal': 'controlled_stopped'}, mx='gone'),
     {'starts': [B2, MY], 'alerts': []})
case('control, v3: a reused PID counts as alive', w(version=3, mx='reused', max_sleeps=10), {'end': 'still_waiting', 'starts': [], 'alerts': []},
     ((('v3', 262, 'time.sleep(POLL_CARD_S)'), ('v3', 264, "alive = 'job_formal_local.py' in open('/proc/%d/cmdline'")),
      {'raised': {'type': 'Stuck', 'lines': [262]}, 'phase': 'waiting_mx_end', 'gate_sleeps': 11}))

# ---------------------------------------------------------------- 7 the start script, unedited, at its paths
SPASS = {'rc': 0, 'stops': [], 'job_pid': True, 'jobs': ['my_r2/code/job_formal_local.py'], 'code': True, 'prestart': True}


def s(**kw):
    return dict({'type': 'script'}, **kw)


def stop(text, prestart):
    return {'rc': 3, 'stops': ['STOP: ' + text], 'job_pid': False, 'jobs': [], 'code': False, 'prestart': prestart}


def by_prog(o):
    return {r['prog']: r for r in o['seen']}


def good_record(inherited_a='unset', inherited_m='unset'):
    d = TODAY['diag']

    def check(o):
        bad = []
        want = ['cl526_cpu inherited_ATEN_CPU_CAPABILITY=%s inherited_MKL_CBWR=%s at_entry: ATEN_CPU_CAPABILITY=unset MKL_CBWR=unset cpu_capability=AVX2 torch=2.11.0+cu128 interpreter='
                % (inherited_a, inherited_m),
                'cl526_rebuild param_bytes_sha256=%s initial_model_state_sha256=%s file_sha256=%s seeded_torch_state_sha256=%s cpu_capability=%s torch=%s num_threads=%s'
                % (d['param_bytes_sha256'], d['initial_model_state_sha256'], d['initial_model_state_sha256'], d['seeded']['torch_state_sha256'],
                   d['cpu_capability'], d['torch'], d['num_threads'])]
        rec = o['record']
        if len(rec) != 3 or not rec[0].startswith('min_free_mib=16384 ') or not rec[1].startswith(want[0]) or rec[2] != want[1]:
            bad.append('start record %r' % rec)
        p = by_prog(o)
        if [r['prog'] for r in o['seen']] != ['cpu_probe.py', 'diag_init.py', 'job_formal_local.py']:
            bad.append('order %r' % [r['prog'] for r in o['seen']])
            return bad
        for name in p:
            for k in ('ATEN_CPU_CAPABILITY', 'MKL_CBWR'):
                if k in p[name]['env']:
                    bad.append('%s set in %s' % (k, name))
        diag = p['diag_init.py']
        env = {k: diag['env'].get(k) for k in TODAY['env']}
        if env != TODAY['env'] or diag['env'].get('LC_ALL') != 'C' or diag['nice'] != 19 or diag['cwd'] != H + '/rebuild_cl526_01' or diag['argv'][0] != '-B' or diag['argv'][-1] != 'nocuda':
            bad.append('diag %r' % diag)
        if p['cpu_probe.py']['argv'][:2] != ['-B', '-I'] or p['cpu_probe.py']['env'].get('CUDA_VISIBLE_DEVICES') != '':
            bad.append('probe %r' % p['cpu_probe.py'])
        job = p['job_formal_local.py']
        if job['nice'] != 0 or not job['sighup_ignored'] or job['cwd'] != H + '/my_r2/code' or 'CUDA_VISIBLE_DEVICES' in job['env']:
            bad.append('job %r' % job)
        return bad
    return check


case('start script: passes, three-line record, programs in order', s(), SPASS, None, good_record())
case('start script: both CPU variables inherited, recorded, unset at entry', s(env={'ATEN_CPU_CAPABILITY': 'default', 'MKL_CBWR': 'COMPATIBLE'}), SPASS, None,
     good_record('set:default', 'set:COMPATIBLE'))
case('control: the pinned script launches in the same world', s(script='pinned'), dict(SPASS, prestart=False))
new, old = seen_obs['start script: passes, three-line record, programs in order'], seen_obs['control: the pinned script launches in the same world']
bad = [x['case_error'] for x in (new, old) if 'case_error' in x]
kept = {}
if not bad:
    a, b = by_prog(new).get('job_formal_local.py'), by_prog(old).get('job_formal_local.py')
    kept = {'new_job': a, 'pinned_job': b, 'new_deployed': new['deployed'], 'pinned_deployed': old['deployed']}
    if not a or not b or not new['deployed'] or new['deployed'] != old['deployed']:
        bad.append('deployed bytes differ')
    else:
        for k in ('argv', 'cwd', 'nice', 'sighup_ignored', 'env'):
            x, y = a[k], b[k]
            if k == 'env':
                x, y = ({q: v for q, v in e.items() if q not in ('_', 'SHLVL')} for e in (x, y))
            if x != y:
                bad.append('%s differs: %r / %r' % (k, x, y))
record('new against pinned script: same deployed bytes, job argv, env, cwd, priority', bad, kept=kept)
new, old = seen_obs['success state, written by the real job main: starts'], seen_obs['start script: passes, three-line record, programs in order']
bad = [x['case_error'] for x in (new, old) if 'case_error' in x]
kept = {}
if not bad:
    jobs = [r for r in new['seen'] if r['prog'] == 'job_formal_local.py']
    kept = {'through_watcher': jobs, 'direct': by_prog(old).get('job_formal_local.py')}
    if len(jobs) != 2 or not kept['direct']:
        bad.append('jobs %d' % len(jobs))
    else:
        a, b = jobs[-1], kept['direct']
        x, y = ({q: v for q, v in r['env'].items() if q not in ('_', 'SHLVL', 'PWD', 'OLDPWD')} for r in (a, b))
        if x != y or a['argv'] != b['argv'] or a['nice'] != b['nice']:
            bad.append('differs: %r / %r' % (x, y))
record('through the watcher against direct: same job argv, env, priority', bad, kept=kept)

DIFFERS = 'the M_Y rebuild differs from 11-22'
CHANGED_AS = {'torch_state_sha256': 'seeded_torch_state_sha256'}
for key in ('param_bytes_sha256', 'initial_model_state_sha256', 'torch_state_sha256', 'cpu_capability', 'torch', 'num_threads'):
    case('rebuild %s differs: stop before deploy' % key, s(world={'diag': {key: 1 if key == 'num_threads' else 'other'}}), stop(DIFFERS, True),
         rebuild_differs({CHANGED_AS.get(key, key): '1' if key == 'num_threads' else 'other'}))
case('rebuild state file differs: stop', s(world={'pt_sha': '0' * 64}), stop(DIFFERS, True), rebuild_differs({'file_sha256': '0' * 64}))
case('rebuild prints no DIAG: stop', s(world={'diag_lines': 0}), stop(DIFFERS, True),
     rebuild_differs({k: '' for k in RB_KEYS if k != 'file_sha256'}))
case('rebuild prints two DIAG: stop', s(world={'diag_lines': 2}), stop(DIFFERS, True),
     rebuild_differs({k: '%s\n%s' % (RB_BASE[k], RB_BASE[k]) for k in RB_KEYS if k != 'file_sha256'}))
case('rebuild exits 7: stop', s(world={'diag_rc': 7}), stop('rebuild rc 7', True), refused_at('rebuild_rc', AT_REBUILD, rebuild_got=None, cpu_rec=cpu_line()))
case('probe exits 5: stop', s(world={'probe_rc': 5}), stop('CPU probe rc 5', True), refused_at('probe_rc', AT_PROBE, cpu_rec=cpu_line(empty=True)))
case('probe capability DEFAULT: stop', s(world={'probe_cap': 'DEFAULT'}), stop('CPU state differs from the 11-22 rebuild', True),
     refused_at('cpu', AT_PROBE, cpu_rec=cpu_line(cap='DEFAULT')))
case('probe capability AVX512: stop', s(world={'probe_cap': 'AVX512'}), stop('CPU state differs from the 11-22 rebuild', True),
     refused_at('cpu', AT_PROBE, cpu_rec=cpu_line(cap='AVX512')))
case('probe torch differs: stop', s(world={'probe_torch': '2.11.1+cu128'}), stop('CPU state differs from the 11-22 rebuild', True),
     refused_at('cpu', AT_PROBE, cpu_rec=cpu_line(torch='2.11.1+cu128')))
PRE_CHANGED = {'diag_changed': H + '/rebuild_cl526_01/bin/diag_init.py', 'src_changed': H + '/rebuild_cl526_01/src/train_entry.py',
               'input_changed': H + '/rebuild_cl526_01/inputs/my.json', 'probe_changed': H + '/ctl/watch4/cpu_probe.py'}
for what in ('diag_changed', 'src_changed', 'input_changed', 'probe_changed'):
    case('%s: stop before the first write' % what, s(before=[what]), stop('a pre-start program or input differs', False),
         refused_at('pre', EARLY, ['pre:' + PRE_CHANGED[what]], cpu_rec=None))
FIRST = 'train-s02-batch-0001-autobot-full'
OTHER_SHA = hashlib.sha256(b'other').hexdigest()
case('prestart directory exists: stop', s(before=['prestart_exists']), stop('prestart directory exists or cannot be made', True),
     refused_at('prestart', EARLY, mkdir_error=False, prestart_files={}, cpu_rec=None))
case('target directory exists: stop', s(before=['code_exists']),
     {'rc': 3, 'stops': ['STOP: target directory already exists: %s/my_r2/code or %s/my_r2/runtime' % (H, H)], 'jobs': [], 'prestart': False},
     refused_at('target', EARLY, code=True, bus_seen=None))
case('a link differs: stop', s(before=['link_changed']), stop('a symlink differs', False),
     refused_at('link', EARLY, ['link:%s/my_r2/inputs/data/h5_trainorder/%s/0.h5' % (H, FIRST)], bad_links='1'))
case('H5 mtime differs: stop', s(before=['mtime_changed']), stop('formal H5 size or mtime differs', False),
     refused_at('h5', EARLY, ['h5:%s/0.h5' % FIRST], bad_links=None))
case('filtered list differs: stop', s(before=['list_changed']), stop('a file_list.pkl differs', False),
     refused_at('list', EARLY, ['arm:%s/file_list.pkl' % FIRST], bad_links='0', manifest=None))
case('arm manifest differs: stop', s(before=['manifest_changed']), stop('arm manifest differs', False),
     refused_at('manifest', EARLY, ['manifest'], manifest=OTHER_SHA))
case('other bus: stop', s(world={'bus': '00000000:99:00.0'}), stop('card 1 is on bus 00000000:99:00.0, not 00000000:04:00.0', False),
     refused_at('bus', EARLY, bus_seen='00000000:99:00.0', avail=None))
case('no space: stop', s(world={'avail': 1}), stop('space', False),
     refused_at('space', EARLY, avail='1 floor=150000000000 quota=4294967296', bad_links=None))

# ---------------------------------------------------------------- 8 the installer, unedited, through bash -s as it would be sent


def sha(rel):
    with open(FX + '/' + rel, 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()


installed = {'watch_241_v4.py': sha('package/watch_241_v4.py'), 'cpu_probe.py': sha('package/cpu_probe.py'), 'SCRIPT_SHA256.json': sha('package/SCRIPT_SHA256.json'),
             'scripts/00000000_04_00.0/%s/start_241.sh' % MY: sha('package/start_241_my_cl526.sh')}
installed.update({'scripts/00000000_04_00.0/%s/start_241.sh' % r: sha('watch3_scripts/%s/start_241.sh' % r) for r in (B2, B3)})


def install_bytes(o):
    bad = ['%s differs' % k for k, v in installed.items() if o['files'].get(k) != v]
    extra = set(o['files']) - set(installed) - {'watch.pid', 'watch.out', 'watch.err', 'watch.log', 'state.json', ALERT}
    return bad + ['unexpected %s' % k for k in sorted(extra)] + (['writable'] if o.get('modes') != ['0o0'] else [])


def i(**kw):
    return dict({'type': 'installer'}, **kw)


def refused(text, watch4=False):
    return {'rc': 3, 'stops': ['STOP: ' + text], 'watch4': watch4, 'watcher_started': False, 'jobs': [], 'code': False}


FAILED_WHY = "M_X ended 'run_failed', not 'completed_finished'"
case('installer: six files as bound, real watcher at priority 0, holds on failed M_X', i(record=FAILED),
     {'rc': 0, 'stops': [], 'installed': True, 'dry': True, 'watcher_started': True, 'phase': 'held', 'alerts': [ALERT], 'jobs': [], 'code': False, 'prestart': False},
     (NONSUCCESS, {'why': FAILED_WHY, 'alert_why': FAILED_WHY, 'logged_why': [FAILED_WHY], 'log_events': ['watch_start', 'mx_not_successful'], 'watch_err': ''}), install_bytes)
case('installer: watcher priority is 0 while it waits for a record', i(),
     {'rc': 0, 'stops': [], 'installed': True, 'priority': '0', 'phase': 'waiting_mx_end', 'alerts': [], 'jobs': [], 'code': False},
     ((('watch', 339, "STATE['my']['mx_checked']"), ('watch', 340, 'time.sleep(POLL_CARD_S)')),
      {'why': None, 'mx_checked': True, 'log_events': ['watch_start'], 'watch_err': ''}), install_bytes)
case('installer at priority 10: stop', i(nice=10), refused('priority is not 0'), install_refused('priority'))
case('installer: watch4 exists: stop', i(before=['watch4_exists']), refused('%s/ctl/watch4 exists' % H, True), install_refused('exists', files={}))
case('installer: a watcher runs: stop', i(before=['watcher_running']), refused('a watcher is running'), install_refused('watcher', other_watcher_alive=True))
case("installer: v3's script differs: stop", i(before=['v3_changed']), refused("v3's installed scripts differ"),
     install_refused('v3', failed_lines=['%s/ctl/watch3/scripts/%s/%s/start_241.sh: FAILED' % (H, BUS, B2)]))
for p in ('my_r2/code', 'my_r2/runtime', 'my_r2/prestart', 'smoke/my_r2_b2', 'smoke/my_r2_b3'):
    case('installer: %s exists: stop' % p, i(before=['exists:' + p]), {'rc': 3, 'stops': ['STOP: %s exists' % p], 'watch4': False, 'watcher_started': False, 'jobs': []},
         install_refused('path'))
case('installer: nvidia-smi fails: stop', i(world={'smi_fail': True}), refused('nvidia-smi'), install_refused('smi'))

# ---------------------------------------------------------------- 9 the citations themselves
FILES = {'watch': 'package/watch_241_v4.py', 'start': 'package/start_241_my_cl526.sh', 'install': 'package/install_watch4_241.sh',
         'job': 'job/job_formal_local.py', 'v3': 'v3/watch_241_v3.py'}
text_lines = {}
for k, rel in FILES.items():
    with open(FX + '/' + rel, encoding='utf-8') as f:
        text_lines[k] = f.read().split('\n')
bad, n_cites = [], 0
of = None
for c in all_cites:
    if isinstance(c, str):
        of = c
        continue
    n_cites += 1
    src_lines, line, text = text_lines[c[0]], c[1], c[2]
    if text not in src_lines[line - 1]:
        bad.append('%s: %s line %d does not hold %r' % (of, c[0], line, text))
    elif len(c) > 3 and [k for k, x in enumerate(src_lines, 1) if text in x] != [line]:
        bad.append('%s: %r is not only on %s line %d' % (of, text, c[0], line))
for t in table:
    if t['needs_reason'] and (not t['reason'] or not t['cites']):
        bad.append('%s: no reason or no code line' % t['name'])
    for k, v in t['reason'].items():
        if k in t['want'] and dumps(v) != dumps(t['want'][k]):
            bad.append('%s: reason contradicts the expectation on %s' % (t['name'], k))
record('every reason has a code line, and every cited line holds its text', bad, '%d citations' % n_cites, {'citations': n_cites})

if TABLE:
    print(json.dumps({'cases': count['n'], 'citation_problems': bad, 'citations': n_cites, 'table': table}, indent=1, sort_keys=True))
    sys.exit(1 if bad else 0)
print('REHEARSAL cases=%d failed=%d with_asserted_reason=%d (135 v1 records + 1 citation check; no case added)' % (count['n'], count['failed'], count['reasons']))
sys.exit(1 if count['failed'] else 0)
