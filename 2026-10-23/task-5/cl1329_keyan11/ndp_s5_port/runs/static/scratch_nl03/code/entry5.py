"""NDPNet S5 E9, research 11 candidate 2026-12-22 (241 side; not executed on the PC).
One lane process of the fixed-lane run:  python -I -B code/entry5.py <root> <grant5 sha256> <package sha256> <lane> [--dry]
Started only by code/outer5.py.  Order: platform guard (site_entry.platform_guard, unchanged) -> grant5.json and
package inventory -> CPU pin -> exclusive lane records (rec5) -> imports and single-thread checks -> Landlock isolation
with the ten pinned input files (bridge.Domain.bound, unchanged list) -> lanes5.Lane.run.
No resume, retry, restart, dynamic admission or T1 path.  Exit codes: 0 closed, 1 fault, 2 records refused, 3 held."""
import ctypes, functools, json, os, re, stat, sys, time
from pathlib import Path, PurePosixPath

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE)]
from site_custody import SOURCE, ENTRY, SEEDS, need, token, checked, sha, parse, pack, inputs, Sink, exclusive
from s5_timing import VIEWS
import site_entry

ATTEMPT = re.compile(r'E9-S5-125705-p[0-9]{2}')
LANE_FILES = ('lanes5.py', 'rec5.py', 'bridge5.py', 'entry5.py', 'outer5.py')
NEVER = ('parent.py', 'lane.py', 'admission.py', 'host5.py', 'prior_a01.py', 'grant.json', 'grant5.json', 'OWNER_S5_A02.txt')


def release(root, grant_sha):
    """grant5.json beside the code: attempt, package, lanes, cpus, limits.  The context is the digest of the grant."""
    raw = checked(root / 'grant5.json', grant_sha)
    g = parse(raw)
    need(set(g) == {'attempt', 'root', 'package_sha256', 'owner_sha256', 'lanes', 'cpus', 'limit_s', 'tail_s',
                    'factor_permille', 'end_ns', 'worker_bytes', 'eps'})
    need(ATTEMPT.fullmatch(g['attempt']) and g['root'] == str(root) and root.name == 'cl1330_ndp_s5_' + g['attempt'])
    need(token(g['owner_sha256']) and set(g['lanes']) == set(g['cpus']) and len(set(g['cpus'].values())) == len(g['cpus']))
    need(g['limit_s'] == 230400 and g['tail_s'] == 7200 and g['factor_permille'] == 1250 and g['eps'] == 1e-6)
    need(g['worker_bytes'] == 20 * 2 ** 30 and type(g['end_ns']) is int and g['end_ns'] > time.time_ns())
    return g, sha(raw)


def inventory5(code, package):
    m = parse(checked(code / 'FILES.json', package))
    need(isinstance(m, dict) and 'FILES.json' not in m)
    seen = set()
    for p in code.rglob('*'):
        need(not p.is_symlink())
        if p.is_dir():
            continue
        seen.add(p.relative_to(code).as_posix())
    need(seen == set(m) | {'FILES.json'})
    for k, h in m.items():
        q = PurePosixPath(k)
        need(not q.is_absolute() and '..' not in q.parts and k == q.as_posix() and '\\' not in k)
        checked(code / k, h)
    need(m['s5_source_pins.json'] == SOURCE and set(LANE_FILES) <= set(m) and not set(m).intersection(NEVER))
    need({'bridge.py', 'site_entry.py', 'site_custody.py', 'code.json', 's5_buckets_pc.py', 'first_bucket.py',
          ENTRY + '/main.py', 'retained107/independent5.py'} <= set(m))
    return m


def isolate5(files, read_dirs):
    """site_entry.isolate with two read-only directory rules: admin (peer state lines) and restricted/packets."""
    c = ctypes.CDLL(None, use_errno=True)
    attr = (ctypes.c_uint64 * 2)((1 << 15) - 1, 3)
    fd = c.syscall(444, ctypes.byref(attr), ctypes.sizeof(attr), 0)
    need(fd >= 0)

    def allow(path, bits):
        f = os.open(path, os.O_PATH | os.O_CLOEXEC)
        try:
            rule = (ctypes.c_uint32 * 3)(bits, 0, f)
            need(c.syscall(445, fd, 1, ctypes.byref(rule), 0) == 0)
        finally:
            os.close(f)
    try:
        for file in files:
            need(file.resolve(strict=True) == file and file.is_file())
            allow(file, 4)
        for d in read_dirs:
            need(d.resolve(strict=True) == d and d.is_dir())
            allow(d, 12)
        allow(Path(sys.prefix) / 'lib', 12)
        allow(Path('/proc/self/status'), 4)
        need(c.prctl(38, 1, 0, 0, 0) == 0 and c.syscall(446, fd, 0) == 0)
    finally:
        os.close(fd)

    def audit(name, args):
        if name in ('socket.connect', 'socket.bind', 'os.fork', 'os.exec', 'subprocess.Popen', 'os.system',
                    'os.posix_spawn', 'os.forkpty'):
            raise PermissionError('S5 isolation')
    sys.addaudithook(audit)


