"""Step-4 rehearsal driver (runs in WSL).  Each case runs in a fresh namespace through sandbox_case.py.

Every expected outcome is written here, before the run.  Supplement 09 section 2.4's list is covered by name:
  success state -> starts; every non-success state the job code can write -> holds (the list is checked against the job's own source);
  malformed record -> holds; missing record with the job gone -> holds; record appearing while the watcher sleeps -> handled on the next poll.

usage: python3 -I -B rehearse_package.py FIXTURE_DIR"""
import ast, hashlib, json, subprocess, sys

FX = sys.argv[1]
HERE = __file__.rsplit('/', 1)[0]
H = '/home/thsxw/cl417_exposure'
B2, B3, MY = 'cl417-my-smokeb2-s20261007-v1', 'cl417-my-smokeb3-s20261007-v1', 'cl417-my-s20261007-v1'
ALERT = 'ALERT_mx_not_successful'
TODAY = json.load(open(FX + '/TODAY.json'))
DONE = {'kind': 'main', 'terminal': 'finished'}
# states the job can write, with the line that writes each (job_formal_local.py a85d4d20)
JOB_STATES = [(317, 'stopped_card'), (321, 'never_started'), (904, 'stopped_precheck'), (916, 'stopped_local_budget'), (963, 'run_wait_limit_passed'),
              (963, 'stopped_oom'), (963, 'run_failed'), (963, 'stopped_step'), (966, 'stopped_card'), (969, 'stopped_disturbed'), (1003, 'stopped_step')]
COMPLETED = ('finished', 'controlled_stopped')

count = {'n': 0, 'failed': 0}
seen_obs = {}


def record(name, bad, note=''):
    count['n'] += 1
    count['failed'] += bool(bad)
    print('%s %03d %s%s' % ('FAIL' if bad else 'PASS', count['n'], name, ' | ' + note if note else ''), flush=True)
    for b in bad:
        print('       ! %s' % (str(b)[:500],), flush=True)


def run(spec):
    inner = ('mount -t tmpfs tmpfs /home && mkdir -p /home/thsxw && mount -t tmpfs tmpfs /mnt && mkdir -p /mnt/evo/thsxw && cd / && '
             'exec unshare --user --map-user=1000 --map-group=1000 /usr/bin/python3 -I -B "$0" "$1" "$2"')
    cmd = ['unshare', '-Urm', '--pid', '--fork', '--mount-proc', 'sh', '-c', inner, HERE + '/sandbox_case.py', FX, json.dumps(spec)]
    r = subprocess.run(cmd, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=420)
    lines = [x for x in r.stdout.decode('utf-8', 'replace').splitlines() if x.startswith('OBS ')]
    if r.returncode != 0 or len(lines) != 1:
        return {'case_error': 'rc=%s %s' % (r.returncode, r.stderr.decode('utf-8', 'replace')[-500:])}
    return json.loads(lines[0][4:])


def compare(want, o):
    if 'case_error' in o:
        return [o['case_error']]
    return ['%s: expected %r, found %r' % (k, v, o.get(k)) for k, v in want.items() if o.get(k) != v]


def case(name, spec, want, extra=None):
    o = run(spec)
    bad = compare(want, o)
    if not bad and extra:
        bad = extra(o)
    record(name, bad, str(o.get('why') or ' '.join(o.get('stops') or ''))[:110])
    seen_obs[name] = o


HOLD = {'end': 'returned', 'phase': 'held', 'saved_phase': 'held', 'calls': [], 'starts': [], 'signals': [], 'alerts': [ALERT], 'jobs': [], 'code': False, 'prestart': False}
LAUNCH = {'end': 'returned', 'phase': 'launched', 'saved_phase': 'launched', 'starts': [B2, MY], 'signals': [[90001, 15], [90002, 15]], 'alerts': [],
          'jobs': ['smoke/my_r2_b2/code/job_formal_local.py', 'my_r2/code/job_formal_local.py'], 'code': True, 'prestart': True}


