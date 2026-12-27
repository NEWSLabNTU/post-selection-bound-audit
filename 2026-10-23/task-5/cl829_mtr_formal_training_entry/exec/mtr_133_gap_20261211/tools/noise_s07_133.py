"""CL1017-07 step 2: seed-07 0.1 m noise (N1, N1b, N2) on 133 GPU0, one window segment per process.

Usage (from the runtime directory, PYTHONPATH and process env as run_s07.sh, CUDA_VISIBLE_DEVICES = the card UUID):
  runtime/bin/python -Bu tools/noise_s07_133.py RUNTIME SEG_DIR LO HI STOP_FILE [synthetic]
(synthetic: CPU SyntheticMTR stand-in, at most 8 windows, for a mechanics smoke only.)
Computes, for manifest ordinals LO <= k < HI in manifest order, with the 12-09 entry's own functions:
  n1  noise_try_window(kind='n1',  amp_idx 0 = 0.1 m)   windows with outside candidates only (as the 12-09 entry)
  n1b noise_try_window(kind='n1b', amp_idx 0 = 0.1 m)   windows with outside candidates only
  n2  noise_n2_window(amp_idx 1 = 0.1 m)                all windows (formal batches of 128)
and writes each window's shard in the 12-09 format (npz with side_json) to SEG_DIR/<kind>/w/<shard_key>.npz, then one
line per kind to SEG_DIR/<kind>/LEDGER.jsonl. A window counts only when all its kinds are written. On start, an
existing SEG_DIR is resumed: every listed shard is re-hashed against its ledger line and those windows are skipped; a
shard without a ledger line is ignored and rewritten. Stops before a new window when STOP_FILE exists. Same model build
and S4(b) check as womd_production_s07_139_20261210.py; construction checks of the 12-09 entry on the first window.
No labels, no scoring. Prints NOISE_* lines; exit 0 when the range is done or stopped at a window boundary, 3 refused.
"""
import io
import json
import os
import sys
import time
from pathlib import Path

import zero_n2_s07_133 as z

b = z.b
np = b.np
KINDS = ("n1", "n1b", "n2")
N1_AMP_IDX, N2_AMP_IDX = 0, 1   # 0.1 m in N1_AMPLITUDES and in N2_EPSILONS


def load_done(seg):
    """Windows whose every applicable kind has a ledger line and a shard with that digest."""
    done = {}
    for kind in KINDS:
        ledger = seg / kind / "LEDGER.jsonl"
        rows = [json.loads(x) for x in ledger.read_text().splitlines()] if ledger.is_file() else []
        for r in rows:
            if b.sha256_file(str(seg / kind / r["file"])) != r["sha256"]:
                raise b.Refused("existing %s shard differs from its ledger line: %s" % (kind, r["file"]))
            done.setdefault(r["window_id"], set()).add(kind)
    return done


