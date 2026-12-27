"""PC only, research 11, 2026-12-22. Runs ONE lane of the new S5 lane runner (lanes5.Lane, unchanged) on the invented
data of fixture5b, with the package's own recorder (rec5.Recorder) and sink (site_custody.Sink).  The PC env below
replaces only what entry5 does on 241 (platform checks, input binding, Landlock isolation, CPU pinning).
usage: python -I -B pc_lane5.py <code root> <run root> <lane> <mode 3|1> [--set key=int ...] [--hook file.py:function]
A hook (test only) is called as hook(env, lanes5) before the lane starts and may patch the process to inject a fault."""
import ctypes, importlib.util, json, os, sys, time
from pathlib import Path
for k in ('MKL_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'NUMEXPR_NUM_THREADS', 'VECLIB_MAXIMUM_THREADS'):
    os.environ[k] = '1'
os.environ['CUDA_VISIBLE_DEVICES'] = ''
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
code, run, lane, mode = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve(), sys.argv[3], sys.argv[4]
opts = sys.argv[5:]


class _PMC(ctypes.Structure):
    _fields_ = [('cb', ctypes.c_ulong), ('PageFaultCount', ctypes.c_ulong), ('PeakWorkingSetSize', ctypes.c_size_t),
                ('WorkingSetSize', ctypes.c_size_t), ('QuotaPeakPagedPoolUsage', ctypes.c_size_t),
                ('QuotaPagedPoolUsage', ctypes.c_size_t), ('QuotaPeakNonPagedPoolUsage', ctypes.c_size_t),
                ('QuotaNonPagedPoolUsage', ctypes.c_size_t), ('PagefileUsage', ctypes.c_size_t),
                ('PeakPagefileUsage', ctypes.c_size_t)]


def peak():
    c = _PMC()
    c.cb = ctypes.sizeof(c)
    k32 = ctypes.WinDLL('kernel32')
    k32.GetCurrentProcess.restype = ctypes.c_void_p
    ok = ctypes.WinDLL('psapi').GetProcessMemoryInfo(ctypes.c_void_p(k32.GetCurrentProcess()), ctypes.byref(c), c.cb)
    return int(c.PeakWorkingSetSize) if ok else 1


class PCEnv:
    def __init__(self, code, run, cfg):
        import fixture5b as F
        self.F, self.root, self.run, self.cfg = F, code, run, cfg
        self.X = F.load(code)
        import s5_buckets_pc, site_custody, rec5, lanes5
        for m in (s5_buckets_pc, site_custody, rec5, lanes5):
            assert Path(m.__file__).resolve().parent == code, m.__name__
        self.engine, self.buckets, self.custody = self.X.engine, s5_buckets_pc, site_custody
        kernel = self.X.M.r.cl298_core
        kernel.RSS_LIMIT_GB = cfg['worker_bytes'] / 2 ** 30
        self.manifest = json.loads((code / 'FILES.json').read_bytes())

    def open(self, lane):
        self.X.host.stage = lane.stage
        if 0 in lane.buckets:
            import hashlib
            self.package = hashlib.sha256((self.root / 'FILES.json').read_bytes()).hexdigest()
            self.sink = self.custody.Sink(self.run / 'restricted/E9.json', self.cfg['context'], self.cfg['attempt'], self.package)
        return True

    def new_series(self):
        return self.F.new_series()

    def make(self, s, g):
        f = self.F.Fixture(g)
        return f, f.cfg

    def peak_bytes(self):
        return peak()

    def stage_private(self, rows, summary, proof):
        import digests5 as D
        seal = self.sink.receive(rows, summary, proof, self.engine.groups())
        out = dict(seal=seal, per_group=D.group_digests(rows), reduction=D.summary_digests(rows, summary))
        with (self.run / 'restricted/DIGESTS.json').open('x', encoding='utf8') as f:
            f.write(json.dumps(out, sort_keys=True, indent=1) + '\n')
        return seal


def main():
    sys.path[:0] = [str(code)]
    import lanes5, rec5
    lanes = lanes5.LANES3 if mode == '3' else lanes5.SERIAL
    cfg = dict(context='pc-' + run.name, attempt='PC-' + run.name, lanes={k: list(v) for k, v in lanes.items()},
               limit_s=64 * 3600, tail_s=2 * 3600, factor_permille=1250, end_ns=time.time_ns() + 3 * 86400 * 10 ** 9,
               worker_bytes=20 * 2 ** 30, eps=1e-6)
    hook = None
    i = 0
    while i < len(opts):
        if opts[i] == '--set':
            k, v = opts[i + 1].split('=')
            cfg[k] = int(v)
        elif opts[i] == '--hook':
            hook = opts[i + 1]
        i += 2
    env = PCEnv(code, run, cfg)
    if hook:
        path, fn = hook.rsplit(':', 1)
        spec = importlib.util.spec_from_file_location('hook5', path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        getattr(mod, fn)(env, lanes5)
    rec = rec5.Recorder(run, lane, cfg['lanes'], cfg['context'])
    rec.POLL_S = 2
    rc = lanes5.Lane(env, rec, cfg, lane).run()
    sys.exit(rc)


main()
