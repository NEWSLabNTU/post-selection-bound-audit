"""NDPNet T1 per-window quantities for the post-read table (research 11, 2026-12-23).  T1 entry r5 only.

Governing: supplement SUPP01_NDP_T1_RUNTIME_20261223.md (b26f3df4...) section 3, agreed by the owner at 20:50
(OWNER_FIRST_READ_ANSWERS_20261223.txt, bff8a0cd..., line 4).  Main prior view only (F0-29).  For every window with a
replacement menu, from the same read, the same outer-fold fits and the same choices as the main table:
  N6_projection  the signed inner product <rhat, v_k> of N6's chosen fit in the window's outer fold, taken before the
                 threshold (cl259_core.n6_inner; N6 acts where the layer has a training window, the product is not 0
                 and its absolute value exceeds the fold threshold);
  N6_threshold   that outer fold's N6 threshold tau;
  N6_fit_mm      the residual predicted by N6's chosen fit (the ridge fit of the alpha N6 chose in that outer fold),
                 as its mean per-frame length in mm: cl248_core.gate_score(BASEB[alpha_N6][a][k]);
  S_fit_mm       the same for the fit S chose in that outer fold (alpha of S's choice).
Windows without a replacement menu (L = 0) get None in all four.  A value that is not finite is written as the string
'inf', '-inf' or 'nan', so the row stays valid JSON.  The S replacement displacement is not recorded (section 3).

How the values are caught, without changing a reader byte:
  1. on entry, cl298_core.score_ext is replaced, for this T1 call only, by a pass-through; during each main.scoring
     call it is armed for its first call (the fit of view F0-29, the first pass of scoring's view loop).  The armed
     call runs score_ext with _debug (score_ext's own parameter, documented to change no computation; when fde33 is
     attached it is fde33's dict, else one of ours), and before it returns reads from that dict BASEB, fields, n6,
     c6_out and pos_r, and from the return per_fold and acted.  Every later call passes straight through;
  2. per outer fold: N6's chosen (alpha, kappa, tau) in the dict equals the one in per_fold; the test windows equal
     the dict's; from fields('N6', a, alpha) the signed products; the gate rebuilt from them (has, product != 0,
     |product| > tau) must equal the reader's own N6 acted flags, and the correction rebuilt from them
     (cl259_core.n6_corr with the chosen kappa) must equal the reader's own c6_out on every acted window (this fixes
     the sign); then the four values;
  3. after scoring returns: the kept fit must reproduce, row by row and exactly, every row's C_eval, N6 and S of view
     F0-29 (the rows are in the fit's window order); only then the four values are written into that view's dict.
On any exception or mismatch all four fields are None for every row of that seed (a missing record), the reason goes
to LOG, and nothing is raised: the main table, the flags and the endpoint aggregates go on unchanged.
Scene-level keys are unchanged, so main.private's field check is unchanged.  The values never enter joint.json or
restricted_summary.json: both are built from per-seed and pooled statistics, not from rows.
Entry order (entry35): win35 is entered before flags31 and fde33, so fde33's own first-call wrapper calls this module's
pass-through, which calls the original score_ext with fde33's _debug dict; fde33 copies and clears it after this
module has read it."""
import math

import numpy as np

VIEW = 'F0-29'
FIELDS = ('N6_projection', 'N6_threshold', 'N6_fit_mm', 'S_fit_mm')
LOG = []
TEST = None          # PC tests only: a dict that receives each seed's kept values


def _num(x):
    x = float(x)
    if math.isfinite(x):
        return x
    return 'nan' if math.isnan(x) else ('inf' if x > 0 else '-inf')


