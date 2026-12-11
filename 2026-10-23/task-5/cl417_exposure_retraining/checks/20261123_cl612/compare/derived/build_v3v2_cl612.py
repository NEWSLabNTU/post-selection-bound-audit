"""CL587 section 2: build mx_replication_241.sh, the one read-only script for 241.

The script is a short bash header (nvidia-smi first, one marker line, then `exec nice -n 19 env CUDA_VISIBLE_DEVICES= "$PY" -I -B -`) followed
by the Python program as the rest of the same stream: bash reads a script from a pipe one byte at a time, so Python reads exactly the text
after the exec line.  No here-document, so no temporary file on 241.
Copied byte for byte from compare_runs.py (9b7b89ca..., checked here): VOLATILE_PATHS (line 23), MAX_DIFFS (28), _is_tensor, _is_ndarray,
_is_np_scalar, _tensor_bytes (31-45), deep_compare (48-101).  PY is start_241.sh line 9 of M_X v2 (152f3599..., checked here).
Writes one new file; sends nothing; applies ssh_log.py's DENY and rm rules to the result.
r2 (review wf_2a0e7686-824, S3 and S9; supersedes build_replication_cl587.py, which stays): every output line states observed beside
expected; part A runs each WD in its own guarded part, so one failure cannot take the later runs' inventory with it.

usage: python -I -B build_replication_cl587_r2.py OUT"""
import hashlib, importlib.util, sys

T5 = 'D:/Codex/2026-10-23/task-5/'
CMP = T5 + 'cl117_port_entry/rev11/src/compare_runs.py'
V2START = T5 + 'cl417_exposure_retraining/launch/out_r2/241/00000000_04_00.0/cl417-mx-s20261007-v2/start_241.sh'
WRAPPER = T5 + 'cl131_post_seed2_tools/phase_b/ssh_log.py'
WANT = {CMP: '9b7b89cae402987851f33df12a0b2bcf426bba74669db3a2a59cc420a390e5c5',
        V2START: '152f35991664a0a9319e4b0ae5753377777d62d9c7dda6d93f995a6cb508126e',
        WRAPPER: 'a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'}
COPIED = ((23, 23), (28, 28), (31, 45), (48, 101))
sha = lambda b: hashlib.sha256(b).hexdigest()
raw = {}
for p, h in WANT.items():
    with open(p, 'rb') as f:
        raw[p] = f.read()
    if sha(raw[p]) != h:
        sys.exit('STOP: %s is not %s' % (p, h))
cmp_lines = raw[CMP].decode('utf-8').split('\n')
blocks = ['\n'.join(cmp_lines[a - 1:b]) for a, b in COPIED]
py_line = raw[V2START].decode('utf-8').split('\n')[8]
if py_line != 'PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python':
    sys.exit('STOP: start:9 is not the PY line')

HEADER = r'''nvidia-smi < /dev/null
echo "R_NVSMI_RC=$?"
# CL612 (CL417): read-only, bit-exact comparison of v3 with v2 on 241.  Built by build_v3v2_cl612.py (derived from CL587 r2).
# It creates or changes no file and signals nothing.  No here-document: the Python program is the rest of this stream, which bash has not read
# yet (from a pipe bash reads its script one byte at a time), so nothing goes to a temporary file.
echo "R_BEGIN cl587 date=$(date -Is < /dev/null) host=$(hostname < /dev/null) shell_pid=$$ bash=$BASH_VERSION"
__PYLINE__
exec nice -n 19 env CUDA_VISIBLE_DEVICES= "$PY" -I -B -
'''

