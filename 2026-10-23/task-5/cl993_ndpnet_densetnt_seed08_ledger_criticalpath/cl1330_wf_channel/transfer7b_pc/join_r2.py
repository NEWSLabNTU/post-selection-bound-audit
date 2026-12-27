"""Optional same-pass adapter. No opening, publication, allocation or storage.
The scorer authenticates the input order, scale and both private commitments.
Call after those commitments, not inside the primary push.
"""
import numpy as np


def prepare(transfer, secondary, meta, windows, raw_metrics, scale, coverage):
    """raw_metrics[s][i] is audit22.fullpass.all_metrics, or None if missing.
    Pass the full qualified roster and Registered.finish()['coverage'].
    """
    seeds = transfer.SEEDS
    need = transfer.need
    n = len(meta)
    totals = coverage['totals']
    need(set(raw_metrics) == set(windows) == set(seeds)
         and all(len(raw_metrics[s]) == len(windows[s]) == n for s in seeds), 'roster')
    need(totals['qualified'] == n and totals['active_days'] == len({r['day'] for r in meta})
         and totals['requested'] == totals['active_days'] + totals['no_eval_days']
         and totals['replaceable'] == sum(r['excess'] > 0 for r in meta), 'coverage')
    losses = {}
    for s in seeds:
        rows = losses[s] = []
        for r, w, a in zip(meta, windows[s], raw_metrics[s]):
            if a is None:
                rows.append(None)
                continue
            entry = transfer.extract(r, w, a)
            rows.append(entry if np.isfinite(entry[2]) and np.isfinite(entry[3]).all() else None)
    batch = transfer.prepare(meta, np.ones(n, dtype=bool), windows, losses, scale, secondary)
    batch.result['counts'].update(no_valid_days=int(totals['no_eval_days']),
                                  requested=int(totals['requested']), recordings=int(totals['active_days']))
    return batch
