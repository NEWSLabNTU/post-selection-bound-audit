"""NDPNet T1 original-side worker on 241 (research 11, 2026-12-23; dispatch DISPATCH_NDP_T1_PREP_20261223.md fac015c0...
sections 1-3 and 5; owner 12-23: run settings as S5).  One process, one attempt, no retry.

usage: python -I -B <root>/t1/t1_run.py <session json> <session sha256> [--dry]
A real run is started only by <root>/t1/t1_outer.py.  --dry runs every step before the journal (platform, session,
root and both inventories, CPU pin, single-thread settings, imports and version(), configuration, evidence link,
training catalogue and the nine training-file digests, presence of the ten bound inputs) and prints one line; it writes
nothing.  Order of a real run:
  platform guard (as S5 site_entry.platform_guard) -> session -> root, package and kit inventories -> CPU pin ->
  torch threads 1 -> entry32.version() (imports main and, through main.code(), tables29) -> policy threads 1 and kernel
  memory limit 20 GiB (S5 entry5.py lines 125-143) -> configuration, evidence, numeric inventory -> environment record
  -> journal 'begin' -> entry32.bind -> once() (per seed: journal reserve-<seed> before the truth source) -> journal
  'complete' -> result.json.
Modes: 'formal' (FormalTruth, real attempt pattern, no fake field, nothing absent, release file present) and
'rehearsal' (SyntheticTruth, LabelGuard, the fake attempt pattern, every external field a labelled fake, the
addendum may be listed absent to show the joint projection's own failure).  A rehearsal session naming the real attempt
pattern or the real root is refused before anything is touched.  end_ns is the latest start; there is no timer.
Exit codes: 0 once() returned (result.json written); 1 fault (after the journal 'begin': result.json written; before it:
traceback only, nothing written in the journal); 2 refused by a check before 'begin' (session, platform, root,
inventories, settings, configuration), nothing written in the journal."""
import functools
import hashlib
import json
import os
import re
import resource
import socket
import stat
import sys
import time
import traceback
from copy import deepcopy
from pathlib import Path, PurePosixPath

PY = '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
PY_SHA = '181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8'
HOME = Path('/home/thsxw')
FORMAL = re.compile(r'NDPNet-CL1330-T1-a[0-9]{2}')
REHEARSAL = re.compile(r'NDPNet-T1-REHEARSAL-r[0-9]{2}')
P01 = '4ec1182aa3009f6aee162391c804f0f5c7c59d11e0f0212b30ba04160c21a952'
S5_CPUS = (0, 1, 3)
WORKER_BYTES = 20 * 2 ** 30
EXTERNAL = ('source', 'clearance', 'positive_control', 'fixed_decision_sha256', 'inventory_review_sha256')
PROJECTION = ('closed', 'restricted')
FAKE = 'NDPNet-T1-REHEARSAL-FAKE-NOT-A-RECEIPT:'
ENTRY = 'tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main'
ADDENDUM = ('tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/governing/'
            'projection_sign/ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md')
KEYS = {'attempt', 'mode', 'root', 'package_sha256', 'kit_sha256', 'absent', 'cpu', 'worker_bytes', 'threads',
        'end_ns', 'release_sha256', 'external', 'projection', 'numeric_inventory_sha256', 'fake'}
THREAD_ENV = ('OMP_NUM_THREADS', 'MKL_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'NUMEXPR_NUM_THREADS',
              'VECLIB_MAXIMUM_THREADS')
SEEDS = (20261006, 20261007, 20261008)
WATCH = ('tables29', 'tables21', 'executed29', 'gain20', 'main', 'fde33', 'flags31')


class Refused(Exception):
    pass


def need(ok, why):
    if not ok:
        raise Refused(why)


def sha(b):
    return hashlib.sha256(b).hexdigest()


def fake(name):
    return sha((FAKE + name).encode())


def token(h):
    need(type(h) is str and re.fullmatch('[0-9a-f]{64}', h) is not None, 'digest')
    return h


def parse(raw):
    def unique(items):
        d = dict(items)
        need(len(d) == len(items), 'duplicate key')
        return d
    return json.loads(raw, object_pairs_hook=unique)


