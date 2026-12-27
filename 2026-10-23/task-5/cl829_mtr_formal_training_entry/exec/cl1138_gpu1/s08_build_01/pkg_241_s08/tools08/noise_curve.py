"""CL1017-28: larger-amplitude curves of the matched-search control, N1 and N1b at 0.3, 1.0 and 3.0 m, seeds 06, 07, 08.

Usage (from the runtime directory; PYTHONPATH and process env as the driver sets them):
  runtime/bin/python -Bu tools/noise_curve.py RUNTIME SEG_DIR SEED AMP_IDX AMP_M LO HI STOP_FILE [synthetic]
One process = one seed, one amplitude, one window segment (manifest ordinals LO <= k < HI). N2 has no larger amplitude in
the registration and is not computed. Derived from noise_s07_133.py: same model build and S4(b) check, windows, batches of
128, shard format, ledger lines, resume by re-hash, stop file at a window boundary. Differences:
  amplitude  AMP_IDX and AMP_M come from the plan table and must both be the registered pair (cl275 registration v1.0
             line 42: 0.1, 0.3, 1.0, 3.0 m, index in that order from 0); the entry's own amplitudes, seed word and
             experiment numbers must be the registered ones too. Anything else is refused before a folder or model is made.
  arithmetic registration addendum 01 section 3: angle and displacement in float64, source promoted to float64, sum, one
             cast to the source type. The 12-09 entry casts the displacement to float32 first; not used here.
  check      per window and kind the first 8 tries of the first batch, as fed to the model, are recomputed from the
             registration text (stream, try order, one added vector per object) and must agree bit for bit.
No labels, no scoring. Prints NOISE_* lines; exit 0 when the range is done or stopped at a window boundary, 3 refused.
"""
import importlib
import io
import json
import os
import sys
import time
from pathlib import Path

ZERO_MODULE = {"06": "zero_n2_s06", "07": "zero_n2_s07_133", "08": "zero_n2_s08"}
AMP_TEXT = ("0.1", "0.3", "1.0", "3.0")
KINDS = ("n1", "n1b")
EXPERIMENT = {"n1": 1, "n2": 2, "n1b": 3}
FED = {}   # meta, arrays, amp_idx of the window being forwarded; empty outside noise_try_window
COUNT = {"tries_rechecked": 0}

if len(sys.argv) > 3 and sys.argv[3] not in ZERO_MODULE:
    print("NOISE_REFUSED unknown seed", sys.argv[3], flush=True)
    sys.exit(3)
z = importlib.import_module(ZERO_MODULE[sys.argv[3] if len(sys.argv) > 3 else os.environ["CURVE_SEED"]])
b = z.b
np = b.np


def check_amplitude(idx, text):
    if tuple(b.N1_AMPLITUDES) != tuple(float(t) for t in AMP_TEXT) or b.NOISE_SEED != 20261117 or b.NOISE_EXP != EXPERIMENT:
        raise b.Refused("the entry's amplitudes, seed word or experiment numbers are not the registered ones")
    if idx not in (1, 2, 3) or text != AMP_TEXT[idx]:
        raise b.Refused("amplitude %r with index %r is not a registered curve amplitude" % (text, idx))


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


