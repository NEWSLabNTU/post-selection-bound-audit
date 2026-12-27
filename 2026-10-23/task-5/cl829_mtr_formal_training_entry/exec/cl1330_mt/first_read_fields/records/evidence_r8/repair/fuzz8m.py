"""finish() of staged_r8 against a model that says, before each call, which arms it must close, whether it must refuse the pass, and
that every sealed complete record has the bytes of a run without a fault. Data: made38 'menus' (0,1,2,5,12 neighbours; none outside).
Usage: fuzz8.py <kind> <seconds> <rng>"""
import json, random, sys, time
from types import SimpleNamespace as NS
import made38 as d
d.window, d.certificate, d.seed_inputs = d.change(['menus'])
import projection33 as P3, profile33 as P2, endpoint36 as P4, staged_r8 as st
import numpy as np
kind, budget, rs = sys.argv[1], float(sys.argv[2]), int(sys.argv[3])
if len(sys.argv) > 4:                                   # the fault of r7 put back: the document in memory decides, not the sealed one
    def old(out):
        arms = ("F_product", "F_statistics") + st.THREE + (("C_product", "C_profile") if "C" in out.receipts else ())
        return [a for a in arms if st.kept(out.receipts, a) is None or a in st.WHERE and not st.settled(getattr(out, st.WHERE[a]))]
    st.unfinished = old
SEED, LARGE = d.SEEDS[rs % 3], 0
good = not kind.startswith('refused')
class Mem:
    """In memory. rule(name) -> None, 'begin', 'write' or 'seal': where it fails. sealed: name -> bytes."""
    def __init__(self, rule): self.rule, self.sealed, self.opened = rule, {}, []
    def begin_exclusive(self, seed, arm):
        assert arm not in self.opened; self.opened.append(arm)
        how, buf = self.rule(arm), []
        if how == 'begin': raise PermissionError('x')
        def write(b):
            if how == 'write': raise OSError('x')
            buf.append(bytes(b)); return len(b)
        def seal(t):
            if how == 'seal': raise OSError('x')
            self.sealed[arm] = b''.join(buf); return t
        return NS(write=write, seal_and_verify=seal)
    def failed(self, *a):
        if self.rule('failed'): raise OSError('the note fails too')
ORIG = {(m, k): getattr(m, k) for m, k in ((P3, 'window'), (P3, 'identity'), (P3, 'seed'), (P2, 'window'), (P2, 'again'), (P2, 'seed'), (P4, 'window'), (P4, 'seed'), (P4.EP, 'scene_summary'))}
def reset():
    for (m, k), f in ORIG.items(): setattr(m, k, f)
def boom(*_): raise MemoryError('made-up')
def patch(f, at):
    def nth(m, k):
        c = []
        def inner(*a):
            c.append(1); return boom() if len(c) == at else ORIG[m, k](*a)
        setattr(m, k, inner)
    if f == 'P_stream': nth(P3, 'window')
    if f == 'B_stream': nth(P2, 'window')
    if f == 'E_stream': nth(P4, 'window')
    if f == 'C_stream': nth(P2, 'again')
    if f == 'P_run': P3.identity = boom
    if f == 'P_call': P3.seed = boom
    if f == 'E_run': P4.EP.scene_summary = boom
    if f in ('B_run', 'C_run'):
        inner = P2.seed
        P2.seed = lambda *a: boom() if ('C' if 'C' in a[4:] else 'B') == f[0] else inner(*a)
FAULTS = ('P_stream', 'B_stream', 'E_stream', 'C_stream', 'P_run', 'P_call', 'E_run', 'B_run', 'C_run')
ARM = dict(P='F_projection', B='F_profile', E='F_endpoint', C='C_profile'); LET = {v: k for k, v in ARM.items()}
arm_of = lambda n: n.rsplit('_', 1)[0] if n.rsplit('_', 1)[-1].isdigit() else n
start = dict(clean=((), ()), streams=(('P_stream', 'B_stream', 'E_stream', 'C_stream'), ()), nowrite=((), 'all'), certonly=(('C_stream',), ()), mixed=(('E_run', 'B_stream'), ('F_statistics', 'F_projection', 'C_product')),
             refused=(('B_stream', 'E_stream'), ('F_product', 'F_projection')), refused_nowrite=((), 'all'), nocert=(('P_call', 'B_run'), ('F_product',)), Cbroken=(('P_run', 'E_stream'), ('F_statistics',)))
