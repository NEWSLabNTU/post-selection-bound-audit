"""Exercise only INDEX-to-Top-1 and original error-offset projection."""
from hashlib import sha256
import io
import json
from pathlib import Path
import sys
from types import SimpleNamespace

HERE = Path(__file__).resolve().parent
T5 = HERE.parents[5]
for path in (
    'cl1329_keyan11/aux_29m_a24', 'cl1329_keyan11/aux_28i', 'cl1329_keyan11/aux_28i_key',
    'cl1329_keyan11/aux_nd_28j', 'cl1329_keyan11/aux_nd_28k', 'cl1329_keyan11/aux_nd_28k_pass',
    'cl1329_keyan11/aux_29l', 'cl1329_keyan11/aux_29l_site', 'cl1329_keyan11/b2_1226',
):
    sys.path.insert(0, str(T5 / path))
sys.path[:0] = [str(HERE), str(HERE.parent)]

import numpy as np
from a24_m import Scope, Window, cell_k
from top1_ab_a24 import prepare_seed


def packed(**fields):
    dst = io.BytesIO()
    np.savez(dst, **fields)
    return dst.getvalue()


def digest(buf):
    return sha256(buf).hexdigest()


def ordered_bytes(keys):
    return json.dumps(keys, ensure_ascii=False, separators=(',', ':')).encode()


def fixture(*, wrong_index=False, stale_top1=False):
    keys = ('fabricated-29p-A', 'fabricated-29p-B')
    seed = '20261006'
    source = SimpleNamespace(keys=keys, seeds=(seed,), passed=(True,), batch='fake-batch',
                             model='AutoBot', version='fake-issued-version')
    a = Window(keys[0], cell_k.fold_of(keys[0]), True, 14, 1, 29, 'fake-AB-menu-A')
    b = Window(keys[1], cell_k.fold_of(keys[1]), False, 1, 0, 2, 'fake-AB-menu-B')
    scope = Scope((a, b), 1, 'top1')
    probabilities = np.zeros((29, 6), dtype=np.float32)
    probabilities[:, 4] = 1.
    probabilities[0, 1:3] = 2.
    stored = np.argmax(probabilities, axis=1)
    if stale_top1:
        stored[15] = 2
    trajectories = np.broadcast_to(np.arange(29)[:, None, None, None] * 10
                                   + np.arange(6)[None, :, None, None], (29, 6, 30, 2)).astype(np.float32)
    layout = np.array([(0, -1, -1)] + [(1, o, -1) for o in range(1, 15)]
                      + [(2, o, 0) for o in range(1, 15)])
    forward = packed(traj=trajectories, probs=probabilities, top1=stored,
                     a_type=layout[:, 0], o_slot=layout[:, 1], i_index=layout[:, 2],
                     order_traj=np.array(['synthetic poison'], dtype=object))
    index = ordered_bytes([
        dict(scenario_id=keys[1], superset_index=14, file='w/noneligible.npz',
             sha256='2' * 64, actions=3),
        dict(scenario_id=keys[0], superset_index=71 if wrong_index else 70, file='w/eligible.npz',
             sha256=digest(forward), actions=43),
    ])
    stored_keys = ordered_bytes(keys[::-1])
    error = packed(window_ids_json=np.frombuffer(stored_keys, dtype=np.uint8),
                   offsets=np.array([0, 2, 31]),
                   top1_ade=np.array([888, 999] + list(range(100, 129))),
                   top1_mode=np.array(['synthetic poison'], dtype=object))
    opens = []

    def open_one(seed0, key, name, sha):
        opens.append((seed0, key, name, sha == digest(forward)))
        return forward

    def prepare():
        return prepare_seed(source, scope, seed, index_raw=index, index_sha=digest(index),
                            error_raw=error, error_sha=digest(error),
                            error_ordered_sha=digest(stored_keys), superset_by_key={keys[0]: 70, keys[1]: 14},
                            take_admitted_shard=open_one)

    return prepare, opens


def check(label, actual, expected):
    print(f'{label}: observed={actual!r} expected={expected!r}', flush=True)
    if actual != expected:
        raise AssertionError(label)


def main():
    prepare, opens = fixture()
    seed = prepare()
    error, = seed.errors
    xy, = seed.choices
    check('one eligible member from the pinned row', opens,
          [('20261006', 'fabricated-29p-A', 'w/eligible.npz', True)])
    check('same physical labels with original error offset',
          (error.stamp == xy.stamp, error.physical_rows == xy.physical_rows, tuple(error.values)),
          (True, True, (100,) + tuple(range(115, 129))))
    check('same-row probability first max and outward xy projection',
          (xy.values.shape, str(xy.values.dtype), tuple(xy.values[:, 0, 0])),
          ((15, 30, 2), 'float64', (1.,) + tuple(float(i * 10 + 4) for i in range(15, 29))))

    for label, flag, reason, calls in (
        ('discrepant INDEX witness', 'wrong_index', 'index-window-binding', 0),
        ('stale same-row Top-1', 'stale_top1', 'forward-top1-first-max', 1),
    ):
        prepare, opens = fixture(**{flag: True})
        try:
            tuple(prepare().choices)
        except ValueError as exc:
            check(label, (str(exc), len(opens)), (reason, calls))
        else:
            raise AssertionError(label)


if __name__ == '__main__':
    main()
