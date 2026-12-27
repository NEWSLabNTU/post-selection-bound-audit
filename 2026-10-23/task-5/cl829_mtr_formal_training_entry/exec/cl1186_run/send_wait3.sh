set -eu
# 241, CL1186 section 3: places pad3_s0.py (unchanged) and its waiter, starts the waiter in tmux. No labels, deletes nothing, no signal
umask 077; X=/home/thsxw/mtr_formal_241/cl1138_gpu1; cd $X/pos06; echo "SEND $(date -Iseconds)"; df -B1 --output=avail /home | tail -n 1
[ ! -e pad3 ]; [ ! -e pad3_s0.py ]; [ ! -e wait_pad3.py ]
cat > pad3_s0.py <<'PY'
"""CL1182 section 3, a measurement for the ruling: no registered check, replaces no stored result, no labels, no scoring.
All windows with 1 to 3 candidates and N1 rows. S0 was forwarded there in a first formal batch of 63, 94 or 125 rows (size "s0"); their N1 rows fill one batch of 31, 62 or 93 rows (size "registered").
  ZERO   S0 forwarded in a batch of each size (s0, registered, 128) against action 0 of the first formal batch: every output of every row equal bit for bit? largest differences
  POS    the rows of each of four positive arms, registered = alone in their batch; for size s0 and 128:  a filled with S0, first in the batch;  b filled with displaced rows of another arm;  c the same, last
         a = b = c bit for bit: at that size a row's output depends on that row alone. registered_against_a: how far the stored rows are from the filled ones
  VALID  the two exception windows (1276 formal, 4466 n2): row S0 in batches of 128 with n copies of the second action, the rest S0, first or last: its output and the number of valid agents of the batch;
         SWAP: the same number of valid agents, but companions of other values (the arm's displaced S0, 0.01 m)
No command-line arguments: LOOK_RUNTIME, LOOK_OUT from the environment, LOOK_STEP unused."""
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
say("PAD_START", {"checkpoint": ident["checkpoint_sha256"], "gpu": ident.get("gpu"), "utc": b.utc()})


def rep(arrays, n):
    return {f: np.repeat(arrays["s0_" + f][None], n, axis=0) for f in F}


def valid(x):
    return int(x["obj_trajs_mask"].reshape(len(x[F[0]]), x["obj_trajs_mask"].shape[1], -1).any(axis=2).sum())


done = 0
for k, item in enumerate(items):
    L = len(item["meta"]["cand_ids"])
    if not 1 <= L <= 3:
        continue
    meta, arrays, _, _ = b.load_window(inputs, item)
    s0, cand = ({f: arrays[p + f] for f in F} for p in ("s0_", "cand_"))
    actions = b.editor.enumerate_actions(meta["slot_ids"], meta["cand_ids"])
    m, n = len(actions), 31 * L
    assert m == 32 + 31 * L and n < m < 128
    ref = cut(forward(b.editor.build_actions(s0, cand, actions), arrays, meta), 0, 1)
    res = {}
    for name, size in (("s0", m), ("registered", n), ("128", 128)):
        many = {q: np.repeat(ref[q], size, axis=0) for q in KEYS}
        got = forward(rep(arrays, size), arrays, meta)
        res[name] = dict(apart(got, many), rows=size, equal_rows=same(got, many))
    say("ZERO", {"ordinal": k, "candidates": L, "sizes": res})
    xs = [c.registered_batch(kind, s0, b.noise_tries(kind, meta, idx), 0, n, float(c.AMP_TEXT[idx]))[0] for kind, idx in ARMS]
    for i, (kind, idx) in enumerate(ARMS):
        x, other = xs[i], xs[(i + 1) % len(ARMS)]
        reg = forward(x, arrays, meta)
        for name, size in (("s0", m), ("128", 128)):
            fill = pick(other, np.arange(size - n)[::-1] % n)
            a = cut(forward(join(x, rep(arrays, size - n)), arrays, meta), 0, n)
            bb, cc = cut(forward(join(x, fill), arrays, meta), 0, n), cut(forward(join(fill, x), arrays, meta), size - n, size)
            say("POS", {"ordinal": k, "candidates": L, "kind": kind, "amplitude_m": float(c.AMP_TEXT[idx]), "size": name, "rows": n, "a_equals_b": same(a, bb), "a_equals_c": same(a, cc),
                        "registered_equals_a": same(reg, a), "registered_against_a": apart(reg, a)})
    done += 1
for k, name in ((1276, "formal"), (4466, "n2")):
    meta, arrays, _, _ = b.load_window(inputs, items[k])
    moved = b.n2_perturb(meta, arrays, 0, 0.01)[0]
    use, alt = (arrays, moved) if name == "formal" else (moved, arrays)
    lists = []
    for u in (use, alt):
        u0, uc = ({f: u[p + f] for f in F} for p in ("s0_", "cand_"))
        lists.append(b.editor.build_actions(u0, uc, b.editor.enumerate_actions(meta["slot_ids"], meta["cand_ids"])))
    two, oth = lists
    take = lambda x, j, n: pick(x, np.full(n, j))
    base = None
    for q in sorted({*range(0, 128, 8), 1, 2, 3, 4, 5, 6, 12, 62, 63, 64, 65, 126, 127}):
        for how, x, at in (("first", join(take(two, 0, 1), take(two, 0, 127 - q), take(two, 1, q)), 0), ("last", join(take(two, 1, q), take(two, 0, 127 - q), take(two, 0, 1)), 127),
                           ("swap", join(take(two, 0, 1), take(oth, 0, 127 - q), take(oth, 1, q)), 0)):
            got = cut(forward(x, arrays, meta), at, at + 1)
            base = got if base is None else base
            say("VALID", dict(apart(got, base), ordinal=k, kind=name, how=how, second_action_rows=q, valid_agents=valid(x), equal=same(got, base) == 1))
