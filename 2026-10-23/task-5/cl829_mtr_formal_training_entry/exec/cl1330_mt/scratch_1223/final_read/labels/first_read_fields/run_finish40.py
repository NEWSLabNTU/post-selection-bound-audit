"""finish() in random order: refused writes, faults inside the analyses, and second passes that are missing, short, broken,
of another seed, or right. After each call the sealed bytes decide what is open, not unfinished(). Adopted from the second
reviewer's fuzz7.py (records/evidence_r7). Usage: run_finish40.py <kind> <new folder> <folder that holds the seed folders> <sequences>"""
import json
import random
import sys
from pathlib import Path
from types import SimpleNamespace as NS

import made35 as d
import projection39
import profile39
import endpoint40
import staged_r10 as staged

kind, out, runs = sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3])
SEQUENCES, SEED = int(sys.argv[4]), d.SEEDS[0]
ARMS = ('F_product', 'F_statistics', 'F_acted', 'F_projection', 'F_profile', 'F_endpoint', 'C_product', 'C_profile')
ORIGINAL = {(m, k): getattr(m, k) for m, k in ((projection39, 'window'), (projection39, 'identity'), (projection39, 'seed'), (profile39, 'window'),
            (profile39, 'again'), (profile39, 'seed'), (endpoint40, 'window'), (endpoint40, 'seed'), (endpoint40, 'pairs'), (endpoint40.EP, 'scene_summary'))}


def reset():
    for (m, k), f in ORIGINAL.items():
        setattr(m, k, f)


def raises(*_):
    raise MemoryError('made-up')


def patch(name, at=10):
    def nth(m, k):
        calls = []

        def inner(*a):
            calls.append(1)
            return raises() if len(calls) == at else ORIGINAL[m, k](*a)
        setattr(m, k, inner)
    if name.endswith('_stream'):
        nth(*{'paths': (projection39, 'window'), 'bias': (profile39, 'window'), 'ends': (endpoint40, 'window'), 'cert': (profile39, 'again')}[name[:-7]])
    elif name in ('bias_call', 'cert_call'):
        inner = profile39.seed
        profile39.seed = lambda *a: raises() if ('C' if 'C' in a[4:] else 'F') == {'b': 'F', 'c': 'C'}[name[0]] else inner(*a)
    else:
        setattr(*{'paths_compute': (projection39, 'identity'), 'paths_call': (projection39, 'seed'), 'ends_compute': (endpoint40.EP, 'scene_summary'),
                  'ends_call': (endpoint40, 'seed')}[name], raises)


FAULTS = [a + b for a in ('paths', 'ends') for b in ('_compute', '_call', '_stream')] + ['bias_call', 'bias_stream', 'cert_call', 'cert_stream']


class Box(d.Folder):
    """d.Folder with a rule: rule(name) True refuses the write."""

    def __init__(self, base, rule):
        super().__init__(base, ())
        self.rule = rule

    def begin_exclusive(self, seed, arm):
        self.refuse = {arm} if self.rule(arm) else set()
        return super().begin_exclusive(seed, arm)


good, broken, cert, start_faults, refuse = {
    'streams': (True, False, True, ('paths_stream', 'bias_stream', 'ends_stream'), ()),
    'nowrite': (True, False, True, (), ARMS),
    'refused': (False, False, True, ('bias_stream', 'ends_stream'), ('F_product',)),
    'refused_nowrite': (False, False, True, (), ARMS),
    'Cbroken': (True, True, True, ('paths_compute', 'ends_call'), ('F_statistics', 'F_profile')),
    'nocert': (True, False, False, ('paths_call', 'bias_call'), ('F_product',)),
    'late': (True, False, True, ('cert_stream',), ('C_product',)),
    'oncefail': (True, False, True, ('ends_compute', 'cert_call'), ())}[kind]
ref = runs / ('s06' if good else 's06_refused')
arm_of = lambda name: next((x for x in ARMS if name == x or name.startswith(x + '_') and name[len(x) + 1:].isdigit()), None)
reads = {'F': 0, 'second view': 0, 'C': 0, 'O_CERT': 0}
view, c, order, binding = d.seed_inputs(SEED, 6, good, reads)
if broken:
    c.stream = d.broken(c.stream)
for f in start_faults:
    patch(f)
