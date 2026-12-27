"""CL1017-35: the 0.1 m noise (N1, N1b, N2) and the N2 noise at 0.01 m with the registered arithmetic, seeds 06, 07, 08.

Usage (from the runtime directory; PYTHONPATH and process env as the driver sets them):
  runtime/bin/python -Bu tools/noise_reg.py RUNTIME SEG_DIR SEED SET AMP_M LO HI STOP_FILE [synthetic]
  SET 0p1m      N1 and N1b at amplitude index 0 and N2 at index 1, all 0.1 m (what noise_s0X.py computed)
  SET n2_0p01m  N2 at index 0, 0.01 m
Replaces noise_s07_133.py, noise_s06.py and noise_s08.py, whose entry rounded the displacement to float32 before adding it.
Everything else is theirs: model build, S4(b) check, windows, batches, shard and ledger format, resume by re-hash, stop file.
Displaced inputs are made by registered_batch of noise_curve.py (589912ff), the curve program's own function: source to
float64, plus the float64 displacement, one cast (registration addendum 01 section 3). N2 uses the same function: the window's
objects (occupied non-target slots in slot order, then the outside candidates in cand_ids order) are laid out 31 at a time.
Per window the inputs are recomputed from the registration text and must agree bit for bit before the forward pass: the first
8 tries of N1 and N1b, every object of N2. AMP_M comes from the driver's table and must be the registered one of SET.
No labels, no scoring. Prints NOISE_* lines; exit 0 when the range is done or stopped at a window boundary, 3 refused.
"""
import io
import json
import os
import sys
import time
from pathlib import Path

import noise_curve as c

b, z, np = c.b, c.z, c.np
SETS = {"0p1m": ("0.1", (("n1", 0), ("n1b", 0), ("n2", 1))), "n2_0p01m": ("0.01", (("n2", 0),))}
N2_TEXT = ("0.01", "0.1")
CALLS = {"n2_perturb": 0, "n2_objects_rechecked": 0}


def check_set(name, text):
    if tuple(b.N1_AMPLITUDES) != tuple(float(t) for t in c.AMP_TEXT) or tuple(b.N2_EPSILONS) != tuple(float(t) for t in N2_TEXT) \
            or b.NOISE_SEED != 20261117 or b.NOISE_EXP != c.EXPERIMENT:
        raise b.Refused("the entry's amplitudes, seed word or experiment numbers are not the registered ones")
    if name not in SETS or text != SETS[name][0]:
        raise b.Refused("amplitude %r is not the registered one of set %r" % (text, name))
    for kind, idx in SETS[name][1]:
        if (N2_TEXT if kind == "n2" else c.AMP_TEXT)[idx] != text:
            raise b.Refused("set table is inconsistent")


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


b.n2_perturb = n2_perturb


def needed(item, kinds):
    return {k for k in kinds if k == "n2" or item["meta"]["cand_ids"]}


def load_done(seg, kinds):
    done = {}
    for kind in kinds:
        ledger = seg / kind / "LEDGER.jsonl"
        rows = [json.loads(x) for x in ledger.read_text().splitlines()] if ledger.is_file() else []
        for r in rows:
            if b.sha256_file(str(seg / kind / r["file"])) != r["sha256"]:
                raise b.Refused("existing %s shard differs from its ledger line: %s" % (kind, r["file"]))
            done.setdefault(r["window_id"], set()).add(kind)
    return done


