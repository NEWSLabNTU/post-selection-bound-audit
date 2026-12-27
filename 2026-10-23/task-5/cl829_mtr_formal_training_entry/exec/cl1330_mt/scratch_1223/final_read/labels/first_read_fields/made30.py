"""Made-up data only. Shared by the checks of this folder: paths, the real fit29 modules, one made-up seed and
the private folder stand-in. Extends primary30/test_staged.py, whose windows had one outside candidate and so
could reach neither the additivity nor the alignment fields. No study file is opened except program text."""
import hashlib
import json
import os
import sys
from pathlib import Path
from types import SimpleNamespace as NS

for t in ('OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS', 'OMP_NUM_THREADS'):
    os.environ[t] = '1'
HERE = Path(__file__).resolve().parent
T5 = HERE.parents[3]
B = T5 / 'cl1329_keyan11/da29/r2'
sys.path[:0] = [str(HERE), str(HERE / 'orig'), str(B / 'collect_01'), str(B)] + [str(T5 / x) for x in (
    'cl1321_keyan10/candidate/t1', 'cl1320_keyan10/supplement', 'cl1323_keyan10', 'cl1324_keyan10',
    'cl1324_keyan10/dense')]
import numpy as np
from fit29 import independent, main, native

H = lambda b: hashlib.sha256(b).hexdigest()
SEEDS = (20261006, 20261007, 20261008)
SLOTS = ['id%02d' % i for i in range(32)]
ids = tuple(sorted(k for f in range(5) for k in
                   [x for x in ('s%04d' % j for j in range(150)) if independent.fold(x) == f][:5]))
n = len(ids)
draws = np.random.Generator(np.random.PCG64(20261115)).integers(0, n, (20000, n))
index = H(json.dumps(ids).encode())
BIG = 33                                # outside candidates in a large window


def width(i, large):
    """Outside candidates of window i: `large` windows with 33, three with none, the others with two."""
    return BIG if i < large else 0 if i >= n - 3 else 2


def outs(i, large):
    return ['x%02d' % j for j in range(width(i, large))]


def obj(name, rank, rng):
    return dict(track_id=name, rank=rank, history_valid_frames=int(rng.integers(3, 22)), current_valid=True,
                current_distance=float(5 + rank), object_type=('VEHICLE', 'PEDESTRIAN', 'CYCLIST')[rank % 3])


def window(seed, i, large, good):
    """good False: the constant-velocity stand-in is exactly right, so the usability gate must refuse."""
    rng = np.random.default_rng([seed, i])
    out = outs(i, large)
    menu = native.menu(SLOTS, out)
    na = len(menu)
    h = np.zeros((32, 21, 39))
    h[0, :, 35] = 1.
    h[0, :, 0] = np.arange(21) * .1
    stage = dict(context=[obj(k, j, rng) for j, k in enumerate(SLOTS[1:])],
                 outside=[obj(k, 31 + j, rng) for j, k in enumerate(out)])
    chosen = {o['track_id'] for o in stage['context'][::3] + stage['outside'][::2]}
    m = NS(sid=ids[i], ego=SLOTS[0], superset_index=i, lexical=i, slots=SLOTS, outs=out, physical=menu,
           stage=stage, objects=stage, selected_ids=chosen,
           history=dict(s0_obj_trajs=h, s0_obj_trajs_mask=np.ones((32, 21), bool)))
    y = rng.normal(size=(30, 2))
    base = rng.normal(size=(64, 30, 2)).astype(np.float32)
    # One row effect and one column effect plus noise, so that R2 differs between windows.
    slot, col = np.array([[p[1], p[2]] for p in menu]).T
    shift = .3 * rng.normal(size=33)[slot] * (slot > 0) + .3 * rng.normal(size=34)[col] * (col >= 0)
    q = base[None] + shift[:, None, None, None].astype(np.float32)
    q = q + rng.normal(scale=.05, size=(na, 64, 1, 2)).astype(np.float32)
    p = rng.uniform(.001, .1, (na, 64))
    p[:, 0] = .2 + rng.random(na)
    p /= p.sum(1)[:, None]
    raw = dict(probs=p, traj=q, kept_ids=np.tile(np.arange(6), (na, 1)), kept_traj=q[:, :6],
               top1=np.zeros(na, np.int16), a_type=[t[0] for t in menu], o_slot=[t[1] for t in menu],
               i_index=[t[2] for t in menu])
    return m, raw, y, np.full((30, 2), 20.) if good else y.copy(), q[1:32, 0]


class Folder:
    """Private sink stand-in with the names of primary30/test_staged.py. refuse: names whose write raises."""

    def __init__(self, base, refuse=()):
        base.mkdir(parents=True)
        self.base, self.refuse, self.log, self.active = base, set(refuse), [], None

    def begin_exclusive(self, seed, arm):
        self.log.append(arm + ' open')
        target = self.base / arm
        f = self.active = target.open('xb')

        def write(b):
            if arm in self.refuse:
                raise OSError('made-up write failure')
            return f.write(b)

        def seal(token):
            f.flush()
            os.fsync(f.fileno())
            f.close()
            assert H(target.read_bytes()) == token
            self.log.append(arm + ' sealed')
            return token
        return NS(write=write, seal_and_verify=seal)

    def failed(self, seed, arm, kind):
        self.active.close()
        self.log.append(arm + ' failed ' + kind)


def seed_inputs(seed, large, good, reads):
    """The once-only streams of one seed. reads counts how many records of each stream were taken."""
    hold = []

    def source():
        for i in range(n):
            row = window(seed, i, large, good)
            reads['F'] += 1
            hold.append(row)
            yield row

    def side():
        for m, a, y, cv, o in hold:
            reads['second view'] += 1
            L = len(m.outs)
            _, ctx = main.features.history_columns(m.history, 31 + L, L)
            v = main.features.history_columns(m.history, 31 + L, L)[0][4]
            yield m, a, [0.] * 18 if ctx is None else ctx, v, y

    def cert():
        for m, a, y, cv, o in hold:
            reads['C'] += 1
            q = a['traj'].copy()
            if seed == SEEDS[-1]:
                q[0, 0, :, 0] += .008
            yield m, dict(a, traj=q, kept_traj=q[:, :6])

    def order():
        for m, a, y, cv, o in hold:
            reads['O_CERT'] += 1
            yield m.sid, SLOTS[1:], o
    view = NS(seed=seed, model='MTR', table=(np.arange(1, 10) * .5, np.full((10, 30, 2), .007)),
              tolerance=(1e-8, 1e-9), cuts=(8., 15.), stream=source(), independent=side())
    actions = sum(1 + 31 + 31 * width(i, large) for i in range(n))
    binding = NS(seed=seed, counts=(n, actions, n * 31), index=index,
                 **{k: H(('%d %s' % (seed, k)).encode()) for k in ('F', 'C', 'O', 'O_CERT')})
    return view, NS(seed=seed, ordered=ids, stream=cert()), order(), binding


LOG = []


def check(name, observed, expected):
    ok = observed == expected
    LOG.append(ok)
    print(('ok   ' if ok else 'FAIL ') + name + '\n       observed ' + repr(observed)[:600]
          + '\n       expected ' + repr(expected)[:600], flush=True)
    return ok


def done():
    print('checks=%d failed=%d' % (len(LOG), LOG.count(False)))
    return 1 if LOG.count(False) else 0
