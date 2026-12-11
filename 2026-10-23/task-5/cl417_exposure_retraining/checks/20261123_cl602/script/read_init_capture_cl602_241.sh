nvidia-smi < /dev/null
echo "R_NVSMI_RC=$?"
# CL602 (CL417): read-only reading of the init-weight captures of the two replays and of how each replay ended.  Built by
# build_init_read_cl602.py; sent once by send_one.py.  It creates or changes no file and signals nothing.  No here-document: the Python
# program is the rest of this stream, which bash has not read yet, so nothing goes to a temporary file.
echo "R_BEGIN cl602-initread date=$(date -Is < /dev/null) host=$(hostname < /dev/null) shell_pid=$$ bash=$BASH_VERSION"
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
exec nice -n 19 env CUDA_VISIBLE_DEVICES= "$PY" -I -B -
# CL602 Python part: read-only; standard library only; no tensor is loaded.
import hashlib, json, os, sys, time, traceback

T0 = time.time()
H = '/home/thsxw/cl417_exposure'
HOOK_SHA = 'fe9d1bd84be899124fff1b731889e4f78f5928ea5e4aa7a87f8f65b7cbb326f9'
STOPW_SHA = '8c23445af8a6ba51ae7b041430a9c9c60971ef8f2e40e94e1fac659369d01df6'
ARMS = (('mx', H + '/mx_rp1', 'cl417-mx-s20261007-rp1'),
        ('my', H + '/my_rp1', 'cl417-my-s20261007-rp1'))
USERBASE_FILES = ['lib/python3.10/site-packages/usercustomize.py']
CAPTURE_FILES = ['init_capture.json', 'initial_model_state.pt', 'param_sha.json']
RECORD_FIELDS = ('schema', 'hook_sha256', 'param_bytes_sha256', 'initial_model_state_sha256', 'entries', 'devices', 'dtypes', 'model_class',
                 'rng_before', 'rng_after', 'rng_unchanged', 'pid', 'argv', 'time_unix_start', 'time_unix_end')
JSON_CAP = 1 << 26


def say(*parts):
    print('|'.join(str(p) for p in parts), flush=True)


def js(x, cap=600):
    s = json.dumps(x, sort_keys=True, default=repr)
    return s if len(s) <= cap else s[:cap] + '...(%d chars, sha256 %s)' % (len(s), hashlib.sha256(s.encode()).hexdigest())


def sha_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for block in iter(lambda: f.read(1 << 20), b''):
            h.update(block)
    return h.hexdigest()


def load_json(path):
    if os.path.getsize(path) > JSON_CAP:
        raise RuntimeError('%s is larger than %d bytes' % (path, JSON_CAP))
    with open(path, 'rb') as f:
        return json.loads(f.read().decode('utf-8'))


def tree(root):
    out = []
    for d, dirs, files in os.walk(root):
        dirs.sort()
        for n in sorted(files):
            out.append(os.path.relpath(os.path.join(d, n), root))
    return out


def part(name, fn):
    try:
        fn()
    except Exception as exc:
        say('X_ERROR', name, 'observed=%s %s' % (type(exc).__name__, str(exc)[:300].replace('\n', ' ')), 'expected=no error',
            traceback.format_exc().strip().split('\n')[-1][:300])


def hook_part(arm, base):
    ub = base + '/cl602/userbase'
    if not os.path.isdir(ub):
        say('C_USERBASE', arm, 'observed=absent', 'expected=%s' % js(USERBASE_FILES))
        return
    say('C_USERBASE', arm, 'observed=%s' % js(tree(ub)), 'expected=%s' % js(USERBASE_FILES))
    p = ub + '/' + USERBASE_FILES[0]
    say('C_HOOK_FILE', arm, 'observed=%s' % (sha_file(p) if os.path.isfile(p) else 'absent'), 'expected=%s' % HOOK_SHA)
    p = base + '/cl602/stop_after_epoch1.py'
    say('C_STOPW_FILE', arm, 'observed=%s' % (sha_file(p) if os.path.isfile(p) else 'absent'), 'expected=%s' % STOPW_SHA)


