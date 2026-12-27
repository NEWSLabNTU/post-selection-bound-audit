"""CL1172 section 1 item 5: material for filling the last batch up to 128 rows. A measurement for the ruling: no registered check, replaces no stored result, no labels, no scoring.
Windows: every LOOK_STEP-th of the manifest, as in zero_r_look_01. Reference S0: action 0 of the first batch of the window's formal ledger.
  ZERO    S0 forwarded 128 times in one batch against the reference: every output equal bit for bit? (and the same in the size of the last batch, for comparison)
  POS     rows of the last batch of one positive arm forwarded  stored: as registered, alone in a batch of their number;  a: first in a batch of 128, filled with copies of S0;
          b: first, filled with other displaced rows of the same window;  c: last, after the filling of b.   a = b = c bit for bit means: at 128 rows a row's output depends on that row alone
  FULL    a batch of 128 displaced rows, and the same rows in reverse order: each row's output the same bit for bit?
  LIST    the same as POS for the last batch of an action list (formal: amplitude 0; n2: 0.01 m)
  COUNT   over all windows of the manifest: rows and batches that a fill would recompute, per arm
No command-line arguments (noise_curve.py would read them): LOOK_RUNTIME, LOOK_STEP, LOOK_OUT from the environment."""
import json
import os
import time
from pathlib import Path

import noise_reg as r

b, c, z, np = r.b, r.c, r.z, r.np
runtime, step, dst = Path(os.environ["LOOK_RUNTIME"]), int(os.environ["LOOK_STEP"]), Path(os.environ["LOOK_OUT"])
inputs = runtime / "full_inputs"
items = json.loads((inputs / "INPUT.json").read_text())["windows"]
KEYS, F = ("traj", "probs", "kept_ids", "top1"), b.AGENT_FIELDS
ARMS = (("n1", 0), ("n1b", 1), ("n1", 2), ("n1", 3))
SPENT = {"batches_128": 0, "seconds_128": 0.0}


def say(k, d):
    print(k, json.dumps(d, sort_keys=True), file=out, flush=True)


def forward(x, arrays, meta):
    t = time.monotonic()
    p = adapter.forward(x, arrays, meta)
    if len(x[F[0]]) == 128:
        SPENT["batches_128"] += 1
        SPENT["seconds_128"] += time.monotonic() - t
    return {k: p[k] for k in KEYS}


def same(p, q):
    """Number of rows whose four stored outputs are equal bit for bit."""
    ok = np.ones(len(p["top1"]), bool)
    for k in KEYS:
        u, v = np.ascontiguousarray(p[k]), np.ascontiguousarray(q[k])
        assert u.dtype == v.dtype and u.shape == v.shape
        ok &= (u.reshape(len(ok), -1).view(np.uint8) == v.reshape(len(ok), -1).view(np.uint8)).all(axis=1)
    return int(ok.sum())


def apart(p, q):
    """Largest difference of p against q; six: the modes that q returns, row by row."""
    d = np.abs(p["traj"].astype(np.float64) - q["traj"]).reshape(len(p["top1"]), 64, -1).max(axis=2)
    return {"six_m": float(np.take_along_axis(d, q["kept_ids"].astype(np.int64), axis=1).max()), "all64_m": float(d.max()), "prob": float(np.abs(p["probs"].astype(np.float64) - q["probs"]).max()),
            "top1_differs": int((p["top1"] != q["top1"]).sum()), "kept_differ": int((p["kept_ids"] != q["kept_ids"]).any(axis=1).sum())}


def cut(p, lo, hi):
    return {k: p[k][lo:hi] for k in KEYS}


def join(*parts):
    return {f: np.concatenate([x[f] for x in parts]) for f in F}


def pick(x, idx):
    return {f: x[f][idx] for f in F}


def last_batch(x, filler, arrays, meta):
    """x: the rows of a last batch; filler: 128 - n other rows of the same window."""
    n = len(x[F[0]])
    s0 = {f: np.repeat(arrays["s0_" + f][None], 128 - n, axis=0) for f in F}
    stored, a = forward(x, arrays, meta), cut(forward(join(x, s0), arrays, meta), 0, n)
    bb, cc = cut(forward(join(x, filler), arrays, meta), 0, n), cut(forward(join(filler, x), arrays, meta), 128 - n, 128)
    return {"rows": n, "a_equals_b": same(a, bb), "a_equals_c": same(a, cc), "stored_equals_a": same(stored, a), "stored_against_a": apart(stored, a)}


