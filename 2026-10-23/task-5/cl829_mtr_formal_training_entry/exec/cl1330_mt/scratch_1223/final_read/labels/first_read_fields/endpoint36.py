"""MTR WOMD (241), CL1334 supplement 04. CANDIDATE, not installed, issues nothing. Supersedes endpoint34.py (kept): the
numbers are the same; together() keeps the pooled values when only a seed that failed its gate is missing. Five descriptive endpoint
aggregates, arm F only, mm. Fields and definitions are those of the signed reader amendment 02 r5 (3f0745ea) section 1.
FDE is the position error of the Top-1 path at frame 30 (3 s), Top-1 of all 64, lowest raw ID on a tie.
  E_FDE     FDE of S0, every final window, L = 0 included
  H_FDE     best gain over the legal replacements, chosen afresh by FDE, never below 0; 0 at L = 0
  Hdel_FDE  best gain over the deletions, chosen afresh by FDE, never below 0; 0 at L = 0, where none is evaluated
  W4_FDE    FDE(C-eval) - FDE(N6)     W2_FDE    FDE(N6) - FDE(S)
Corrections, acts and choices are those already made on ADE; nothing is fitted or chosen again for W4 and W2.
H and Hdel come from the reader's own rule (fit29 cl152_quantities) with FDE in the place of ADE. Point, count and
standard error across windows come from the registered womdr/endpoints.py.
E, H, Hdel for every seed; W4, W2 only for a seed that passed the usability gate. Pooled over the passing seeds,
equal weight, when at least two passed. Band of the pooled value: the reader's inherited scene bootstrap
(cl197_bootstrap): the first 2,000 rows of the shared draws, 2.5% and 97.5% quantiles; the seeds share each draw.
What is written: the cells and the 2,000 replicate means of each field. No error of a single window or input is written
as such. But the draws are fixed and public to the reader of the file, so the means are 2,000 equations: where fewer than
2,000 windows can differ from zero, their single values can be solved from them. The records stay in the private folder.
"""
from math import fsum
from pathlib import Path

import numpy as np

from fit29 import items18_k31
from projection33 import C, PS, need, writers
from womdr import endpoints as EP

NATIVE, PAIRS = EP.NATIVE, EP.PAIRS
FRAME, REPLICATES = 29, 2000
ITEM = 'endpoint_aggregates'
NOTE = ('Descriptive only: no A to E state, no comparison with the ADE margin, no primary endpoint is changed. H_FDE and '
        'Hdel_FDE choose their winner by FDE; W4_FDE and W2_FDE keep the decisions made on ADE.')
TWO = 'two of three registered seeds passed the usability gate'
ADAPTER = C.sha256_file(Path(__file__))                            # on import, so before any label
norm = lambda x: 1000 * np.linalg.norm(x, axis=-1)


def window(m, a, y):
    """E, H, Hdel of one window; then its endpoints minus the truth, S0 and the replacements in menu order."""
    end = a.Y[:, FRAME] - np.asarray(y)[FRAME]
    kind, J = np.array([t[0] for t in m.physical]), norm(end)
    need(kind[0] == 0 and len(kind) == len(end) and np.isfinite(J).all(), 'S0 first, every endpoint finite')
    q = items18_k31.cl152_quantities(J, J, J, kind, None, len(m.outs))
    return (q['S0_top1'], q['H_top1'], q['Hdel_top1']), end[0], end[kind == 2]


def pairs(rows, fit):
    """W4 and W2 per window at frame 30, as staged.fixed() forms the same three predictions for ADE."""
    c, q = np.asarray(fit.calibration)[:, FRAME], np.asarray(fit.n6_fixed)[:, FRAME]
    out = np.zeros((len(rows), 2))
    for i, (_, s0, swaps) in enumerate(rows):
        act, k = bool(fit.acted['S|F0'][i]), int(fit.s_choice[i])
        need(0 <= k < len(swaps) if act else k == -1, 'the input S chose')
        base = s0 - c[i]
        n6 = norm(base - q[i] if fit.acted['N6|F0'][i] else base)
        out[i] = norm(base) - n6, n6 - norm((swaps[k] if act else s0) - c[i])
    return out


