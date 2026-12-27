"""Reviewer's helper. Programs under test imported unchanged; faults are patched in memory and taken away again."""
import json, sys, time, gc, random, copy
from pathlib import Path
from types import SimpleNamespace as NS
HERE = Path(__file__).resolve().parent
TASK = Path(r'D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')
SEALED = HERE.parent / 'ff7'
sys.path.insert(0, str(TASK))
import made35 as d
import numpy as np
import projection33, profile33, endpoint36
import staged_r7 as staged
GOODARMS = ('F_product', 'F_statistics', 'F_projection', 'F_profile', 'F_endpoint', 'C_product', 'C_profile')
ORIG = {(m, k): getattr(m, k) for m, k in ((projection33, 'window'), (projection33, 'identity'), (projection33, 'seed'),
        (projection33.C, 'donor_sequence_sha256'), (profile33, 'window'), (profile33, 'again'), (profile33, 'seed'), (profile33, 'cells'),
        (endpoint36, 'window'), (endpoint36, 'seed'), (endpoint36, 'pairs'), (staged, 'statistics_record'), (staged, 'product_record'),
        (staged, 'certificate_record'))}
def reset():
    for (m, k), f in ORIG.items(): setattr(m, k, f)
def oom(*a, **k): raise MemoryError('made-up')
def nth(f, at):
    c = []
    def inner(*a):
        c.append(1)
        if len(c) == at: raise MemoryError('made-up')
        return f(*a)
    return inner
# name -> patch; all inside the four analyses
def patch(name, at=10):
    if name == 'paths_stream': projection33.window = nth(ORIG[projection33, 'window'], at)
    if name == 'bias_stream': profile33.window = nth(ORIG[profile33, 'window'], at)
    if name == 'ends_stream': endpoint36.window = nth(ORIG[endpoint36, 'window'], at)
    if name == 'cert_stream': profile33.again = nth(ORIG[profile33, 'again'], at)
    if name == 'paths_compute': projection33.identity = oom
    if name == 'paths_call': projection33.seed = oom
    if name == 'ends_compute': endpoint36.EP_scene = None; endpoint36.pairs = oom
    if name == 'ends_call': endpoint36.seed = oom
    if name == 'bias_compute': profile33.cells = lambda rows, M, names=profile33.NAMES: oom() if patch.arm == 'F' else ORIG[profile33, 'cells'](rows, M, names)
    if name in ('bias_call', 'cert_call'):
        inner = profile33.seed
        profile33.seed = lambda *a, _i=inner, _w=('C' if name == 'cert_call' else 'F'): oom() if ('C' if 'C' in a[4:] else 'F') == _w else _i(*a)
patch.arm = 'F'
class Box(d.Folder):
    """d.Folder with a refusal rule: a set of names, or a function(name) -> True to refuse."""
    def __init__(self, base, refuse=()):
        super().__init__(Path(base), ())
        self.rule = refuse if callable(refuse) else (lambda name, _s=set(refuse): name in _s)
        self.opened = {}
    def begin_exclusive(self, seed, arm):
        self.refuse = {arm} if self.rule(arm) else set()
        self.opened[arm] = self.base / arm
        return super().begin_exclusive(seed, arm)
def run(folder, seed=20261006, good=True, refuse=(), broken=False, cert=True, large=6, quiet=False, module=staged):
    reads = {'F': 0, 'second view': 0, 'C': 0, 'O_CERT': 0}
    view, c, order, binding = d.seed_inputs(seed, large, good, reads)
    if broken: c.stream = d.broken(c.stream)
    box = Box(HERE / 'runs' / folder, refuse)
    t = time.time()
    z = module.seed_stage(seed, d.ids, range(d.n), view, d.draws, c if cert else None, order, box, binding)
    if not quiet:
        print('%s: %s | C failure %s | unrecorded %s | open %s | held %s | reads %s | %.1f s' % (folder, state(z), z.failure, sorted(z.unrecorded),
              module.unfinished(z), z.held is not None, reads, time.time() - t), flush=True)
    return z, box, reads
def state(z):
    f = lambda x: None if x is None else x['status'] if x['status'] == 'complete' else '%(stage)s/%(category)s' % x['failure']
    return dict(proj=f(z.projection), prof=f(z.profile), ends=f(z.endpoint), cert=f(z.profile_C))
def F2(seed=20261006, good=True, large=6): return ((m, raw) for m, raw, *_ in (d.window(seed, i, large, good, 'raw') for i in range(d.n)))
def C2(seed=20261006, good=True, large=6): return ((m, d.certificate(seed, m.superset_index, raw)) for m, raw in F2(seed, good, large))
def snap(z):
    y = NS(**vars(z)); y.receipts, y.unrecorded = dict(z.receipts), dict(z.unrecorded)
    if z.held is not None: y.held = NS(**vars(z.held))
    return y
class Files:
    """Every sealed file of one seed over several folders."""
    def __init__(self, *boxes): self.boxes = list(boxes)
    def path(self, arm):
        x = [b.base / arm for b in self.boxes if (b.base / arm).exists()]
        assert len(x) == 1, (arm, x)
        return x[0]
    def read(self, arm): return self.path(arm).read_bytes()
def truly_open(z, files, passed=True, C=None):
    """Independent of unfinished(): what the sealed bytes say. Open = no sealed record, or the last sealed one is a failed document."""
    C = 'C' in z.receipts if C is None else C
    out = []
    for arm in GOODARMS[:5] + (GOODARMS[5:] if C else ()):
        have = sorted((k for k in z.receipts if k == arm or (k.startswith(arm + '_') and k[len(arm) + 1:].isdigit())), key=lambda k: (len(k), k))
        if not have: out.append(arm); continue
        head = json.loads(files.read(have[-1]).split(b'\n', 1)[0])
        doc = head.get('document')
        if doc is not None and doc['status'] != 'complete' and not (doc['failure']['category'] == 'usability_gate' and not passed): out.append(arm)
    return out
def last(z, arm):
    return sorted((k for k in z.receipts if k == arm or (k.startswith(arm + '_') and k[len(arm) + 1:].isdigit())), key=lambda k: (len(k), k))[-1]
def bytes_as_good(z, files, ref):
    bad = []
    for arm in GOODARMS:
        if not (SEALED / ref / arm).exists(): continue
        try: k = last(z, arm)
        except IndexError: bad.append(arm + ' none'); continue
        if files.read(k).replace(('"arm":"%s"' % k).encode(), ('"arm":"%s"' % arm).encode(), 1) != (SEALED / ref / arm).read_bytes(): bad.append(arm)
    return bad
