"""CL1123 section A: the zero-amplitude ledgers of one segment, N2 (check V) and N1 (check R), one seed. Made from noise_share.py
(a6ec922a), the program of the positive arms, by build_zero_share_r1.py: same inputs, model build, production functions
noise_n2_window and noise_try_window, batches, shard bytes, ledger lines, writer. Only differences: both amplitude tables hold 0 while
those functions run, and each window is checked as soon as it is forwarded:
  inputs  the N2 arrays of the window and the first N1 batch equal the stored input bit for bit
  V       the complete output of the N2 ledger call, written with the formal writer's own lines, has the SHA-256 that the formal
          LEDGER.jsonl of the seed records for the window, so every stored field of every action is bitwise equal
  R       every N1 row against the window's S0 (action 0 of that N2 ledger): x and y of the 30 stored steps, for the six modes the S0
          forward returned and for all 64 queries; full-64 Top-1; mode probabilities
A window that fails V, or whose Top-1 differs in a full batch of 128 rows, is written and then the program ends with exit 4. Every other result of R, also another Top-1 in the last batch, is recorded for
each window and the program goes on: R passes a window when Top-1 is the same and the six returned modes differ by <= 1e-3 m (registration addendum 01);
the 64 queries are recorded only.
Usage (from the runtime directory; PYTHONPATH and process env as the driver sets them; ZERO_FORMAL_LEDGER = the seed's formal LEDGER.jsonl):
  runtime/bin/python -Bu zero_share.py RUNTIME SEG_DIR SEED zero 0 LO HI STOP_FILE LEDGER_DIR [synthetic]
CHECK.jsonl in LEDGER_DIR (copied to SEG_DIR when complete) has one line per window. No labels, no scoring. Exit 0 done or stopped at a
boundary, 3 refused, 4 a check failed, 5 a file could not be written or read (resumable).
"""
import io
import json
import os
import platform
import queue
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import noise_reg as r

b, z, c, np = r.b, r.z, r.c, r.np
WAITING, THREADS = 16, 6


FORMAL_LEDGER_SHA = {"06": "808d09961d7a1a2ad301e204dc64fd5d6c21b56eecb268ccc8e96afdc8a77a87",
                     "07": "3fb6de34ffcbdc414f468ba5ae400173bacaae84564c1003ffdc7fd57f01c2a4",
                     "08": "0b0e27f8b08bf43f06bf2454e92543837f11107c61e364daa22d8deda2272e55"}
LIMIT_M, CAUSE_M = 1e-3, 1e-4
FULL = {}   # complete output of the last ledger_window call
_ledger_window = b.ledger_window


def keep_full(*args):
    out, side = _ledger_window(*args)
    FULL.update(out=out, side=side)
    return out, side


b.ledger_window = keep_full


def zero_window(adapter, kind, meta, arrays, idx, budget, rec):
    """The production function of this kind with both amplitude tables at 0, after comparing its input with the stored input."""
    keep = b.N1_AMPLITUDES, b.N2_EPSILONS
    b.N1_AMPLITUDES, b.N2_EPSILONS = (0.0,) * len(keep[0]), (0.0,) * len(keep[1])
    try:
        if kind == "n2":
            moved, _ = b.n2_perturb(meta, arrays, idx, 0.0)
            same = set(moved) == set(arrays) and all(b.bitwise_equal(moved[k], arrays[k]) for k in arrays)
        else:
            table = b.noise_tries(kind, meta, idx)
            n = min(128, len(table["try_index"]))
            x, _, _ = b.build_noise_batch(kind, {f: arrays["s0_" + f] for f in b.AGENT_FIELDS}, table, 0, n, 0.0)
            same = all(b.bitwise_equal(x[f], np.repeat(arrays["s0_" + f][None], n, axis=0)) for f in b.AGENT_FIELDS)
        if not same:
            raise b.Refused("%s input of window %s at amplitude 0 is not the stored input" % (kind, meta["window_id"]))
        fn = b.noise_n2_window if kind == "n2" else lambda *a: b.noise_try_window(a[0], kind, *a[1:])
        return fn(adapter, meta, arrays, idx, budget, rec)
    finally:
        b.N1_AMPLITUDES, b.N2_EPSILONS = keep


def formal_sha(out, side, digest):
    """SHA-256 of the shard the formal writer makes of this output (womd_production_s06.py, same lines for 07 and 08)."""
    side = dict(side, input_sha256=digest, seed=b.SEED, packing="formal", checkpoint_sha256=z.CKPT_SHA)
    buf = io.BytesIO()
    np.savez(buf, side_json=np.frombuffer(b.canonical_json(side).encode(), dtype=np.uint8), **out)
    return b.sha_bytes(buf.getvalue())