def capture_part(arm, base):
    cd = base + '/cl602/capture'
    if not os.path.isdir(cd):
        say('C_CAPTURE_FILES', arm, 'observed=absent', 'expected=%s' % js(CAPTURE_FILES))
        return
    names = sorted(os.listdir(cd))
    say('C_CAPTURE_FILES', arm, 'observed=%s' % js(names), 'expected=%s' % js(CAPTURE_FILES))
    for n in names:
        p = os.path.join(cd, n)
        if os.path.isfile(p) and not os.path.islink(p):
            say('C_FILE', arm, n, 'observed=bytes %d sha256 %s' % (os.path.getsize(p), sha_file(p)), 'expected=a regular file')
        else:
            say('C_FILE', arm, n, 'observed=not a regular file', 'expected=a regular file')
    p = os.path.join(cd, 'init_capture.json')
    if os.path.isfile(p):
        rec = load_json(p)
        for fld in RECORD_FIELDS:
            say('C_RECORD', arm, fld, 'observed=%s' % js(rec.get(fld, '<missing>'), 4000), 'expected=judged on this PC')
        say('C_RECORD_KEYS', arm, 'observed=%s' % js(sorted(rec)), 'expected=recorded')
    p = os.path.join(cd, 'param_sha.json')
    if os.path.isfile(p):
        params = load_json(p)
        canon = hashlib.sha256(json.dumps(params, sort_keys=True).encode()).hexdigest()
        say('C_RECOMPUTE', arm, 'observed=param_bytes_sha256 %s entries %d' % (canon, len(params)),
            'expected=equal to the record (sha256 of json.dumps(per-entry SHAs, sort_keys=True), diag_init.py:40)')
        for k in sorted(params):
            say('C_PARAM', arm, k, 'observed=%s' % params[k], 'expected=recorded')


def run_part(arm, base, rid):
    p = base + '/code/job/terminal.json'
    if os.path.isfile(p):
        t = load_json(p)
        res = t.get('result') if isinstance(t.get('result'), dict) else {}
        say('C_TERMINAL', arm, 'observed=state %s terminal_state %s' % (t.get('state'), res.get('terminal_state')),
            'expected=state completed_controlled_stopped terminal_state controlled_stopped', 'reason %s' % js(t.get('reason'), 400))
    else:
        say('C_TERMINAL', arm, 'observed=absent', 'expected=state completed_controlled_stopped terminal_state controlled_stopped')
    p = '%s/runtime/%s/RUN_LINEAGE.jsonl' % (base, rid)
    if os.path.isfile(p):
        with open(p, 'rb') as f:
            rows = [json.loads(ln) for ln in f if ln.endswith(b'\n')]
        starts = [r for r in rows if r.get('kind') == 'run_start']
        cks = [[r.get('epoch'), r.get('global_step')] for r in rows if r.get('kind') == 'checkpoint_complete']
        say('C_LINEAGE', arm, 'observed=run_start %d checkpoint_complete %s' % (len(starts), js(cks)),
            'expected=run_start 1, checkpoint_complete at epoch 1 only', 'run_start %s' % js(starts, 800))
    else:
        say('C_LINEAGE', arm, 'observed=absent', 'expected=run_start 1, checkpoint_complete at epoch 1 only')
    p = base + '/cl602/stop_writer.log'
    if os.path.isfile(p):
        with open(p, 'rb') as f:
            lines = f.read().decode('utf-8', 'replace').split('\n')
        for ln in lines:
            if ln:
                say('C_STOP_LOG', arm, 'observed=%s' % ln[:1500], 'expected=one start line and one placed line with nlink=1 same=True')
    else:
        say('C_STOP_LOG', arm, 'observed=absent', 'expected=one start line and one placed line with nlink=1 same=True')


say('R_PY', 'observed=python %s pid %d nice %d CUDA_VISIBLE_DEVICES=%r' % (sys.version.split()[0], os.getpid(), os.nice(0), os.environ.get('CUDA_VISIBLE_DEVICES')),
    "expected=nice 19, CUDA_VISIBLE_DEVICES=''")
for arm, base, rid in ARMS:
    if not os.path.isdir(base):
        say('C_BASE', arm, base, 'observed=absent', 'expected=exists (absent is a result)')
        continue
    say('C_BASE', arm, base, 'observed=exists', 'expected=exists')
    part('C hook %s' % arm, lambda: hook_part(arm, base))
    part('C capture %s' % arm, lambda: capture_part(arm, base))
    part('C run %s' % arm, lambda: run_part(arm, base, rid))
say('R_END', 'observed=elapsed_s %.1f' % (time.time() - T0), 'expected=the end is reached')
