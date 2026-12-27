"""NDPNet T1 endpoint aggregates, the five FDE fields (research 11, 2026-12-23).  T1 entry r4 only.
fde33 supersedes fde32.py (881fb61f..., kept, never run): the joint document's seed entries now drop 'columns' (five
field names, the same as the cells' keys) as well as the replicate means, so that the joint passes this module's own
rule of no list longer than three items.  No other change.

Governing: supplement 4 (SUPP04_MTR_WOMD_FDE_AGGREGATES_20261222.md, 20ccf52c...) section 1, whose fields and definitions
are those of the signed reader amendment 02 r5 (3f0745ea...) section 1; dispatch DISPATCH_NDP_T1_PREP_20261223.md
(fac015c0...) section 5; the owner's "终点误差：要加".  A port of MTR's endpoint40.py (9d1a7dc5...): the same seed, pool,
pooled and together; the per-window values come from NDPNet's own scoring instead of MTR's journal.

FDE: 1000 x the distance between the Top-1 path and the truth at frame 30 (index 29), mm.
  E_FDE     S0, every final window, L = 0 included
  H_FDE     best gain over the legal replacements, chosen afresh by FDE, never below 0; 0 at L = 0
  Hdel_FDE  best gain over the deletions, chosen afresh by FDE, never below 0; 0 at L = 0
  W4_FDE    FDE(C) - FDE(N6)     W2_FDE    FDE(N6) - FDE(S)     (view F0-29, the main arm)
E, H, Hdel: the registered womdr/items18.cl152_quantities with FDE in the place of ADE.
W4, W2: the C, N6 and S predictions the reader already scored on ADE: C = y0 - Etil (Etil the C-med table of the window's
outer fold), N6 = C - c6 where N6 acted, S = the replacement S chose minus Etil where S acted, else C.  Nothing is fitted
or chosen again.
Points, counts, SE: womdr/endpoints.scene_summary and check_seed; the W4 and W2 pooled points also through
endpoints.pool.  Band: the first 2,000 rows of the draw matrix the seed's scoring built (draws.build_matrix's own return,
checked against the product's bootstrap digest); per row the window mean; over the passing seeds the equal-weight mean;
the 2.5% and 97.5% quantiles.  E, H, Hdel for every seed; W4, W2 only for a seed that passed the usability gate; pooled
over the passing seeds when at least two passed and they share one ordered window list with the joint step.

How the values are caught, without changing a reader byte:
  1. during each main.scoring call, the first call of cl298_core.score_ext (the fit of view F0-29, on the first pass of
     scoring's view loop) is made with _debug={} (score_ext's own parameter, documented to change no computation); from
     it Rout (the residual after the C-med table) and c6_out (the N6 correction, 0 where N6 did not act) are copied and
     the dict is dropped; the call's own arguments give E = y0 - y and each replaceable window's Top-1 action paths; its
     return gives the C, N6 and S totals, the acts and the replacement S chose.  score_ext is restored at once;
  2. during the same scoring call draws.build_matrix's return is kept (a reference, no copy);
  3. after scoring returns: checks (the caught fit is view F0-29: exactly the rows' C_eval, N6, S; the rebuilt C, N6, S
     predictions give the rows' gains; every action's 30-frame mean distance equals the reader's own action_ade, the
     reader's reconcile tolerance; the kept matrix has the product's bootstrap digest), then the cells and the 2,000
     replicate means, written to <out>/endpoint_aggregates/<seed>.json;
  4. when the handoff ends, by success or by failure: the seed records are read back and <out>/endpoint_aggregates/
     joint.json is written, without the replicate means.
NDPNet's reader keeps no native S0 FDE total, so the MTR check "E_FDE equals the native S0 FDE" becomes the per-action
check against action_ade in step 3.
A failure is that record's own state (status 'failed', the stage, a bounded category); nothing is raised into the reader
and no other output file is touched.  No error of a single window or action is written.  The replicate means stay in the
seed records: the draws are fixed and public, so where 2,000 windows or fewer differ from zero the means determine the
single values; that is why they never enter the joint document.
"""
import hashlib
import json
import math
import os
import sys
from math import fsum
from pathlib import Path

