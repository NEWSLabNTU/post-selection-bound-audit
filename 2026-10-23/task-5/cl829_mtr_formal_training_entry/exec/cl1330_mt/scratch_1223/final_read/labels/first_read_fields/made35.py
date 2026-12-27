"""Made-up data for supplement 02 and reply 03. Supersedes made34.py (kept; its
paths differed by one straight displacement, so the deletion best by ADE was always best by FDE) and made33.py (kept; its window with
frame 19 missing had no acceleration, so both constant velocities were equal there): the stream carries the usability gate's own
constant velocity, two windows have gaps where it differs from the registered one of item 12b, stored probabilities
of kind raw do not sum to exactly one, and arm C has its own trajectories and probabilities.
Extends made31.py (unchanged): moving targets in all three speed tiers, histories
with acceleration, a constant-velocity prediction computed from them, and own retained raw IDs for every input.
kind 'raw': retained sets, their order, the winner and exact ties vary. kind 'six': every input retains 0..5 in that
order, the winner is one of them, no ties. The streams are read by the registered programs; no output is made here."""
from made31 import *
from fit29 import cl247_core

TIME = .1 * np.arange(1, 31)
SPEED = [.2] + list(np.linspace(1, 4.6, 9)) + list(np.linspace(6, 20, 15))     # one window in the slowest tier


def retained(rng, first, spoil):
    """Another input's six: the same IDs in a new order, or one or two of them exchanged; spoil removes that ID."""
    six = list(first)
    if rng.random() < .4:
        for j in rng.choice(6, int(rng.integers(1, 3)), replace=False):
            six[j] = int(rng.choice([k for k in range(64) if k not in six]))
    if spoil is not None and spoil in six:
        six[six.index(spoil)] = int(rng.choice([k for k in range(64) if k not in six]))
    return [six[j] for j in rng.permutation(6)]


def gate_cv(xy, seen):
    """The gate's rule (dev35 scorer/reference_predictors.py cv_state): latest consecutive valid pair, from frame 20."""
    for j in range(20, 0, -1):
        if seen[j] and seen[j - 1]:
            return xy[20] + (xy[j] - xy[j - 1]) / .1 * TIME[:, None]
    return None


