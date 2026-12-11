"""r3 (supersedes build_init_records_cl612_r2.py, which stays with its record compare_build_02; review records/review_01, judges F8, F13,
F15; revision r3): the marker is 'R_BEGIN cl612-initrecords-r3' (a judge can tell which reader wrote an output); I_FIELD also prints
non_persistent_buffers and enforced (revision r3); I_FORWARD_FILE prints the first-forward file's bytes and SHA-256 (its event's
record_sha256 is checked against it); I_STATE_ZIP prints the member names of initial_model_state.pt read with the standard zipfile module
(the archive name torch.save gave it), or 'not a zip file'; I_BUDGET prints each initial_state row whole.  Read r3 for r2 below.

CL612 section 3.4 (third item) and SUPPLEMENT_01 item 4: build read_init_records_cl612_r2_241.sh, one read-only script for 241 that
prints what the revised entry recorded in each formal run (v3, M_Y) and the facts needed to check it; judged on this PC by
judge_init_records_cl612.py against each other and against the 11-22 rebuild.
r2 (supersedes build_init_records_cl612.py, which stays with its record compare_build_01): it was written before the revision's r2 added
the first-forward check; r2 also prints initial_state_first_forward.json (I_FORWARD), the batch-start record's allocation counts
(I_FIELD cuda_allocations) and the initial_state_first_forward event rows.

Same shape as the CL587 builder r2: bash header (nvidia-smi first, one marker line, then `exec nice -n 19 env CUDA_VISIBLE_DEVICES= "$PY" -I -B -`)
and the Python program as the rest of the stream.  The program imports no torch; it opens only files under the two runs' own output roots,
named explicitly (RUN_LINEAGE.jsonl, then runs/<run_id>/ of the single run_start row: initial_state_record.json, initial_model_state.pt,
run_events.jsonl, budget_log.jsonl), and lists only that run folder's names.  Every line is printed observed beside expected.
Writes one new file; sends nothing; applies ssh_log.py's DENY and rm rules to the result.

usage: python -I -B build_init_records_cl612_r2.py OUT"""
import hashlib, importlib.util, sys

T5 = 'D:/Codex/2026-10-23/task-5/'
V2START = T5 + 'cl417_exposure_retraining/launch/out_r2/241/00000000_04_00.0/cl417-mx-s20261007-v2/start_241.sh'
WRAPPER = T5 + 'cl131_post_seed2_tools/phase_b/ssh_log.py'
WANT = {V2START: '152f35991664a0a9319e4b0ae5753377777d62d9c7dda6d93f995a6cb508126e',
        WRAPPER: 'a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'}
sha = lambda b: hashlib.sha256(b).hexdigest()
raw = {}
for p, h in WANT.items():
    with open(p, 'rb') as f:
        raw[p] = f.read()
    if sha(raw[p]) != h:
        sys.exit('STOP: %s is not %s' % (p, h))
py_line = raw[V2START].decode('utf-8').split('\n')[8]
if py_line != 'PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python':
    sys.exit('STOP: start:9 is not the PY line')

HEADER = r'''nvidia-smi < /dev/null
echo "R_NVSMI_RC=$?"
# CL612 (CL417): read-only print of the initial-state records of the two formal runs (v3, M_Y).  Built by build_init_records_cl612_r3.py;
# sent once by send_one.py.  It creates or changes no file and signals nothing.  No here-document: the Python program is the rest of this
# stream, which bash has not read yet, so nothing goes to a temporary file.
echo "R_BEGIN cl612-initrecords-r3 date=$(date -Is < /dev/null) host=$(hostname < /dev/null) shell_pid=$$ bash=$BASH_VERSION"
__PYLINE__
exec nice -n 19 env CUDA_VISIBLE_DEVICES= "$PY" -I -B -
'''

