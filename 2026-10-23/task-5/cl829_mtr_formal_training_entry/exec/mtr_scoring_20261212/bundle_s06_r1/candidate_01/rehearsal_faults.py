"""Exercise cancellation at the normal tolerance by changing a synthetic fault case's model input to scoring."""
import numpy as np


def prediction_reader(ledger, fault, wid):
    def read(meta):
        prediction = ledger.read_predictions(meta)
        if meta['window_id'] != wid:
            return prediction
        t, p, top = prediction
        actions = meta['actions']
        j = next(i for i,a in enumerate(actions) if a['kind'] == 'R')
        old = int(top[0])
        if fault == 'T6':
            deletion = next(i for i,a in enumerate(actions) if a['kind'] == 'D' and a['slot'] == actions[j]['slot'])
            t[deletion, top[deletion], :, 0] = np.float32(1e18)
            t[j, top[j], :, 0] = t[0, old, :, 0] + np.float32(13)
        elif fault == 'decomposition':
            m = (old+1) % p.shape[1]
            p[j] = 0
            p[j, m] = 1
            top[j] = m
            t[j, old, :, 0] = np.float32(1e18)
            t[j, m, :, :2] = t[0, old, :, :2] + np.float32(17)
        else:
            raise ValueError('unknown numerical fault')
        changed = type(prediction)((t, p, top))
        changed.kept = prediction.kept
        return changed
    return read