import numpy as np

FRAME, REPLICATES = 29, 2000
ITEM = 'endpoint_aggregates'
FOLDER = 'endpoint_aggregates'
VIEW = 'F0-29'
SEEDS = (20261006, 20261007, 20261008)
REL, ABS = 1e-12, 1e-8                      # main.reconcile's tolerance for the independent ADE
NOTE = ('Descriptive only: no A to E state, no comparison with the ADE margin, no primary endpoint is changed. H_FDE and '
        'Hdel_FDE choose their winner by FDE; W4_FDE and W2_FDE keep the decisions made on ADE.')
TWO = 'two of three registered seeds passed the usability gate'
ADAPTER = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
LOG = []
TEST = None            # synthetic walks only: a dict that receives each seed's caught inputs; stays None in T1


def _reg():
    from womdr import endpoints, items18, common, writers, projection_sign, draws
    return endpoints, items18, common, writers, projection_sign, draws


def need(ok, category):
    if not ok:
        from womdr.common import Stop
        raise Stop(category)


def close(a, b):
    return math.isclose(float(a), float(b), rel_tol=REL, abs_tol=ABS)


def native(cap, rows, frame=FRAME):
    """Per window (E, H, Hdel) by FDE, in row order.  Checks every action against the reader's action_ade."""
    _, I18, _, _, _, _ = _reg()
    E, acts, L = cap['E'], cap['acts'], cap['L']
    n = len(rows)
    need(E.shape == (n, 30, 2) and len(L) == n and np.isfinite(E).all(), 'fde_shape')
    out = np.zeros((n, 3))
    for i, row in enumerate(rows):
        need(int(L[i]) == len(row['outside']), 'fde_menu')
        if i in acts:
            Y, kind = np.asarray(acts[i]['Y'], dtype=float), np.asarray(acts[i]['kind'])
            need(Y.ndim == 3 and Y.shape[1:] == (30, 2) and len(kind) == len(Y) and int(kind[0]) == 0, 'fde_menu')
            need(np.array_equal(Y[0], cap['Y0'][i]), 'fde_menu')
            D = Y - Y[0] + E[i]                  # each action's path minus the truth; exactly E[i] for S0
        else:
            need(int(L[i]) == 0, 'fde_menu')
            kind, D = np.array([0]), E[i][None]
        dist = 1000.0 * np.linalg.norm(D, axis=-1)
        ade = row['action_ade']
        need(len(ade) >= len(D) and np.isfinite(dist).all(), 'fde_native')
        for k in range(len(D)):
            need(close(fsum(dist[k].tolist()) / 30, ade[k]), 'fde_native')
        J = dist[:, frame]
        q = I18.cl152_quantities(J, J, J, kind, None, int(L[i]))
        out[i] = q['S0_top1'], q['H_top1'], q['Hdel_top1']
    return out