def w(**kw):
    return dict({'type': 'watcher'}, **kw)


# ---------------------------------------------------------------- 0 the state list against the job's source
src = open(FX + '/job/job_formal_local.py', encoding='utf-8').read()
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
record("the rehearsed states are every state the job's source can write", [] if sorted(found) == want else ['found %r' % sorted(found)], '%d writes' % len(found))

# ---------------------------------------------------------------- 1 success starts
case('success state, written by the real job main: starts', w(record=DONE, mx='gone'), dict(LAUNCH, gate_sleeps=0))
case('success state while the job process is still there: starts', w(record=DONE, mx='alive'), dict(LAUNCH, gate_sleeps=0))
case('record appears during a sleep: started on the next poll', w(actions={'1': [DONE]}), dict(LAUNCH, gate_sleeps=1))
case('record appears during the third sleep', w(actions={'3': [DONE]}), dict(LAUNCH, gate_sleeps=3))
case('record appears and the job exits in the same sleep: starts', w(actions={'1': [DONE, 'end_mx']}), dict(LAUNCH, gate_sleeps=1))
case('record appears, job gone, other account has the PID: starts', w(actions={'1': [DONE]}, other_uid=True), dict(LAUNCH, gate_sleeps=1))

# ---------------------------------------------------------------- 2 every non-success state holds
for line, state in JOB_STATES:
    case('non-success %s (job line %d): holds' % (state, line), w(record={'kind': 'finish', 'state': state}, mx='gone'), HOLD)
    case('non-success %s (line %d) appearing during a sleep: holds' % (state, line), w(actions={'1': [{'kind': 'finish', 'state': state}, 'end_mx']}), dict(HOLD, gate_sleeps=1))
case('completed_controlled_stopped, by the real job main: holds', w(record={'kind': 'main', 'terminal': 'controlled_stopped'}, mx='gone'), HOLD)
case('completed_controlled_stopped during a sleep: holds', w(actions={'1': [{'kind': 'main', 'terminal': 'controlled_stopped'}]}), dict(HOLD, gate_sleeps=1))
case('exception inside the real job main (line 1003): holds', w(record={'kind': 'main', 'terminal': 'raise'}, mx='gone'), HOLD)
case('job main without a terminal state writes nothing, job gone: holds', w(record={'kind': 'main', 'terminal': None}, mx='gone'), dict(HOLD, gate_sleeps=1))
case('a state the code cannot write: holds', w(record={'kind': 'finish', 'state': 'anything_else'}), HOLD)

# ---------------------------------------------------------------- 3 unreadable or malformed holds
GOOD = '{"state":"completed_finished","result":{"terminal_state":"finished"}}'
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
    case('malformed, %s: holds' % label, w(record={'kind': 'raw', 'data': data}), HOLD)
case('malformed, not UTF-8: holds', w(record={'kind': 'bytes', 'data': [255, 254, 123, 125]}), HOLD)
case('unreadable, mode 000: holds', w(record={'kind': 'raw', 'data': GOOD, 'mode': 0}), HOLD)
case('being written (empty, mode 600): holds', w(record={'kind': 'raw', 'data': '', 'mode': 0o600}), HOLD)
for kind in ('dir', 'fifo', 'dangling', 'link_to_success'):
    case('not a regular file, %s: holds' % kind, w(record={'kind': kind}), HOLD)
case('malformed record appearing during a sleep: holds', w(actions={'1': [{'kind': 'raw', 'data': '{'}]}), dict(HOLD, gate_sleeps=1))

# ---------------------------------------------------------------- 4 job gone without a record holds
for label, kind in (('job gone', 'gone'), ('job a zombie', 'zombie'), ('PID reused by another job script', 'reused'), ('PID reused, path only as a prefix', 'reused_substring')):
    case('no record, %s: holds' % label, w(mx=kind), dict(HOLD, gate_sleeps=1))