def begin(faults, refuse, reads):
    view, c, order, binding = d.seed_inputs(SEED, LARGE, good, reads)
    if kind == 'Cbroken': c.stream = d.broken(c.stream)
    box = Mem(lambda n: 'write' if n not in ('F', 'C', 'failed') and (refuse == 'all' or arm_of(n) in refuse) else None)
    for f in faults: patch(f, 10)
    z = st.seed_stage(SEED, d.ids, range(d.n), view, d.draws, None if kind == 'nocert' else c, order, box, binding)
    reset(); return z, box
R1 = dict.fromkeys(('F', 'second view', 'C', 'O_CERT'), 0); R2 = dict(R1)
ref, rbox = begin((), (), R1); assert st.unfinished(ref) == [] and ref.held is None
z0, box0 = begin(*start[kind], R2)
print(kind, SEED, 'gate', z0.product.gate['pass'], '| open at the start', st.unfinished(z0), '| C', z0.failure)
F = [(m, raw) for m, raw, *_ in (d.window(SEED, i, LARGE, good) for i in range(d.n))]
C = [(m, d.certificate(SEED, m.superset_index, raw)) for m, raw in F]
G = [(m, raw) for m, raw, *_ in (d.window(d.SEEDS[(rs + 1) % 3], i, LARGE, good) for i in range(d.n))]
def ulp(stream, at):                                     # one window differs in the last bit of S0's top path at one frame
    s = list(stream); m, raw = s[at]; raw = {k: np.array(v) for k, v in raw.items()}; k = int(raw['top1'][0])
    raw['traj'][0, k, 29, 0] = np.nextafter(raw['traj'][0, k, 29, 0], np.float32(np.inf)) + np.float32(2e-5)
    raw['kept_traj'] = raw['traj'][np.arange(len(raw['traj']))[:, None], raw['kept_ids']]; s[at] = m, raw; return s
