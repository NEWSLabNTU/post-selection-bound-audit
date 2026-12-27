"""Diagnosis for check R (registration addendum 01: a difference above 1e-4 m, the cause has to be found). Not the registered check, replaces no result of it. No labels, no scoring.
Every row of an N1 batch at amplitude 0 holds the same input S0, so only the NUMBER of rows in a batch can change its output.
part 1  the window that failed (ordinal 760): S0 forwarded in batches of many sizes, 30 twice, against action 0 of the first formal batch of the window
part 2  every STEP-th window of the manifest: S0 in a batch of the size of the window's last N1 batch, the same comparison
No command-line arguments (noise_curve.py would read them): LOOK_RUNTIME, LOOK_STEP, LOOK_OUT from the environment."""
import json
import os
import time
from pathlib import Path

import noise_reg as r

b, z, np = r.b, r.z, r.np
runtime, step, dst = Path(os.environ["LOOK_RUNTIME"]), int(os.environ["LOOK_STEP"]), Path(os.environ["LOOK_OUT"])
inputs = runtime / "full_inputs"
items = json.loads((inputs / "INPUT.json").read_text())["windows"]
adapter, ident, _ = z.build_real(runtime)
out = open(dst, "x")


def say(k, d):
    print(k, json.dumps(d, sort_keys=True), file=out, flush=True)


def s0_of(meta, arrays):
    """Action 0 of the first batch of the formal ledger."""
    s0, cand = ({f: arrays[p + f] for f in b.AGENT_FIELDS} for p in ("s0_", "cand_"))
    actions = b.editor.enumerate_actions(meta["slot_ids"], meta["cand_ids"])[:128]
    p = adapter.forward(b.editor.build_actions(s0, cand, actions), arrays, meta)
    return {k: p[k][0] for k in ("traj", "probs", "kept_ids", "top1")}, len(actions)


def at_size(meta, arrays, table, n):
    x, _, _ = b.build_noise_batch("n1", {f: arrays["s0_" + f] for f in b.AGENT_FIELDS}, table, 0, n, 0.0)
    assert all(b.bitwise_equal(x[f], np.repeat(arrays["s0_" + f][None], n, axis=0)) for f in b.AGENT_FIELDS)
    return adapter.forward(x, arrays, meta)


def compare(p, s0):
    six = [int(v) for v in s0["kept_ids"]]
    d = np.abs(p["traj"].astype(np.float64) - s0["traj"]).reshape(len(p["traj"]), 64, -1).max(axis=2)
    return {"six_m": float(d[:, six].max()), "all64_m": float(d.max()), "prob": float(np.abs(p["probs"].astype(np.float64) - s0["probs"]).max()), "top1_differs": int((p["top1"] != s0["top1"]).sum()),
            "kept_differ": int((p["kept_ids"] != s0["kept_ids"]).any(axis=1).sum()), "rows_equal_each_other": bool((p["traj"] == p["traj"][:1]).all() and (p["probs"] == p["probs"][:1]).all())}


t0 = time.time()
say("LOOK_START", {"checkpoint": ident["checkpoint_sha256"], "gpu": ident["gpu"], "step": step, "utc": b.utc()})
meta, arrays, _, _ = b.load_window(inputs, items[760])
s0, first = s0_of(meta, arrays)
table = b.noise_tries("n1", meta, 0)
say("WINDOW_760", {"window_id": meta["window_id"], "n1_rows": len(table["try_index"]), "first_formal_batch": first})
for n in (1, 2, 4, 8, 12, 16, 20, 24, 28, 29, 30, 30, 31, 32, 33, 36, 40, 44, 48, 52, 56, 60, 62, 64, 72, 80, 96, 112, 120, 124, 127, 128):
    say("SIZE", dict(compare(at_size(meta, arrays, table, n), s0), n=n))
for k in range(0, len(items), step):
    meta, arrays, _, _ = b.load_window(inputs, items[k])
    if not meta["cand_ids"]:
        say("NO_N1", {"ordinal": k})
        continue
    table = b.noise_tries("n1", meta, 0)
    n = len(table["try_index"])
    s0, first = s0_of(meta, arrays)
    last = n % 128 or 128
    say("TAIL", dict(compare(at_size(meta, arrays, table, last), s0), ordinal=k, n1_rows=n, last_batch=last, first_formal_batch=first))
say("LOOK_END", {"seconds": round(time.time() - t0, 1), "utc": b.utc()})