case('no record, job exits during the second sleep: holds', w(actions={'2': ['end_mx']}), dict(HOLD, gate_sleeps=2))
case("no record, the PID is another account's: holds", w(other_uid=True), dict(HOLD, gate_sleeps=1))
case('no job.pid: holds', w(mx='no_pid_file'), HOLD)
case('garbage job.pid: holds', w(mx='bad_pid_file'), HOLD)
case('no job.pid although the record says success: holds', w(mx='no_pid_file', record=DONE), HOLD)
case('no record, job alive: keeps waiting, starts nothing',
     w(max_sleeps=20), {'end': 'still_waiting', 'calls': [], 'starts': [], 'signals': [], 'alerts': [], 'jobs': [], 'code': False, 'prestart': False})
case('alert name already taken: still holds', w(record={'kind': 'finish', 'state': 'run_failed'}, before=['alert_exists']), HOLD)
case('state file cannot be saved: holds, nothing starts', w(record=DONE, before=['state_is_dir']), dict(HOLD, saved_phase=None))

# ---------------------------------------------------------------- 5 after the gate, as v3
case('first start check stopped on the card: b3, then M_Y', w(record=DONE, world={'job_end': {B2: 'stopped_card'}}),
     dict(LAUNCH, starts=[B2, B3, MY], jobs=['smoke/my_r2_b2/code/job_formal_local.py', 'smoke/my_r2_b3/code/job_formal_local.py', 'my_r2/code/job_formal_local.py']))
case('first start check never started: b3, then M_Y', w(record=DONE, world={'job_end': {B2: 'never_started'}}),
     dict(LAUNCH, starts=[B2, B3, MY], jobs=['smoke/my_r2_b2/code/job_formal_local.py', 'smoke/my_r2_b3/code/job_formal_local.py', 'my_r2/code/job_formal_local.py']))
case('start check failed: M_Y held', w(record=DONE, world={'job_end': {B2: 'run_failed'}}),
     {'end': 'returned', 'phase': 'held', 'starts': [B2], 'signals': [], 'code': False, 'prestart': False})
case('both start checks stopped on the card: M_Y held', w(record=DONE, world={'job_end': {B2: 'stopped_card', B3: 'stopped_card'}}),
     {'end': 'returned', 'phase': 'held', 'starts': [B2, B3], 'code': False, 'prestart': False})
case('start-check peak above 16384 MiB: M_Y held', w(record=DONE, world={'peak': 20000}),
     {'end': 'returned', 'phase': 'held', 'starts': [B2], 'code': False, 'prestart': False})
case('rebuild digest differs inside the arm script: M_Y held, no arm job', w(record=DONE, world={'diag': {'param_bytes_sha256': '0'}}),
     {'end': 'returned', 'phase': 'held', 'starts': [B2, MY], 'jobs': ['smoke/my_r2_b2/code/job_formal_local.py'], 'code': False, 'prestart': True})
case('arm job ended at start: held', w(record=DONE, world={'job_end': {MY: 'stopped_card'}}), {'end': 'returned', 'phase': 'held', 'starts': [B2, MY]})
case('card has too little free memory, then enough: waits, then starts', w(record=DONE, world={'used': 19412}, actions={'3': [{'world': {'used': 9154}}]}), LAUNCH)
case('MPS on the card: waits, starts nothing', w(record=DONE, world={'apps': [[4321, 'M', 'nvidia-cuda-mps-server']]}, max_sleeps=12),
     {'end': 'still_waiting', 'starts': [], 'jobs': [], 'code': False, 'prestart': False})
case('own process on the card: waits, starts nothing', w(record=DONE, world={'apps': [[1, 'C', '/usr/bin/python3']]}, max_sleeps=12, own_app=True),
     {'end': 'still_waiting', 'starts': [], 'jobs': [], 'code': False, 'prestart': False})