def platform():
    import ctypes
    need(os.getuid() == os.geteuid() == 1000090 and socket.gethostname() == 'newslab-server-241', 'host')
    need(sys.flags.isolated and sys.dont_write_bytecode and os.environ.get('CUDA_VISIBLE_DEVICES') == '', 'flags')
    need(all(os.environ.get(k) == '1' for k in THREAD_ENV), 'thread environment')
    need(sys.executable == PY and sha(Path(PY).read_bytes()) == PY_SHA, 'interpreter')
    os.umask(0o077)
    resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
    c = ctypes.CDLL(None)
    need(c.prctl(4, 0, 0, 0, 0) == 0, 'dumpable')
    os.nice(19 - os.nice(0))
    need(os.nice(0) == 19 and c.syscall(251, 1, 0, 3 << 13) == 0 and c.syscall(252, 1, 0) >> 13 == 3, 'nice')


def session(path, digest):
    """Pure: reads only the session file.  Refuses before the root is touched."""
    path = Path(path)
    raw = path.read_bytes()
    need(sha(raw) == token(digest), 'session digest')
    s = parse(raw)
    need(set(s) == KEYS, 'session keys')
    mode, att = s['mode'], s['attempt']
    need(mode in ('formal', 'rehearsal') and type(att) is str, 'mode')
    if mode == 'formal':
        need(FORMAL.fullmatch(att) is not None, 'formal attempt')
    else:
        need(REHEARSAL.fullmatch(att) is not None and FORMAL.search(att) is None, 'rehearsal attempt')
    root = HOME / ('cl1330_ndp_t1_' + att)
    need(s['root'] == str(root) and path.parent == root / 'launch', 'root')
    if mode == 'rehearsal':
        need(not root.name.startswith('cl1330_ndp_t1_NDPNet-CL1330'), 'rehearsal root')
    need(set(s['external']) == set(EXTERNAL) and set(s['projection']) == set(PROJECTION), 'external keys')
    if mode == 'formal':
        need(s['absent'] == [] and s['fake'] == [], 'formal: nothing absent, nothing fake')
        for k in EXTERNAL:
            need(token(s['external'][k]) != fake(k), 'formal external ' + k)
        for k in PROJECTION:
            need(token(s['projection'][k]) != fake(k), 'formal projection ' + k)
        need(token(s['release_sha256']) != fake('release'), 'formal release')
        token(s['numeric_inventory_sha256'])
    else:
        need(s['absent'] in ([], [ADDENDUM]), 'rehearsal absent')
        need(s['fake'] == sorted(EXTERNAL + PROJECTION + ('release',)), 'rehearsal fakes listed')
        need(all(s['external'][k] == fake(k) for k in EXTERNAL), 'rehearsal external fakes')
        need(all(s['projection'][k] == fake(k) for k in PROJECTION), 'rehearsal projection fakes')
        need(s['release_sha256'] == fake('release') and s['numeric_inventory_sha256'] is None, 'rehearsal release')
    need(s['package_sha256'] == P01, 'package')
    token(s['kit_sha256'])
    need(type(s['cpu']) is int and s['cpu'] >= 0 and s['cpu'] not in S5_CPUS, 'cpu')
    need(s['worker_bytes'] == WORKER_BYTES and s['threads'] == 1, 'run settings')
    need(type(s['end_ns']) is int and s['end_ns'] > time.time_ns(), 'end')
    return s, root, raw


def inventory(folder, pin, absent):
    m = parse(Path(folder, 'FILES.json').read_bytes())
    need(sha(Path(folder, 'FILES.json').read_bytes()) == pin, 'inventory digest ' + folder.name)
    need(isinstance(m, dict) and 'FILES.json' not in m and set(absent) <= set(m), 'inventory form')
    seen = set()
    for p in folder.rglob('*'):
        need(not p.is_symlink(), 'link')
        if not p.is_dir():
            seen.add(p.relative_to(folder).as_posix())
    need(seen == (set(m) - set(absent)) | {'FILES.json'}, 'inventory members ' + folder.name)
    for k, h in m.items():
        q = PurePosixPath(k)
        need(not q.is_absolute() and '..' not in q.parts and '\\' not in k, 'member name')
        if k not in absent:
            need(sha((folder / k).read_bytes()) == h, 'member digest ' + k)
    return m


def directory(p, empty=False):
    st = p.lstat()
    need(stat.S_ISDIR(st.st_mode) and st.st_uid == os.getuid() and stat.S_IMODE(st.st_mode) & 0o077 == 0, 'dir ' + p.name)
    if empty:
        need(not os.listdir(p), 'dir not empty ' + p.name)


class Log:
    def __init__(self, path):
        self.f = open(path, 'xb', buffering=0) if path else None
        self.t0 = time.monotonic_ns()

    def __call__(self, stage, **kw):
        line = dict(kw, t=stage, at_ns=time.time_ns(), mono_ns=time.monotonic_ns() - self.t0, pid=os.getpid(),
                    peak_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * 1024)
        if self.f:
            self.f.write((json.dumps(line, sort_keys=True) + '\n').encode())
            os.fsync(self.f.fileno())


