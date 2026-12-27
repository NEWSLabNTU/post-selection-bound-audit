"""made35.py (unchanged) with kinds of windows its seeds never had. change(modes) replaces its window() and streams:
  menus   windows without outside candidates have fewer neighbours, as in the real set: 0, 1, 2, 5, 12; the last window has none
  top1    the most probable path is the same for every input except in three windows: small cells of the Top-1 version
  flat    in all windows but three every deletion leaves the paths of S0: small cells almost everywhere
  six     as flat, but six windows keep their deletions: more than four, and some draws hold none of them
The changes are those of the second reviewer's gen3.py (records/evidence_r7).
Environment WINDOWS=170: that many windows instead of 25, the same number in every outer fold. The registered table writes
another word beside a cell once it holds 150 windows, which 25 windows can never show."""
import os

import made30
if os.environ.get('WINDOWS'):
    made30.n = int(os.environ['WINDOWS'])
    made30.ids = tuple(sorted(k for f in range(5) for k in
                              [x for x in ('s%04d' % j for j in range(4000)) if made30.independent.fold(x) == f][:made30.n // 5]))
    assert len(made30.ids) == made30.n
    made30.draws = made30.np.random.Generator(made30.np.random.PCG64(20261115)).integers(0, made30.n, (20000, made30.n))
    made30.index = made30.H(made30.json.dumps(made30.ids).encode())
import made35
from made35 import *
made35.SPEED = SPEED = (made35.SPEED * (n // 25 + 1))[:n]

FEW = {n - 1: 0, n - 2: 1, n - 3: 2, 10: 5, 12: 12}
occupied = lambda m: sum(s is not None for s in m.slots) - 1


def change(modes):
    base, cert = made35.window, made35.certificate

    def window(seed, i, large, good, kind='raw'):
        m, raw, y, cv, o = base(seed, i, large, good, kind)
        keep = {'flat': (7, 8, 11), 'six': (7, 8, 11, 13, 14, 15)}
        if 'top1' in modes and i not in (7, 8, 11):
            raw['probs'][:] = raw['probs'][0]
        if any(k in modes and i not in v for k, v in keep.items()):
            for k in ('traj', 'kept_ids', 'probs'):
                raw[k][1:32] = raw[k][0]
        raw['top1'] = raw['probs'].argmax(1).astype(np.int16)
        raw['kept_traj'] = raw['traj'][np.arange(len(raw['traj']))[:, None], raw['kept_ids']]
        if 'menus' in modes and i in FEW:
            k = 1 + FEW[i]
            slots = SLOTS[:k] + [None] * (32 - k)
            raw = {a: b[:k] for a, b in raw.items()}
            stage = dict(context=m.stage['context'][:k - 1], outside=[])
            m = NS(**dict(vars(m), slots=slots, outs=[], physical=native.menu(slots, []), stage=stage, objects=stage))
            o = o[:k - 1]
        return m, raw, y, cv, o

    def certificate(seed, i, a):
        """Drawn for the whole menu, then cut, so that the numbers do not depend on the mode."""
        if len(a['probs']) in {1 + k for k in FEW.values()} and 'menus' in modes:
            whole = cert(seed, i, base(seed, i, 6, True)[1])
            return {k: v[:len(a['probs'])] for k, v in whole.items()}
        return cert(seed, i, a)

    def seed_inputs(seed, large, good, reads, kind='raw'):
        view, c, _, binding = made35_inputs(seed, large, good, reads, kind)
        rows = [window(seed, i, large, good, kind) for i in range(n)]

        def side():
            for m, a, y, cv, o in rows:
                reads['second view'] += 1
                L = len(m.outs)
                common, ctx = main.features.history_columns(m.history, occupied(m) + L, L)
                yield m, a, [0.] * 18 if ctx is None else ctx, common[4], y

        def order():
            for m, a, y, cv, o in rows:
                reads['O_CERT'] += 1
                yield m.sid, [s for s in m.slots[1:] if s is not None], o
        view.independent = side()
        binding.counts = (n, sum(len(m.physical) for m, *_ in rows), sum(occupied(m) for m, *_ in rows))
        return view, c, order(), binding
    made35_inputs = made35.seed_inputs
    made35.window, made35.certificate = window, certificate
    return window, certificate, seed_inputs
