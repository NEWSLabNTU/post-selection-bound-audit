set -eu
# 241: the two windows of the padding measurement again, on GPU1 beside the twin, in tmux; own folder, no labels, deletes nothing, no signal
umask 077; X=/home/thsxw/mtr_formal_241/cl1138_gpu1/pos06; cd $X; [ ! -e pad2 ]; [ ! -e pad2_two.py ]; echo "SEND $(date -Iseconds)"
cat > pad2_two.py <<'PY'
"""Supplement of pad_tail.py (see make_two.py). CL1172 section 1 item 5: material for filling the last batch up to 128 rows. A measurement for the ruling: no registered check, replaces no stored result, no labels, no scoring.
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
for k in (1276, 4466):
    meta, arrays, _, _ = b.load_window(inputs, items[k])
    actions = b.editor.enumerate_actions(meta["slot_ids"], meta["cand_ids"])
    for name in ("formal", "n2"):
        use = arrays if name == "formal" else b.n2_perturb(meta, arrays, 0, 0.01)[0]
        u0, uc = ({f: use[p + f] for f in F} for p in ("s0_", "cand_"))
        n = len(actions)
        x = b.editor.build_actions(u0, uc, actions)
        filler = b.editor.build_actions(u0, uc, [actions[q % n] for q in range(128 - n)])
        s0 = {f: np.repeat(arrays["s0_" + f][None], 128 - n, axis=0) for f in F}
        batches = {"a": join(x, s0), "b": join(x, filler), "c": join(filler, x)}
        res = {q: forward(v, arrays, meta) for q, v in batches.items()}
        res = {q: cut(v, 128 - n, 128) if q == "c" else cut(v, 0, n) for q, v in res.items()}
        again = cut(forward(batches["b"], arrays, meta), 0, n)
        for j in range(n):
            one = {q: cut(v, j, j + 1) for q, v in res.items()}
            say("TWO", {"ordinal": k, "kind": name, "row": j, "action": str(actions[j]), "b_against_a": apart(one["b"], one["a"]), "c_against_a": apart(one["c"], one["a"]), "c_against_b": apart(one["c"], one["b"]),
                        "b_again_equal": same(cut(again, j, j + 1), one["b"]) == 1})
say("PAD_END", dict(SPENT, utc=b.utc()))
PY
cat > launch_pad2.py <<'PY'
"""Runs pad2_two.py with the environment zero_queue.py gives its programs, on GPU1 beside the certificate twin (card 0 is in use by the multi-object WOMD run); folder pad2. usage: /usr/bin/python3 -I -B launch_pad_gpu1.py FOLDER"""
import json, subprocess, sys
from pathlib import Path
P = Path(sys.argv[1])
sys.path.insert(0, str(P / "pkg"))
import zero_queue as Q
c = json.loads((P / "pkg/CONFIG_POS06.json").read_bytes())
(P / "pad2").mkdir()
c.update(work=str(P / "pad2"), gpu_uuid="GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581", dense_pattern=None)
q = Q.Queue("241pad", c)
q.card(0)
with open(P / "pad2/pad.log", "xb") as f:
    rc = subprocess.run(q.argv("06", P / "pad2_two.py", [], False), cwd=c["runtime"]["06"], env=q.env("06", {"LOOK_RUNTIME": c["runtime"]["06"], "LOOK_STEP": "29", "LOOK_OUT": str(P / "pad2/TWO.txt")}), stdin=subprocess.DEVNULL, stdout=f, stderr=subprocess.STDOUT).returncode
q.log("PAD_RC", rc)
sys.exit(rc)
PY
[ "$(sha256sum < pad2_two.py | cut -d' ' -f1)" = 097dca25a0ea8e8277a3d1df5723e1cdc830745426350ef30ed573e19c97e5ad ]; [ "$(sha256sum < launch_pad2.py | cut -d' ' -f1)" = 6b71c89ef52b2fcf7b530ef2465d640163c6fc176b3ee817ee454dd858514e7f ]; echo DIGESTS_OK
tmux new-session -d -s mtr06_pad2 -c $X "/usr/bin/python3 -I -B launch_pad2.py $X 2>&1 | tee pad2_job.log"
for i in $(seq 12); do sleep 10; grep -q PAD_RC pad2_job.log && break; done; cat pad2_job.log; tail -n 3 pad2/pad.log | cut -c1-300; cat pad2/TWO.txt; sha256sum pad2/TWO.txt; echo "SEND_END $(date -Iseconds)"