case('arm script changed after install: refused by its pin', w(record=DONE, before=['tamper_arm_script']),
     {'end': 'raised', 'starts': [B2], 'code': False, 'prestart': False})
case('start-check script changed after install: refused by its pin', w(record=DONE, before=['tamper_smoke_script']),
     {'end': 'raised', 'starts': [], 'jobs': [], 'code': False, 'prestart': False})

# ---------------------------------------------------------------- 6 control: the defect in v3
case('control, v3: a failed M_X still starts the M_Y sequence', w(version=3, record={'kind': 'finish', 'state': 'run_failed'}, mx='gone'),
     {'starts': [B2, MY], 'jobs': ['smoke/my_r2_b2/code/job_formal_local.py', 'my_r2/code/job_formal_local.py'], 'alerts': []})
case('control, v3: a controlled stop starts the M_Y sequence', w(version=3, record={'kind': 'main', 'terminal': 'controlled_stopped'}, mx='gone'),
     {'starts': [B2, MY], 'alerts': []})
case('control, v3: a reused PID counts as alive', w(version=3, mx='reused', max_sleeps=10), {'end': 'still_waiting', 'starts': [], 'alerts': []})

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


case('start script: passes, three-line record, programs in order', s(), SPASS, good_record())
case('start script: both CPU variables inherited, recorded, unset at entry', s(env={'ATEN_CPU_CAPABILITY': 'default', 'MKL_CBWR': 'COMPATIBLE'}), SPASS,
     good_record('set:default', 'set:COMPATIBLE'))
case('control: the pinned script launches in the same world', s(script='pinned'), dict(SPASS, prestart=False))
new, old = seen_obs['start script: passes, three-line record, programs in order'], seen_obs['control: the pinned script launches in the same world']
bad = [x['case_error'] for x in (new, old) if 'case_error' in x]
if not bad:
    a, b = by_prog(new).get('job_formal_local.py'), by_prog(old).get('job_formal_local.py')
    if not a or not b or not new['deployed'] or new['deployed'] != old['deployed']:
        bad.append('deployed bytes differ')
    else:
        for k in ('argv', 'cwd', 'nice', 'sighup_ignored', 'env'):
            x, y = a[k], b[k]
            if k == 'env':
                x, y = ({q: v for q, v in e.items() if q not in ('_', 'SHLVL')} for e in (x, y))
            if x != y:
                bad.append('%s differs: %r / %r' % (k, x, y))
record('new against pinned script: same deployed bytes, job argv, env, cwd, priority', bad)
new, old = seen_obs['success state, written by the real job main: starts'], seen_obs['start script: passes, three-line record, programs in order']
bad = [x['case_error'] for x in (new, old) if 'case_error' in x]
if not bad:
    jobs = [r for r in new['seen'] if r['prog'] == 'job_formal_local.py']
    if len(jobs) != 2:
        bad.append('jobs %d' % len(jobs))
    else:
        a, b = jobs[-1], by_prog(old)['job_formal_local.py']
        x, y = ({q: v for q, v in r['env'].items() if q not in ('_', 'SHLVL', 'PWD', 'OLDPWD')} for r in (a, b))
        if x != y or a['argv'] != b['argv'] or a['nice'] != b['nice']:
            bad.append('differs: %r / %r' % (x, y))
record('through the watcher against direct: same job argv, env, priority', bad)

DIFFERS = 'the M_Y rebuild differs from 11-22'
for key in ('param_bytes_sha256', 'initial_model_state_sha256', 'torch_state_sha256', 'cpu_capability', 'torch', 'num_threads'):
    case('rebuild %s differs: stop before deploy' % key, s(world={'diag': {key: 1 if key == 'num_threads' else 'other'}}), stop(DIFFERS, True))