BODY = r'''# CL612 Python part: read-only; standard library only; explicit paths only.
import hashlib, json, os, sys, time, traceback, zipfile

T0 = time.time()
H = '/home/thsxw/cl417_exposure'
ARMS = (('v3', H + '/mx_r3/runtime/cl417-mx-s20261007-v3'),
        ('my', H + '/my_r3/runtime/cl417-my-s20261007-v3'))
CAP = 1 << 26


def say(*parts):
    print('|'.join(str(p) for p in parts), flush=True)


def js(x, cap=4000):
    s = json.dumps(x, sort_keys=True, default=repr)
    return s if len(s) <= cap else s[:cap] + '...(%d chars, sha256 %s)' % (len(s), hashlib.sha256(s.encode()).hexdigest())


def sha_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for block in iter(lambda: f.read(1 << 20), b''):
            h.update(block)
    return h.hexdigest()


def jsonl(path):
    if os.path.getsize(path) > CAP * 4:
        raise RuntimeError('%s is too large' % path)
    with open(path, 'rb') as f:
        return [json.loads(line) for line in f if line.endswith(b'\n')]


def part(name, fn):
    try:
        fn()
    except Exception as exc:
        say('X_ERROR', name, 'observed=%s %s' % (type(exc).__name__, str(exc)[:300].replace('\n', ' ')), 'expected=no error',
            traceback.format_exc().strip().split('\n')[-1][:300])


def arm(tag, root):
    if not os.path.isdir(root):
        say('I_ROOT', tag, root, 'observed=absent', 'expected=exists')
        return
    say('I_ROOT', tag, root, 'observed=exists', 'expected=exists')
    starts = [r for r in jsonl(os.path.join(root, 'RUN_LINEAGE.jsonl')) if r.get('kind') == 'run_start']
    say('I_RUN_START', tag, 'observed=%d %s' % (len(starts), js([r.get('run_id') for r in starts])), 'expected=1')
    if len(starts) != 1:
        return
    run_dir = os.path.join(root, 'runs', starts[0]['run_id'])
    say('I_RUN_DIR', tag, run_dir, 'observed=%s' % js(sorted(os.listdir(run_dir)) if os.path.isdir(run_dir) else 'absent'),
        'expected=contains initial_model_state.pt and initial_state_record.json')
    p = os.path.join(run_dir, 'initial_state_record.json')
    if not os.path.isfile(p):
        say('I_RECORD', tag, 'observed=absent', 'expected=present')
        return
    if os.path.getsize(p) > CAP:
        raise RuntimeError('record too large')
    data = open(p, 'rb').read()
    rec = json.loads(data.decode('utf-8'))
    say('I_RECORD', tag, 'observed=bytes %d sha256 %s' % (len(data), hashlib.sha256(data).hexdigest()), 'expected=present')
    for key in ('schema', 'revision', 'where', 'position', 'objects', 'param_bytes_sha256', 'entry_count', 'state_file', 'rng_before', 'rng_after',
                'rng_unchanged', 'cuda_allocations', 'non_persistent_buffers', 'enforced'):
        say('I_FIELD', tag, key, 'observed=%s' % js(rec.get(key, '<missing>')), 'expected=judged on this PC')
    build = rec.get('build_point') or {}
    say('I_BUILD', tag, 'observed=%s' % js({k: v for k, v in build.items() if k != 'entry_sha256'}), 'expected=equal_to_first_pass true')
    entries = rec.get('entries') or []
    for e in entries:
        say('I_ENTRY', tag, e.get('name'), 'observed=%s' % js({k: e.get(k) for k in ('kind', 'shape', 'dtype', 'device', 'sha256')}), 'expected=recorded')
    recomputed = hashlib.sha256(json.dumps(dict((e['name'], e['sha256']) for e in entries), sort_keys=True).encode()).hexdigest()
    say('I_RECOMPUTE', tag, 'observed=%s entries %d' % (recomputed, len(entries)), 'expected=the recorded param_bytes_sha256')
    bsha = build.get('entry_sha256') or {}
    say('I_BUILD_RECOMPUTE', tag, 'observed=%s entries %d' % (hashlib.sha256(json.dumps(bsha, sort_keys=True).encode()).hexdigest(), len(bsha)),
        'expected=the build_point param_bytes_sha256')
    sp = os.path.join(run_dir, 'initial_model_state.pt')
    say('I_STATE_FILE', tag, 'observed=%s' % ('bytes %d sha256 %s' % (os.path.getsize(sp), sha_file(sp)) if os.path.isfile(sp) else 'absent'),
        'expected=the recorded state_file bytes and sha256')
    try:
        with zipfile.ZipFile(sp) as z:
            names = z.namelist()
        say('I_STATE_ZIP', tag, 'observed=%s' % js(names), 'expected=the member names torch.save wrote (recorded)')
    except (zipfile.BadZipFile, OSError) as exc:
        say('I_STATE_ZIP', tag, 'observed=not a zip file: %s' % str(exc)[:200], 'expected=the member names torch.save wrote (recorded)')
    events = jsonl(os.path.join(run_dir, 'run_events.jsonl'))
    ev = [r for r in events if r.get('kind') == 'initial_state_recorded']
    say('I_EVENT', tag, 'observed=%d %s' % (len(ev), js(ev)), 'expected=1 row with the recorded digests')
    ev = [r for r in events if r.get('kind') == 'initial_state_first_forward']
    say('I_FORWARD_EVENT', tag, 'observed=%d %s' % (len(ev), js(ev)), 'expected=1 row with the first-forward digest')
    p = os.path.join(run_dir, 'initial_state_first_forward.json')
    if os.path.isfile(p) and os.path.getsize(p) <= CAP:
        fdata = open(p, 'rb').read()
        say('I_FORWARD_FILE', tag, 'observed=bytes %d sha256 %s' % (len(fdata), hashlib.sha256(fdata).hexdigest()), 'expected=present')
        fwd = json.loads(fdata.decode('utf-8'))
        say('I_FORWARD', tag, 'observed=%s' % js(fwd, 8000), 'expected=equal_to_batch_start true, rng_equal_to_batch_start_after true, global_step 0')
    else:
        say('I_FORWARD', tag, 'observed=absent', 'expected=present')
    rows = [r for r in jsonl(os.path.join(run_dir, 'budget_log.jsonl')) if r.get('epoch') == 'initial_state']
    say('I_BUDGET', tag, 'observed=%s' % js(rows), 'expected=before_save, then after_save passed with the state file sha256')


say('R_PY', 'observed=python %s pid %d nice %d CUDA_VISIBLE_DEVICES=%r' % (sys.version.split()[0], os.getpid(), os.nice(0), os.environ.get('CUDA_VISIBLE_DEVICES')),
    "expected=nice 19, CUDA_VISIBLE_DEVICES=''")
for tag, root in ARMS:
    part('I %s' % tag, lambda: arm(tag, root))
say('R_END', 'observed=elapsed_s %.1f' % (time.time() - T0), 'expected=the end is reached')
'''

text = HEADER.replace('__PYLINE__', py_line) + BODY
data = text.encode('ascii')
spec = importlib.util.spec_from_file_location('ssh_log', WRAPPER)
W = importlib.util.module_from_spec(spec)
spec.loader.exec_module(W)
deny = sorted(set(m.group(0) for m in W.DENY.finditer(text)))
rms = W.RM.findall(text)
with open(sys.argv[1], 'xb') as f:
    f.write(data)
print('PY %s' % py_line)
print('WRAPPER_RULES deny=%s rm=%s' % (deny, rms))
print('SCRIPT %s bytes=%d sha256=%s' % (sys.argv[1], len(data), sha(data)))
sys.exit(0 if not deny and not rms else 4)