def recompute(kind, meta, arrays, amp_idx, x, tries):
    """Separate computation from the registration text for the first `tries` tries; True when x agrees bit for bit."""
    amp, L = float(AMP_TEXT[amp_idx]), len(meta["cand_ids"])
    g = np.random.Generator(np.random.PCG64(np.random.SeedSequence([20261117, 1 if kind == "n1" else 3, amp_idx, meta["noise_window_index"]])))
    valid = arrays["s0_obj_trajs_mask"]
    for q in range(tries):
        want = {f: arrays["s0_" + f].copy() for f in b.AGENT_FIELDS}
        for s in ([1 + q // L] if kind == "n1" else range(1, 32)):
            t = 2 * np.pi * g.random()
            for axis, step in ((0, amp * np.cos(t)), (1, amp * np.sin(t))):
                for f in ("obj_trajs", "obj_trajs_pos"):
                    for frame in np.flatnonzero(valid[s]):
                        want[f][s, frame, axis] = np.float64(want[f][s, frame, axis]) + step
                want["obj_trajs_last_pos"][s, axis] = np.float64(want["obj_trajs_last_pos"][s, axis]) + step
        if not all(b.bitwise_equal(want[f], x[f][q]) for f in b.AGENT_FIELDS):
            return False
    return True


def fed_batch(kind, s0, table, lo, hi, amp):
    x, touch, vec = registered_batch(kind, s0, table, lo, hi, amp)
    if FED and lo == 0:
        n = min(hi, FED.get("tries", 8))
        if amp != float(AMP_TEXT[FED["amp_idx"]]) or not recompute(kind, FED["meta"], FED["arrays"], FED["amp_idx"], x, n):
            raise b.Refused("%s input of window %s is not the registered displacement" % (kind, FED["meta"]["window_id"]))
        COUNT["tries_rechecked"] += n
    return x, touch, vec


b.build_noise_batch = fed_batch


def load_done(seg):
    """Windows whose every kind has a ledger line and a shard with that digest."""
    done = {}
    for kind in KINDS:
        ledger = seg / kind / "LEDGER.jsonl"
        rows = [json.loads(x) for x in ledger.read_text().splitlines()] if ledger.is_file() else []
        for r in rows:
            if b.sha256_file(str(seg / kind / r["file"])) != r["sha256"]:
                raise b.Refused("existing %s shard differs from its ledger line: %s" % (kind, r["file"]))
            done.setdefault(r["window_id"], set()).add(kind)
    return done


def _complete(item, done):
    return not item["meta"]["cand_ids"] or set(KINDS) <= done.get(item["meta"]["window_id"], set())


def main():
    runtime, seg, seed, amp_idx, amp_text = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3], int(sys.argv[4]), sys.argv[5]
    lo, hi, stop_file = int(sys.argv[6]), int(sys.argv[7]), Path(sys.argv[8])
    mode = sys.argv[9] if len(sys.argv) > 9 else "real"
    check_amplitude(amp_idx, amp_text)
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
    this = {"seed": b.SEED, "amp_idx": amp_idx, "amplitude_m": float(amp_text), "range": [lo, hi], "mode": mode}
    resumed = seg.is_dir()
    if resumed:
        for p in seg.glob("START_*.json"):
            old = json.loads(p.read_text())
            if {k: old[k] for k in this} != this:
                raise b.Refused("%s in this folder belongs to another seed, amplitude, range or mode" % p.name)
    else:
        seg.mkdir(parents=False)
        for kind in KINDS:
            (seg / kind / "w").mkdir(parents=True)
    done = load_done(seg)
    adapter, ident, entry_code = (z.build_real if mode == "real" else z.build_synthetic)(runtime)
    m0, a0, _, _ = b.load_window(inputs, items[0])
    s4b = b.s4b_check(adapter, m0, a0)
    if mode == "real" and s4b["verdict"] != "pass":
        raise b.Refused("existing S4b equivalence check did not pass")
    first = items[lo:hi]
    replaceable = [i for i in first if i["meta"]["cand_ids"]]
    checks = {}
    if replaceable:
        m, a, _, _ = b.load_window(inputs, replaceable[0])
        checks = {kind: b.construction_check(kind, m, a, amp_idx) for kind in KINDS}
    if not all(c["pass"] for c in checks.values()):
        raise b.Refused("construction check failed: %r" % checks)
    code = {p.name: b.sha256_file(str(p)) for p in (Path(__file__), Path(z.__file__), Path(b.__file__), b.WORK / "entry.py",
                                                     b.WORK / "editor.py", b.WORK / "mtr_adapter.py")}
    start = dict(this, resumed=resumed, windows_replaceable=len(replaceable),
                 windows_already_done=sum(1 for i in replaceable if _complete(i, done)), identity=ident, training_entry=entry_code,
                 code=code, s4b=s4b["verdict"], construction_checks=checks, started_utc=b.utc(), pid=os.getpid(),
                 displacement="float64 sum, one cast (noise registration addendum 01 section 3)", init_s=time.monotonic() - t0)
    b.atomic_write_json(str(seg / ("START_%s.json" % time.strftime("%Y%m%dT%H%M%S"))), start)
    print("NOISE_START", json.dumps({k: start[k] for k in ("seed", "amp_idx", "amplitude_m", "range", "resumed", "windows_replaceable",
                                                            "windows_already_done", "s4b", "init_s")}), flush=True)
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
            rec = {"edit_s": 0.0, "forward_s": 0.0}
            FED.update(meta=meta, arrays=arrays, amp_idx=amp_idx)
            out, side = b.noise_try_window(adapter, kind, meta, arrays, amp_idx, budget, rec)
            FED.clear()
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
    complete = sum(1 for i in replaceable if _complete(i, done))
    summary = dict(this, stop_reason=reason, windows_this_process=stats["windows"], windows_replaceable=len(replaceable),
                   windows_complete=complete, range_complete=complete == len(replaceable), rows=stats["rows"], bytes=stats["bytes"],
                   tries_rechecked=COUNT["tries_rechecked"], loop_seconds=el, forward_s=stats["forward_s"], write_s=stats["write_s"],
                   rows_per_s=sum(stats["rows"].values()) / el if el else None, ended_utc=b.utc())
    b.atomic_write_json(str(seg / ("END_%s.json" % time.strftime("%Y%m%dT%H%M%S"))), summary)
    print("NOISE_END", json.dumps(summary, sort_keys=True), flush=True)


if __name__ == "__main__":
    try:
        main()
    except b.Refused as exc:
        print("NOISE_REFUSED", str(exc), flush=True)
        sys.exit(3)