def main():
    runtime, seg, lo, hi, stop_file = Path(sys.argv[1]), Path(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), Path(sys.argv[5])
    mode = sys.argv[6] if len(sys.argv) > 6 else "real"
    if mode not in ("real", "synthetic") or (mode == "synthetic" and hi - lo > 8):
        raise b.Refused("mode is real, or synthetic on at most 8 windows (mechanics smoke on CPU)")
    t0 = time.monotonic()
    inputs = runtime / "full_inputs"
    if json.loads((runtime / "FULL_INPUTS_VERIFIED_133.json").read_text())["verdict"] != "pass":
        raise b.Refused("133 full inputs were not verified")
    if [b.sha256_file(str(inputs / "INPUT.json")), b.sha256_file(str(inputs / "SELECTION.json"))] != [z.INPUT_SHA, z.SELECTION_SHA]:
        raise b.Refused("input manifest or selection digest differs")
    items = json.loads((inputs / "INPUT.json").read_text())["windows"]
    if not 0 <= lo < hi <= len(items):
        raise b.Refused("window range outside the manifest")
    resumed = seg.is_dir()
    if not resumed:
        seg.mkdir(parents=False)
        for kind in KINDS:
            (seg / kind / "w").mkdir(parents=True)
    done = load_done(seg)
    adapter, ident, entry_code = (z.build_real if mode == "real" else z.build_synthetic)(runtime)
    m0, a0, _, _ = b.load_window(inputs, items[0])
    s4b = b.s4b_check(adapter, m0, a0)
    if mode == "real" and s4b["verdict"] != "pass":
        raise b.Refused("existing S4b equivalence check did not pass")
    checks = {}
    first = items[lo:hi]
    for kind, idx in (("n1", N1_AMP_IDX), ("n1b", N1_AMP_IDX), ("n2", N2_AMP_IDX)):
        cand = [i for i in first if i["meta"]["cand_ids"]] if kind != "n2" else first
        if cand:
            m, a, _, _ = b.load_window(inputs, cand[0])
            checks[kind] = b.construction_check(kind, m, a, idx)
    if not all(c["pass"] for c in checks.values()):
        raise b.Refused("construction check failed: %r" % checks)
    code = {p.name: b.sha256_file(str(p)) for p in (Path(__file__), Path(z.__file__), Path(b.__file__), b.WORK / "entry.py",
                                                     b.WORK / "editor.py", b.WORK / "mtr_adapter.py")}
    start = {"range": [lo, hi], "resumed": resumed, "windows_already_done": sum(1 for i in first if i["meta"]["window_id"] in done
                                                                                 and _complete(i, done)),
             "identity": ident, "training_entry": entry_code, "code": code, "s4b": s4b["verdict"], "construction_checks": checks,
             "amplitudes_m": {"n1": b.N1_AMPLITUDES[N1_AMP_IDX], "n1b": b.N1_AMPLITUDES[N1_AMP_IDX], "n2": b.N2_EPSILONS[N2_AMP_IDX]},
             "started_utc": b.utc(), "pid": os.getpid(), "init_s": time.monotonic() - t0}
    b.atomic_write_json(str(seg / ("START_%s.json" % time.strftime("%Y%m%dT%H%M%S"))), start)
    print("NOISE_START", json.dumps({k: start[k] for k in ("range", "resumed", "windows_already_done", "s4b", "init_s")}), flush=True)
    budget = b.Budget(1e12, 1e12)
    stats = {"windows": 0, "rows": {k: 0 for k in KINDS}, "bytes": 0, "forward_s": 0.0, "write_s": 0.0}
    reason, t_loop = "range done", time.monotonic()
    for k, item in enumerate(first, start=lo):
        if stop_file.exists():
            reason = "stop file present"
            break
        if _complete(item, done):
            continue
        meta, arrays, digest, _ = b.load_window(inputs, item)
        lines = {}
        for kind in KINDS:
            if kind != "n2" and not meta["cand_ids"]:
                continue
            rec = {"edit_s": 0.0, "forward_s": 0.0}
            if kind == "n2":
                out, side = b.noise_n2_window(adapter, meta, arrays, N2_AMP_IDX, budget, rec)
            else:
                out, side = b.noise_try_window(adapter, kind, meta, arrays, N1_AMP_IDX, budget, rec)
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
        done[meta["window_id"]] = set(lines)
        stats["windows"] += 1
        if stats["windows"] == 1 or stats["windows"] % 100 == 0:
            el = time.monotonic() - t_loop
            print("NOISE_PROGRESS", json.dumps({"ordinal": k, "windows": stats["windows"], "rows": stats["rows"],
                                                "rows_per_s": sum(stats["rows"].values()) / el if el else None,
                                                "bytes": stats["bytes"], "utc": b.utc()}), flush=True)
    el = time.monotonic() - t_loop
    complete = sum(1 for i in first if _complete(i, done))
    summary = {"range": [lo, hi], "stop_reason": reason, "windows_this_process": stats["windows"],
               "windows_complete_in_range": complete, "range_complete": complete == len(first), "rows": stats["rows"],
               "bytes": stats["bytes"], "loop_seconds": el, "forward_s": stats["forward_s"], "write_s": stats["write_s"],
               "rows_per_s": sum(stats["rows"].values()) / el if el else None, "ended_utc": b.utc()}
    b.atomic_write_json(str(seg / ("END_%s.json" % time.strftime("%Y%m%dT%H%M%S"))), summary)
    print("NOISE_END", json.dumps(summary, sort_keys=True), flush=True)


def _complete(item, done):
    need = set(KINDS) if item["meta"]["cand_ids"] else {"n2"}
    return need <= done.get(item["meta"]["window_id"], set())


if __name__ == "__main__":
    try:
        main()
    except b.Refused as exc:
        print("NOISE_REFUSED", str(exc), flush=True)
        sys.exit(3)
