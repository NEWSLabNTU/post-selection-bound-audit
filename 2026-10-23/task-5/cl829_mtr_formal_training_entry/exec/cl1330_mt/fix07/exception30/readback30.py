import numpy as np
A_S0,A_DEL,A_REP=0,1,2
def action_table(side, arrays):
    """Rows keyed by action identity (window, type, o slot, o id, i id) - the cross-seed alignment key."""
    rows = []
    for j in range(len(arrays['a_type'])):
        kind, o, i = int(arrays['a_type'][j]), int(arrays['o_slot'][j]), int(arrays['i_index'][j])
        rows.append((side['window_id'], kind, o, side['slot_ids'][o] if o >= 0 else None,
                     side['cand_ids'][i] if i >= 0 else None))
    return rows


def prediction_view(arrays, side):
    """Label-free scorer-facing contract; do NOT call AutoBot minADE on all 64."""
    n = len(arrays['probs'])
    ids = arrays['kept_ids']
    if ids.shape != (n, 6) or (ids < 0).any() or (ids >= 64).any() or any(len(set(row.tolist())) != 6 for row in ids):
        raise ValueError('Invalid actual returned IDs')
    kept = arrays['traj'][np.arange(n)[:, None], ids]
    if not np.array_equal(kept, arrays['kept_traj']):
        raise ValueError('Lossless returned-six readback differs')
    top = arrays['probs'].argmax(-1)
    if not np.array_equal(top, arrays['top1']):
        raise ValueError('Lowest-raw-ID Top-1 differs')
    return {'action_keys': action_table(side, arrays),
            'raw_xy_metres': arrays['traj'], 'raw_probabilities': arrays['probs'],
            'top1_xy_metres': arrays['traj'][np.arange(n), top],
            'minade6_xy_metres': kept, 'kept_raw_ids': ids, 'frame': side['frame']}