case('rebuild state file differs: stop', s(world={'pt_sha': '0' * 64}), stop(DIFFERS, True))
case('rebuild prints no DIAG: stop', s(world={'diag_lines': 0}), stop(DIFFERS, True))
case('rebuild prints two DIAG: stop', s(world={'diag_lines': 2}), stop(DIFFERS, True))
case('rebuild exits 7: stop', s(world={'diag_rc': 7}), stop('rebuild rc 7', True))
case('probe exits 5: stop', s(world={'probe_rc': 5}), stop('CPU probe rc 5', True))
case('probe capability DEFAULT: stop', s(world={'probe_cap': 'DEFAULT'}), stop('CPU state differs from the 11-22 rebuild', True))
case('probe capability AVX512: stop', s(world={'probe_cap': 'AVX512'}), stop('CPU state differs from the 11-22 rebuild', True))
case('probe torch differs: stop', s(world={'probe_torch': '2.11.1+cu128'}), stop('CPU state differs from the 11-22 rebuild', True))
for what in ('diag_changed', 'src_changed', 'input_changed', 'probe_changed'):
    case('%s: stop before the first write' % what, s(before=[what]), stop('a pre-start program or input differs', False))
case('prestart directory exists: stop', s(before=['prestart_exists']), stop('prestart directory exists or cannot be made', True))
case('target directory exists: stop', s(before=['code_exists']),
     {'rc': 3, 'stops': ['STOP: target directory already exists: %s/my_r2/code or %s/my_r2/runtime' % (H, H)], 'jobs': [], 'prestart': False})
case('a link differs: stop', s(before=['link_changed']), stop('a symlink differs', False))
case('H5 mtime differs: stop', s(before=['mtime_changed']), stop('formal H5 size or mtime differs', False))
case('filtered list differs: stop', s(before=['list_changed']), stop('a file_list.pkl differs', False))
case('arm manifest differs: stop', s(before=['manifest_changed']), stop('arm manifest differs', False))
case('other bus: stop', s(world={'bus': '00000000:99:00.0'}), stop('card 1 is on bus 00000000:99:00.0, not 00000000:04:00.0', False))
case('no space: stop', s(world={'avail': 1}), stop('space', False))

# ---------------------------------------------------------------- 8 the installer, unedited, through bash -s as it would be sent


def sha(rel):
    with open(FX + '/' + rel, 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()


FAILED = {'kind': 'finish', 'state': 'run_failed'}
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


case('installer: six files as bound, real watcher at priority 0, holds on failed M_X', i(record=FAILED),
     {'rc': 0, 'stops': [], 'installed': True, 'dry': True, 'watcher_started': True, 'phase': 'held', 'alerts': [ALERT], 'jobs': [], 'code': False, 'prestart': False}, install_bytes)
case('installer: watcher priority is 0 while it waits for a record', i(),
     {'rc': 0, 'stops': [], 'installed': True, 'priority': '0', 'phase': 'waiting_mx_end', 'alerts': [], 'jobs': [], 'code': False}, install_bytes)
case('installer at priority 10: stop', i(nice=10), refused('priority is not 0'))
case('installer: watch4 exists: stop', i(before=['watch4_exists']), refused('%s/ctl/watch4 exists' % H, True))
case('installer: a watcher runs: stop', i(before=['watcher_running']), refused('a watcher is running'))
case("installer: v3's script differs: stop", i(before=['v3_changed']), refused("v3's installed scripts differ"))
for p in ('my_r2/code', 'my_r2/runtime', 'my_r2/prestart', 'smoke/my_r2_b2', 'smoke/my_r2_b3'):
    case('installer: %s exists: stop' % p, i(before=['exists:' + p]), {'rc': 3, 'stops': ['STOP: %s exists' % p], 'watch4': False, 'watcher_started': False, 'jobs': []})
case('installer: nvidia-smi fails: stop', i(world={'smi_fail': True}), refused('nvidia-smi'))

print('REHEARSAL cases=%d failed=%d' % (count['n'], count['failed']))
sys.exit(1 if count['failed'] else 0)