z0 = staged.seed_stage(SEED, d.ids, range(d.n), view, d.draws, c if cert else None, order, Box(out / 'seed', lambda a: arm_of(a) in refuse), binding)
reset()
print('at the start open:', staged.unfinished(z0), '| C:', z0.failure)
ledger = lambda seed=SEED: ((m, raw) for m, raw, *_ in (d.window(seed, i, 6, good) for i in range(d.n)))
other = lambda seed=SEED: ((m, d.certificate(seed, m.superset_index, raw)) for m, raw in ledger(seed))
take = lambda stream, k: (x for i, x in zip(range(k), stream))


def sealed(z, folders):
    """What the files say: name -> (arm, bytes); and the arms that are open."""
    have = {k: next((b / k).read_bytes() for b in folders if (b / k).exists() and d.H((b / k).read_bytes()) == z.receipts[k]) for k in z.receipts if arm_of(k)}
    left = []
    for arm in ARMS[:6] + (ARMS[6:] if 'C' in z.receipts else ()):
        mine = sorted((k for k in have if arm_of(k) == arm), key=lambda k: (len(k), k))
        doc = json.loads(have[mine[-1]].partition(b'\n')[0]).get('document') if mine else None
        if not mine or doc and doc['status'] != 'complete' and doc['failure']['category'] != 'usability_gate':
            left.append(arm)
    return have, left


rng, wrong, calls, ends = random.Random(20261222), [], 0, 0
for q in range(SEQUENCES):
    z = NS(**vars(z0))
    z.receipts, z.unrecorded, z.stored, z.held = dict(z0.receipts), dict(z0.unrecorded), dict(z0.stored), NS(**vars(z0.held))
    folders, story = [out / 'seed'], []
    for step in range(5):
        if not staged.unfinished(z):
            break
        last = step == 4 or step and rng.random() < .3
        faults = [] if last else [f for f in FAULTS if rng.random() < .15]
        p = 0 if last else rng.choice([0, .5, .8, 1])
        how = 'both' if last else rng.choice(['none', 'F', 'C', 'both', 'F short', 'both, C short', 'F breaks', 'both, C breaks', 'F of another seed', 'C as F'])
        for f in faults:
            patch(f, rng.randint(1, 25))
        a = ledger() if 'F' in how.split(',')[0] or 'both' in how else None
        b = other() if how == 'C' or 'both' in how else None
        a = {'F short': lambda: take(ledger(), 24), 'F breaks': lambda: d.broken(ledger(), rng.randint(0, 24)), 'F of another seed': lambda: ledger(d.SEEDS[1]),
             'C as F': other}.get(how, lambda: a)()
        b = {'both, C short': lambda: take(other(), 24), 'both, C breaks': lambda: d.broken(other(), rng.randint(0, 24))}.get(how, lambda: b)()
        folders.append(out / ('%d_%d' % (q, step)))
        key = rng.random()
        box = Box(folders[-1], lambda name: random.Random('%s %s' % (key, name)).random() < p)
        shot = lambda: (dict(z.receipts), dict(z.unrecorded), *map(id, (z.projection, z.profile, z.endpoint, z.profile_C, z.held, z.held and z.held.rows)))
        before, raised = shot(), None
        try:
            left = staged.finish(z, box, d.draws, a, b)
        except Exception as e:
            raised, left = type(e).__name__, staged.unfinished(z)
        reset()
        calls += 1
        story.append((how, faults, p, raised, left))
        have, now = sealed(z, folders)
        tell = lambda what: wrong.append((what, story[:]))
        if sorted(left) != sorted(now):
            tell('named %s, the files say %s' % (left, now))
        if (z.held is None) != (not left):
            tell('what it was given is dropped too early or kept too long')
        if raised and (shot() != before or list(folders[-1].iterdir()) or how in ('none', 'F', 'C', 'both')):
            tell('a refused second pass left a trace, or a right one was refused')
        for k, blob in have.items():
            doc = json.loads(blob.partition(b'\n')[0]).get('document')
            if (doc is None or doc['status'] == 'complete') and blob.replace(('"arm":"%s"' % k).encode(), ('"arm":"%s"' % arm_of(k)).encode(), 1) != (ref / arm_of(k)).read_bytes():
                tell('complete, but not the bytes of the good run: ' + k)
        if last:
            ends += 1
            if left:
                tell('a clean finish() leaves something open')
            break
d.check('%s: %d sequences, every finish(): what is named is what the files lack; every complete record has the bytes of the good run' % (kind, SEQUENCES), wrong[:2], [])
d.check('%s: no source with truth opened again' % kind, (reads['F'], reads['second view']), (d.n, d.n if good else 0))
print('       %d calls of finish(), %d sequences ended by a clean one' % (calls, ends))
sys.exit(d.done())