def window(seed, i, large, good, kind='raw'):
    rng = np.random.default_rng([seed, i, 32])
    out = outs(i, large)
    menu = native.menu(SLOTS, out)
    na = len(menu)
    v, a = SPEED[i], (-1., 0., 1.)[i % 3]
    tau = .1 * (np.arange(21) - 20)
    h, seen = np.zeros((32, 21, 39)), np.ones((32, 21), bool)
    h[0, :, 0] = v * tau + .5 * a * tau ** 2
    h[0, :, 35] = v
    if i == 5:
        seen[0, 12] = False                              # a0 cannot be estimated
    if i == 9:
        seen[0, 19] = False                              # two rules for constant velocity give two answers
    if i == 8:
        seen[0, :18] = seen[0, 19] = False               # frames 18 and 20 only: the gate has none, item 12b has one
    if i == n - 1:
        seen[0, :20] = False                             # one frame only: no constant-velocity prediction
    stage = dict(context=[obj(k, j, rng) for j, k in enumerate(SLOTS[1:])],
                 outside=[obj(k, 31 + j, rng) for j, k in enumerate(out)])
    chosen = {o['track_id'] for o in stage['context'][::3] + stage['outside'][::2]}
    m = NS(sid=ids[i], ego=SLOTS[0], superset_index=i, lexical=i, slots=SLOTS, outs=out, physical=menu, stage=stage,
           objects=stage, selected_ids=chosen, history=dict(s0_obj_trajs=h, s0_obj_trajs_mask=seen))
    cv = gate_cv(h[0, :, :2], seen[0])
    path = np.column_stack([v * TIME, 0 * TIME]) if cv is None else cv
    s = TIME / 3
    if good:
        path = path + np.column_stack([2 * rng.normal() * s, (6 + rng.normal()) * s ** 2])
    y = path.astype(np.float32).astype(np.float64)
    # Paths: an own end error each, a common forward bias, and one effect per slot and per outside candidate.
    end = 1.2 * rng.normal(size=(64, 1, 2)) + [.4, 0]
    base = y + end * s[None, :, None] + rng.normal(scale=.01, size=(64, 30, 2))
    w = int(rng.integers(6 if kind == 'six' else 64))
    first = list(range(6)) if kind == 'six' else [w] + [int(k) for k in rng.choice([k for k in range(64) if k != w], 5, replace=False)]
    p = rng.uniform(.001, .02, (na, 64))
    lead = np.full(na, w)
    other = np.flatnonzero(rng.random(na) < .25)
    lead[other[other > 0]] = rng.integers(6 if kind == 'six' else 64, size=(other > 0).sum())
    keep = np.tile(np.arange(6), (na, 1))
    if kind == 'raw':
        first = [first[j] for j in rng.permutation(6)]
        if i in (n - 2, n - 3):
            first[first.index(w)] = int(rng.choice([k for k in range(64) if k not in first]))    # Top-1 outside the six
        best = first[int(np.argmin(np.linalg.norm(base[first] - y, axis=-1).mean(1)))]
        keep = np.array([first] + [retained(rng, first, best if j % 7 == 3 else None) for j in range(1, na)])
        if i == 2:                                       # two equal paths, both the best, the higher ID most probable
            lo, hi = sorted(first[:2])
            base[lo] = base[hi] = y + .05
            lead[0] = hi
    if i == 4:                                           # the best path meets the truth exactly at three frames
        j = first[int(np.argmin(np.linalg.norm(base[first] - y, axis=-1).mean(1)))]
        base[j, :3] = y[:3]
    slot, col = np.array([[t[1], t[2]] for t in menu]).T
    size = .3 * rng.normal(size=33)[slot] * (slot > 0) + .3 * rng.normal(size=34)[col] * (col >= 0)
    turn = rng.normal(size=(na, 1, 2)) * [1, .4]
    move = size[:, None, None] * turn * s[None, :, None]
    bend = np.random.default_rng([seed, i, 34]).normal(scale=.25, size=(na, 1, 2))
    move += bend * (s * (1 - s))[None, :, None]          # nothing at 3 s: ADE and FDE prefer different inputs
    move[:2] = 0                                         # S0, and one deletion that changes nothing
    jitter = rng.normal(scale=.04, size=(na, 64, 1, 2))
    jitter[:2] = 0
    if i == 2 and kind == 'raw':
        jitter[:, hi] = jitter[:, lo]
    q = (base[None] + move[:, None] + jitter * s[None, None, :, None]).astype(np.float32)
    p[np.arange(na), lead] = .3 + rng.random(na)
    if i == 3 and kind == 'raw':                         # two equally probable winners
        p[:, first[0]] = p[:, first[1]] = 2.
    p /= p.sum(1)[:, None]
    if kind == 'raw':
        p *= 1 + (4e-7, -4e-7)[i % 2]                    # inside the reader's 1e-6
    raw = dict(probs=p, traj=q, kept_ids=keep, kept_traj=q[np.arange(na)[:, None], keep],
               top1=p.argmax(1).astype(np.int16), a_type=[t[0] for t in menu], o_slot=[t[1] for t in menu],
               i_index=[t[2] for t in menu])
    return m, raw, y, cv, q[1:32, 0]


def certificate(seed, i, a):
    """Arm C of one window: small own differences in coordinates and probabilities."""
    rng = np.random.default_rng([seed, i, 33])
    q, p = a['traj'].copy(), a['probs'] * (1 + 1e-3 * rng.random(a['probs'].shape))
    q += (.002 * rng.normal(size=q.shape)).astype(np.float32)
    if seed == SEEDS[-1]:
        q[0, :, :, 0] += .008
    p /= p.sum(1)[:, None]
    return dict(a, traj=q, kept_traj=q[np.arange(len(q))[:, None], a['kept_ids']], probs=p, top1=p.argmax(1).astype(np.int16))


def seed_inputs(seed, large, good, reads, kind='raw'):
    """As made30.seed_inputs, on window() above."""
    hold = []

    def source():
        for i in range(n):
            row = window(seed, i, large, good, kind)
            reads['F'] += 1
            hold.append(row)
            yield row

    def side():
        for m, a, y, cv, o in hold:
            reads['second view'] += 1
            L = len(m.outs)
            common, ctx = main.features.history_columns(m.history, 31 + L, L)
            yield m, a, [0.] * 18 if ctx is None else ctx, common[4], y

    def cert():
        for m, a, y, cv, o in hold:
            reads['C'] += 1
            yield m, certificate(seed, m.superset_index, a)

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