def main():
    runtime, seg, seed, name, amp_text = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3], sys.argv[4], sys.argv[5]
    lo, hi, stop_file = int(sys.argv[6]), int(sys.argv[7]), Path(sys.argv[8])
    mode = sys.argv[9] if len(sys.argv) > 9 else "real"
    check_set(name, amp_text)
    plan = SETS[name][1]
    kinds = tuple(k for k, _ in plan)
    if str(b.SEED) != "202610" + seed:
        raise b.Refused("seed module does not belong to seed " + seed)
    if mode not in ("real", "synthetic") or (mode == "synthetic" and hi - lo > 8):
        raise b.Refused("mode is real, or synthetic on at most 8 windows (mechanics smoke on CPU)")
    t0 = time.monotonic()
    inputs = runtime / "full_inputs"
    if json.loads((runtime / "FULL_INPUTS_VERIFIED_133.json").read_text())["verdict"] != "pass":
        raise b.Refused("full inputs were not verified")
    if [b.sha256_file(str(inputs / "INPUT.json")), b.sha256_file(str(inputs / "SELECTION.json"))] != [z.INPUT_SHA, z.SELECTION_SHA]:
        raise b.Refused("input manifest or selection digest differs")
    items = json.loads((inputs / "INPUT.json").read_text())["windows"]
    if not 0 <= lo < hi <= len(items):
        raise b.Refused("window range outside the manifest")
    order = {w: k for k, w in enumerate(sorted((i["meta"]["window_id"] for i in items), key=lambda s: s.encode("utf-8")))}
    if len(order) != 5858 or any(i["meta"]["noise_window_index"] != order[i["meta"]["window_id"]] for i in items):
        raise b.Refused("window numbers are not the byte order of all 5858 window ids")
    this = {"seed": b.SEED, "set": name, "amplitude_m": float(amp_text), "range": [lo, hi], "mode": mode}
    resumed = seg.is_dir()
    if resumed:
        for p in seg.glob("START_*.json"):
            old = json.loads(p.read_text())
            if {k: old.get(k) for k in this} != this:
                raise b.Refused("%s in this folder belongs to another seed, set, amplitude, range or mode" % p.name)
    else:
        seg.mkdir(parents=False)
        for kind in kinds:
            (seg / kind / "w").mkdir(parents=True)
    done = load_done(seg, kinds)
    complete = lambda item: needed(item, kinds) <= done.get(item["meta"]["window_id"], set())
    adapter, ident, entry_code = (z.build_real if mode == "real" else z.build_synthetic)(runtime)
    m0, a0, _, _ = b.load_window(inputs, items[0])
    s4b = b.s4b_check(adapter, m0, a0)
    if mode == "real" and s4b["verdict"] != "pass":
        raise b.Refused("existing S4b equivalence check did not pass")
    first = items[lo:hi]
    checks = {}
    for kind, idx in plan:
        cand = [i for i in first if i["meta"]["cand_ids"]] if kind != "n2" else first
        if cand:
            m, a, _, _ = b.load_window(inputs, cand[0])
            checks[kind] = b.construction_check(kind, m, a, idx)
    if not all(v["pass"] for v in checks.values()):
        raise b.Refused("construction check failed: %r" % checks)
    code = {p.name: b.sha256_file(str(p)) for p in (Path(__file__), Path(c.__file__), Path(z.__file__), Path(b.__file__),
                                                     b.WORK / "entry.py", b.WORK / "editor.py", b.WORK / "mtr_adapter.py")}
    start = dict(this, plan=[list(p) for p in plan], resumed=resumed, windows_already_done=sum(1 for i in first if complete(i)),
                 identity=ident, training_entry=entry_code, code=code, s4b=s4b["verdict"], construction_checks=checks,
                 started_utc=b.utc(), pid=os.getpid(), init_s=time.monotonic() - t0,
                 displacement="float64 sum, one cast (noise registration addendum 01 section 3)")
    b.atomic_write_json(str(seg / ("START_%s.json" % time.strftime("%Y%m%dT%H%M%S"))), start)
    print("NOISE_START", json.dumps({k: start[k] for k in ("seed", "set", "amplitude_m", "range", "resumed", "windows_already_done",
                                                            "s4b", "init_s")}), flush=True)
    budget = b.Budget(1e12, 1e12)
    stats = {"windows": 0, "rows": {k: 0 for k in kinds}, "bytes": 0, "forward_s": 0.0, "write_s": 0.0}
    reason, t_loop = "range done", time.monotonic()
    for k, item in enumerate(first, start=lo):
        if stop_file.exists():
            reason = "stop file present"
            break
        if complete(item):
            continue
        meta, arrays, digest, _ = b.load_window(inputs, item)
        lines = {}
        for kind, idx in plan:
            if kind not in needed(item, kinds):
                continue
            rec = {"edit_s": 0.0, "forward_s": 0.0}
            c.FED.update(meta=meta, arrays=arrays, amp_idx=idx, n2=kind == "n2")
            if kind == "n2":
                out, side = b.noise_n2_window(adapter, meta, arrays, idx, budget, rec)
            else:
                out, side = b.noise_try_window(adapter, kind, meta, arrays, idx, budget, rec)
            c.FED.clear()
            side.update(input_sha256=digest, seed=b.SEED, checkpoint_sha256=z.CKPT_SHA, manifest_ordinal=k)
            t = time.monotonic()
            buf = io.BytesIO()
            np.savez(buf, side_json=np.frombuffer(b.canonical_json(side).encode("utf-8"), dtype=np.uint8), **out)
            rel = "w/" + b.shard_key(meta["window_id"]) + ".npz"
            data = buf.getvalue()
            sha = b.atomic_write_bytes(str(seg / kind / rel), data)
            stats["write_s"] += time.monotonic() - t
            stats["forward_s"] += rec["forward_s"]
            stats["rows"][kind] += int(side["n_rows"])
            stats["bytes"] += len(data)
            lines[kind] = {"window_id": meta["window_id"], "ordinal": k, "file": rel, "sha256": sha, "n_rows": int(side["n_rows"])}
        for kind, line in lines.items():
            with open(seg / kind / "LEDGER.jsonl", "a", encoding="utf-8") as f:
                f.write(b.canonical_json(line) + "\n")
                f.flush()
                os.fsync(f.fileno())
        done[meta["window_id"]] = done.get(meta["window_id"], set()) | set(lines)
        stats["windows"] += 1
        if stats["windows"] == 1 or stats["windows"] % 100 == 0:
            el = time.monotonic() - t_loop
            print("NOISE_PROGRESS", json.dumps({"ordinal": k, "windows": stats["windows"], "rows": stats["rows"],
                                                "rows_per_s": sum(stats["rows"].values()) / el if el else None,
                                                "bytes": stats["bytes"], "utc": b.utc()}), flush=True)
    el = time.monotonic() - t_loop
    n_done = sum(1 for i in first if complete(i))
    summary = dict(this, stop_reason=reason, windows_this_process=stats["windows"], windows_complete_in_range=n_done,
                   range_complete=n_done == len(first), rows=stats["rows"], bytes=stats["bytes"], tries_rechecked=c.COUNT["tries_rechecked"],
                   n2_objects_rechecked=CALLS["n2_objects_rechecked"], loop_seconds=el, forward_s=stats["forward_s"], write_s=stats["write_s"],
                   rows_per_s=sum(stats["rows"].values()) / el if el else None, ended_utc=b.utc())
    b.atomic_write_json(str(seg / ("END_%s.json" % time.strftime("%Y%m%dT%H%M%S"))), summary)
    print("NOISE_END", json.dumps(summary, sort_keys=True), flush=True)


if __name__ == "__main__":
    try:
        main()
    except b.Refused as exc:
        print("NOISE_REFUSED", str(exc), flush=True)
        sys.exit(3)
