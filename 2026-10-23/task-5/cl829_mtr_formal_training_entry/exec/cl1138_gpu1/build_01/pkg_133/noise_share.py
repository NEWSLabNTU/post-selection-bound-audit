"""CL1020-34 section B: one segment computed on 133 and written straight to the NAS. Sets: the curve amplitudes (N1, N1b at 0.3,
1.0, 3.0 m) and N2 at 0.01 m. Same inputs, checks, model, batches, shard bytes and ledger lines as noise_curve.py (589912ff) and
noise_reg.py (4c395815), whose functions are used here unchanged. Only the writing differs: THREADS threads write the shards to
SEG_DIR (temporary file, fsync, rename) while the next window is computed, so the card does not wait for the NAS.
Usage (from the runtime directory; PYTHONPATH and process env as the driver sets them):
  runtime/bin/python -Bu tools/noise_share.py RUNTIME SEG_DIR SEED SET AMP_M LO HI STOP_FILE LEDGER_DIR [synthetic]
  SET 1, 2, 3 = amplitude index of 0.3, 1.0, 3.0 m (N1, N1b); SET n2_0p01m = N2 at index 0, 0.01 m
The running ledger is in LEDGER_DIR on the local disk, lines in window order, each only after its shard was renamed into place; a
resumed run re-hashes the shards it lists. When the range is complete the ledger is written to SEG_DIR in one piece. At most
WAITING windows are held in memory; if the NAS is slower than the card the loop waits: write_wait_s in NOISE_END.
No labels, no scoring. Exit 0 done or stopped at a boundary, 3 refused, 5 a file could not be written or read (resumable).
"""
import io
import json
import os
import queue
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import noise_reg as r

b, z, c, np = r.b, r.z, r.c, r.np
WAITING, THREADS = 16, 6


def plan_of(name, text):
    """Registered pair or refusal; returns the kinds with their amplitude index and the receipt fields of the sister program."""
    if name in ("1", "2", "3"):
        c.check_amplitude(int(name), text)
        return (("n1", int(name)), ("n1b", int(name))), {"amp_idx": int(name)}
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
                 started_utc=b.utc(), pid=os.getpid(), init_s=time.monotonic() - t0, output="%s, %d writer threads, running ledger in %s" % (seg, THREADS, ledgers),
                 displacement="float64 sum, one cast (noise registration addendum 01 section 3)")
    b.atomic_write_json(str(seg / ("START_%s.json" % time.strftime("%Y%m%dT%H%M%S"))), start)
    print("NOISE_START", json.dumps(dict(this, resumed=resumed, windows_already_done=start["windows_already_done"], s4b=s4b["verdict"],
                                         init_s=start["init_s"])), flush=True)
    budget = b.Budget(1e12, 1e12)
    stats = {"windows": 0, "rows": {k: 0 for k in kinds}, "bytes": 0, "forward_s": 0.0}
    reason, t_loop, writer = "range done", time.monotonic(), Writer(ledgers)
    for k, item in enumerate(first, start=lo):
        if stop_file.exists():
            reason = "stop file present"
            break
        if complete(item):
            continue
        meta, arrays, digest, _ = b.load_window(inputs, item)
        job = []
        for kind, idx in plan:
            if kind not in r.needed(item, kinds) - done.get(meta["window_id"], set()):
                continue
            rec = {"edit_s": 0.0, "forward_s": 0.0}
            c.FED.update(meta=meta, arrays=arrays, amp_idx=idx, n2=kind == "n2")
            if kind == "n2":
                out, side = b.noise_n2_window(adapter, meta, arrays, idx, budget, rec)
            else:
                out, side = b.noise_try_window(adapter, kind, meta, arrays, idx, budget, rec)
            c.FED.clear()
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
        done[meta["window_id"]] = done.get(meta["window_id"], set()) | {j[0] for j in job}
        stats["windows"] += 1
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
    shard_s = sorted(writer.shard_s) or [0.0]
    summary = dict(this, stop_reason=reason, windows_this_process=stats["windows"], windows_complete_in_range=n_done,
                   range_complete=n_done == len(first), rows=stats["rows"], bytes=stats["bytes"], tries_rechecked=c.COUNT["tries_rechecked"],
                   n2_objects_rechecked=r.CALLS["n2_objects_rechecked"], loop_seconds=el, forward_s=stats["forward_s"],
                   write_wait_s=writer.wait_s, write_drain_s=writer.drain_s,
                   shard_write_p50_s=shard_s[len(shard_s) // 2], shard_write_max_s=shard_s[-1], rows_per_s=sum(stats["rows"].values()) / el if el else None, ended_utc=b.utc())
    b.atomic_write_json(str(seg / ("END_%s.json" % time.strftime("%Y%m%dT%H%M%S"))), summary)
    print("NOISE_END", json.dumps(summary, sort_keys=True), flush=True)


if __name__ == "__main__":
    try:
        main()
    except b.Refused as exc:
        print("NOISE_REFUSED", str(exc), flush=True)
        sys.exit(3)
    except (WriteFailed, OSError) as exc:
        print("NOISE_FILE_ERROR", repr(exc), flush=True)
        sys.exit(5)
