"""CL522 section 3 items 2 and 3: run the real v3.1 freeze-and-configure code on a stand-in tree; trace file use; see which path enters which digest.

usage: python s09_path_trace_v1.py NEW_DIR_NAME_UNDER_records
Real code executed, text unchanged in the baseline: formal_daemon_v3_1.py prepare() and checked_run() and spawn(), make_frozen.py,
make_config.py, entry_samples.manifest_bytes, entry_checkpoint.binding_config_sha256.
Stand-ins: the file system (every /home and /tmp3 path maps below NEW_DIR; the cl464 code and venv files that are only hashed are synthesized
bytes), two tiny products instead of 20, time, Popen, and the precondition checker's result (not executed).
Variants move exactly one path by replacing that one path expression in memory (each replacement must hit exactly once).
Compared against the baseline, per variant, for seed 20261006 v1: eight digests and the run identity string.
binding_config_sha256 is computed on all non-pending config fields (the entry's resolve() keeps exactly those that its mode uses).
Not covered: the checker, the entry's validation, third-party libraries, a full disk."""
import builtins
import collections
import hashlib
import io
import json
import os
import pathlib
import pickle
import posixpath
import sys
import types

H = pathlib.Path(__file__).resolve().parent.parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(H / 'entry'))
import entry_checkpoint  # noqa: E402
import entry_samples  # noqa: E402,F401

ROOT = H / 'records' / sys.argv[1]
ROOT.mkdir()
W, T, NEW = '/home/thsxw/wf_train', '/tmp3/thsxw_wf', '/tmp3/thsxw_wf/MOVED'
PRODS = ['train-s02-batch-0001-wayformer-full-a2', 'train-s02-batch-0002-wayformer-full']
D, F, C = 'formal_daemon_v3_1.py', 'make_frozen.py', 'make_config.py'
SRC = {n: (H / 'remote' / n).read_text(encoding='utf-8') for n in (D, F, C)}

VARIANTS = collections.OrderedDict([
    ('baseline', []),
    ('state', [(D, "STATE = W + '/daemon_state.json'", "STATE = '%s/daemon_state.json'" % NEW)]),
    ('precondition_output', [(D, "with open(W + '/logs/%s.preconditions.txt' % rid", "with open('" + NEW + "/%s.preconditions.txt' % rid")]),
    ('freeze_record', [(D, "record = fz + '/FREEZE_RECORD_f20.json'", "record = '%s/FREEZE_RECORD_f20.json'" % NEW)]),
    ('acceptance_files', [(F, "bpath = os.path.join(out_dir, 'acceptance_%s.json' % p)", "bpath = os.path.join('" + NEW + "', 'acceptance_%s.json' % p)")]),
    ('frozen_manifest', [(F, "mpath = os.path.join(out_dir,", "mpath = os.path.join('%s'," % NEW),
                         (C, "m = os.path.join(FROZEN,", "m = os.path.join('%s'," % NEW),
                         (D, "files = {'manifest': fz + '", "files = {'manifest': '%s' + '" % NEW)]),
    ('frozen_roots_record', [(F, "rpath = os.path.join(out_dir,", "rpath = os.path.join('%s'," % NEW),
                             (C, "r = os.path.join(FROZEN,", "r = os.path.join('%s'," % NEW),
                             (D, "'roots_record': fz + '", "'roots_record': '%s' + '" % NEW)]),
    ('train_roots_file', [(F, "tpath = os.path.join(out_dir,", "tpath = os.path.join('%s'," % NEW),
                          (C, "open(os.path.join(FROZEN, 'train_roots_", "open(os.path.join('%s', 'train_roots_" % NEW),
                          (D, "'train_roots': fz + '", "'train_roots': '%s' + '" % NEW)]),
    ('application_file', [(D, "app = W + '/configs/application_", "app = '%s' + '/application_" % NEW)]),
    ('config_file', [(D, "cfg = W + '/configs/%s.json' % rid", "cfg = '" + NEW + "/%s.json' % rid")]),
    ('control_path', [(D, "ctl = W + '/control/", "ctl = '%s' + '/control/" % NEW)]),
    ('exceptions_file_read', [(D, "'exceptions=' + W + '/configs/", "'exceptions=' + '%s/" % NEW)]),
])