def handles5(allowed):
    """No inherited data handle: 0-2 are /dev/null; every other descriptor is a lane record opened by this process."""
    for name in os.listdir('/proc/self/fd'):
        n = int(name)
        try:
            st = os.fstat(n)
        except OSError as exc:
            if exc.errno == 9:
                continue
            raise
        if n < 3 or stat.S_ISCHR(st.st_mode):
            need(os.path.samefile('/proc/self/fd/' + name, os.devnull))
        elif stat.S_ISREG(st.st_mode):
            need((st.st_dev, st.st_ino) in allowed)
        else:
            need(stat.S_ISFIFO(st.st_mode) or stat.S_ISSOCK(st.st_mode) or stat.S_ISDIR(st.st_mode))


class Ticket:
    def __init__(self, g, context, lane):
        self.attempt, self.context, self.lane = g['attempt'], context, lane
        self.worker_bytes, self.eps, self.end_ns = g['worker_bytes'], g['eps'], g['end_ns']


class Bundle5:
    """site_entry.Bundle for one lane: same imports, single-thread settings and kernel memory limit."""
    def __init__(self, root, t, cpu, files, lane_buckets, held, package, sink=True):
        self.root, self.t, self.cpu, self.files, self.lane_buckets, self.held = root, t, cpu, files, lane_buckets, held
        self.package = package
        self.code = code = root / 'code'
        self.context = t.context
        self.opened = False
        self.source_sha = SOURCE
        self.source_bytes = checked(code / 's5_source_pins.json', SOURCE)
        self.reader_code = parse(checked(code / 'code.json', files['code.json']))
        need(parse((code / ENTRY / 'ledger_refs.json').read_bytes()) == parse(self.source_bytes)['ledgers'])
        import torch, torch._dynamo
        torch.set_num_threads(1)
        torch.set_num_interop_threads(1)
        sys.path[:0] = [str(code / ENTRY)]
        import main, adapter_r3, policies, projected
        import k6_projection_r2, k6_directed_pc, paper1309, paper_routes23, paper29, tables29
        from retained107 import engine, binding5, independent5, s5_controls_pc
        import lanes5, rec5, bridge5
        for m in (main, adapter_r3, policies, projected, k6_projection_r2, k6_directed_pc, paper1309, paper_routes23,
                  paper29, tables29, engine, binding5, independent5, s5_controls_pc, lanes5, rec5, bridge5):
            need(Path(m.__file__).resolve().relative_to(code).as_posix() in files)
        need(main.code() == self.reader_code)
        self.main, self.boundary, self.engine = main, adapter_r3, engine
        policies.core.Config = functools.partial(policies.core.Config, threads=1)
        kernel = main.r.fit.__globals__['cl298_core']
        need(kernel is main.r.cl298_core is sys.modules['cl298_core'])
        need(kernel.score_ext.__globals__ is kernel.rss_check.__globals__ is vars(kernel))
        need(kernel.score_ext.__globals__['rss_check'] is kernel.rss_check and kernel.RSS_LIMIT_GB == 12)
        kernel.RSS_LIMIT_GB = t.worker_bytes / 2 ** 30
        need(kernel.rss_check.__globals__['RSS_LIMIT_GB'] * 2 ** 30 == t.worker_bytes)
        need(sys.modules['cl240_core']._ADE28 is not None)
        projected.PJ.wording()
        if 0 in lane_buckets and sink:
            self.sink = Sink(root / 'restricted/E9.json', t.context, t.attempt, package)
            st = os.fstat(self.sink.file.fileno())
            self.held.add((st.st_dev, st.st_ino))
        handles5(self.held)

    def single_thread_cpu_only(self):
        import torch
        return (os.sched_getaffinity(0) == {self.cpu} and torch.get_num_threads() == torch.get_num_interop_threads() == 1
                and not torch.cuda.is_initialized() and len(os.listdir('/proc/self/task')) == 1)

    def peak_bytes(self):
        import resource
        return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * 1024

    def isolate_exactly(self, paths):
        need(not self.opened and paths == inputs(self.source_bytes) and self.single_thread_cpu_only())
        handles5(self.held)
        isolate5([self.code / p for p in (*self.files, 'FILES.json')] + list(paths),
                 [self.root / 'admin', self.root / 'restricted/packets'])
        self.opened = True
        need(self.main.code() == self.reader_code and self.main.r.cl298_core.rss_gb() is not None)
        return True

    def mark(self, j, g, stage, seed):
        need(self.opened and j == g[0] and j in self.lane_buckets and seed in SEEDS
             and stage in tuple('fit_' + v for v in VIEWS) + ('policies',))

    def stage_private(self, rows, summary, proof):
        need(self.opened and 0 in self.lane_buckets)
        return self.sink.receive(rows, summary, proof, self.engine.groups())