def extract(d, res, fold, repl, W, K9):
    """Per window the four values (tuple) or None, from score_ext's _debug dict d and its return res; or raise."""
    fold = np.asarray(fold)
    repl = np.asarray(repl, dtype=bool)
    n = len(fold)
    BASEB, fields, n6, pos_r, c6 = d['BASEB'], d['fields'], d['n6'], d['pos_r'], d['c6_out']
    pf6 = {x['outer_fold']: x['chosen'] for x in res.per_fold['N6|F0']}
    pfs = {x['outer_fold']: x['chosen'] for x in res.per_fold['S|F0']}
    act6 = np.asarray(res.acted['N6|F0'], dtype=bool)
    if not (len(act6) == n == len(pos_r) and set(pf6) == set(pfs) == set(n6) == set(int(f) for f in fold[repl])):
        raise ValueError('folds')
    out = [None] * n
    for a in sorted(pf6):
        ch = n6[a]['ch']
        if any(ch[k] != pf6[a][k] for k in ('alpha', 'p', 'tau')):
            raise ValueError('fold %d: N6 choice' % a)
        te = np.flatnonzero((fold == a) & repl)
        if not np.array_equal(te, n6[a]['te']):
            raise ValueError('fold %d: test windows' % a)
        F = fields('N6', a, ch['alpha'])
        pte = pos_r[te]
        ip = np.asarray(F['ip'], dtype=np.float64)[pte]
        ok = np.asarray(F['has'], dtype=bool)[pte] & (ip != 0)
        sc = np.where(ok, np.abs(ip), np.nan)
        acted = np.isfinite(sc) & (sc > ch['tau'])
        if not np.array_equal(acted, act6[te]):
            raise ValueError('fold %d: N6 acted flags not reproduced' % a)
        c, _, _ = K9.n6_corr(ip, np.asarray(F['V'])[pte], np.asarray(F['mk'])[pte], np.asarray(F['has'])[pte], ch['p'])
        if not np.array_equal(np.where(acted[:, None, None], c, 0.0), c6[te]):
            raise ValueError('fold %d: N6 correction not reproduced' % a)
        g6 = W.gate_score(BASEB[ch['alpha']][a][te])
        gs = W.gate_score(BASEB[pfs[a]['alpha']][a][te])
        tau = _num(ch['tau'])
        for j, k in enumerate(te):
            out[int(k)] = (_num(ip[j]), tau, _num(g6[j]), _num(gs[j]))
    if any((v is None) == bool(repl[k]) for k, v in enumerate(out)):
        raise ValueError('coverage')
    return out


def check_rows(rows, res, vals):
    """The kept fit is the F0-29 fit whose values the rows hold; or raise."""
    n = len(rows)
    base, n6, s = res.baseline, res.totals['N6|F0'], res.totals['S|F0']
    if not (len(base) == len(n6) == len(s) == len(vals) == n):
        raise ValueError('length')
    for i, row in enumerate(rows):
        v = row[VIEW]
        if not (v['C_eval'] == float(base[i]) and v['N6'] == float(n6[i]) and v['S'] == float(s[i])):
            raise ValueError('row %d: kept fit does not reproduce the row' % i)
        if (vals[i] is None) != (len(row['outside']) == 0):
            raise ValueError('row %d: menu' % i)


def attach(seed, rows, kept):
    """Write the four fields into every row's F0-29 dict.  Never raises."""
    vals = None
    try:
        if not isinstance(kept, tuple):
            raise kept if isinstance(kept, Exception) else ValueError('fit not kept')
        vals, res = kept
        check_rows(rows, res, vals)
        LOG.append((seed, VIEW, 'written', sum(v is not None for v in vals)))
    except Exception as e:
        vals = None
        LOG.append((seed, VIEW, type(e).__name__, str(e)[:160]))
    try:
        for i, row in enumerate(rows):
            x = vals[i] if vals is not None else None
            row[VIEW].update(zip(FIELDS, x if x is not None else (None,) * len(FIELDS)))
    except Exception as e:
        LOG.append((seed, VIEW, 'write ' + type(e).__name__, str(e)[:160]))
    if TEST is not None:
        TEST[seed] = None if vals is None else list(vals)


class attached:
    """Install for one T1 call; restores main.scoring and cl298_core.score_ext on exit."""

    def __init__(self, main):
        self.main = main

    def __enter__(self):
        m = self.main
        kernel = m.r.fit.__globals__['cl298_core']
        W, K9 = kernel.W, kernel.K9
        orig_scoring, orig_score_ext = m.scoring, kernel.score_ext
        self.orig = (orig_scoring, kernel, orig_score_ext)
        state = dict(armed=False, kept=None)

        def score_ext(dev, X, Y0, E, acts, *a, **k):
            if not state['armed']:
                return orig_score_ext(dev, X, Y0, E, acts, *a, **k)
            state['armed'] = False
            d = k.get('_debug')
            own = d is None
            if own:
                d = {}
                k['_debug'] = d
            res = orig_score_ext(dev, X, Y0, E, acts, *a, **k)
            try:
                state['kept'] = (extract(d, res, dev.fold, dev.repl, W, K9), res)
            except Exception as e:
                state['kept'] = e
            if own:
                d.clear()
            return res

        def scoring(*args, **kw):
            state['armed'], state['kept'] = True, None
            try:
                out = orig_scoring(*args, **kw)
            finally:
                state['armed'] = False
            kept, state['kept'] = state['kept'], None
            try:
                attach(out[0]['seed'], out[0]['scenes'], kept)
            except Exception as e:
                LOG.append((None, None, 'attach ' + type(e).__name__, str(e)[:160]))
            return out
        kernel.score_ext = score_ext
        m.scoring = scoring
        return self

    def __exit__(self, *exc):
        orig_scoring, kernel, orig_score_ext = self.orig
        self.main.scoring = orig_scoring
        kernel.score_ext = orig_score_ext
        return False