def digest(data):
    return hashlib.sha256(data).hexdigest()


def run(name, edits):
    base = ROOT / name
    trace = []
    texts = dict(SRC)
    for which, old, new in edits:
        assert texts[which].count(old) == 1, (name, which, old, texts[which].count(old))
        texts[which] = texts[which].replace(old, new)

    def real(p):
        p = str(p).replace('\\', '/')
        assert p.startswith(('/home/', '/tmp3/')), p
        return base / p.lstrip('/')

    def note(op, p):
        fr = sys._getframe(1)
        while fr and not fr.f_code.co_filename.startswith('SUT:'):
            fr = fr.f_back
        if fr and fr.f_code.co_name == 'sha' and fr.f_back:
            fr = fr.f_back
        if fr:
            trace.append((fr.f_code.co_filename[4:], fr.f_lineno, op, str(p).replace('\\', '/')))

    def put(p, data):
        q = real(p)
        q.parent.mkdir(parents=True, exist_ok=True)
        with open(q, 'xb') as f:
            f.write(data)

    def fake_open(p, mode='r', *a, **k):
        note('WRITE' if set(mode) & set('wax+') else 'READ', p)
        q = real(p)
        if not set(mode) & set('wax+') and not q.exists() and str(p).startswith(('/home/thsxw/cl464/', W + '/entry/')):
            local = H / 'entry' / posixpath.basename(p)
            return io.BytesIO(local.read_bytes() if str(p).startswith(W + '/entry/') else str(p).encode())
        if set(mode) & set('wax+'):
            q.parent.mkdir(parents=True, exist_ok=True)
        return open(q, mode, *a, **k)

    def makedirs(p, exist_ok=False):
        note('MKDIR', p)
        real(p).mkdir(parents=True, exist_ok=True)

    def replace(a, b):
        note('RENAME', b)
        os.replace(real(a), real(b))

    def exists(p):
        note('PROBE', p)
        return real(p).exists()

    fake_path = types.SimpleNamespace(join=posixpath.join, dirname=posixpath.dirname, basename=posixpath.basename, exists=exists, lexists=exists)
    fake_os = types.SimpleNamespace(path=fake_path, makedirs=makedirs, replace=replace)

    def execute(which, argv):
        out = []
        fake_sys = types.SimpleNamespace(argv=argv, path=[])

        def imp(n, *a, **k):
            return fake_os if n == 'os' else fake_sys if n == 'sys' else builtins.__import__(n, *a, **k)
        b = dict(vars(builtins), open=fake_open, print=lambda *x, **k: out.append(' '.join(map(str, x))), __import__=imp)
        g = {'__builtins__': b, '__name__': 'sut' if which == D else '__main__', '__file__': which}
        exec(compile(texts[which], 'SUT:' + which, 'exec'), g)
        return g, '\n'.join(out) + '\n'

    put(W + '/GATES_PASSED.json', b'{"gate1_passed": true, "pin_memory": true}')
    for q in (W + '/configs/approved_env_exceptions_142.json', NEW + '/approved_env_exceptions_142.json'):
        put(q, b'[]')
    put(W + '/tools/launch_preconditions_v1.py', (H / 'remote/launch_preconditions_v1.py').read_bytes())
    put(T + '/formal_logs/.keep', b'')
    put(T + '/repack/lzf/SHA256SUMS_LZF.txt', b'stand-in\n')
    for p in PRODS:
        put('%s/repack/lzf/%s/0.h5' % (T, p), p.encode())
        put('%s/repack/lzf/%s/file_list.pkl' % (T, p), pickle.dumps({p.split('-wayformer')[0] + '_sample-%d' % i: None for i in range(3)}, protocol=2))
        put('%s/xfer/markers/%s.verified' % (T, p), (digest(p.encode()) + '\n').encode())
        put('%s/repack/markers/%s.ok' % (T, p), b'VERIFY {"differences": 0}\n')

    g, _ = execute(D, [])

    def child(argv, **k):
        note('EXEC', argv[2])
        script = posixpath.basename(argv[2])
        if script == 'launch_preconditions_v1.py':
            out = 'PRECONDITIONS_OK %s\n' % argv[argv.index('--config-sha256') + 1]
        else:
            out = execute(script, argv[2:])[1]
        return types.SimpleNamespace(returncode=0, stdout=out, stderr='')

    def popen(argv, cwd, **k):
        note('EXEC', cwd + '/' + argv[4])
        k['stdout'].close()
        k['stderr'].close()
        return types.SimpleNamespace(pid=1)

    g['subprocess'] = types.SimpleNamespace(run=child, Popen=popen, DEVNULL=-3)
    g['now'] = lambda: '2026-01-01T00:00:00+0800'
    g['log'] = lambda *a: None
    g['products'] = lambda: list(PRODS)
    prep = g['prepare']
    # prepare() insists on 20 products; the stand-in has two, so only that assertion's constant is given two
    code = prep.__code__
    prep.__code__ = code.replace(co_consts=tuple(2 if c == 20 and type(c) is int else c for c in code.co_consts))
    s = g['load_state']()
    prep(s)
    rec = g['checked_run'](s, 20261006, 'gpu1', 1, 'first')
    g['spawn'](s, rec)

    def content(p):
        return real(p).read_bytes()

    cfg = json.loads(content(rec['config']).decode('utf-8'))
    values = {k: v['value'] for k, v in cfg['fields'].items() if v['value'] != '__PENDING_DECISION__'}
    fz = json.loads(content(s['freeze']['path']).decode('utf-8'))['files']
    d = collections.OrderedDict([
        ('manifest', fz['manifest']['sha256']),
        ('train_roots_file', fz['train_roots']['sha256']),
        ('roots_record', fz['roots_record']['sha256']),
        ('acceptance_content', digest(b''.join(content(r['acceptance']['basis']['path'])
                                               for r in json.loads(content(fz['roots_record']['path']).decode('utf-8'))['roots']))),
        ('freeze_record', s['freeze']['sha256']),
        ('application', rec['application_sha256']),
        ('config_file', rec['config_sha256']),
        ('binding_config_sha256', entry_checkpoint.binding_config_sha256(values)),
        ('run_identity', values['run_identity']),
    ])
    return d, trace