def run(root, grant_sha, package_sha, lane, dry=False):
    """dry: every step before the first input (guard, grant, inventory, CPU pin, imports, single-thread checks,
    configs of the lane) and nothing else: no lane record, no sink, no input, nothing written under root.
    One administrative line goes to stdout."""
    root = Path(root)
    site_entry.platform_guard(root)          # host, user, interpreter digest, -I -B, no GPU, nice 19, idle I/O
    g, context = release(root, token(grant_sha))
    need(g['package_sha256'] == token(package_sha) and lane in g['lanes'])
    files = inventory5(root / 'code', g['package_sha256'])
    cpu = g['cpus'][lane]
    need(type(cpu) is int and cpu in os.sched_getaffinity(0))
    os.sched_setaffinity(0, {cpu})
    import lanes5, rec5
    cfg = dict(context=context, attempt=g['attempt'], lanes=g['lanes'], limit_s=g['limit_s'], tail_s=g['tail_s'],
               factor_permille=g['factor_permille'], end_ns=g['end_ns'], worker_bytes=g['worker_bytes'], eps=g['eps'])
    lanes5.plan_check(cfg['lanes'])
    held = set()
    if dry:
        report = os.dup(1)
        st = os.fstat(report)
        if stat.S_ISREG(st.st_mode):
            held.add((st.st_dev, st.st_ino))
    else:
        rec = rec5.Recorder(root, lane, cfg['lanes'], context)
        try:
            rec.prepare()
        except BaseException:
            return 2
        for fobj in [rec.log_f, rec.state_f, *rec.used.values(), *[x for pair in rec.out.values() for x in pair]]:
            st = os.fstat(fobj.fileno())
            held.add((st.st_dev, st.st_ino))
    with open(os.devnull, 'r+b', buffering=0) as f:
        need(f.fileno() > 2)
        for n in (0, 1, 2):
            os.dup2(f.fileno(), n)
    t = Ticket(g, context, lane)
    if dry:
        bundle = Bundle5(root, t, cpu, files, tuple(g['lanes'][lane]), held, g['package_sha256'], sink=False)
        import bridge5
        env = bridge5.Domain5(t, g['lanes'][lane], cpu, bundle)
        need(len(env.configs) == lanes5.groups_of(g['lanes'][lane]) and bundle.single_thread_cpu_only())
        line = dict(dry='ok', lane=lane, cpu=cpu, package=g['package_sha256'], context=context, configs=len(env.configs),
                    compiled=sys.modules['cl240_core']._ADE28 is not None, peak_bytes=bundle.peak_bytes())
        os.write(report, (json.dumps(line, sort_keys=True) + '\n').encode())
        return 0
    try:
        bundle = Bundle5(root, t, cpu, files, tuple(g['lanes'][lane]), held, g['package_sha256'])
        import bridge5
        env = bridge5.Domain5(t, g['lanes'][lane], cpu, bundle)
    except BaseException as exc:
        rec.log('fault', lane=lane, pid=os.getpid(), kind=type(exc).__name__, stage='setup', at_ns=time.time_ns())
        rec.stop(lane, 'fault', type(exc).__name__)
        return 1
    return lanes5.Lane(env, rec, cfg, lane).run()


if __name__ == '__main__':
    need(len(sys.argv) == 5 or sys.argv[5:] == ['--dry'])
    sys.exit(run(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], dry=sys.argv[5:] == ['--dry']))
