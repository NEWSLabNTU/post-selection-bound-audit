"""MTR WOMD (241). CANDIDATE, not installed, issues nothing. Supersedes projection33.py (kept): the note, the reasons for
what is not computed and this text follow the registration page; the joint document says itself what is absent. No number
changes.
Projection and sign, extension site S7: arm F, S0 and every deletion. No predictor, no provider, no opening of labels.
Governing: REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md, Part A (275fcb66 when this was written; not signed yet).

Every statistic, the resampling, the small-cell rule and the wording come from the registered files in
projection_sign/ (cl485_core, cl474_core, cl240_core, womdr), copied without a change and checked by ready().
What is defined here is what differs for MTR, section A3 of the page:
  - each input has its own six retained raw IDs; the main version takes the one with the least true ADE among them,
    the lowest raw ID on an exact tie (the frozen core keeps the probability winner on a tie, so it is not used here);
  - "switched" compares raw IDs, and entries to and exits from the other input's six are counted;
  - the Top-1 version takes the most probable of all 64, the lowest raw ID on a tie, retained or not;
  - of the older companion table only top1 and min6 over deletions are computed. fixed6 (a choice of scope), the
    replacement group and the two columns against six-mode movement are given as absent.

Use: ready() before the label stream is opened; Held.add once per window inside the stream; seed() after item 12a,
with the donors item 12a drew; together() in the later joint process. A fault stays in this analysis.
"""
from pathlib import Path
from types import SimpleNamespace as NS
import sys

import numpy as np

PKG = Path(__file__).resolve().with_name('projection_sign')
for p in (PKG, PKG / 'frozen', PKG / 'cl298'):
    if str(p) not in sys.path:
        sys.path.append(str(p))
from womdr import common as C, draws, projection_bindings as PB, writers
from womdr import projection_sign as PS, projection_sign_joint as PJ

SITE = 7
METHODS, GROUPS = ('top1', 'min6'), ('delete', 'legal_delete')
HELPERS = {
    'womdr/__init__.py': '4670e1564f1413c041abd5eb74f0c711deb2d88197ca93989881e49e33005fee',
    'womdr/common.py': '01b2b80b24dc0d1bfb981467c123847af9479d42db87cd63c4cc9db2284fb4f4',
    'womdr/draws.py': '526e1b3dfff77039b788549c89ddf8bb434d821c0dbb253629118506928d2b85',
    'womdr/endpoints.py': 'bcff38ef2089b4e9dfc3f381d7ff0116231f9d81c9b2dd6c49ebb736c50073b8',
    'womdr/inputs.py': '9aa893271eb7e8e2fd6c384c812bc2c206d9be986b0f0670f807ac418c690b99',
    'womdr/projection_bindings.py': '411072d55dd7c39f8d36411cc29e78c778a5c7feacc45e7dffd229cb57a5877c',
    'womdr/writers.py': '6a3935a6f2884f3500d3f1f0b91ab1e1b2ac3a15ed96b0f3569cded4b408caba'}
MOTION = 'absent: it averages over six matched modes, and every MTR input returns its own six raw IDs'
ABSENT = {'fixed6': 0, 'replace': 'absent: the signed plan defines no replacement entry',
          'magnitude_motion': MOTION, 'sign_motion': MOTION}
NOTE = ('Site S7, MTR: an architecture-secondary extension site, not an original confirmatory site; definitions and '
        'readings: registration supplement MTR WOMD S7, Part A. S1, S5, S6 and S7 are read on one set, the WOMD evaluation '
        'set, and are not independent replications. Arm F only, S0 and every deletion. '
        'Main version: of the six raw IDs each input itself retained, the one with the least true ADE; an exact tie '
        'goes to the lowest raw ID, where addendum v0.10 keeps the probability winner; switched means that the raw ID '
        'changed. Top-1 version: the most probable of all 64, retained or not. A seed listed as usability_gate did not '
        'pass the gate: nothing was computed for it, no analysis failed.')


def need(ok, why):
    if not ok:
        raise ValueError(why)


def name(site):
    return 'projection_sign_S%d' % site


def ready():
    """Before any label is read: the packaged bytes, the modules loaded from here, the registered wording. Raises."""
    for rel, sha in {**PB.package_files(), **HELPERS}.items():
        C.check_sha(PKG / rel, sha, rel)
    for m in (C, draws, PB, writers, PS, PJ):
        need(Path(m.__file__).resolve().parent == PKG / 'womdr', 'another womdr is loaded')
    PJ.wording()
    return PS.load_core()


ADAPTER = C.sha256_file(__file__)                                  # on import, so before any label


def bindings():
    return writers._clean(dict(PB.product_bindings(), mtr_adapter_sha256=ADAPTER))