def run(session_path, digest, dry):
    platform()
    s, root, raw = session(session_path, digest)
    rehearsal = s['mode'] == 'rehearsal'
    directory(root)
    for d in ('admin', 'launch', 'code', 't1'):
        directory(root / d)
    directory(root / 'journal', empty=True)
    out = root / 'restricted'
    need(not os.path.lexists(out) and not os.path.lexists(root / 'admin/result.json'), 'fresh root')
    need(Path(__file__).resolve() == root / 't1/t1_run.py', 'worker location')
    code, t1 = root / 'code', root / 't1'
    inventory(code, s['package_sha256'], s['absent'])
    inventory(t1, s['kit_sha256'], [])
    if not rehearsal:
        need(sha((root / 'launch/RELEASE.md').read_bytes()) == s['release_sha256'], 'release file')
    log = Log(None if dry else root / 'admin/log.jsonl')
    log('accepted', attempt=s['attempt'], mode=s['mode'], session=digest)
    return body(s, root, raw, digest, code, t1, out, rehearsal, dry, log)


def body(s, root, raw, digest, code, t1, out, rehearsal, dry, log):
    guard = None
    sys.path[:0] = [str(t1), str(code / ENTRY), str(code)]
    import t1_site as site
    if rehearsal:
        guard = site.LabelGuard(root, sys.prefix)
        sys.addaudithook(guard.hook)
        guard.active = True
    events = dict(on=False, seen=[])

    def watch(event, args):
        if events['on'] and event == 'import' and args and args[0] not in events['seen']:
            events['seen'].append(args[0])
    sys.addaudithook(watch)
    events['on'] = True
    import colorsys                              # positive control: a first import statement raises the event
    events['on'] = False
    need(events['seen'] == ['colorsys'], 'import watch')
    events['seen'].clear()
    need(s['cpu'] in os.sched_getaffinity(0), 'cpu not allowed')
    os.sched_setaffinity(0, {s['cpu']})
    import numpy as np
    import torch
    torch.set_num_threads(1)
    torch.set_num_interop_threads(1)
    import entry32 as t
    code_map, header = t.version()
    import main, policies, bind_pc, training30, env_link_pc, source5, flags31, fde33, accept30, t1_judge_r2
    import site_custody
    t29 = sys.modules['tables29']
    for mod in (t, site, bind_pc, training30, env_link_pc, flags31, fde33, accept30, t1_judge_r2):
        need(Path(mod.__file__).resolve().parent == t1, 'module place ' + mod.__name__)
    need(Path(main.__file__).resolve() == code / ENTRY / 'main.py' and Path(t29.__file__).resolve() == code / ENTRY /
         'tables29.py' and Path(source5.__file__).resolve() == code / 'source5.py', 'reader place')
    identity29 = dict(pid=os.getpid(), module_id=id(t29), file_sha256=sha(Path(t29.__file__).read_bytes()))
    need(sys.modules['cl240_core']._ADE28 is not None, 'menu28 compiled')
    # Run settings as S5 (entry5.py 125-143): policy threads 1, kernel memory limit 20 GiB.
    policies.core.Config = functools.partial(policies.core.Config, threads=1)
    kernel = main.r.fit.__globals__['cl298_core']
    need(kernel is main.r.cl298_core is sys.modules['cl298_core'], 'kernel')
    need(kernel.score_ext.__globals__ is kernel.rss_check.__globals__ is vars(kernel), 'kernel globals')
    need(kernel.score_ext.__globals__['rss_check'] is kernel.rss_check and kernel.RSS_LIMIT_GB == 12, 'kernel default')
    kernel.RSS_LIMIT_GB = s['worker_bytes'] / 2 ** 30
    need(kernel.rss_check.__globals__['RSS_LIMIT_GB'] * 2 ** 30 == s['worker_bytes'], 'kernel limit')
    need(policies.core.Config().threads == 1, 'policy threads')
    single = (os.sched_getaffinity(0) == {s['cpu']} and torch.get_num_threads() == torch.get_num_interop_threads() == 1
              and not torch.cuda.is_initialized() and len(os.listdir('/proc/self/task')) == 1)
    need(single, 'single thread')
    log('settings', cpu=s['cpu'], policy_threads=1, torch_threads=1, kernel_bytes=s['worker_bytes'])
    # Configuration and evidence (the walk's construction, with the 241 bytes in place of the fixtures).
    records = t1 / 'records'
    bind_pc.CODE = code
    bind_pc.PC = t1 / 'ndp'
    cfg, _ = bind_pc.fields()
    source = (records / 'numeric_sources_ndp_r2.json').read_bytes()
    src = env_link_pc.fields(source)
    reader = json.dumps(code_map, sort_keys=True, separators=(',', ':')).encode() + b'\n'
    historical = (records / 'fixed_output_scope.json').read_bytes()
    envdoc = dict(host='241', python=sys.version.split()[0], numpy=np.__version__, torch=torch.__version__,
                  interpreter=PY, interpreter_sha256=PY_SHA, package=s['package_sha256'], reader=t.READER,
                  torch_threads=1, interop_threads=1, policy_threads=1, blas_threads=1,
                  kernel_memory_bytes=s['worker_bytes'], device='cpu')
    envbytes = (json.dumps(envdoc, sort_keys=True, separators=(',', ':')) + '\n').encode()
    record = dict(host='241', versions='python %s; numpy %s; torch %s' % (envdoc['python'], envdoc['numpy'],
                                                                         envdoc['torch']),
                  precision='bound code defaults on CPU, no GPU', layout='p01 package %s; one pinned core; 1 thread'
                  % s['package_sha256'][:8], record_sha256=sha(envbytes), record_lines='admin/environment.json line 1')
    inv = env_link_pc.prepare(source, reader, record)
    if not rehearsal:
        need(sha(inv) == s['numeric_inventory_sha256'], 'numeric inventory')
    links = dict(s['external'], numeric_inventory_sha256=sha(inv))
    env = {k: dict(x['fixed'], gpu=x['producer']['gpu'], host=x['producer']['producer'], layout=x['layout'],
                   framework='not recorded', record_lines='records/numeric_sources_ndp_r2.json per_seed')
           for k, x in src['per_seed'].items()}
    cfg.update(links, training_status={str(x): 'available' for x in SEEDS}, review_only=False)
    pin = main.identity(cfg)
    checked = dict(links, reader_manifest_bytes=reader, reader_record=record, source_map_bytes=source,
                   source_map_sha256=sha(source), environment=deepcopy(env), closed=s['projection']['closed'],
                   restricted=s['projection']['restricted'])
    proof = dict(reader=code_map, ledger_refs=cfg['ledgers'], environment=env, k6_receipt=links['positive_control'],
                 method='S5', fixed_output=sha(historical), fixed_output_bytes=historical,
                 fixed_review=dict(links, source_scope=sha(historical), noise=False, cross_environment_pair=False,
                                   same_seed_ledger_window_only=True, config=pin),
                 source=cfg['source'], scope='T1', shared_support=cfg['order_sha'], bound_folds=cfg['folds'],
                 readback_verified=True, isolation_verified=True, training_status=cfg['training_status'],
                 environment_signoff=True, admission_certified=True, source_kind='signed_main')
    if rehearsal:
        rows, evs = [None] * 107, [None] * 24
    else:
        p = parse((root / 'launch/S5_PROJECTION.json').read_bytes())
        need(p['closed'] == s['projection']['closed'] and p['restricted'] == s['projection']['restricted'], 'S5 receipt')
        rows, evs = p['rows'], p['events']
    proj = dict(bind_pc.MATCH, rows=rows, events=evs, closed=s['projection']['closed'],
                restricted=s['projection']['restricted'], zero_proven=False, release=False, certified=False)
    refs = (code / ENTRY / 'train_refs.json').read_bytes()
    match = (records / 'T1_SOURCE_MATCH.json').read_bytes()
    _, files, marker = training30.catalog(refs, match)
    admission = dict(source_map_sha256=sha(source), marker_sha256=marker, binding=pin, files=files,
                     profiles={str(x): dict(status='pending') for x in SEEDS})
    t.evidence_link(cfg, proof, checked, proj, inv, code_map)
    training30.bind(cfg, pin, train_refs=refs, source_match=match, admission=admission, load_once=lambda n: None)
    ctrain = Path(training30.ROOT)
    for name, h in files.items():
        need(sha((ctrain / name).read_bytes()) == h, 'training file ' + name)
    bound = site_custody.inputs((code / 's5_source_pins.json').read_bytes())
    need(all(p.is_file() for p in bound) and len(bound) == 10, 'bound inputs')
    log('configured', pin=pin, inventory=sha(inv))
    if dry:
        line = dict(dry='ok', attempt=s['attempt'], mode=s['mode'], cpu=s['cpu'], pin=pin, numeric_inventory=sha(inv),
                    environment_record=sha(envbytes), compiled=True, training_files=len(files), bound_inputs=len(bound),
                    absent=s['absent'], peak_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * 1024,
                    outside_opened=sorted(guard.outside) if guard else None)
        print(json.dumps(line, sort_keys=True), flush=True)
        return 0
    with open(root / 'admin/environment.json', 'xb') as f:
        f.write(envbytes)
    capture = dict(ordered=None, dbs=None)
    if rehearsal:
        real_bind = main.bind

        def bind_capture(c, stack, fixture=None, *, dense=None):
            got = real_bind(c, stack, fixture, dense=dense)
            capture['ordered'], capture['dbs'] = got
            return got
        main.bind = bind_capture
        truth = site.SyntheticTruth(capture, source5)
    else:
        truth = site.FormalTruth(main, cfg)
    journal = site.Journal(root / 'journal', s['attempt'], digest)
    host = site.Host(main, cfg, pin, proof, journal, truth, log)
    takers = site.Consumers(journal, log)
    fetch = site.Fetch(ctrain, files, log)
    journal.commit('begin', dict(pin=pin, mode=s['mode'], package=s['package_sha256'], kit=s['kit_sha256'],
                                 cpu=s['cpu'], tables29=identity29, inventory=sha(inv)))
    log('begin')
    result = dict(attempt=s['attempt'], mode=s['mode'], session=digest, cpu=s['cpu'], pin=pin, status='fault',
                  tables29_before=identity29)
    stage = 'bind'
    try:
        once, state, receipt = t.bind(cfg, pin, host, out, reviewed=checked, projection=proj, inventory=inv,
                                      admission=admission, train_refs=refs, source_match=match, load_once=fetch,
                                      primary=takers.primary, supplement=takers.supplement)
        stage = 'once'
        events['on'] = True
        handed = once()
        events['on'] = False
        stage = 'complete'
        journal.commit('complete', dict(handoff=handed, stages=list(journal.stages)))
        result.update(status='complete', handoff=handed)
    except BaseException as exc:
        events['on'] = False
        result.update(stage=stage, error=type(exc).__name__, error_text=str(exc)[:200],
                      trace=traceback.format_exc().splitlines()[-4:])
    t29_after = sys.modules.get('tables29')
    result['tables29_after'] = dict(pid=os.getpid(), module_id=id(t29_after), same_object=t29_after is t29)
    result['imports_during_once'] = sorted(events['seen'])
    result['watched_imported_again'] = [n for n in events['seen'] if n in WATCH]
    result['journal'] = list(journal.stages)
    result['spent'] = [x for x in SEEDS if journal.committed('reserve-' + str(x))]
    result['fetched'] = list(fetch.taken)
    result['consumers'] = list(takers.taken)
    result['flags_log'] = [list(map(str, x)) for x in flags31.LOG]
    result['fde_log'] = [list(map(str, x)) for x in fde33.LOG]
    if (out / 'joint.json').exists():
        try:
            ok, lines = t1_judge_r2.judge(json.loads((out / 'joint.json').read_bytes()))
            result['judge'] = dict(ok=ok, lines=lines)
        except Exception as exc:
            result['judge'] = dict(ok=False, lines=['judge raised ' + type(exc).__name__])
    else:
        result['judge'] = dict(ok=False, lines=['no joint.json'])
    sizes = {}
    if out.is_dir():
        for p in sorted(out.rglob('*')):
            if p.is_file():
                sizes[p.relative_to(out).as_posix()] = p.stat().st_size
    result['out_files'] = sizes
    result['out_bytes'] = sum(sizes.values())
    result['journal_bytes'] = sum(p.stat().st_size for p in (root / 'journal').iterdir() if p.is_file())
    result['peak_bytes'] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * 1024
    if guard:
        result['label_guard'] = dict(refused=guard.refused, outside_opened=sorted(guard.outside))
    log('result', status=result['status'])
    with open(root / 'admin/result.json', 'x', encoding='utf-8') as f:
        json.dump(result, f, sort_keys=True, indent=1, default=str)
    return 0 if result['status'] == 'complete' else 1


if __name__ == '__main__':
    args = sys.argv[1:]
    dry = args[2:] == ['--dry']
    if len(args) not in (2, 3) or (len(args) == 3 and not dry):
        print('usage: t1_run.py <session json> <session sha256> [--dry]')
        sys.exit(2)
    try:
        code = run(args[0], args[1], dry)
    except Refused as exc:
        print(json.dumps(dict(refused=str(exc), at_ns=time.time_ns())), flush=True)
        code = 2
    sys.exit(code)