say("PAD_END", dict(SPENT, windows=done, seconds=round(time.time() - t0, 1), utc=b.utc()))
PY
cat > wait_pad3.py <<'PY'
"""CL1186 section 3, on 241 in tmux: waits for (1) the eight curve rows done and verified, (2) the certificate twin of seed 06 ended with rc 0, (3) no multi-object WOMD process and no paused zero instance 241g0,
(4) two readings of >= 12288 MiB free on GPU0; then runs pad3_s0.py once on GPU0 (the card whose 32-window check passed). Zero rows on GPU1 are no hindrance. No labels, no signal, deletes nothing.
usage: /usr/bin/python3 -I -B wait_pad3.py CL1138_FOLDER"""
import json, re, subprocess, sys, time
from pathlib import Path

GPU0, SEGS = "GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f", ["seg_%04d_%04d" % (x, min(x + 750, 5858)) for x in range(0, 5858, 750)]
LIMIT_S = 129_600


def missing(x, running):
    """What is still waited for; running(pattern) tells whether a process of ours matches."""
    out = []
    log = x / "pos06/rows.log"
    last = [l for l in (log.read_text(errors="replace").splitlines() if log.is_file() else []) if re.search(r" PQ_(START|STOP|DONE) ?", l)][-1:]
    seg = sum((x / "out/s06_curves/amp3_3p0m" / s / "SEG_VERIFIED.json").is_file() for s in SEGS)
    if not last or " PQ_DONE rows" not in last[0] or seg != 8 or running("pos06/pkg/[p]os_queue.py"):
        out.append("rows %d of 8%s" % (seg, " STOPPED" if last and " PQ_STOP" in last[0] else ""))
    twin = [l for l in (x / "run_s06/queue.log").read_text(errors="replace").splitlines() if " ZQ_STEP_END 06_order_certificate " in l][-1:]
    if not twin or " rc 0 " not in twin[0] + " ":
        out.append("twin%s" % (" ENDED_BADLY" if twin else ""))
    if running("cl1005_multiobj/[w]omd"):
        out.append("multi-object run")
    if running("[z]ero_queue.py 241g0 "):
        out.append("241g0 paused")
    return out


def main(x):
    now = lambda: time.strftime("%Y-%m-%dT%H:%M:%S%z")
    running = lambda p: subprocess.run(["pgrep", "-u", "thsxw", "-f", p], stdout=subprocess.DEVNULL).returncode == 0
    P, t0, said = x / "pos06", time.time(), None
    print(now(), "W3_START", flush=True)
    while True:
        m = missing(x, running)
        if m != said:
            print(now(), "W3_WAIT", "; ".join(m) or "nothing", flush=True)
            said = m
        if not m:
            break
        if time.time() - t0 > LIMIT_S:
            print(now(), "W3_STOP waited %d s: report" % LIMIT_S, flush=True)
            return 4
        time.sleep(60)
    sys.path.insert(0, str(P / "pkg"))
    import zero_queue as Q
    c = json.loads((P / "pkg/CONFIG_POS06.json").read_bytes())
    (P / "pad3").mkdir()
    c.update(work=str(P / "pad3"), gpu_uuid=GPU0)
    q = Q.Queue("241pad", c)
    try:
        q.card(0)
    except Q.Stop as e:
        print(now(), "W3_STOP", e, ": report", flush=True)
        return 4
    print(now(), "W3_RUN", flush=True)
    with open(P / "pad3/pad.log", "xb") as f:
        rc = subprocess.run(q.argv("06", P / "pad3_s0.py", [], False), cwd=c["runtime"]["06"], env=q.env("06", {"LOOK_RUNTIME": c["runtime"]["06"], "LOOK_STEP": "1", "LOOK_OUT": str(P / "pad3/S0.txt")}), stdin=subprocess.DEVNULL, stdout=f, stderr=subprocess.STDOUT).returncode
    print(now(), "W3_END rc", rc, flush=True)
    return rc


if __name__ == "__main__":
    sys.exit(main(Path(sys.argv[1])))
PY
[ "$(sha256sum < pad3_s0.py | cut -d' ' -f1)" = 76b0b783c59f5df92de4be2aeafe9d78be42f082bf84f2d8cd8dc062762280ed ]; [ "$(sha256sum < wait_pad3.py | cut -d' ' -f1)" = cb2fc0d4d14cb1f7fefa9f5bded1beb2be8d192a9a84aeaba2c3f2fb07002ccb ]; echo DIGESTS_OK
tmux new-session -d -s mtr06_pad3 -c $X/pos06 "/usr/bin/python3 -I -B wait_pad3.py $X 2>&1 | tee pad3_job.log"
sleep 8; cat pad3_job.log; tmux ls | grep mtr06; echo "SEND_END $(date -Iseconds)"