def pairs(cap, rows, frame=FRAME):
    """Per window (W4, W2) at frame 30 from the C, N6 and S predictions the reader scored; checked against the rows."""
    E, R, c6, res, acts = cap['E'], cap['Rout'], cap['c6'], cap['result'], cap['acts']
    n = len(rows)
    need(R.shape == c6.shape == (n, 30, 2), 'fde_shape')
    a6, aS, jS = res.acted['N6|F0'], res.acted['S|F0'], res.s_choice
    out = np.zeros((n, 2))
    for i in range(n):
        eC = R[i]
        if bool(a6[i]):
            eN = R[i] - c6[i]
        else:
            need(not np.any(c6[i]), 'fde_rebuild')
            eN = eC
        j = int(jS[i])
        if bool(aS[i]):
            Y, kind = np.asarray(acts[i]['Y'], dtype=float), np.asarray(acts[i]['kind'])
            swaps = Y[kind == 2]
            need(0 <= j < len(swaps), 'fde_rebuild')
            eS = R[i] + (swaps[j] - Y[0])
        else:
            need(j == -1, 'fde_rebuild')
            eS = eC
        e0 = np.linalg.norm(E[i], axis=-1).mean()
        gain = lambda e: 1000.0 * (e0 - np.linalg.norm(e, axis=-1).mean())
        v = rows[i][VIEW]
        need(close(gain(eC), v['C_eval']) and close(gain(eN), v['N6']) and close(gain(eS), v['S']), 'fde_rebuild')
        f = lambda e: 1000.0 * float(np.linalg.norm(e[frame]))
        out[i] = f(eC) - f(eN), f(eN) - f(eS)
    return out


def same_view(cap, rows):
    """The caught fit is the F0-29 fit whose values the rows hold (exact, as main.scoring took them)."""
    res = cap['result']
    for i, row in enumerate(rows):
        v = row[VIEW]
        need(v['C_eval'] == float(res.baseline[i]) and v['N6'] == float(res.totals['N6|F0'][i])
             and v['S'] == float(res.totals['S|F0'][i]), 'fde_view')


def seed(number, product, cap, M, frame=FRAME, rows_from=0):
    """One seed's record: cells and, above the small-cell limit, the 2,000 replicate means.  Never raises."""
    EP, _, C, W, PS, DR = _reg()
    passed = bool(product.get('gate', {}).get('pass')) if isinstance(product, dict) else False
    doc = dict(analysis=ITEM, arm=VIEW, status='failed', failure=None, seed=number, unit='mm', frame=frame + 1,
               gate='passed' if passed else 'failed', adapter_sha256=ADAPTER)
    try:
        need(cap is not None and cap.get('result') is not None, 'fde_not_caught')
        rows = product['scenes']
        ids = [r['id'] for r in rows]
        n = len(ids)
        need(C.ids_digest(ids) == product['ordered_ids_sha256'], 'fde_order')
        same_view(cap, rows)
        X = native(cap, rows, frame)
        if passed:
            X = np.column_stack((X, pairs(cap, rows, frame)))
        need(np.isfinite(X).all(), 'fde_value')
        need(M is not None and DR.matrix_digest(M) == product['bootstrap']['sha'] and M.shape[1] == n
             and len(M) >= rows_from + REPLICATES, 'fde_matrix')
        cells = {k: EP.scene_summary(x, n) for k, x in zip(EP.NATIVE + EP.PAIRS, X.T)}
        EP.check_seed(cells, n, passed)
        doc.update(windows=n, order_sha256=C.ids_digest(ids), cells=cells, columns=list(cells),
                   replicates=[] if n <= C.SUPPRESS_AT else [
                       (np.bincount(row, minlength=n) @ X / n).tolist() for row in M[rows_from:rows_from + REPLICATES]],
                   status='complete')
    except Exception as e:
        doc = {k: v for k, v in doc.items() if k not in ('windows', 'order_sha256', 'cells', 'columns', 'replicates')}
        doc.update(status='failed', failure=dict(stage='compute', category=PS.category_of(e)))
    return W._clean(doc)


def not_run(number, category, stage='not run'):
    return dict(analysis=ITEM, arm=VIEW, status='failed', seed=number, failure=dict(stage=stage, category=category))


def pool(cells, passers, n):
    """Points only: the mean over the passing seeds.  W4 and W2 go through the registered pool() as well."""
    EP, _, C, _, _, _ = _reg()
    if n <= C.SUPPRESS_AT:
        return {k: EP.suppressed(n) for k in EP.NATIVE + EP.PAIRS}
    out = {k: dict(point=fsum(cells[s][k]['point'] for s in passers) / len(passers), unit='mm', support=n)
           for k in EP.NATIVE + EP.PAIRS}
    need({k: out[k] for k in EP.PAIRS} == EP.pool({s: cells[s] for s in passers}, passers, n), 'fde_pool')
    return out


