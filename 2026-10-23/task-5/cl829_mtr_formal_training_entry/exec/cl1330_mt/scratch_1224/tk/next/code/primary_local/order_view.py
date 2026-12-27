"""In-memory projection for the pending MTR reader. No source or authority here.

The original custodian verifies the arm receipt, ledger, shard bytes and sealed
metadata before passing this window. Use O during F, and O_CERT only inside
the later C pass after F is sealed and accepted. Do not reopen either stream.
"""
import numpy as np


def require(ok):
    if not ok:
        raise ValueError("order window mismatch")


def project(arm, seed, meta, native_side, side, arrays):
    """Return F's fifth field, or a staged.seed_stage order_c item for C."""
    require(arm in ("F", "C") and seed in (20261006, 20261007, 20261008))
    role = "formal" if arm == "F" else "certificate"
    slots = tuple(meta.slots)
    require(len(slots) == 32 and slots[0] == meta.ego and meta.ego is not None)
    neighbors = tuple(x for x in slots[1:] if x is not None)
    n = len(neighbors)
    require(slots == (meta.ego,) + neighbors + (None,) * (31 - n))
    require(len(set(slots[:n + 1])) == n + 1)
    require(side["window_id"] == native_side["window_id"] == meta.sid)
    require(side["seed"] == native_side["seed"] == seed)
    require(side["packing"] == native_side["packing"] == role)
    for field in ("input_sha256", "checkpoint_sha256"):
        require(side[field] == native_side[field])
    require(tuple(side["slot_ids"]) == tuple(native_side["slot_ids"]) == slots)
    require(tuple(side["order_object_ids"]) == neighbors and side["n_actions"] == n)
    require(side["batches"] == ([n] if arm == "F" and n else [1] * n))
    require(len(side["tensor_sha256"]) == n)
    require(np.array_equal(arrays["o_slot"], np.arange(1, n + 1)))
    require(np.array_equal(arrays["a_type"], np.full(n, 3)))
    require(np.array_equal(arrays["i_index"], np.full(n, -1)))
    prob, traj, top = arrays["probs"], arrays["traj"], arrays["top1"]
    require(prob.shape == (n, 64) and traj.shape == (n, 64, 30, 2))
    require(prob.dtype == traj.dtype == np.float32 and top.dtype == np.int16)
    require(np.isfinite(traj).all() and np.isfinite(prob).all() and (prob >= 0).all())
    require(np.allclose(prob.sum(axis=1, dtype=np.float64), 1, atol=1e-6, rtol=0))
    # Registration r10_r7 L294 uses the first maximum across all 64 queries.
    win = prob.argmax(axis=1)
    require(np.array_equal(top, win))
    xy = traj[np.arange(n), win]
    xy.flags.writeable = False
    return xy if arm == "F" else (meta.sid, neighbors, xy)