# ------------------------------------------------------------------------------------------------ inside the stream
def window(K, sid, outside, kind, q, keep, p, y):
    """S0 and the deletions of one window: gains, displacements and the S0 error of both versions. All in memory."""
    on = np.flatnonzero(np.asarray(kind) != 2)
    need(kind[0] == 0 and np.array_equal(on, np.arange(len(on))) and np.all(np.asarray(kind)[1:len(on)] == 1),
         'S0 first, then the deletions')
    q, keep, p = q[on], np.asarray(keep)[on].astype(int), p[on]
    r = np.arange(len(on))
    ade = K.ref.C.ade_mm(q, y)
    kept = np.take_along_axis(ade, keep, axis=1)
    best = np.where(kept == kept.min(1)[:, None], keep, q.shape[1]).min(1)
    top = p.argmax(1)
    fields = {}
    for method, k in (('top1', top), ('min6', best)):
        x = q[r, k]
        fields[method] = NS(d=(ade[0, k[0]] - ade[r, k])[1:], delta=(x - x[0])[1:], switched=(k != k[0])[1:],
                            error=x[0] - y)
    return NS(id=sid, outside=outside, fields=fields,
              entered=~(best[1:, None] == keep[:1]).any(1),          # chosen by the deletion, not among S0's six
              left=~(best[0] == keep[1:]).any(1),                    # chosen by S0, not among the deletion's six
              top_outside=~(top[:, None] == keep).any(1))            # S0 first


class Held:
    """What the label stream leaves in memory for this analysis. A fault ends only the collection."""

    def __init__(self, K):
        self.K, self.rows, self.failure = K, [], None

    def add(self, m, a, y):
        if self.failure is None:
            try:
                kind = np.array([t[0] for t in m.physical])
                self.rows.append(window(self.K, m.sid, len(m.outs), kind, a.q, a.k, a.p, y))
            except Exception as e:
                self.rows, self.failure = [], PS.category_of(e)


# ------------------------------------------------------------------------------------------------ one seed
def accumulator(K):
    """cl485_core.Seed with the two versions fed from window(). Below the marked line its add() is repeated."""
    class Seed(K.Seed):
        def __init__(self):
            super().__init__()
            self.companions = {m: {g: K.Companion() for g in GROUPS} for m in METHODS}

        def add(self, w, donors):
            need(w.id not in self.rows, 'duplicate window')
            self.empty += int(len(donors['min6']) == 0)
            for method in METHODS:
                f, away = w.fields[method], donors[method]
                d, delta, switched, e = f.d, f.delta, f.switched, f.error
                need(away.shape in ((0, 30, 2), (20, 30, 2)) and np.isfinite(away).all(), 'donor directions')
                need(np.isfinite(d).all() and np.isfinite(delta).all() and np.isfinite(e).all(), 'non-finite input')
                g = K.ref.project(delta, K.ref.unit(e))
                alt = -1000. * np.einsum('mtk,rtk->mr', delta, away) / K.ref.C.SCORE_FRAMES
                for group in GROUPS if w.outside >= 1 else GROUPS[:1]:
                    self.companions[method][group].add(d, g, np.zeros(len(d)), switched, alt)
                # ---- cl485_core.Seed.add from here on
                b = K.remainder(e, delta)
                if len(d):
                    violation = np.maximum(g-b-d, d-g)
                    scale = 1000. * (np.linalg.norm(e, axis=-1).mean() + np.linalg.norm(delta, axis=-1).mean(axis=1))
                    tol = 128 * np.finfo(np.float64).eps * np.maximum(1., scale)
                    self.max_violation = max(self.max_violation, float(violation.max()))
                    if not np.isfinite(b).all() or np.any(violation > tol):
                        raise ArithmeticError('remainder bound failure')
                if np.any((d > 1) & (g <= 0)):
                    raise ArithmeticError('gain-side 1 mm check failed')
                counts = K.cell_counts(d, g, b)
                if method == 'top1':
                    self.extra['top1'] += counts
                    continue
                self.rows[w.id] = np.r_[counts, K.sign_counts(d, g, alt)]
                for label, subset in (('switch', switched), ('stay', ~switched)):
                    self.extra[label] += K.cell_counts(d[subset], g[subset], b[subset])
                keep = np.abs(d) > 1
                self.gains += int(np.sum(d > 1))
                self.g_zero += int(np.sum(keep & (g == 0)))
                if keep.any():
                    self.contributing += 1
                    self.zero_pairs += int(np.sum(np.all(e == 0, axis=1)))
                self.b_values.append(b[keep])
                self.band_d.append(d[keep & (g >= 0) & (g <= b)])
    return Seed()


def identity(rows):
    """Raw-ID changes over all deletions. With one to four windows only the number of windows stays, and it says so."""
    def cell(masks):
        windows, actions = sum(bool(m.any()) for m in masks), int(sum(m.sum() for m in masks))
        small = 0 < windows <= C.SUPPRESS_AT
        return dict(windows=windows, actions=None if small else actions, **(dict(suppressed_small_cell=True) if small else {}))
    f = [r.fields['min6'].switched for r in rows]
    return dict(deletions=int(sum(map(len, f))), switched=cell(f), entered=cell([r.entered for r in rows]),
                left=cell([r.left for r in rows]), either=cell([r.entered | r.left for r in rows]),
                deletion_top1_outside_its_six=cell([r.top_outside[1:] for r in rows]),
                S0_top1_outside_its_six=dict(windows=sum(bool(r.top_outside[0]) for r in rows)))


