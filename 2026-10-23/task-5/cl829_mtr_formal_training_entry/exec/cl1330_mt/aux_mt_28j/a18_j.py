"""In-memory A18 views for the existing independent reviewer.

The caller already validated the accepted final batch, each paired header and
its buffers, selections, choices, counts and witnesses. Supply the two module
objects from the pinned review context (post27 and paired_i). No data loader,
group fit, station call, new draw stream, ticket or acceptance path lives here.
"""
from dataclasses import dataclass
import numpy as np


@dataclass(frozen=True)
class _Basis:
    order: tuple
    fold: np.ndarray
    own: np.ndarray


class A18:
    """Construct from the admitted common order, not from a speed partition."""

    def __init__(self, post, witness, *, ids, order_sha256, index, folds, own):
        n = len(ids)
        post.need(type(ids) is tuple and n and all(type(i) is str and i for i in ids)
                  and len(set(ids)) == n and post.ids_digest(ids) == order_sha256
                  and post.pin(index), 'order')
        fold = post.array(folds, n, 'iu')
        post.need(set(fold) == set(range(5)) and np.array_equal(fold, post.folds_of(ids)), 'fold')
        self.p = _Basis(ids, fold.copy(), post.bit(own, n))
        self.index, self.digest = index, order_sha256
        self.post, self.w = post, witness

    def _pair(self, seed, source, item):
        # item = unpacked[seed][:2]. Source is taken from the independent handoff.
        (h, t), (j, v) = item
        post, p = self.post, self.p
        post.need(seed in post.SEEDS and post.pin(source) and
                  all(b['seed'] == seed and b['index'] == self.index and
                      b['source'] == source and b['gate']['pass'] is True for b in (h, j))
                  and h['gate'] == j['gate'], 'identity')
        post.need(h['unit'] == 'mm' and j['order_sha256'] == self.digest, 'unit-order')
        post.need(np.array_equal(post.bit(v['replaceable'], len(p.order)), p.own), 'mask')
        return t, v

    def one_fold(self, seed, fold, source, item):
        """One seed and one original fold. Does not require draws, donors or the other seeds."""
        post, w, p = self.post, self.w, self.p
        post.need(type(fold) is int and fold in range(5), 'fold')
        t, v = self._pair(seed, source, item)
        n = len(p.order)
        c, g, s = (post.bit(v[k], n) for k in (post.C, post.G, post.S))
        post.need(np.array_equal(c, p.own), 'plain-mask')
        post.need(not ((g | s) & ~p.own).any(), 'outside')
        raw = w.vector(t[post.C], n, 'f')
        base = w.vector(t['baseline'], n, 'f')
        post.need(np.array_equal(raw[~c], base[~c]), 'closed')
        # Start from this fold's own positions. Keep the sign, original sequence
        # and binary64 reduction, including windows where S acted for zero gain.
        eligible = np.flatnonzero((p.fold == fold) & p.own)
        outer = eligible[~g[eligible]]
        inner = outer[s[outer]]

        def total(ix):
            z = (raw[ix] - base[ix]).sum(dtype=np.float64)
            post.need(np.isfinite(z), 'fold-sum')
            return float(z)

        return dict(n_O=len(outer), n_U=len(inner), sum_C_F0_O_mm=total(outer),
                    sum_C_F0_U_mm=total(inner))

    def project(self, *, records, receipts, draws):
        """Independent counterpart of the two formal A18 fields in peer28.selection.

        Takes precisely the same two-pair projections as mtr_fallback, from the
        independent side. A17 is still required for the complete peer comparison.
        """
        post, w, p = self.post, self.w, self.p
        n = len(p.order)
        post.need(tuple(records) == post.SEEDS == w.SEEDS and set(receipts) == set(post.SEEDS),
                  'mtr-complete')
        post.matrix_proof(draws, n)
        rows, inc = [], []
        for seed, item in records.items():
            t, v = self._pair(seed, receipts[seed], item)
            row = w.Record(seed, p.order, {k:t[k] for k in ('baseline', *post.ARMS)},
                           {k:post.bit(v[k], n) for k in post.ARMS})
            rows.append(row)
            inc.append(w._prepare(p, row, True))
        result, folds = w._fallback(p, rows, inc, draws)
        return dict(fallback=result, folds=folds)
