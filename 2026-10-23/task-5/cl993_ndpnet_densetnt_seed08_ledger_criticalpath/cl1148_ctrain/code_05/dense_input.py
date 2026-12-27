"""CL1148: a DenseTNT training-pack item in the form the formal ledgers feed, and the check that its agent part is the inference-mode one."""
import os, pickle, sys, zlib

import numpy as np

import ctrain_lib as L

sys.path[:0] = [str(L.DENSE / 'run03/densetnt/formal')]
from womd_dense import VectorNet, model_args          # noqa: E402  (puts the native folder on the path)
import utils                                           # noqa: E402
import utils_cython                                    # noqa: E402

_args = None


def args(output):
    """As n0_ledger_r4.py, class Dense: the training options with do_train off and do_eval on."""
    global _args
    if _args is None:
        os.makedirs(output, exist_ok=True); _args = model_args(output); _args.do_train = False; _args.do_eval = True
    return _args


def read_item(con, scene, center):
    row = con.execute('SELECT data FROM members WHERE scene=? AND center=?', (scene, int(center))).fetchone()
    if row is None:
        L.stop(8, 'a record is missing from the DenseTNT pack')
    return pickle.loads(zlib.decompress(row[0]))


def frame_validity(item, size, mask):
    """Validity of each actor's 21 history frames, or None when the pack contradicts the store. The store keeps valid_mask (frames t and t-1 both valid) and the sizes, no flag per frame.
    A size means a valid frame except in rare raw states that are invalid and still carry one; there the sizes contradict valid_mask. Only for such an actor the validity written in the
    pack's rows is taken, and it must give valid_mask in every frame and have no state without a size."""
    pairs = lambda v: v[:, 1:] & v[:, :-1]
    valid = size.copy(); odd = (pairs(size) != mask[:, 1:]).any(1)
    if odd.any():
        n = len(size); w = item['matrix'][:n * 20].reshape(n, 20, -1); pack = np.zeros_like(size)         # 20 rows per actor: state at t in columns 0-6, at t+1 in 20-26; 2 and 22 are the length
        pack[:, :20] |= w[:, :, 2] != 0; pack[:, 1:] |= w[:, :, 22] != 0
        if (pairs(pack)[odd] != mask[odd, 1:]).any() or (pack & ~size)[odd].any():
            return None
        valid[odd] = pack[odd]
    return valid


def agents_equal(item, record, center):
    """The agent rows of the pack against get_agents(...) run again in inference mode on the store's 21 history frames: same bits."""
    a = record['agent']; ids = a['id'].tolist(); k = [ids.index(i) for i in record['ranks'][center][:32]]
    length = a['length'][k].numpy()
    if item['map_start_polyline_idx'] != len(k) or len(item['matrix']) < 20 * len(k) or length.shape != (len(k), 21):
        return False
    valid = frame_validity(item, length > 0, a['valid_mask'][k, :21].numpy())
    if valid is None:
        return False
    states = np.stack([a['position'][k, :21, 0].numpy(), a['position'][k, :21, 1].numpy(), length, a['width'][k].numpy(), a['heading'][k, :21].numpy(),
                       a['velocity'][k, :21, 0].numpy(), a['velocity'][k, :21, 1].numpy()], -1).astype(np.float32)
    states[:, :, :2] = utils_cython.get_normalized(states[:, :, :2], item['normalizer'])
    rows, spans, _ = utils_cython.get_agents(states, valid, a['type'][k].numpy().astype(np.int32), False, args(L.HOME / 'tmp/model_log'))
    n = len(rows); got = [(s.start, s.stop) for s in item['polyline_spans'][:len(spans)]]
    return bool(item['map_start_polyline_idx'] == len(k) and got == [(int(x), int(y)) for x, y in spans] and item['matrix'][:n].dtype == rows.dtype and item['matrix'][:n].tobytes() == rows.tobytes())


def inference_item(item, goals):
    """Labels zeroed and the two training-only fields dropped, as vector_input(..., with_train_labels=False) returns it."""
    out = {k: item[k] for k in ('matrix', 'polyline_spans', 'map_start_polyline_idx', 'normalizer', 'speed')}
    out.update(goals_2D=goals, labels=np.zeros((60, 2), np.float32), labels_is_valid=np.zeros(60, bool))
    return out


def assert_no_future(item):
    if set(item) != {'matrix', 'polyline_spans', 'map_start_polyline_idx', 'normalizer', 'speed', 'goals_2D', 'labels', 'labels_is_valid'} or item['labels'].any() or item['labels_is_valid'].any():
        L.stop(8, 'a training label is still in the model input')
    return item