def against_s0(out, s0):
    """Every N1 row against the window's S0."""
    six = [int(v) for v in s0["kept_ids"]]
    res = {"rows": len(out["top1"]), "max_six_m": 0.0, "max_64_m": 0.0, "max_prob": 0.0, "rows_six_above_1e-4": 0, "rows_64_above_1e-4": 0,
           "top1_differs": int((out["top1"] != s0["top1"]).sum()), "kept_ids_or_order_differ": int((out["kept_ids"] != s0["kept_ids"]).any(axis=1).sum())}
    for lo in range(0, res["rows"], 512):
        d = np.abs(out["traj"][lo:lo + 512].astype(np.float64) - s0["traj"]).reshape(-1, 64, s0["traj"][0].size).max(axis=2)
        res["max_64_m"], res["max_six_m"] = max(res["max_64_m"], float(d.max())), max(res["max_six_m"], float(d[:, six].max()))
        res["rows_six_above_1e-4"] += int((d[:, six].max(axis=1) > CAUSE_M).sum())
        res["rows_64_above_1e-4"] += int((d.max(axis=1) > CAUSE_M).sum())
        res["max_prob"] = max(res["max_prob"], float(np.abs(out["probs"][lo:lo + 512].astype(np.float64) - s0["probs"]).max()))
    res.update({"last_batch_rows": res["rows"] % 128 or 128, "above_1e-4": res["max_six_m"] > CAUSE_M, "above_1e-3": res["max_six_m"] > LIMIT_M, "top1_same": res["top1_differs"] == 0})
    res["pass"] = res["top1_same"] and not res["above_1e-3"]
    p = np.sort(np.asarray(s0["probs"], dtype=np.float64).ravel())
    res.update({"full_batches_top1_differs": int((out["top1"][:res["rows"] - res["last_batch_rows"]] != s0["top1"]).sum()), "s0_gap_first_second": float(p[-1] - p[-2])})
    return res


def load_formal(seed, mode):
    path = os.environ["ZERO_FORMAL_LEDGER"]
    if mode == "real" and b.sha256_file(path) != FORMAL_LEDGER_SHA[seed]:
        raise b.Refused("formal ledger index of seed %s has another digest" % seed)
    return {x["window_id"]: x for x in map(json.loads, Path(path).read_text().splitlines())}


def plan_of(name, text):
    """Registered pair or refusal; returns the kinds with their amplitude index and the receipt fields of the sister program."""
    if name in ("1", "2", "3"):
        c.check_amplitude(int(name), text)
        return (("n1", int(name)), ("n1b", int(name))), {"amp_idx": int(name)}
    if name == "zero":
        r.check_set("0p1m", "0.1")   # the entry still holds the registered amplitudes, seed word and experiment numbers
        if text != "0":
            raise b.Refused("amplitude %r is not 0" % text)
        return (("n2", 0), ("n1", 0)), {"set": name}
    if name != "n2_0p01m":
        raise b.Refused("set %r is not computed by this program" % name)
    r.check_set(name, text)
    return r.SETS[name][1], {"set": name}


class Writer:
    """put() hands one window over; shards are written by the pool, ledger lines by one thread in the order of put()."""

    def __init__(self, ledgers):
        self.ledgers, self.pool, self.q = Path(ledgers), ThreadPoolExecutor(THREADS), queue.Queue(WAITING)
        self.error, self.wait_s, self.drain_s, self.shard_s = None, 0.0, 0.0, []
        self.thread = threading.Thread(target=self._commit, daemon=True)
        self.thread.start()

    def _shard(self, path, data):
        t = time.monotonic()
        sha = b.atomic_write_bytes(path, data)
        self.shard_s.append(time.monotonic() - t)
        return sha

    def _commit(self):
        while True:
            job = self.q.get()
            if job is None:
                return
            if self.error is not None:
                continue
            try:
                lines = [(kind, dict(line, sha256=fut.result())) for kind, fut, line in job]
                for kind, line in lines:
                    with open(self.ledgers / kind / "LEDGER.jsonl", "a", encoding="utf-8") as f:
                        f.write(b.canonical_json(line) + "\n")
                        f.flush()
                        os.fsync(f.fileno())
            except BaseException as exc:
                self.error = exc

    def check(self):
        if self.error is not None:
            raise WriteFailed(repr(self.error))

    def put(self, seg, job):
        self.check()
        t = time.monotonic()
        self.q.put([(kind, self.pool.submit(self._shard, str(seg / kind / line["file"]), data), line) for kind, data, line in job])
        self.wait_s += time.monotonic() - t

    def close(self):
        t = time.monotonic()
        self.q.put(None)
        self.thread.join()
        self.pool.shutdown()
        self.drain_s = time.monotonic() - t
        self.check()