def pooled(docs, passers, n):
    """Points by pool(), bands from the replicate means of the passing seeds, which share each draw and one list."""
    EP, _, C, _, _, _ = _reg()
    out = pool({s: docs[s]['cells'] for s in passers}, passers, n)
    if n > C.SUPPRESS_AT:
        R = np.array([docs[s]['replicates'] for s in passers], dtype=float)
        need(R.shape == (len(passers), REPLICATES, 5) and np.isfinite(R).all(), 'fde_replicates')
        for k, x in zip(EP.NATIVE + EP.PAIRS, R.mean(0).T):
            out[k]['ci95'] = np.quantile(x, [.025, .975]).tolist()
    return out


def shape_ok(obj):
    """The joint document: no replicate key and no list longer than three items anywhere."""
    if isinstance(obj, dict):
        return 'replicates' not in obj and all(shape_ok(v) for v in obj.values())
    if isinstance(obj, (list, tuple)):
        return len(obj) <= 3 and all(shape_ok(v) for v in obj)
    return True


def together(docs, ref):
    """docs: seed -> record read back (or None).  ref: (windows, order digest) of the joint step's ordered list, or
    None.  The passing seeds are those whose record says the gate passed.  Never raises."""
    EP, _, C, W, PS, _ = _reg()
    passers = [s for s in SEEDS if docs.get(s) and docs[s].get('gate') == 'passed']
    keep = lambda s, d: dict({k: v for k, v in d.items() if k not in ('replicates', 'columns')},
                             gate='passed' if s in passers else 'failed: archived, not interpreted')
    out = dict(analysis=ITEM, status='complete', failure=None, note=NOTE, frame=FRAME + 1, passing=passers,
               seeds={str(s): keep(s, docs.get(s) or not_run(s, 'record_absent')) for s in SEEDS}, pooled=None,
               label=TWO if len(passers) == 2 else None,
               reason=None if len(passers) >= 2 else 'fewer than two seeds passed the gate: no pooled value')
    try:
        have = {s: d for s, d in docs.items() if d and d.get('status') == 'complete'}
        need(all(d['seed'] == s for s, d in have.items()), 'fde_seed_record')
        for s, d in have.items():
            EP.check_seed(d['cells'], d['windows'], s in passers)
        if len(passers) >= 2:
            if not set(passers) <= set(have):
                out.update(status='failed', failure=dict(stage='joint', category='passing_record_incomplete'))
            elif ref is not None and {(have[s]['windows'], have[s]['order_sha256']) for s in passers} == {tuple(ref)}:
                out['pooled'] = pooled(have, passers, ref[0])
            else:
                out.update(status='failed', failure=dict(stage='joint', category='window_lists_differ'), reason='the '
                           'passing seeds and the joint step do not have one ordered window list: no pooled point and '
                           'no pooled band')
        absent = [str(s) for s in SEEDS if s not in have]
        if absent and out['failure'] is None:
            out.update(status='failed', failure=dict(stage='joint', category='seed_record_absent', seeds=absent))
    except Exception as e:
        out.update(status='failed', pooled=None, failure=dict(stage='joint', category=PS.category_of(e)))
    if out['pooled'] is None and out['reason'] is None:
        out['reason'] = 'no pooled value: ' + out['failure']['category']
    out = W._clean(out)
    if not shape_ok(out):
        out = dict(analysis=ITEM, status='failed', pooled=None, passing=passers,
                   failure=dict(stage='joint', category='fde_joint_shape'), reason='refused: per-draw values in the joint')
    return out


def encode(doc):
    return json.dumps(doc, ensure_ascii=False, sort_keys=True, allow_nan=False).encode('utf8')


