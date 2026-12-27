"""CL1124 order rows, CL1133 comparator, registered N2. Function bodies unchanged."""
import numpy as np
import json
from pathlib import Path
import sys
c=sys.modules[__name__]
b=None
FED={}
N2_TEXT=("0.01","0.1")
REGISTERED_EPS=(0.01,0.1)
CALLS={"n2_perturb":0,"n2_objects_rechecked":0}
A_ORDER=3
KEYS=("traj","probs","kept_ids","top1","a_type","o_slot","i_index")
ACTION_KEYS=("a_type","o_slot","i_index")
def order_inputs(s0, nv):
    """CL197 order_inputs: the registered compact deletion of o, then the removed rows at the last occupied slot."""
    built = b.editor.build_actions(s0, None, [(b.A_DEL, o, -1) for o in range(1, nv)])
    for j, o in enumerate(range(1, nv)):
        for f in b.AGENT_FIELDS:
            built[f][j, nv - 1] = s0[f][o]
    return built

def check_row(s0, nv, row, o):
    """Before the forward pass: same objects (history, mask and positions together) in another order; o last; target in place."""
    whole = lambda src, s: b"".join(np.ascontiguousarray(src[f][s]).tobytes() for f in b.AGENT_FIELDS)
    if sorted(whole(row, s) for s in range(32)) != sorted(whole(s0, s) for s in range(32)):
        raise b.Refused("the set of objects of an order row differs from the native input")
    if whole(row, nv - 1) != whole(s0, o) or whole(row, 0) != whole(s0, 0):
        raise b.Refused("the moved object is not in the last occupied slot, or the target changed")

def order_window(adapter, meta, arrays, size):
    """The formal ledger's run_window with the order rows in place of its action list."""
    s0, nv = {f: arrays["s0_" + f] for f in b.AGENT_FIELDS}, b.editor.n_valid(meta["slot_ids"])
    slots, ids = list(range(1, nv)), meta["slot_ids"]
    predictions, sizes, tensors = [], [], []
    post = [ids[:o] + ids[o + 1:nv] + [ids[o]] + ids[nv:] for o in slots]
    if slots:
        built = order_inputs(s0, nv)
        for j, o in enumerate(slots):
            check_row(s0, nv, {f: built[f][j] for f in b.AGENT_FIELDS}, o)
            tensors.append(b.editor.tensor_digest(built, j))
        for lo in range(0, len(slots), size):
            part = {f: built[f][lo:lo + size] for f in b.AGENT_FIELDS}
            predictions.append(adapter.forward(part, arrays, meta))
            sizes.append(len(part["obj_trajs"]))
        out = {k: np.concatenate([p[k] for p in predictions]) for k in ("traj", "probs", "kept_ids", "kept_traj", "top1")}
    else:   # no context object: an empty shard, so that every window of the formal ledger has one
        out = {"traj": np.zeros((0, 64, 30, 2), np.float32), "probs": np.zeros((0, 64), np.float32), "kept_ids": np.zeros((0, 6), np.int64),
               "kept_traj": np.zeros((0, 6, 30, 2), np.float32), "top1": np.zeros(0, np.int16)}
    n = len(slots)
    out.update(a_type=np.full(n, A_ORDER, dtype=np.int8), o_slot=np.asarray(slots, dtype=np.int16), i_index=np.full(n, -1, dtype=np.int32))
    side = dict(meta, n_actions=n, post_ids=post, post_ids_sha256=[b.sha256_json(p) for p in post], tensor_sha256=tensors, batches=sizes,
                fixed_window_fields_sha256=b.sha256_json({f: b.sha256_json(arrays["w_" + f].tolist()) for f in b.entry.WINDOW_FIELDS}),
                order_object_ids=[ids[o] for o in slots])
    for f in ("center_objects_world", "map_center", "track_index_to_predict"):
        out["w_" + f] = arrays["w_" + f]
    return out, side