WRONG_F = dict(short=lambda: F[:-1], long=lambda: F + F[:1], reversed=lambda: F[::-1], seed=lambda: G, C=lambda: C, breaks=lambda: d.broken(iter(F), 17), bit=lambda: ulp(F, 24), empty=lambda: [])
WRONG_C = dict(short=lambda: C[:-1], reversed=lambda: C[::-1], F=lambda: F, breaks=lambda: d.broken(iter(C), 3), bit=lambda: ulp(C, 23), empty=lambda: [])
rng, wrong, count = random.Random(rs), [], dict(calls=0, sequences=0, refused=0, closed_by_a_minimal_call=0)
t0, passed = time.time(), z0.product.gate['pass']
base_ok = {k: ('%s_stream' % k) not in start[kind][0] for k in 'PBE'}; base_ok['C'] = base_ok['B'] and 'C_stream' not in start[kind][0] and 'C' in z0.receipts
while time.time() - t0 < budget and len(wrong) < 3:
    count['sequences'] += 1
    z = NS(**vars(z0)); z.receipts, z.unrecorded, z.stored, z.held = dict(z0.receipts), dict(z0.unrecorded), dict(z0.stored), NS(**vars(z0.held)) if z0.held else None
    if z.held is None: break
    files, ok, story = dict(box0.sealed), dict(base_ok), []
    settled = {a: st.settled(getattr(z, st.WHERE[a])) for a in ARM.values()}      # from the run itself, only at the start
    for step in range(6):
        open_ = st.unfinished(z)
        if not open_: break
        todo = [a for a in open_ if a in LET and not settled[a]]
        minimal = rng.random() < .35                     # only what is needed, without a fault: must close everything
        needF = any(not ok[LET[a]] for a in todo if a != 'C_profile') or 'C_profile' in todo and not ok['B']
        needC = 'C_profile' in todo and (not ok['C'])
        faults = [] if minimal else [f for f in FAULTS if rng.random() < .12]
        a = 'right' if (needF if minimal else rng.random() < .4) else None if minimal or rng.random() < .5 else rng.choice(sorted(WRONG_F))
        c = 'right' if (needC if minimal else rng.random() < .4) else None if minimal or rng.random() < .5 else rng.choice(sorted(WRONG_C))
        draws = d.draws if minimal or rng.random() < .93 else rng.choice([d.draws[::-1], d.draws[:, ::-1], d.draws[:2000], np.roll(d.draws, 1, 0)])
        p = 0 if minimal else rng.choice([0, 0, .5, .8, 1])
        key = rng.random()
        rule = lambda n: (lambda r: r.choice(['begin', 'write', 'seal']) if r.random() < p else None)(random.Random('%s%s' % (key, n)))
        for f in faults: patch(f, rng.randint(1, 25))
        box = Mem(rule)
        shot = lambda: (dict(z.receipts), dict(z.unrecorded), dict(map(lambda kv: (kv[0], id(kv[1])), z.stored.items())), *map(id, (z.projection, z.profile, z.endpoint, z.profile_C, z.held, z.held and z.held.rows, z.held and z.held.beside_F)))
        before, raised = shot(), None
        # the model, before the call
        must_raise = draws is not d.draws or bool(todo) and a not in (None, 'right') or 'C_profile' in todo and c not in (None, 'right')
        new = dict(ok)
        if a == 'right' and todo:
            for k in 'PBE': new[k] = k + '_stream' not in faults
        if c == 'right' and 'C_profile' in todo: new['C'] = new['B'] and 'C_stream' not in faults
        done = {x: True for x in open_ if x not in todo}
        for x in todo:
            k = LET[x]
            done[x] = new[k] and k + '_run' not in faults and not (k == 'P' and 'P_call' in faults) and (k != 'C' or new['B']) or k == 'P' and not passed
        def writes(x):
            free = (n for n in st.names(x) if n not in z.receipts and n not in z.unrecorded)
            return rule(next(free)) is None or rule(next(free)) is None
        expect = open_ if must_raise else [x for x in open_ if not (done[x] and writes(x))]
        try: left = st.finish(z, box, draws, a and iter(F if a == 'right' else WRONG_F[a]()), c and iter(C if c == 'right' else WRONG_C[c]()))
        except Exception as e: raised, left = type(e).__name__, st.unfinished(z)
        reset(); count['calls'] += 1; count['refused'] += bool(raised)
        story.append((a, c, 'draws' if draws is not d.draws else '', faults, p, raised, left))
        tell = lambda what: wrong.append((what, story[-3:]))
        if bool(raised) != must_raise: tell('refused %s, the model says %s' % (raised, must_raise))
        if raised and (shot() != before or box.opened): tell('a refused pass left a trace')
        if left != expect: tell('open %s, the model says %s' % (left, expect))
        if (z.held is None) != (not left): tell('held dropped or kept wrongly')
        if not raised:
            ok = new
            for x in todo: settled[x] = done[x]
        files.update(box.sealed)
        if set(files) != set(z.receipts) or any(d.H(files[k]) != z.receipts[k] for k in files): tell('receipts and sealed files differ')
        for k, b in box.sealed.items():
            doc = json.loads(b.partition(b'\n')[0]).get('document')
            if (doc is None or doc['status'] == 'complete') and b.replace(('"arm":"%s"' % k).encode(), ('"arm":"%s"' % arm_of(k)).encode(), 1) != rbox.sealed[arm_of(k)]: tell('other bytes: ' + k)
        if minimal:
            count['closed_by_a_minimal_call'] += not left
        if wrong: break
print(count, 'reads', R2, '| WRONG:', len(wrong), *wrong[:2], sep='\n  ')