def seed(K, number, ids, held, pairs, item12, site=SITE):
    """pairs: the donors item 12a drew, one tuple per window. item12: their digest, taken by the caller."""
    ids, n = list(ids), len(ids)
    seq = dict(item12_sha256=item12, hook_sha256=None, equal=False, draws=None)
    doc = dict(analysis=name(site), status='failed', failure=None, seed=number, site_index=site, donor_sequence=seq)
    try:
        doc['bindings'] = bindings()
        if held.failure is not None:
            return writers._clean(dict(doc, failure=dict(stage='stream', category=held.failure)))
        rows = held.rows
        need(number in C.SEEDS and [r.id for r in rows] == ids and len(pairs) == n, 'one row per window, in order')
        away = {m: K.ref.unit(np.array([r.fields[m].error for r in rows])) for m in METHODS}
        acc, sup, used = accumulator(K), PS.Support(), []
        for r, pair in zip(rows, pairs):
            d = np.asarray(pair, dtype=np.int64)
            need(d.shape in ((0,), (20,)) and np.all((0 <= d) & (d < n)), 'donors')
            before = {k: v.copy() for k, v in acc.extra.items()}
            acc.add(r, {m: v[d] for m, v in away.items()})
            used.append(d)
            sup.add(acc, r.id, before)
        seq.update(hook_sha256=C.donor_sequence_sha256(ids, used), draws=sum(map(len, used)))
        seq['equal'] = seq['hook_sha256'] == seq['item12_sha256']
        if not seq['equal']:
            raise C.Stop('donor_sequence_mismatch', 'item 12a and this analysis')
        point, tables = acc.finish()
        for groups in tables.values():
            for t in groups.values():
                t.update(magnitude_motion=None, sign_motion=None)
        order, reps = K.bootstrap(acc.rows, site)
        need(order == sorted(ids, key=C.utf8_key), 'bootstrap order')
        held_back = {}
        deletions = int(acc.companions['min6']['delete'].full.best_n)
        point = PS.publish_point(point, sup, deletions, held_back)
        companion, support = PS.publish_companion(acc, tables, held_back)
        intervals, replicates = PS.publish_intervals(K, reps, sup, held_back)
        doc.update(point=point, companion=companion, intervals=intervals, replicates=replicates,
                   support=dict(sup.n, deletion=deletions, companion=support), suppressed=held_back,
                   raw_id=identity(rows), absent=ABSENT, order_sha256=C.ids_digest(ids),
                   bootstrap_order_sha256=C.ids_digest(order), status='complete')
    except Exception as e:
        doc['failure'] = dict(stage='compute', category=PS.category_of(e))
    return writers._clean(doc)


def not_run(number, category, stage='gate', site=SITE):
    return dict(analysis=name(site), status='failed', seed=number, site_index=site,
                failure=dict(stage=stage, category=category))


# ------------------------------------------------------------------------------------------------ three seeds, no labels
def load(doc, number, ids, item12, site):
    try:
        if doc is None:
            return None, 'seed_record_absent'
        if doc['status'] != 'complete':
            return None, doc['failure']['category']
        seq = doc['donor_sequence']
        if not (seq['equal'] is True and seq['item12_sha256'] == seq['hook_sha256'] == item12):
            return None, 'donor_sequence_mismatch'
        if not (doc['site_index'] == site and doc['analysis'] == name(site) and doc['seed'] == number
                and doc['bindings'] == bindings() and doc['order_sha256'] == C.ids_digest(ids)
                and doc['point']['windows'] == len(ids)
                and doc['bootstrap_order_sha256'] == C.ids_digest(sorted(ids, key=C.utf8_key))):
            return None, 'projection_identity'
        return doc, None
    except Exception as e:
        return None, PS.category_of(e)


def read(words, ids, passers, loaded, head):
    out = PJ.build(PS.load_core(), words, ids, list(passers), loaded)
    for s in C.SEEDS:
        if out['seeds'][str(s)]['status'] == 'interpreted':
            out['seeds'][str(s)].update(raw_id=loaded[s][0]['raw_id'], absent=ABSENT, seed=loaded[s][0]['seed'])
    t = out['site']
    if t['sentence_B_clause']:
        line = ('On the WOMD evaluation set, the MTR architecture gave mean loss-side sign agreement that %s '
                '(L = %s).' % (t['sentence_B_clause'], t['mean']['primary']['L']))
        t['reading_text'] = ' '.join(x for x in (line, t['qualifier_text'], t['label']) if x)
    return writers._clean(dict(out, bindings=bindings(), **head))


def together(docs, item12, ids, passers, site=SITE):
    """docs: seed -> its record. item12: seed -> the digest the parent stored on its own. Never raises an Exception."""
    head, stage = dict(analysis=name(site), site_index=site, note=NOTE, absent=ABSENT), 'wording'
    try:
        words = PJ.wording()
        stage = 'reading'
        ids = list(ids)
        loaded = {s: load(docs.get(s), s, ids, item12.get(s), site) for s in C.SEEDS}
        return read(words, ids, passers, loaded, head)
    except Exception as e:
        return dict(head, status='failed', failure=dict(stage=stage, category=PS.category_of(e)))