BODY = r'''# CL587 Python part: read-only.  Opens files for reading only; the logs of M_X v2 that grow (step and exposure) are read only through their first K lines.
import gc, hashlib, json, numbers, os, struct, sys, time, traceback

T0 = time.time()
CK_BUDGET_S = 2400
H = '/home/thsxw/cl417_exposure'
RUNS = (('v3', H + '/mx_r3/runtime', 'cl417-mx-s20261007-v3'),
        ('v2', H + '/mx_r2/runtime', 'cl417-mx-s20261007-v2'))
PAIRS = (('v3', 'v2'),)
GROWING = ('v3',)
FILES4 = ('step_log_rank0.jsonl', 'exposure_rank0.jsonl', 'run_events.jsonl', 'sample_manifest.jsonl')
STREAM_ONLY = ('step_log_rank0.jsonl', 'exposure_rank0.jsonl')
LINEAGE = 'RUN_LINEAGE.jsonl'


def say(*parts):
    print('|'.join(str(p) for p in parts), flush=True)


def js(x, cap=400):
    s = json.dumps(x, sort_keys=True, default=repr)
    return s if len(s) <= cap else s[:cap] + '...(%d chars, sha256 %s)' % (len(s), hashlib.sha256(s.encode()).hexdigest())


# ---- copied byte for byte from compare_runs.py (9b7b89ca...), lines 23, 28, 31-45, 48-101 ----
__COPIED__
# ---- end of the copied lines ----


def lines_of(path):
    """Complete lines (ending in a newline) and whether a partial last line follows them."""
    n, partial = 0, False
    with open(path, 'rb') as f:
        for line in f:
            if line.endswith(b'\n'):
                n += 1
            else:
                partial = True
    return n, partial


def jsonl(path):
    with open(path, 'rb') as f:
        return [json.loads(line) for line in f if line.endswith(b'\n')]


def mem_available():
    with open('/proc/meminfo') as f:
        for line in f:
            if line.startswith('MemAvailable:'):
                return int(line.split()[1]) * 1024
    return 0


def part(name, fn):
    try:
        fn()
    except Exception as exc:
        say('X_ERROR', name, 'observed=%s %s' % (type(exc).__name__, str(exc)[:300].replace('\n', ' ')), 'expected=no error',
            traceback.format_exc().strip().split('\n')[-1][:300])


info = {}


def part_a():
    for tag, wd, rid in RUNS:
        part('A %s' % tag, lambda: inventory(tag, wd, rid))


def inventory(tag, wd, rid):
    if True:
        if not os.path.isdir(wd):
            say('A_WD', tag, wd, 'observed=absent', 'expected=exists (absent is a result)')
            return
        say('A_WD', tag, wd, 'observed=exists', 'expected=exists')
        names = sorted(os.listdir(wd))
        say('A_IDENTITY_DIRS', tag, 'observed=%s' % js(names), 'expected=contains %s' % rid)
        for name in names:
            root = os.path.join(wd, name)
            runs = os.path.join(root, 'runs')
            run_dirs = sorted(os.listdir(runs)) if os.path.isdir(runs) else []
            say('A_RUN_DIRS', tag, name, 'observed=%s' % js(run_dirs), 'expected=one run folder')
            with_log = []
            for rd in run_dirs:
                for fn in FILES4:
                    p = os.path.join(runs, rd, fn)
                    if not os.path.isfile(p):
                        say('A_FILE', tag, name, rd, fn, 'observed=absent', 'expected=present')
                        continue
                    size = os.path.getsize(p)
                    if tag in GROWING and fn in STREAM_ONLY:
                        say('A_FILE', tag, name, rd, fn, 'observed=bytes %d' % size, 'expected=present',
                            'lines not counted (read only through the first K lines)')
                    else:
                        n, partial = lines_of(p)
                        say('A_FILE', tag, name, rd, fn, 'observed=bytes %d complete_lines %d partial_tail %s' % (size, n, partial), 'expected=present')
                if os.path.isfile(os.path.join(runs, rd, 'step_log_rank0.jsonl')):
                    with_log.append(rd)
            lin = os.path.join(root, LINEAGE)
            ck = {}
            if os.path.isfile(lin):
                rows = jsonl(lin)
                cks = [r for r in rows if r.get('kind') == 'checkpoint_complete']
                say('A_LINEAGE', tag, name, 'observed=rows %d checkpoint_complete %d' % (len(rows), len(cks)), 'expected=present')
                for r in cks:
                    p = str(r.get('checkpoint_path'))
                    there = os.path.isfile(p)
                    say('A_CKPT', tag, name, 'epoch %s' % r.get('epoch'), 'global_step %s' % r.get('global_step'), p,
                        'recorded_sha256 %s' % r.get('checkpoint_sha256'), 'observed=%s' % ('exists bytes %d' % os.path.getsize(p) if there else 'absent'),
                        'expected=exists')
                    ck.setdefault(r.get('epoch'), []).append(p)
                    CK_RECORDED[p] = r.get('checkpoint_sha256')  # CL612: the lineage row's digest of this file
            else:
                say('A_LINEAGE', tag, name, 'observed=absent', 'expected=present')
            if name == rid:
                info[tag] = {'with_log': with_log, 'runs': runs, 'ck': ck}


CK_RECORDED = {}


def ck_sha_ok(pair, e, pa, pb):
    """CL612: hash both files and compare with their lineage rows before anything is loaded."""
    ok = True
    for side, p in (("a", pa), ("b", pb)):
        h = hashlib.sha256()
        with open(p, "rb") as f:
            for block in iter(lambda: f.read(1 << 24), b""):
                h.update(block)
        got, want = h.hexdigest(), CK_RECORDED.get(p)
        say("B_CK_SHA", "E5", pair, "epoch %s" % e, side, p, "observed=%s" % got, "expected=%s" % want, "match" if got == want else "MISMATCH")
        ok &= got == want
    return ok


def pick(tag):
    d = info.get(tag)
    if d is None:
        return None, 'no identity folder %s' % dict((t, r) for t, _, r in RUNS)[tag]
    if len(d['with_log']) != 1:
        return None, 'run folders with a step log: %d, not 1' % len(d['with_log'])
    return os.path.join(d['runs'], d['with_log'][0]), None


def compare_events(pair, ra, rb):
    ea = jsonl(os.path.join(ra, 'run_events.jsonl'))
    eb = jsonl(os.path.join(rb, 'run_events.jsonl'))
    for kind, fields, item in (('seeded', ('seed', 'python_state_sha256', 'numpy_state_sha256', 'torch_state_sha256'), 'E1'),
                               ('dataset_built', ('manifest_sha256', 'samples'), 'E2'),
                               ('shuffle_trace', ('numpy_state_before_build', 'calls'), 'E2')):
        xa = [e for e in ea if e.get('kind') == kind]
        xb = [e for e in eb if e.get('kind') == kind]
        if len(xa) != 1 or len(xb) != 1:
            say('B_EVENT', item, pair, kind, 'observed=count a %d b %d' % (len(xa), len(xb)), 'expected=one each')
            continue
        for fld in fields:
            va, vb = xa[0].get(fld, '<missing>'), xb[0].get(fld, '<missing>')
            say('B_EVENT', item, pair, kind, fld, 'observed=%s' % ('equal' if va == vb and va != '<missing>' else 'DIFFERENT'),
                'expected=equal', 'a=%s' % js(va, 200), 'b=%s' % js(vb, 200))


def compare_rows(pair, item, fn, ra, rb, a_tag, b_tag, show_values):
    pa, pb = os.path.join(ra, fn), os.path.join(rb, fn)
    if not (os.path.isfile(pa) and os.path.isfile(pb)):
        say('B_ROWS', item, pair, fn, 'observed=a file is absent', 'expected=both present')
        return
    if a_tag in GROWING and b_tag in GROWING:
        raise RuntimeError('both sides grow')
    static = pa if a_tag not in GROWING else pb
    k_static, partial = lines_of(static)
    k = k_static
    equal, first, span = 0, None, [None, None]
    with open(pa, 'rb') as fa, open(pb, 'rb') as fb:
        for i in range(k_static):
            la, lb = fa.readline(), fb.readline()
            if not (la.endswith(b'\n') and lb.endswith(b'\n')):
                k = i
                break
            x, y = json.loads(la), json.loads(lb)
            span[1] = (x.get('epoch'), x.get('batch_idx'))
            if span[0] is None:
                span[0] = span[1]
            if x == y:
                equal += 1
            elif first is None:
                keys = sorted(q for q in set(x) | set(y) if x.get(q) != y.get(q))
                first = (i, keys, {q: x.get(q) for q in keys}, {q: y.get(q) for q in keys})
    say('B_ROWS', item, pair, fn, 'K %d (complete lines of the shorter side; static side %d, partial tail %s)' % (k, k_static, partial),
        'observed=equal rows %d of %d' % (equal, k), 'expected=all %d equal' % k,
        'first compared row (epoch, batch_idx) %s, last %s' % (js(span[0]), js(span[1])))
    if first is not None:
        if show_values:
            say('B_FIRST_DIFF', item, pair, fn, 'observed=row %d' % first[0], 'expected=none', 'fields %s' % js(first[1]),
                'a=%s' % js(first[2], 1500), 'b=%s' % js(first[3], 1500))
        else:
            say('B_FIRST_DIFF', item, pair, fn, 'observed=row %d' % first[0], 'expected=none')
    else:
        say('B_FIRST_DIFF', item, pair, fn, 'observed=none', 'expected=none')


def compare_checkpoints(pair, a_tag, b_tag):
    ca, cb = info[a_tag]['ck'], info[b_tag]['ck']
    common = sorted(e for e in set(ca) & set(cb) if len(ca[e]) == 1 and len(cb[e]) == 1 and os.path.isfile(ca[e][0]) and os.path.isfile(cb[e][0]) and ck_sha_ok(pair, e, ca[e][0], cb[e][0]))
    say('B_CK_EPOCHS', 'E5', pair, 'observed=%s' % js(common), 'expected=at least one epoch',
        'epochs with exactly one complete checkpoint on both sides and both files present')
    if not common:
        return
    import torch
    say('B_CK_TORCH', 'E5', pair, 'observed=torch %s CUDA_VISIBLE_DEVICES=%r' % (torch.__version__, os.environ.get('CUDA_VISIBLE_DEVICES')),
        "expected=torch imports with CUDA_VISIBLE_DEVICES=''")
    for n, e in enumerate(common):
        if time.time() - T0 > CK_BUDGET_S:
            say('B_CK_SKIP', 'E5', pair, 'observed=time budget %d s passed; not compared: epochs %s' % (CK_BUDGET_S, js(common[n:])), 'expected=no skip')
            return
        pa, pb = ca[e][0], cb[e][0]
        sa, sb, mem = os.path.getsize(pa), os.path.getsize(pb), mem_available()
        say('B_CK_SIZES', 'E5', pair, 'epoch %s' % e, 'observed=a_bytes %d b_bytes %d mem_available %d' % (sa, sb, mem),
            'expected=each file at most a quarter of mem_available')
        if sa > mem / 4 or sb > mem / 4:
            say('B_CK_SKIP', 'E5', pair, 'observed=a file is larger than a quarter of the available memory; checkpoint part skipped from epoch %s' % e,
                'expected=no skip')
            return
        try:
            a = torch.load(pa, map_location='cpu', weights_only=False)
            b = torch.load(pb, map_location='cpu', weights_only=False)
        except Exception as exc:
            say('B_CK_SKIP', 'E5', pair, 'observed=epoch %s load failed: %s %s; checkpoint part skipped' % (e, type(exc).__name__, str(exc)[:300].replace('\n', ' ')),
                'expected=no skip')
            return
        diffs = deep_compare(a, b)
        say('B_CK', 'E5', pair, 'epoch %s' % e, 'observed=differences %d' % len(diffs), 'expected=0')
        for d in diffs[:5]:
            say('B_CK_DIFF', 'E5', pair, 'epoch %s' % e, 'observed=%s' % js(d, 600), 'expected=none')
        say('B_CK_DIFF_PATHS', 'E5', pair, 'epoch %s' % e, 'observed=%s' % js([d.get('path') for d in diffs], 20000), 'expected=[]')
        del a, b, diffs
        gc.collect()


def part_b():
    for a_tag, b_tag in PAIRS:
        pair = '%s-%s' % (a_tag, b_tag)
        ra, why_a = pick(a_tag)
        rb, why_b = pick(b_tag)
        if ra is None or rb is None:
            say('B_PAIR', pair, 'observed=not compared: %s' % '; '.join(w for w in (why_a, why_b) if w), 'expected=both sides present')
            continue
        say('B_PAIR', pair, 'observed=compared', 'expected=both sides present', 'a %s' % ra, 'b %s' % rb)
        part('B1-B2 %s' % pair, lambda: compare_events(pair, ra, rb))
        part('B3 %s' % pair, lambda: compare_rows(pair, 'E3', 'step_log_rank0.jsonl', ra, rb, a_tag, b_tag, True))
        part('B4 %s' % pair, lambda: compare_rows(pair, 'E4', 'exposure_rank0.jsonl', ra, rb, a_tag, b_tag, False))
        part('B5 %s' % pair, lambda: compare_checkpoints(pair, a_tag, b_tag))


say('R_PY', 'observed=python %s pid %d nice %d CUDA_VISIBLE_DEVICES=%r' % (sys.version.split()[0], os.getpid(), os.nice(0), os.environ.get('CUDA_VISIBLE_DEVICES')),
    "expected=nice 19, CUDA_VISIBLE_DEVICES=''")
part('A', part_a)
part('B', part_b)
say('R_END', 'observed=elapsed_s %.1f' % (time.time() - T0), 'expected=the end is reached')
'''

text = HEADER.replace('__PYLINE__', py_line) + BODY.replace('__COPIED__', '\n\n\n'.join(blocks))
data = text.encode('ascii')
spec = importlib.util.spec_from_file_location('ssh_log', WRAPPER)
W = importlib.util.module_from_spec(spec)
spec.loader.exec_module(W)
deny = sorted(set(m.group(0) for m in W.DENY.finditer(text)))
rms = W.RM.findall(text)
with open(sys.argv[1], 'xb') as f:
    f.write(data)
for (a, b), blk in zip(COPIED, blocks):
    print('COPIED compare_runs.py:%d-%d sha256=%s' % (a, b, sha(blk.encode('utf-8'))))
print('PY %s' % py_line)
print('WRAPPER_RULES deny=%s rm=%s' % (deny, rms))
print('SCRIPT %s bytes=%d sha256=%s' % (sys.argv[1], len(data), sha(data)))
sys.exit(0 if not deny and not rms else 4)