base_d = None
for name, edits in VARIANTS.items():
    d, trace = run(name, edits)
    if name == 'baseline':
        base_d = d
        print('== baseline trace of the real code: every distinct file operation that names /home or writes')
        print('   (make_frozen and make_config run with their own line numbers; code and venv files that are only hashed are folded)')
        seen, folded = set(), collections.Counter()
        for f, line, op, p in trace:
            if not p.startswith('/home/') and op in ('READ', 'PROBE'):
                continue
            if op == 'READ' and p.startswith(('/home/thsxw/cl464/', W + '/entry/')):
                folded[(f, line, 'cl464' if 'cl464' in p else 'entry')] += 1
                continue
            p = p.replace(PRODS[0], '<product>').replace(PRODS[1], '<product>')
            if (f, line, op, p) not in seen:
                seen.add((f, line, op, p))
                print('%s:%d %s %s' % (f, line, op, p))
        for (f, line, what), n in sorted(folded.items()):
            print('%s:%d READ %d hashed files under %s' % (f, line, n, what))
        print('== digests compared per variant: %d (%s)' % (len(d), ', '.join(d)))
        for k, v in d.items():
            print('baseline %s %s' % (k, v))
    else:
        moved = any(p.startswith(NEW) for _, _, _, p in trace)
        print('VARIANT %-22s moved_path_used=%s changed=%s' % (name, moved, ','.join(k for k in d if d[k] != base_d[k]) or 'none'))
print('END_PATH_TRACE variants=%d' % (len(VARIANTS) - 1))