def formal_order(d, seed):
    """The formal order ledger a certificate twin belongs to: read back, verified, unchanged since."""
    if not (d / "READBACK.json").is_file() or not (d / "ORDER_VERIFIED.json").is_file():
        raise b.Refused("the formal order ledger was not read back and verified")
    v = json.loads((d / "ORDER_VERIFIED.json").read_text())
    if v["seed"] != seed or v["digests"]["LEDGER.jsonl"] != b.sha256_file(str(d / "LEDGER.jsonl")) or v["digests"]["READBACK.json"] != b.sha256_file(str(d / "READBACK.json")):
        raise b.Refused("the formal order ledger is another one than its receipt says")
    return {"order_verified_sha256": b.sha256_file(str(d / "ORDER_VERIFIED.json")), "verified_utc": v["verified_utc"], **{k: v["digests"][k] for k in ("LEDGER.jsonl", "READBACK.json")}}
def registered_batch(kind, s0, table, lo, hi, amp):
    """build_noise_batch with the registered arithmetic; same signature and return values (vec is float64)."""
    n = hi - lo
    x = {f: np.repeat(s0[f][None], n, axis=0) for f in b.AGENT_FIELDS}
    touch = np.zeros((n, 32), dtype=bool)
    vec = np.zeros((n, 32, 2), dtype=np.float64)
    theta = table["theta"][lo:hi]
    d = np.stack([amp * np.cos(theta), amp * np.sin(theta)], axis=-1)
    if kind == "n1":
        rows, slots = np.arange(n), table["o_slot"][lo:hi].astype(np.int64)
        touch[rows, slots] = True
        vec[rows, slots] = d
    else:
        touch[:, 1:] = True
        vec[:, 1:] = d
    valid = x["obj_trajs_mask"] & touch[:, :, None]
    for f, where, v in (("obj_trajs", valid, vec[:, :, None, :]), ("obj_trajs_pos", valid, vec[:, :, None, :]),
                        ("obj_trajs_last_pos", touch, vec)):
        xy = x[f][..., 0:2]
        x[f][..., 0:2] = np.where(where[..., None], (xy.astype(np.float64) + v).astype(x[f].dtype), xy)
    return x, touch, vec
def displace(rows, theta, eps):
    """rows: field -> (m, ...), one angle per row; the rows displaced by registered_batch, 31 at a time."""
    m = len(theta)
    out = {f: rows[f].copy() for f in b.AGENT_FIELDS}
    for lo in range(0, m, 31):
        k = min(31, m - lo)
        page = {f: np.zeros((32,) + rows[f].shape[1:], dtype=rows[f].dtype) for f in b.AGENT_FIELDS}
        angles = np.zeros((1, 31))
        angles[0, :k] = theta[lo:lo + k]
        for f in b.AGENT_FIELDS:
            page[f][1:1 + k] = rows[f][lo:lo + k]
        x, _, _ = c.registered_batch("n1b", page, {"theta": angles}, 0, 1, eps)
        for f in b.AGENT_FIELDS:
            out[f][lo:lo + k] = x[f][0, 1:1 + k]
    return out

def n2_perturb(meta, arrays, amp_idx, eps):
    """Same signature and return value as the entry's n2_perturb."""
    CALLS["n2_perturb"] += 1
    nv, L = b.editor.n_valid(meta["slot_ids"]), len(meta["cand_ids"])
    theta = 2 * np.pi * b.noise_stream("n2", amp_idx, meta["noise_window_index"]).random((nv - 1) + L)
    rows = {f: np.concatenate([arrays["s0_" + f][1:nv], arrays["cand_" + f]]) for f in b.AGENT_FIELDS}
    moved = displace(rows, theta, eps)
    out = dict(arrays)
    for f in b.AGENT_FIELDS:
        s0 = arrays["s0_" + f].copy()
        s0[1:nv] = moved[f][:nv - 1]
        out["s0_" + f], out["cand_" + f] = s0, moved[f][nv - 1:]
    if c.FED and c.FED.get("n2"):
        if eps != float(N2_TEXT[amp_idx]) or not recompute_n2(meta, arrays, amp_idx, out):
            raise b.Refused("n2 input of window %s is not the registered displacement" % meta["window_id"])
        CALLS["n2_objects_rechecked"] += nv - 1 + L
    return out, theta

