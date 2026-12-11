"""CL254 forward-path pack (241, label-free, CPU; supplement 01 item 4).

The first N dev windows in window_id order: the S0 input fields exactly as cached from the dev H5 (cache keys
s0_obj_trajs, s0_obj_trajs_mask, w_map_polylines, w_map_polylines_mask, w_track_index_to_predict - stored under the
H5 field names so the training-machine reader runs unchanged) and, per seed, the ledger's stored S0 output
(traj (6, 60, 5), probs (6,)).  No dev H5 is opened and no future field is read or written.
"""
import argparse
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cl240_core as C  # noqa: E402

FIELDS = (('obj_trajs', 's0_obj_trajs'), ('obj_trajs_mask', 's0_obj_trajs_mask'), ('map_polylines', 'w_map_polylines'),
          ('map_polylines_mask', 'w_map_polylines_mask'), ('track_index_to_predict', 'w_track_index_to_predict'))


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--config', required=True)
    ap.add_argument('--n', type=int, default=200)
    ap.add_argument('--out', required=True)
    a = ap.parse_args(argv)
    import h5py
    from cl131 import cache_build as CB
    from cl131 import ledger as L
    from cl131.common import tools_sha256
    cfg = json.load(open(a.config, encoding='utf-8'))
    if tools_sha256() != cfg['tools_sha256']:
        raise RuntimeError('tools_sha256')
    _, crows = CB.cache_index(cfg['cache'])
    wids = sorted(crows, key=lambda s: s.encode('utf-8'))[:a.n]
    lrows = {int(s['system']): L._ledger_rows(s['ledger']) for s in cfg['seeds']}
    with h5py.File(a.out, 'w') as f:
        for j, w in enumerate(wids):
            meta, z = CB.load_window(cfg['cache'], crows[w])
            g = f.create_group('w%04d' % j)
            g.attrs['window_id'] = w
            for name, key in FIELDS:
                arr = np.asarray(z[key])
                if arr.ndim:
                    g.create_dataset(name, data=arr, compression='gzip', compression_opts=4)
                else:
                    g.create_dataset(name, data=arr)
            for s, led in sorted((int(x['system']), x['ledger']) for x in cfg['seeds']):
                arrays, side = L.load_shard(led, lrows[s][w])
                kind = np.asarray(arrays['a_type']).astype(np.int64)
                s0 = int(np.flatnonzero(kind == C.A_S0)[0])
                g.create_dataset('ledger_%d_traj' % s, data=np.asarray(arrays['traj'][s0]))
                g.create_dataset('ledger_%d_probs' % s, data=np.asarray(arrays['probs'][s0]))
        f.attrs['fields'] = json.dumps(sorted(f['w0000'].keys()))
    print(json.dumps({'windows': len(wids), 'first': wids[0], 'last': wids[-1], 'bytes': os.path.getsize(a.out)}))
    return 0


if __name__ == '__main__':
    sys.exit(main())