def write_new(path, data):
    fd = os.open(str(path), os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(fd, 'wb') as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())


class attached:
    """Install for one T1 call; restores main.scoring, draws.build_matrix and cl298_core.score_ext on exit."""

    def __init__(self, main, out):
        self.main, self.out = main, Path(out)
        self.ref = None
        self.written = {}

    def folder(self):
        f = self.out / FOLDER
        if not f.is_dir():
            f.mkdir(mode=0o700)
        return f

    def __enter__(self):
        m = self.main
        kernel = m.r.fit.__globals__['cl298_core']
        draws = m.draws
        orig_scoring, orig_score_ext, orig_build = m.scoring, kernel.score_ext, draws.build_matrix
        self.orig = (orig_scoring, kernel, orig_score_ext, draws, orig_build)

        def scoring(*args, **kw):
            cap, kept = {}, []

            def score_ext(dev, X, Y0, E, acts, *a, **k):
                kernel.score_ext = orig_score_ext
                d = {}
                k['_debug'] = d
                res = orig_score_ext(dev, X, Y0, E, acts, *a, **k)
                try:
                    cap.update(E=np.array(E, dtype=float), Y0=np.array(Y0, dtype=float), acts=acts,
                               L=np.asarray(dev.L).copy(), Rout=np.array(d['Rout'], dtype=float),
                               c6=np.array(d['c6_out'], dtype=float), result=res)
                except Exception as e:
                    LOG.append((args[1] if len(args) > 1 else None, 'catch ' + type(e).__name__))
                d.clear()
                return res

            def build_matrix(n):
                M = orig_build(n)
                if not kept:
                    kept.append(M)
                return M
            kernel.score_ext, draws.build_matrix = score_ext, build_matrix
            try:
                out = orig_scoring(*args, **kw)
            finally:
                kernel.score_ext, draws.build_matrix = orig_score_ext, orig_build
            try:
                number = out[0]['seed']
                if TEST is not None:
                    p = out[0]
                    TEST[number] = dict(cap=dict(cap), M=kept[0] if kept else None, gate=dict(p['gate']),
                                        bootstrap=dict(p['bootstrap']), order=p['ordered_ids_sha256'],
                                        rows=[dict(id=r['id'], outside=list(r['outside']), action_ade=list(r['action_ade']),
                                                   view=dict(r[VIEW])) for r in p['scenes']])
                doc = seed(number, out[0], cap if cap else None, kept[0] if kept else None)
                if self.ref is None and number == SEEDS[0] and isinstance(out[0].get('scenes'), list):
                    self.ref = (len(out[0]['scenes']), out[0].get('ordered_ids_sha256'))
                path = self.folder() / ('%d.json' % number)
                write_new(path, encode(doc))
                self.written[number] = hashlib.sha256(path.read_bytes()).hexdigest()
                LOG.append((number, 'seed record', doc['status']))
            except Exception as e:
                LOG.append((None, 'seed ' + type(e).__name__, str(e)[:160]))
            cap.clear()
            kept.clear()
            return out
        m.scoring = scoring
        return self

    def __exit__(self, *exc):
        orig_scoring, kernel, orig_score_ext, draws, orig_build = self.orig
        self.main.scoring = orig_scoring
        kernel.score_ext, draws.build_matrix = orig_score_ext, orig_build
        try:
            docs = {}
            for s in SEEDS:
                p = self.out / FOLDER / ('%d.json' % s)
                docs[s] = json.loads(p.read_bytes()) if s in self.written and p.is_file() else None
                if docs[s] is not None and hashlib.sha256(p.read_bytes()).hexdigest() != self.written[s]:
                    docs[s] = None
            if self.written and self.out.is_dir():
                write_new(self.folder() / 'joint.json', encode(together(docs, self.ref)))
                LOG.append((None, 'joint record', 'written'))
        except Exception as e:
            LOG.append((None, 'joint ' + type(e).__name__, str(e)[:160]))
        return False
