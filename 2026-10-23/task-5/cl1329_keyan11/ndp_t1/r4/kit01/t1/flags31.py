"""NDPNet T1 per-window acted flags (research 11, 2026-12-23).  T1 entry r3 only.

Answer ANSWER_KEYAN11_ACTED_FLAGS_20261222.md (c2d3279f...) section 1: the N6 acted flag goes into each seed's
restricted private file (actions.jsonl), from the same read, the same fold fits and the same prior view as the main
table.  The reader (p01 package) keeps it only in memory (cl298_core ACT['N6|F0'], from gated(): score > tau).
Every reader byte stays unchanged.  During one T1 call this module:
  1. wraps main.scoring; inside each call it wraps reader_r2.fit for exactly the first len(main.VIEWS) calls (the
     per-view fits in scoring's view loop), keeps those result objects and then restores the original fit, so the
     policy training that follows receives the original function;
  2. after scoring returns, checks per view that the kept result reproduces, in row order, every row's C_eval, N6, S
     and S flag exactly; only then writes into that view's dict N6_abstain (not result.acted['N6|F0'][i]) and
     S_eligible (len(outside) >= 1, the reader's own repl rule, cross-checked against the row's replacement menu);
  3. on any exception or mismatch writes None to both fields of that view for every row (missing record, never an
     abstention), keeps the reason in LOG and never raises, so the main table and the supplement go on unchanged.
Scene-level keys are unchanged, so main.private's field check is unchanged.  The flags never enter joint.json or
restricted_summary.json: both are built from per-seed and pooled statistics, not from rows.
"""
FIELDS = ('N6_abstain', 'S_eligible')
LOG = []


def _flags(rows, key, res):
    """Per-window (N6_abstain, S_eligible) for one view, or raise."""
    n = len(rows)
    base = res.baseline
    n6, s = res.totals['N6|F0'], res.totals['S|F0']
    a6, a_s = res.acted['N6|F0'], res.acted['S|F0']
    if not (len(base) == len(n6) == len(s) == len(a6) == len(a_s) == n):
        raise ValueError('length')
    out = []
    for i, row in enumerate(rows):
        v = row[key]
        if not (v['C_eval'] == float(base[i]) and v['N6'] == float(n6[i]) and v['S'] == float(s[i])):
            raise ValueError('row %d: kept fit does not reproduce the row' % i)
        f = v['S_abstain']
        if type(f) is not bool or f != (not bool(a_s[i])):
            raise ValueError('row %d: S flag' % i)
        acted6 = bool(a6[i])
        if not acted6 and v['N6'] != v['C_eval']:
            raise ValueError('row %d: N6 abstained but N6 differs from C_eval' % i)
        eligible = len(row['outside']) >= 1
        if eligible != any(k[0] == 'R' for k in row['actions']):
            raise ValueError('row %d: menu' % i)
        if not eligible and (acted6 or not f):
            raise ValueError('row %d: acted without a replacement menu' % i)
        out.append((not acted6, eligible))
    return out


def attach(seed, rows, kept, views):
    """Write the two fields into every row's view dicts.  Never raises."""
    for v, key in enumerate(views):
        try:
            if v >= len(kept):
                raise ValueError('fit result not kept')
            vals = _flags(rows, key, kept[v])
            LOG.append((seed, key, 'written', len(vals)))
        except Exception as e:
            vals = None
            LOG.append((seed, key, type(e).__name__, str(e)[:160]))
        try:
            for i, row in enumerate(rows):
                d = row[key]
                if vals is None:
                    d['N6_abstain'] = d['S_eligible'] = None
                else:
                    d['N6_abstain'], d['S_eligible'] = vals[i]
        except Exception as e:
            LOG.append((seed, key, 'write ' + type(e).__name__, str(e)[:160]))


class attached:
    """Install for one T1 call; restores main.scoring and reader_r2.fit on exit."""

    def __init__(self, main):
        self.main = main

    def __enter__(self):
        m = self.main
        r = m.r
        orig_scoring, orig_fit = m.scoring, r.fit
        views = tuple(m.VIEWS)
        self.orig = (orig_scoring, orig_fit)

        def scoring(*args, **kw):
            kept = []

            def fit(*a, **k):
                res = orig_fit(*a, **k)
                if len(kept) < len(views):
                    kept.append(res)
                if len(kept) >= len(views):
                    r.fit = orig_fit
                return res
            r.fit = fit
            try:
                out = orig_scoring(*args, **kw)
            finally:
                r.fit = orig_fit
            try:
                attach(out[0]['seed'], out[0]['scenes'], kept, views)
            except Exception as e:
                LOG.append((None, None, 'attach ' + type(e).__name__, str(e)[:160]))
            return out
        m.scoring = scoring
        return self

    def __exit__(self, *exc):
        self.main.scoring, self.main.r.fit = self.orig
        return False