out = open(dst, "x")
adapter, ident, _ = z.build_real(runtime)
t0 = time.time()
say("PAD_START", {"checkpoint": ident["checkpoint_sha256"], "gpu": ident.get("gpu"), "step": step, "utc": b.utc()})
for k in range(0, len(items), step):
    meta, arrays, _, _ = b.load_window(inputs, items[k])
    s0, cand = ({f: arrays[p + f] for f in F} for p in ("s0_", "cand_"))
    actions = b.editor.enumerate_actions(meta["slot_ids"], meta["cand_ids"])
    first = actions[:128]
    ref = cut(forward(b.editor.build_actions(s0, cand, first), arrays, meta), 0, 1)
    zero = {f: np.repeat(arrays["s0_" + f][None], 128, axis=0) for f in F}
    many = {q: np.repeat(ref[q], 128, axis=0) for q in KEYS}
    got = forward(zero, arrays, meta)
    n = 31 * len(meta["cand_ids"])
    last = n % 128 if meta["cand_ids"] else 0
    say("ZERO", {"ordinal": k, "n1_rows": n, "last_batch": last, "first_formal_batch": len(first), "equal_rows_of_128": same(got, many), "at_128": apart(got, many),
                 "at_last_size": apart(forward(pick(zero, slice(0, last)), arrays, meta), cut(many, 0, last)) if last else None})
    if meta["cand_ids"]:
        for kind, idx in ARMS:
            amp, table = float(c.AMP_TEXT[idx]), b.noise_tries(kind, meta, idx)
            if n >= 128 and idx == 0:
                x, _, _ = c.registered_batch(kind, s0, table, 0, 128, amp)
                p, q = forward(x, arrays, meta), forward(pick(x, slice(None, None, -1)), arrays, meta)
                say("FULL", {"ordinal": k, "kind": kind, "amplitude_m": amp, "equal_rows_of_128": same(p, {w: q[w][::-1] for w in KEYS})})
            if not last:
                continue
            x, _, _ = c.registered_batch(kind, s0, table, n - last, n, amp)
            whole, _, _ = c.registered_batch(kind, s0, table, 0, min(n, 128), amp)
            say("POS", dict(last_batch(x, pick(whole, np.arange(128 - last) % min(n, 128)), arrays, meta), ordinal=k, kind=kind, amplitude_m=amp))
    tail = len(actions) % 128
    if tail:
        for name in ("formal", "n2"):
            use = arrays if name == "formal" else b.n2_perturb(meta, arrays, 0, 0.01)[0]
            u0, uc = ({f: use[p + f] for f in F} for p in ("s0_", "cand_"))
            x = b.editor.build_actions(u0, uc, actions[-tail:])
            filler = b.editor.build_actions(u0, uc, [actions[q % len(actions)] for q in range(128 - tail)])
            say("LIST", dict(last_batch(x, filler, arrays, meta), ordinal=k, kind=name, n_actions=len(actions)))
tot = {"windows": len(items), "windows_with_n1": 0, "n1_rows": 0, "n1_last_rows": 0, "n1_last_batches": 0, "n1_last_rows_below_96": 0, "n1_last_batches_below_96": 0, "list_rows": 0, "list_last_rows": 0, "list_last_batches": 0,
       "windows_with_n1_and_first_formal_batch_below_128": 0, "n1_rows_there": 0}
for i in items:
    nv, L = b.editor.n_valid(i["meta"]["slot_ids"]), len(i["meta"]["cand_ids"])
    n, na = 31 * L, nv + (nv - 1) * L
    tot["list_rows"] += na
    tot["list_last_rows"] += na % 128
    tot["list_last_batches"] += na % 128 > 0
    if L:
        assert nv == 32
        tot["windows_with_n1"] += 1
        tot["n1_rows"] += n
        tot["n1_last_rows"] += n % 128
        tot["n1_last_batches"] += n % 128 > 0
        tot["n1_last_rows_below_96"] += n % 128 if n % 128 < 96 else 0
        tot["n1_last_batches_below_96"] += 0 < n % 128 < 96
        tot["windows_with_n1_and_first_formal_batch_below_128"] += na < 128
        tot["n1_rows_there"] += n * (na < 128)
say("COUNT", tot)
say("PAD_END", dict(SPENT, seconds=round(time.time() - t0, 1), utc=b.utc()))
