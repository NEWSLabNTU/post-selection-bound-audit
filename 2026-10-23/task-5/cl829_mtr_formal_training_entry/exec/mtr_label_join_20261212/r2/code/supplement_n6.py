"""补充分析，非登记终点: every replacement of a window added to the output that N6 really gave, instead of to the calibrated output.

Start A of window e: the frozen N6 trajectory (C-med minus the N6 step where N6 acted, C-med where it did not).  Displacement: replacement Top-1 V minus native Top-1 P, the
one of the calibrated-start column.  Gain of a replacement = ADE(A) - ADE(V - (P - A)), in mm, positive when the replacement lowers the error.  V - (P - A) keeps the order of
operations of the calibrated-start column, V - (P - C), so the two are bit for bit equal in every window without an N6 step.
Per window: best = max(0, largest gain of the menu), 0 for a window without a replacement; chosen = gain of the replacement S selected where S acted, 0 where it did not.
Runs after SCORES.json is sealed, from Top-1 trajectories kept in memory before the labels were opened.  Any failure is recorded as missing; nothing is read again."""
import mmap
from collections import defaultdict
from multiprocessing import get_context

import numpy as np

import day_bands as day
import postlabel_analysis_mtr as PA

NOTE = '补充分析，非登记终点'
WAIT_SECONDS = 7200          # a killed worker would leave the pool waiting for ever; after this the item is recorded as missing


class Top1Store:
    """float32 Top-1 trajectories of one ledger in anonymous shared memory (made before the workers fork, written by them, no file)."""

    def __init__(self, counts, frames):
        self.offsets = np.concatenate([[0], np.cumsum(counts)]).astype(np.int64)
        shape = (int(self.offsets[-1]), frames, 2)
        self.map = mmap.mmap(-1, max(1, 4 * int(np.prod(shape))))
        self.data = np.frombuffer(self.map, dtype=np.float32, count=int(np.prod(shape))).reshape(shape)

    def put(self, e, top):
        small = top.astype(np.float32)
        if small.astype(np.float64).tobytes() != top.tobytes():
            raise ValueError('Top-1 is not single precision')
        self.data[self.offsets[e]:self.offsets[e + 1]] = small

    def get(self, e):
        return self.data[self.offsets[e]:self.offsets[e + 1]].astype(np.float64)


def window_gains(V, swaps, native, start, y, ade):
    """Gain of every replacement of one window at the start trajectory; NaN in the rows that are not replacements."""
    out = np.full(len(V), np.nan)
    base, shift = ade(start, y), native - start
    for i in swaps:
        out[i] = base - ade(V[i] - shift, y)
    return out


def window_summary(gains, swaps, chosen):
    """(best of the menu or staying, signed gain of the replacement S chose)."""
    return max(0.0, max((gains[i] for i in swaps), default=0.0)), (float(gains[chosen]) if chosen >= 0 else 0.0)


def day_values(rows, values):
    """Window, recording, day: the weights of postlabel_analysis_mtr.daily."""
    grouped, metadata = defaultdict(lambda: defaultdict(list)), {}
    for row, v in zip(rows, values):
        if not np.isfinite(v):
            raise day.IntegrityError('a window without a value')
        identity = (row['city'], row['vehicle_day'])
        metadata[identity] = (row['vehicle'], row['date'])
        grouped[identity][row['recording']].append(float(v))
    return day.validated([day.Day(*identity, *metadata[identity], PA.mean([PA.mean(x) for x in recs.values()])) for identity, recs in grouped.items()])


def table(rows, values, stat):
    """Day-equal mean of each system and of their average, each with the two registered bands."""
    series = {s: day_values(rows[s], values[s]) for s in day.SYSTEMS}
    series['average'] = day.shared_mean([series[s] for s in day.SYSTEMS])
    bundles = day.allocate(series.values(), stat)
    return {str(k): dict(point=PA.mean([d.value for d in days]), day=day.call(days, stat, bundles.get(day.signature(days))), cluster=PA.two_way(days)) for k, days in series.items()}


def run(job, losses_ade, rows, packings, workers, save, event, stat):
    """save(name, arrays) and event(step, **detail) come from the caller; returns the content of the item's own receipt."""
    global _TASK
    out = dict(note=NOTE, item='replacement gains at the N6 output', files={}, tables={}, missing={})
    for packing in packings:
        try:
            values = {'best': {}, 'chosen': {}}
            for s in day.SYSTEMS:
                _TASK = (job, losses_ade, s, packing)
                n = len(job['windows'])
                pool = get_context('fork').Pool(workers)
                try:
                    parts = pool.map_async(_one, range(n), chunksize=8).get(WAIT_SECONDS)
                finally:
                    pool.terminate()
                    pool.join()
                values['best'][s], values['chosen'][s] = (np.array([p[1][k] for p in parts]) for k in (0, 1))
                rel = 'supplement/n6_start_%s_%d.npz' % (packing, s)
                out['files'][rel] = save(rel, dict(offsets=job['top1'][packing][s].offsets, gain_mm=np.concatenate([p[0] for p in parts]), best_mm=values['best'][s], chosen_mm=values['chosen'][s]))
                event('supplement_n6', packing=packing, system=s)
            out['tables'][packing] = {k: table(rows, v, stat) for k, v in values.items()}
            event('supplement_n6_tables', packing=packing)
        except Exception as exc:                                                                          # noqa: BLE001
            out['missing'][packing] = type(exc).__name__
            event('supplement_n6_missing', packing=packing, reason=type(exc).__name__)
    return out


def _one(e):
    job, ade, s, packing = _TASK
    a, meta, store = job['systems'][s], job['ledgers'][s].windows[e], job['top1'][packing][s]
    swaps = [i for i, x in enumerate(meta['actions']) if x['kind'] == 'R']
    if not job['valid'][e]:
        return np.full(len(meta['actions']), np.nan), (np.nan, np.nan)
    gains = window_gains(store.get(e), swaps, a['S0'][e], a['N6'][e], job['y'][e], ade)
    return gains, window_summary(gains, swaps, int(a['S_best'][e]) if a['S_acted'][e] else -1)