def recompute_n2(meta, arrays, amp_idx, got):
    """Separate computation from the registration text, one object and one frame at a time; True when bit for bit equal."""
    eps, ids = float(N2_TEXT[amp_idx]), [s for s in meta["slot_ids"] if s is not None]
    g = np.random.Generator(np.random.PCG64(np.random.SeedSequence([20261117, 2, amp_idx, meta["noise_window_index"]])))
    want = {p + f: arrays[p + f].copy() for p in ("s0_", "cand_") for f in b.AGENT_FIELDS}
    for p, r in [("s0_", s) for s in range(1, len(ids))] + [("cand_", k) for k in range(len(meta["cand_ids"]))]:
        t = 2 * np.pi * g.random()
        for axis, step in ((0, eps * np.cos(t)), (1, eps * np.sin(t))):
            for frame in np.flatnonzero(arrays[p + "obj_trajs_mask"][r]):
                for f in ("obj_trajs", "obj_trajs_pos"):
                    want[p + f][r, frame, axis] = np.float64(want[p + f][r, frame, axis]) + step
            want[p + "obj_trajs_last_pos"][r, axis] = np.float64(want[p + "obj_trajs_last_pos"][r, axis]) + step
    return all(b.bitwise_equal(want[k], got[k]) for k in want)
def compare(out, ref):
    """Row-level, bit-level comparison of the saved keys; rows are axis 0 and must line up by action key."""
    res = {"keys_bitwise": {}, "rows_differing": {}, "max_abs_diff": {}}
    n = len(ref["a_type"])
    res["n_rows_ref"], res["n_rows_out"] = n, len(out["a_type"])
    res["action_keys_equal"] = all(b.bitwise_equal(out[k], ref[k]) for k in ACTION_KEYS)
    for k in KEYS:
        a, r = np.asarray(out[k]), np.asarray(ref[k])
        same = b.bitwise_equal(a, r)
        res["keys_bitwise"][k] = same
        if a.dtype != r.dtype or a.shape != r.shape:
            res["rows_differing"][k] = "dtype/shape %s%s vs %s%s" % (a.dtype, a.shape, r.dtype, r.shape)
            continue
        av = np.ascontiguousarray(a).view(np.uint8).reshape(len(a), -1) if a.size else a.reshape(len(a), -1)
        rv = np.ascontiguousarray(r).view(np.uint8).reshape(len(r), -1) if r.size else r.reshape(len(r), -1)
        res["rows_differing"][k] = int((av != rv).any(axis=1).sum()) if len(a) else 0
        if a.dtype.kind == "f" and a.size:
            res["max_abs_diff"][k] = float(np.nanmax(np.abs(a.astype(np.float64) - r.astype(np.float64))))
    if res["keys_bitwise"]["probs"] is not None and np.asarray(out["probs"]).shape == np.asarray(ref["probs"]).shape:
        res["argmax_probs_flips"] = int((np.argmax(out["probs"], axis=-1) != np.argmax(ref["probs"], axis=-1)).sum())
    res["all_equal"] = bool(res["action_keys_equal"] and all(res["keys_bitwise"].values()) and res["n_rows_ref"] == res["n_rows_out"])
    return res

def run_n2(adapter, meta, arrays, eps_pair, amp_idx):
    rec = {"edit_s": 0.0, "forward_s": 0.0}
    b.N2_EPSILONS = eps_pair
    try:
        out, small = b.noise_n2_window(adapter, meta, arrays, amp_idx, b.Budget(1e12, 1e12), rec)
    finally:
        b.N2_EPSILONS = REGISTERED_EPS
    return out, small, rec