def seed(number, n, held, M, fit=None):
    """fit: the fitted seed, only when it passed the gate."""
    doc = dict(analysis=ITEM, arm='F', status='failed', failure=None, seed=number, unit='mm', adapter_sha256=ADAPTER)
    try:
        if held.failure is not None:
            return dict(doc, failure=dict(stage='stream', category=held.failure))
        rows = held.rows
        need(len(rows) == n == M.shape[1] and len(M) >= REPLICATES, 'one row per window')
        X = np.array([r[0] for r in rows])
        if fit is not None:
            X = np.column_stack((X, pairs(rows, fit)))
        need(np.isfinite(X).all(), 'non-finite value')
        cells = {k: EP.scene_summary(x, n) for k, x in zip(NATIVE + PAIRS, X.T)}
        EP.check_seed(cells, n, fit is not None)
        doc.update(windows=n, cells=cells, columns=list(cells), replicates=[] if n <= C.SUPPRESS_AT else [
            (np.bincount(row, minlength=n) @ X / n).tolist() for row in M[:REPLICATES]], status='complete')
    except Exception as e:
        doc = {k: v for k, v in doc.items() if k not in ('windows', 'cells', 'columns', 'replicates')}
        doc.update(status='failed', failure=dict(stage='compute', category=PS.category_of(e)))
    return writers._clean(doc)


def not_run(number, category, stage='not run'):
    return dict(analysis=ITEM, arm='F', status='failed', seed=number, failure=dict(stage=stage, category=category))


def pool(cells, passers, n):
    """Points only: the mean over the passing seeds. W4 and W2 go through the registered pool() as well."""
    if n <= C.SUPPRESS_AT:
        return {k: EP.suppressed(n) for k in NATIVE + PAIRS}
    out = {k: dict(point=fsum(cells[s][k]['point'] for s in passers) / len(passers), unit='mm', support=n) for k in NATIVE + PAIRS}
    need({k: out[k] for k in PAIRS} == EP.pool({s: cells[s] for s in passers}, passers, n), 'registered pool')
    return out


def pooled(docs, passers, n):
    """Points by pool(), bands from the replicate means of the passing seeds, which share each draw."""
    out = pool({s: docs[s]['cells'] for s in passers}, passers, n)
    if n > C.SUPPRESS_AT:
        R = np.array([docs[s]['replicates'] for s in passers], dtype=float)
        need(R.shape == (len(passers), REPLICATES, 5) and np.isfinite(R).all(), 'replicates')
        for k, x in zip(NATIVE + PAIRS, R.mean(0).T):
            out[k]['ci95'] = np.quantile(x, [.025, .975]).tolist()
    return out


def together(docs, passers):
    """In the later joint process. The replicates stay in the seeds' records. The pooled values need the passing seeds
    only; the document is complete only with all three."""
    passers = [int(s) for s in passers]
    keep = lambda s, d: dict({k: v for k, v in d.items() if k != 'replicates'},
                             gate='passed' if s in passers else 'failed: archived, not interpreted')
    out = dict(analysis=ITEM, status='complete', failure=None, note=NOTE, frame=FRAME + 1, passing=passers,
               seeds={str(s): keep(s, docs[s] or not_run(s, 'record_absent')) for s in C.SEEDS}, pooled=None,
               label=TWO if len(passers) == 2 else None,
               reason=None if len(passers) >= 2 else 'fewer than two seeds passed the gate: no pooled value')
    try:
        have = {s: d for s, d in docs.items() if d and d['status'] == 'complete'}
        need(all(d['seed'] == s for s, d in have.items()) and len({d['windows'] for d in have.values()}) <= 1, 'one window list')
        for s, d in have.items():
            EP.check_seed(d['cells'], d['windows'], s in passers)
        if len(passers) >= 2 and set(passers) <= set(have):
            out['pooled'] = pooled(have, passers, have[passers[0]]['windows'])
        absent = [str(s) for s in C.SEEDS if s not in have]
        if absent:
            out.update(status='failed', failure=dict(stage='joint', category='seed_record_absent', seeds=absent))
    except Exception as e:
        out.update(status='failed', pooled=None, failure=dict(stage='joint', category=PS.category_of(e)))
    return writers._clean(out)