class WriteFailed(Exception):
    pass


def load_done(seg, ledgers, kinds):
    """Windows with a ledger line whose shard on the NAS has that digest; a shard that differs is refused."""
    rows = [(kind, json.loads(x)) for kind in kinds if (ledgers / kind / "LEDGER.jsonl").is_file()
            for x in (ledgers / kind / "LEDGER.jsonl").read_text().splitlines()]
    with ThreadPoolExecutor(THREADS) as pool:
        got = list(pool.map(lambda q: b.sha256_file(str(seg / q[0] / q[1]["file"])), rows))
    done = {}
    for (kind, line), sha in zip(rows, got):
        if sha != line["sha256"]:
            raise b.Refused("existing %s shard differs from its ledger line: %s" % (kind, line["file"]))
        done.setdefault(line["window_id"], set()).add(kind)
    return done


def main():
    runtime, seg, seed, name, amp_text = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3], sys.argv[4], sys.argv[5]
    lo, hi, stop_file, ledgers = int(sys.argv[6]), int(sys.argv[7]), Path(sys.argv[8]), Path(sys.argv[9])
    mode = sys.argv[10] if len(sys.argv) > 10 else "real"
    plan, label = plan_of(name, amp_text)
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
    this = dict({"seed": b.SEED, "amplitude_m": float(amp_text), "range": [lo, hi], "mode": mode}, **label)
    resumed = seg.is_dir()
    if resumed:
        for p in seg.glob("START_*.json"):
            old = json.loads(p.read_text())
            if {k: old.get(k) for k in this} != this:
                raise b.Refused("%s in this folder belongs to another seed, set, amplitude, range or mode" % p.name)
    for kind in kinds:
        if not resumed and (ledgers / kind).exists():
            raise b.Refused("a local ledger exists but the segment folder does not: %s" % (ledgers / kind))
        (ledgers / kind).mkdir(parents=True, exist_ok=True)
        (seg / kind / "w").mkdir(parents=True, exist_ok=True)
    formal = load_formal(seed, mode)
    done = load_done(seg, ledgers, kinds)
    complete = lambda item: r.needed(item, kinds) <= done.get(item["meta"]["window_id"], set())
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
    code = {p.name: b.sha256_file(str(p)) for p in (Path(__file__), Path(r.__file__), Path(c.__file__), Path(z.__file__), Path(b.__file__),
                                                     b.WORK / "entry.py", b.WORK / "editor.py", b.WORK / "mtr_adapter.py")}
    start = dict(this, plan=[list(p) for p in plan], resumed=resumed, windows_already_done=sum(1 for i in first if complete(i)),
                 identity=ident, training_entry=entry_code, code=code, s4b=s4b["verdict"], construction_checks=checks,
                 started_utc=b.utc(), pid=os.getpid(), host=platform.node(), card=os.environ.get("CUDA_VISIBLE_DEVICES"), init_s=time.monotonic() - t0, output="%s, %d writer threads, running ledger in %s" % (seg, THREADS, ledgers),
                 displacement="float64 sum, one cast (noise registration addendum 01 section 3)")
    b.atomic_write_json(str(seg / ("START_%s.json" % time.strftime("%Y%m%dT%H%M%S"))), start)
    print("NOISE_START", json.dumps(dict(this, resumed=resumed, windows_already_done=start["windows_already_done"], s4b=s4b["verdict"],
                                         init_s=start["init_s"])), flush=True)
    budget = b.Budget(1e12, 1e12)
    stats = {"windows": 0, "rows": {k: 0 for k in kinds}, "bytes": 0, "forward_s": 0.0, "r_not_passed": 0}
    reason, t_loop, writer = "range done", time.monotonic(), Writer(ledgers)
    for k, item in enumerate(first, start=lo):
        if stop_file.exists():
            reason = "stop file present"
            break
        if complete(item):
            continue
        meta, arrays, digest, _ = b.load_window(inputs, item)
        job, s0, check = [], None, {"ordinal": k, "window_id": meta["window_id"]}
        if "n2" in done.get(meta["window_id"], set()):   # a run that ended between the two ledger lines of a window
            with np.load(seg / "n2" / ("w/" + b.shard_key(meta["window_id"]) + ".npz"), allow_pickle=False) as x:
                s0 = {f: x[f][0] for f in ("traj", "probs", "kept_ids", "top1")}
        for kind, idx in plan:
            if kind not in r.needed(item, kinds) - done.get(meta["window_id"], set()):
                continue
            rec = {"edit_s": 0.0, "forward_s": 0.0}
            out, side = zero_window(adapter, kind, meta, arrays, idx, budget, rec)
            if kind == "n2":
                s0, row = {f: out[f][0] for f in ("traj", "probs", "kept_ids", "top1")}, formal[meta["window_id"]]
                got = formal_sha(FULL["out"], FULL["side"], digest)
                check["V"] = {"actions": int(side["n_rows"]), "formal_sha256": row["sha256"], "rebuilt_sha256": got,
                              "pass": got == row["sha256"] and row["n_actions"] == side["n_rows"]}
            else:
                check["R"] = against_s0(out, s0)
            side.update(input_sha256=digest, seed=b.SEED, checkpoint_sha256=z.CKPT_SHA, manifest_ordinal=k)
            buf = io.BytesIO()
            np.savez(buf, side_json=np.frombuffer(b.canonical_json(side).encode("utf-8"), dtype=np.uint8), **out)
            data = buf.getvalue()
            rel = "w/" + b.shard_key(meta["window_id"]) + ".npz"
            job.append((kind, data, {"window_id": meta["window_id"], "ordinal": k, "file": rel, "n_rows": int(side["n_rows"])}))
            stats["forward_s"] += rec["forward_s"]
            stats["rows"][kind] += int(side["n_rows"])
            stats["bytes"] += len(data)
        if job:
            writer.put(seg, job)
            with open(ledgers / "CHECK.jsonl", "a", encoding="utf-8") as f:
                f.write(b.canonical_json(check) + "\n")
            failed = ["V"] * (not check.get("V", {"pass": True})["pass"]) + ["R Top-1"] * (check.get("R", {"full_batches_top1_differs": 0})["full_batches_top1_differs"] > 0)
            stats["r_not_passed"] += not check.get("R", {"pass": True})["pass"]
        done[meta["window_id"]] = done.get(meta["window_id"], set()) | {j[0] for j in job}
        stats["windows"] += 1
        if failed and mode == "real":
            reason = "check failed: " + " ".join(failed)
            print("ZERO_CHECK_FAILED", json.dumps(check, sort_keys=True), flush=True)
            break
        if stats["windows"] == 1 or stats["windows"] % 100 == 0:
            el = time.monotonic() - t_loop
            print("NOISE_PROGRESS", json.dumps({"ordinal": k, "windows": stats["windows"], "rows": stats["rows"],
                                                "rows_per_s": sum(stats["rows"].values()) / el if el else None, "bytes": stats["bytes"],
                                                "write_wait_s": writer.wait_s, "utc": b.utc()}), flush=True)
    writer.close()
    el = time.monotonic() - t_loop
    n_done = sum(1 for i in first if complete(i))
    if n_done == len(first):
        for kind in kinds:
            text = (ledgers / kind / "LEDGER.jsonl").read_bytes() if (ledgers / kind / "LEDGER.jsonl").is_file() else b""
            b.atomic_write_bytes(str(seg / kind / "LEDGER.jsonl"), text)
        b.atomic_write_bytes(str(seg / "CHECK.jsonl"), (ledgers / "CHECK.jsonl").read_bytes())
    shard_s = sorted(writer.shard_s) or [0.0]
    summary = dict(this, stop_reason=reason, windows_this_process=stats["windows"], windows_complete_in_range=n_done,
                   range_complete=n_done == len(first), r_windows_not_passed_this_process=stats["r_not_passed"], rows=stats["rows"], bytes=stats["bytes"], tries_rechecked=c.COUNT["tries_rechecked"],
                   n2_objects_rechecked=r.CALLS["n2_objects_rechecked"], loop_seconds=el, forward_s=stats["forward_s"],
                   write_wait_s=writer.wait_s, write_drain_s=writer.drain_s,
                   shard_write_p50_s=shard_s[len(shard_s) // 2], shard_write_max_s=shard_s[-1], rows_per_s=sum(stats["rows"].values()) / el if el else None, ended_utc=b.utc())
    b.atomic_write_json(str(seg / ("END_%s.json" % time.strftime("%Y%m%dT%H%M%S"))), summary)
    print("NOISE_END", json.dumps(summary, sort_keys=True), flush=True)
    return 4 if reason.startswith("check failed") else 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except b.Refused as exc:
        print("NOISE_REFUSED", str(exc), flush=True)
        sys.exit(3)
    except (WriteFailed, OSError) as exc:
        print("NOISE_FILE_ERROR", repr(exc), flush=True)
        sys.exit(5)
