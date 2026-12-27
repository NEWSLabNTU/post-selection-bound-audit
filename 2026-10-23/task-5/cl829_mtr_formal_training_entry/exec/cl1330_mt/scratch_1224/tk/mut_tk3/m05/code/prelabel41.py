"""Everything one seed will need, opened and checked through the functions of the read, before any label of any seed.
F with O and C with O_CERT are read from end to end; counts, identities and digests must agree; the separately written context
must give what the main features give; the correction table, the tolerances, the draws, the registered files and every module of
the later steps are loaded once. Then the whole stage of the read runs on these ledgers with a truth made from the forecasts, a point on
the way from the winner of S0 to another path it kept, and with a tenth of the tolerance: what would refuse only once the labels are open,
above all two fits further apart than allowed, refuses here. Its records are counted and hashed and kept nowhere.
It writes PRELABEL_<seed>.json: counts and digests, how far the two separately written fits and the two feature sets are apart, and the distance
between S0 of F and S0 of C, as aggregates; no forecast value and no result of the stand-in. The label source is asked whether its files are there;
nothing of them is opened. A release without a label source (release41: labels.kind 'none') closes labels41 first: whatever asks for a label from then
on stops this process at once, exit 11.
Usage (by parent41.py): prelabel41.py <release> <sha256> <seed>"""
import copy
import importlib
import sys
import time
from types import SimpleNamespace as NS

import numpy as np

import common41 as c
import labels41
import ledger41
import measure41
import projection39
import staged_r11 as staged
from fit29 import independent, main, native
from store41 import need, sha, wire

SCENES = 5867                                            # the lexical ranks are those of the whole stage list


def annotation_probe():
    """A window without an annotation has no label rows; the reader asks that the source's word and the set in hand agree, and nothing else."""
    import inspect
    need('m.has_annotation is (m.selected_ids is not None)' in inspect.getsource(main.summarize_one), 'reader_needs_a_set_per_window')


class Nowhere:
    """What staged_r11 writes to, without a place: nothing made with the stand-in truth can be mistaken for a reading."""

    def begin_exclusive(self, seed, arm):
        return NS(write=len, seal_and_verify=lambda token: token, abandon=lambda: None)

    def failed(self, *what):
        pass                                             # named in the state that seed_stage returns


def stand_in(m, raw):
    """(y, selected, has an annotation) of one window, from the forecasts and the names of the objects alone; some windows have no annotation."""
    top = int(raw['top1'][0])
    other = [int(k) for k in raw['kept_ids'][0] if k != top][-1]
    a, b = (np.array(raw['traj'][0, k], np.float64) for k in (top, other))
    has = sha(m.sid.encode())[0] not in '01'
    return a + .7 * (b - a), frozenset(k for k in (*m.slots[1:], *m.outs) if k is not None and sha(k.encode())[0] in '02468ace') if has else None, has


def run(rel, seed):
    t0, r, doc = time.time(), c.Run(rel), rel.doc
    if rel.free:
        labels41.close(doc['labels']['closed'])
    tol = c.tolerance(doc)
    annotation_probe()
    for name in ('seed41', 'joint41', 'check_records42', 'check_extra42'):
        importlib.import_module(name)
    projection39.ready()
    src = c.reader(rel, 'prelabel_%d' % seed)
    src.roster()
    n = len(src.ids)
    need(n == doc['counts'][0] and (rel.mode == 'made-up' or src.scenes == SCENES), 'roster')
    cuts, values = table = ledger41.table(src.files, doc['tables'][str(seed)], seed)
    need(cuts.shape == (9,) and values.shape == (10, 30, 2) and np.all(np.diff(cuts) >= 0) and np.isfinite(values).all(), 'correction_table')
    draws = c.registered(n)
    independent.compare_indices(draws, n)
    src.histories()
    if not rel.free:
        labels41.attach(rel, src.files, seed, labels41.rows(src)).ready()
    src.open(seed)
    pair, worst, unequal, made, shift, apart = c.paired(src, doc, seed), 0., 0, [], measure41.Shift(), measure41.Apart()

    def seen(stream):
        nonlocal worst, unequal
        for m, raw, *_ in stream:
            L = len(m.outs)
            common, ctx = main.features.history_columns(m.history, sum(s is not None for s in m.slots) - 1 + L, L)
            other, speed = ledger41.context(m)
            worst = max(worst, float(np.abs(other - (np.zeros(18) if ctx is None else ctx)).max()))
            unequal += speed != common[4]
            shift.formal(raw)
            made.append(stand_in(m, raw))
            yield m, raw

    def beside():
        orders = pair.orders()
        for m, raw in c.certificate(src, seed, pair):
            sid, around, xy = next(orders)
            need(sid == m.sid and len(around) == len(xy), 'order_rows')
            shift.certificate(raw)
            yield m, raw
        need(next(orders, None) is None, 'order_rows')
    f = main.prelabel('MTR', seen(c.formal(src, seed, pair)), src.ids)
    need(worst <= tol[1] and unequal == 0, 'second_context')
    need(f['S0_replaceable_outside'] == 0, 'N4_definition')
    k = main.prelabel('MTR', beside(), src.ids)
    need(f['actions'] == k['actions'] == doc['counts'][1], 'counts')
    far = copy.copy(src)                                 # the gate means nothing on a stand-in: a far constant velocity lets it pass, so all that
    far.cv = [None if x is None else x + 100. for x in src.cv]     # comes behind it, C included, is run as well
    try:
        with apart:
            z = c.stage(far, doc, seed, table, draws, lambda: zip(*made), Nowhere(), (tol[0] / 10, tol[1]))
    except Exception:                                    # by how much, if it came to a comparison
        c.say(step='prelabel', seed=seed, state='the stage refused; so far measured', **apart.document(tol, worst))
        raise
    need(z.failure is None and 'C' in z.receipts and not staged.unfinished(z), 'stage_on_the_stand_in')
    need(apart.windows == n and apart.mm and apart.unequal == 0, 'distances_not_measured')
    spent = getattr(src.files, 'seconds', None)
    out = dict(seed=seed, release=rel.sha, index=src.index, cuts=[float(x) for x in src.cuts], F=f, C=k, windows=n,
               context_difference_within_tolerance=True, stage_on_the_stand_in='through', stand_in_reached_C='C' in z.receipts, cv_absent=sum(x is None for x in src.cv), cv_rules_differ=src.cv_rules_differ,
               files=src.files.files, bytes=src.files.bytes, read_seconds='not measured' if spent is None else round(spent), seconds=round(time.time() - t0), peak_mb=c.peak_mb(),
               S0_F_to_C_mm=shift.document(), label_source='none, closed' if rel.free else 'asked, not opened', unrecorded=dict(z.unrecorded), **apart.document(tol, worst))
    c.whole(r.path('PRELABEL', seed), wire(out))
    c.say(step='prelabel', seed=seed, state='accepted', seconds=out['seconds'], peak_mb=out['peak_mb'], unrecorded=out['unrecorded'])     # {}: F_decision too could be made and written


if __name__ == '__main__':
    seed = int(sys.argv[3])
    try:
        run(c.release(sys.argv[1], sys.argv[2]), seed)
    except Exception as e:
        c.say(step='prelabel', seed=seed, state='refused', **c.fault(e))
        sys.exit(10)
    except labels41.Called as e:
        c.say(step='prelabel', seed=seed, state='stopped at once, a label source was asked for in a run without one', **c.fault(e))
        sys.exit(11)
