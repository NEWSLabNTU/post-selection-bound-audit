set -eu
# CL1017-14 on 139: build the own noise directory N beside the seed-07 runtime R (read-only reuse through symlinks:
# runtime, shared, full_inputs, config, epoch-40 replica and its tensor receipt; the 32 reference formal shards are
# copied, R is never written), put the tools in N/tools (digests checked), write the segment plan on the NAS if absent
# (digest checked), then start one detached CPU job (nice 10, ionice idle): verify the full inputs again into
# N/FULL_INPUTS_VERIFIED_133.json, then the mechanics smoke of driver r4 with two drivers (host 139 ascending, a stand-in
# host x133 descending) sharing one 4-segment smoke plan on the NAS. No card, no labels; R and the certificate untouched.
umask 077
R=/var/tmp/thsxw_mtr_womd07_139_20261210
N=/var/tmp/thsxw_mtr_womd07_139_noise_20261212
NASR=/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s07_noise_0p1m_20261212
NASS=/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s07_noise_smoke_20261212
date -Iseconds
test ! -e "$N"
test -d "$R/production/formal/w"
mkdir "$N"; cd "$N"; mkdir tools noise ref_formal ref_formal/w
for x in runtime shared full_inputs config_s07_a0008.json epoch=040-bc707b8aed7014791.ckpt.replica epoch=040-bc707b8aed7014791.ckpt.replica.tensor_digests.json; do
  test -e "$R/$x"; ln -s "$R/$x" "$x"; done
cat > tools/zero_n2_s07_133.py <<'PAYLOADEOF'
"""CL1017-07 step 1: zero-amplitude N2 for seed 07 on 133, compared bit for bit with the seed-07 formal ledger (139).

Usage (from the runtime directory, PYTHONPATH and process env as run_s07.sh):
  runtime/bin/python -Bu tools/zero_n2_s07_133.py MODE RUNTIME PICKS_JSON OUT_DIR [LIMIT]
  MODE real       GPU, the seed-07 epoch-40 model built exactly as womd_production_s07_139_20261210.py builds it; all picks.
  MODE synthetic  CPU, the C05 SyntheticMTR stand-in (mechanics only; every window is expected to differ); LIMIT
                  takes the first LIMIT picks.

What runs per picked window (registration cl275 section 1 item 7(ii); WOMD addendum 04 line 280):
  the 12-09 entry's noise_n2_window (n2_perturb + ledger_window, formal batches of 128) with the N2 amplitude set to 0,
  then every output key it saves is compared with the formal shard of the same window, row by row and bit for bit,
  keyed by (a_type, o_slot, i_index); action count and batch order are compared too; the perturbed inputs at amplitude
  0 must equal the stored inputs bit for bit.
Negative controls: (a) comparator: one bit flipped in one row of one reference array must be found as exactly one
differing row; (b) live: the registered amplitude 0.01 m (N2 index 0) on one picked window with candidates must differ.
No labels, no scoring; writes only OUT_DIR (must not exist). Prints ZERO_N2_* lines; exit 0 when the run completed
(the verdict is in the output), 3 on a refusal.
"""
import io
import json
import os
import sys
import time
from pathlib import Path

import womd_throughput_gpu0 as b

np = b.np
b.SEED = 20261007
b.RUN_IDENTITY = "cl829-mtr-womd-s20261007-a0008"
b.REGISTERED_IDENTITY = "cl829-mtr-womd-s20261007"
RUN_SHA = "d9edd545fd9221aefc9dddcf1c26357ffecdb98706e9e92a9f910c15d998a56a"
CKPT_SHA = "3886714c215205d82df8a4b611b4bb0212388291361c0106c95ad605ecb0513f"
CKPT_NAME = "epoch=040-bc707b8aed7014791.ckpt.replica"
INPUT_SHA = "a49f206229739486bee1567cd0300d64d11fe94b0aac3d77d8259a358b1b4390"
SELECTION_SHA = "630de8a26781af773940f4c108bb6bab512b44056e968cdc1b889b0d5084b34e"
KEYS = ("traj", "probs", "kept_ids", "top1", "a_type", "o_slot", "i_index")
ACTION_KEYS = ("a_type", "o_slot", "i_index")
REGISTERED_EPS = tuple(b.N2_EPSILONS)


def build_real(runtime):
    cfg = runtime / "config_s07_a0008.json"
    _, values, _ = b.load_run_config(str(cfg), RUN_SHA)
    expected = {k: v for k, v in values["required_process_env"].items() if k != "CUDA_VISIBLE_DEVICES"}
    if {k: os.environ.get(k) for k in expected} != expected:
        raise b.Refused("process environment differs from the training required_process_env")
    shared = runtime / "shared"
    old = Path(values["unitraj_root"])
    values["unitraj_root"] = str(shared / "src")
    for name in ("upstream_config_yaml", "method_yaml"):
        x = values[name]
        x["path"] = str(shared / "src" / Path(x["path"]).relative_to(old))
    values["mtr"]["anchors"]["path"] = str(shared / "intention_A.pkl")
    if b.sha256_file(values["mtr"]["anchors"]["path"]) != values["mtr"]["anchors"]["sha256"]:
        raise b.Refused("anchor digest differs")
    if (b.torch.__version__, b.torch.version.cuda) != ("2.11.0+cu128", "12.8"):
        raise b.Refused("Torch or CUDA differs")
    mods, entry_code = b.import_entry_package(str(shared / "entry_evo"), values)
    path = runtime / CKPT_NAME
    receipt_path = path.with_name(path.name + ".tensor_digests.json")
    receipt = json.loads(receipt_path.read_bytes())
    if b.sha256_file(str(path)) != CKPT_SHA or receipt["identity"] != b.REGISTERED_IDENTITY:
        raise b.Refused("checkpoint digest or seed identity differs")
    model, nms, info = b.build_route_model(mods, values, str(path), receipt)
    b.torch.cuda.set_device("cuda:0")
    ident = {"seed": b.SEED, "mode": "real", "device": "cuda:0", "torch": b.torch.__version__,
             "matmul_precision": b.torch.get_float32_matmul_precision(), "prediction_entry": "trial_eval.mtr_predictions",
             "entry_sha256": b.sha256_file(str(b.CODE / "cl722_mtr_trial_dispatch/trial_eval.py")),
             "checkpoint_sha256": CKPT_SHA, "checkpoint": str(path), "epoch": 40, "run_identity": b.RUN_IDENTITY,
             "mtr_source_sha256": info["mtr_source_sha256"], "nms_source_sha256": info["nms_source_sha256"],
             "anchors_sha256": values["mtr"]["anchors"]["sha256"], "run_config_sha256": RUN_SHA,
             "gpu": b.torch.cuda.get_device_name(0)}
    return b.mtr_adapter.Adapter(model, nms, b.mtr_predictions, ident, "cuda:0"), ident, entry_code


def build_synthetic(runtime):
    if b.torch.cuda.is_available():
        raise b.Refused("synthetic mode must run with no visible GPU")
    _, values, _ = b.load_run_config(str(runtime / "config_s07_a0008.json"), RUN_SHA)
    old = Path(values["unitraj_root"])
    values["unitraj_root"] = str(runtime / "shared" / "src")
    model, nms, info = b.synthetic_model(values)
    ident = {"seed": b.SEED, "mode": "synthetic", "device": "cpu", "checkpoint_sha256": None,
             "nms_source_sha256": info["nms_source_sha256"], "unitraj_root_was": str(old)}
    return b.mtr_adapter.Adapter(model, nms, b.mtr_predictions, ident, "cpu"), ident, None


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


def load_ref(runtime, pick):
    raw = (runtime / "ref_formal" / pick["file"]).read_bytes()
    if b.sha_bytes(raw) != pick["sha256"]:
        raise b.Refused("reference shard digest differs: %s" % pick["file"])
    with np.load(io.BytesIO(raw), allow_pickle=False) as z:
        ref = {k: z[k] for k in z.files}
    side = json.loads(bytes(ref.pop("side_json")).decode("utf-8"))
    return ref, side


def run_n2(adapter, meta, arrays, eps_pair, amp_idx):
    rec = {"edit_s": 0.0, "forward_s": 0.0}
    b.N2_EPSILONS = eps_pair
    try:
        out, small = b.noise_n2_window(adapter, meta, arrays, amp_idx, b.Budget(1e12, 1e12), rec)
    finally:
        b.N2_EPSILONS = REGISTERED_EPS
    return out, small, rec


def main():
    mode, runtime, picks_path, out_dir = sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3]), Path(sys.argv[4])
    limit = int(sys.argv[5]) if len(sys.argv) > 5 else None
    if mode not in ("real", "synthetic") or (mode == "real" and limit is not None):
        raise b.Refused("mode must be real (all picks) or synthetic (optional limit)")
    out_dir.mkdir(parents=False, exist_ok=False)
    t0 = time.monotonic()
    picks = json.loads(picks_path.read_text())["windows"][:limit]
    inputs = runtime / "full_inputs"
    if json.loads((runtime / "FULL_INPUTS_VERIFIED_133.json").read_text())["verdict"] != "pass":
        raise b.Refused("133 full inputs were not verified")
    if [b.sha256_file(str(inputs / "INPUT.json")), b.sha256_file(str(inputs / "SELECTION.json"))] != [INPUT_SHA, SELECTION_SHA]:
        raise b.Refused("input manifest or selection digest differs")
    manifest = json.loads((inputs / "INPUT.json").read_text())
    selection = {w["window_id"]: w for w in json.loads((inputs / "SELECTION.json").read_text())["windows"]}
    items = manifest["windows"]
    adapter, ident, entry_code = (build_real if mode == "real" else build_synthetic)(runtime)
    m0, a0, _, _ = b.load_window(inputs, items[0])
    s4b = b.s4b_check(adapter, m0, a0)
    if mode == "real" and s4b["verdict"] != "pass":
        raise b.Refused("existing S4b equivalence check did not pass")
    code = {p.name: b.sha256_file(str(p)) for p in (Path(__file__), Path(b.__file__), b.WORK / "entry.py",
                                                     b.WORK / "editor.py", b.WORK / "mtr_adapter.py")}
    print("ZERO_N2_START", json.dumps({"mode": mode, "windows": len(picks), "code": code, "s4b": s4b["verdict"],
                                       "init_s": time.monotonic() - t0}, sort_keys=True), flush=True)
    rows, total, live_pick = [], 0, None
    for pick in picks:
        item = items[pick["ordinal"]]
        if item["meta"]["window_id"] != pick["window_id"]:
            raise b.Refused("pick ordinal does not name the same window in INPUT.json")
        meta, arrays, digest, _ = b.load_window(inputs, item)
        zero_arrays, _ = b.n2_perturb(meta, arrays, 1, 0.0)
        inputs_bitwise = all(b.bitwise_equal(zero_arrays[k], arrays[k]) for k in arrays)
        t = time.monotonic()
        out, small, rec = run_n2(adapter, meta, arrays, (0.0, 0.0), 1)
        seconds = time.monotonic() - t
        ref, side = load_ref(runtime, pick)
        res = compare(out, ref)
        formal_batches = selection[pick["window_id"]]["formal_batches"]
        res.update(ordinal=pick["ordinal"], window_id=pick["window_id"], n_actions=pick["n_actions"],
                   zero_inputs_bitwise=inputs_bitwise, batches_equal_formal=small["batches"] == formal_batches == side["batches"],
                   n2_epsilon_used=small["epsilon_m"], seconds=seconds, forward_s=rec["forward_s"], input_sha256=digest)
        res["pass"] = bool(res["all_equal"] and inputs_bitwise and res["batches_equal_formal"] and small["epsilon_m"] == 0.0)
        rows.append(res)
        total += res["n_rows_out"]
        if live_pick is None and item["meta"]["cand_ids"]:
            live_pick = (pick, item, ref)
        print("ZERO_N2_WINDOW", json.dumps({k: res[k] for k in ("ordinal", "n_actions", "pass", "rows_differing",
                                                                    "argmax_probs_flips", "seconds") if k in res},
                                           sort_keys=True), flush=True)
    # negative control (a): comparator finds one flipped bit
    if live_pick is None:
        raise b.Refused("no picked window has outside candidates; the live control needs one")
    pick, item, ref = live_pick
    flipped = {k: v.copy() for k, v in ref.items()}
    row = len(flipped["traj"]) // 2
    flat = flipped["traj"][row].reshape(-1).view(np.uint32)
    flat[0] ^= 1
    ctrl_a = compare(flipped, ref)
    ctrl_a_ok = (not ctrl_a["all_equal"]) and ctrl_a["rows_differing"]["traj"] == 1 and \
        all(ctrl_a["rows_differing"][k] == 0 for k in KEYS if k != "traj")
    # negative control (b): the registered 0.01 m amplitude must change the ledger of a window with candidates
    meta, arrays, _, _ = b.load_window(inputs, item)
    out, small, _ = run_n2(adapter, meta, arrays, REGISTERED_EPS, 0)
    ctrl_b = compare(out, ref)
    ctrl_b_ok = (not ctrl_b["all_equal"]) and ctrl_b["action_keys_equal"] and small["epsilon_m"] == REGISTERED_EPS[0]
    controls = {"comparator_one_bit": {"window": pick["window_id"], "row": row, "rows_differing": ctrl_a["rows_differing"],
                                       "must_fail_and_did": ctrl_a_ok},
                "live_eps_0_01": {"window": pick["window_id"], "epsilon_m": small["epsilon_m"],
                                  "rows_differing": ctrl_b["rows_differing"], "max_abs_diff": ctrl_b["max_abs_diff"],
                                  "argmax_probs_flips": ctrl_b.get("argmax_probs_flips"), "must_fail_and_did": ctrl_b_ok}}
    passed = sum(r["pass"] for r in rows)
    first_bad = [r for r in rows if not r["pass"]]
    summary = {"mode": mode, "windows": len(rows), "windows_pass": passed, "actions": total,
               "all_windows_bitwise_equal": passed == len(rows), "controls_failed_as_required": bool(ctrl_a_ok and ctrl_b_ok),
               "rows_differing_total": {k: sum(r["rows_differing"][k] for r in rows if isinstance(r["rows_differing"][k], int))
                                        for k in KEYS},
               "max_abs_diff_overall": {k: max([r["max_abs_diff"].get(k, 0.0) for r in rows] or [0.0]) for k in ("traj", "probs", "top1")
                                        if any(k in r["max_abs_diff"] for r in rows)},
               "argmax_probs_flips_total": sum(r.get("argmax_probs_flips", 0) for r in rows),
               "first_failing_ordinal": first_bad[0]["ordinal"] if first_bad else None,
               "seconds": time.monotonic() - t0}
    result = {"summary": summary, "identity": ident, "training_entry": entry_code, "code": code, "s4b": s4b,
              "windows": rows, "controls": controls, "picks_sha256": b.sha256_file(str(picks_path))}
    b.atomic_write_json(str(out_dir / "ZERO_N2_RESULT.json"), result)
    print("ZERO_N2_CONTROLS", json.dumps(controls, sort_keys=True), flush=True)
    print("ZERO_N2_COMPLETE", json.dumps(summary, sort_keys=True), flush=True)


if __name__ == "__main__":
    try:
        main()
    except b.Refused as exc:
        print("ZERO_N2_REFUSED", str(exc), flush=True)
        sys.exit(3)
PAYLOADEOF
cat > tools/noise_s07_133.py <<'PAYLOADEOF'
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
PAYLOADEOF
cat > tools/verify_inputs_133.py <<'PAYLOADEOF'
"""CL1017-07: verify the seed-independent WOMD full inputs extracted on 133 against the bound digests.

Usage: python -B verify_inputs_133.py FULL_INPUTS_DIR OUT_JSON
Checks the same receipt fields and frozen digests as womd_production_s07_139_20261210.load_inputs, then
recomputes every shard SHA-256 against INPUT.json and requires that w/ holds exactly the manifest shards.
Writes OUT_JSON (must not exist). Exit 0 and INPUTS_VERIFIED on success, exit 3 and INPUTS_REFUSED otherwise.
"""
import hashlib
import json
import sys
from pathlib import Path

WINDOWS = 5858
ACTIONS = 3150786
FROZEN = {"INPUT.json": "a49f206229739486bee1567cd0300d64d11fe94b0aac3d77d8259a358b1b4390",
          "SELECTION.json": "630de8a26781af773940f4c108bb6bab512b44056e968cdc1b889b0d5084b34e",
          "BUILD_RECEIPT.json": "6aeb1dc8d69339a3246481814bd9a5b42da130bc94ef4d8eb7f79308b982dced"}


def sha_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 22), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    root, out = Path(sys.argv[1]), Path(sys.argv[2])
    if out.exists():
        raise SystemExit("output exists")
    problems = []
    got = {n: sha_file(root / n) for n in FROZEN}
    problems += ["%s digest %s" % (n, got[n]) for n in FROZEN if got[n] != FROZEN[n]]
    receipt = json.loads((root / "BUILD_RECEIPT.json").read_text())
    fields = (receipt["windows_matched"], receipt["windows_failed"], receipt["prefix_windows"],
              receipt["prefix_actions"], receipt["mtr_actions_formula_all_windows"])
    if fields != (WINDOWS, 0, WINDOWS, ACTIONS, ACTIONS):
        problems.append("receipt counts %r" % (fields,))
    if [receipt["input_manifest_sha256"], receipt["selection_sha256"]] != [FROZEN["INPUT.json"], FROZEN["SELECTION.json"]]:
        problems.append("receipt names other manifest digests")
    manifest = json.loads((root / "INPUT.json").read_text())
    selection = json.loads((root / "SELECTION.json").read_text())
    items = manifest["windows"]
    pairs = [(i["meta"]["window_id"], i["sha256"]) for i in items]
    if len(pairs) != WINDOWS or len({p[0] for p in pairs}) != WINDOWS or pairs != [
            (w["window_id"], w["npz_sha256"]) for w in selection["windows"]]:
        problems.append("ordered windows or shard digests differ between INPUT and SELECTION")
    expected = {i["file"]: i["sha256"] for i in items}
    present = {"w/" + p.name for p in (root / "w").iterdir()}
    if present != set(expected):
        problems.append("w/ holds %d files, manifest names %d; extra %d missing %d" % (
            len(present), len(expected), len(present - set(expected)), len(set(expected) - present)))
    bad, nbytes = [], 0
    for rel, digest in expected.items():
        p = root / rel
        if not p.is_file():
            continue
        nbytes += p.stat().st_size
        if sha_file(p) != digest:
            bad.append(rel)
    if bad:
        problems.append("%d shard digests differ, first %s" % (len(bad), bad[0]))
    result = {"root": str(root), "frozen_digests": got, "windows": len(items), "shards_checked": len(expected),
              "shard_bytes": nbytes, "shard_digest_mismatches": len(bad), "problems": problems,
              "verdict": "pass" if not problems else "refused"}
    out.write_text(json.dumps(result, indent=1, sort_keys=True))
    if problems:
        print("INPUTS_REFUSED", json.dumps(problems), flush=True)
        raise SystemExit(3)
    print("INPUTS_VERIFIED", len(items), len(expected), nbytes, flush=True)


if __name__ == "__main__":
    main()
PAYLOADEOF
cat > tools/space_gate_r2.py <<'PAYLOADEOF'
"""CL1017-10/14: space gate before a new seed-07 noise segment, r2 for 133 and 139 (r1 space_gate_133.py 4d8c2cc3 had
the DenseTNT term built in and the B reserve in NOISE_ROOT/B_RESERVE_BYTES; it ran only in the CPU smoke).

Usage: runtime/bin/python -I -B tools/space_gate_r2.py RUNTIME NOISE_ROOT LO HI
need = sum of the named reserves in NOISE_ROOT/RESERVE.json ({"components": {name: bytes}}, set by the executor per host:
       on 133 the DenseTNT 07 ledger directory and the 08 certificate B part; on 139 the 08 formal ledger, the 08
       certificate A part and the 08 checkpoint)
     + expected bytes of segment [LO, HI) = its actions x bytes per action.
Bytes per action: the largest measured over this run's verified segments (bytes on disk / actions), or, before any
segment is verified, 47,415 B (the 12-09 measured N1 + N1b + N2 bytes per row; N1 and N1b rows <= actions).
Nothing is deleted, so every local copy is already outside the free bytes.
Prints SPACE_GATE {json}; exit 0 when free >= need, 3 when not or when the reserve file is missing or malformed.
"""
import json
import os
import shutil
import sys
from pathlib import Path

PRIOR_BYTES_PER_ACTION = 15683 + 15920 + 15812


def tree_bytes(p):
    return sum(f.stat().st_size for f in Path(p).rglob("*") if f.is_file())


def main():
    runtime, root, lo, hi = Path(sys.argv[1]), Path(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    if not root.is_absolute():
        root = runtime / root
    acts = [w["n_actions"] for w in json.loads((runtime / "full_inputs" / "SELECTION.json").read_text())["windows"]]
    if not 0 <= lo < hi <= len(acts):
        print("SPACE_GATE_REFUSED range outside the manifest", flush=True)
        return 3
    try:
        components = json.loads((root / "RESERVE.json").read_text())["components"]
        assert components and all(isinstance(v, int) and v >= 0 for v in components.values())
        reserve = sum(components.values())
    except Exception as exc:
        print("SPACE_GATE_REFUSED reserve file missing or malformed: %r" % (exc,), flush=True)
        return 3
    measured = []
    for seg in sorted(root.glob("seg_*")):
        v = seg / "SEG_VERIFIED.json"
        if v.is_file():
            r = json.loads(v.read_text())["range"]
            a = sum(acts[r[0]:r[1]])
            measured.append({"segment": seg.name, "bytes": tree_bytes(seg), "actions": a})
    bpa = max((m["bytes"] / m["actions"] for m in measured), default=float(PRIOR_BYTES_PER_ACTION))
    seg_actions = sum(acts[lo:hi])
    seg_bytes = int(seg_actions * bpa + 0.999999)
    need = reserve + seg_bytes
    free = shutil.disk_usage(str(runtime)).free
    out = {"range": [lo, hi], "free": free, "need": need, "reserve_components": components,
           "reserve": reserve, "segment_actions": seg_actions, "bytes_per_action": bpa,
           "bytes_per_action_source": "measured" if measured else "prior_12_09", "segment_expected_bytes": seg_bytes,
           "measured_segments": measured, "pass": free >= need}
    print("SPACE_GATE", json.dumps(out, sort_keys=True), flush=True)
    return 0 if free >= need else 3


if __name__ == "__main__":
    sys.exit(main())
PAYLOADEOF
cat > tools/verify_seg_133.py <<'PAYLOADEOF'
"""CL1017-10 section 2: check one finished seed-07 noise segment against its own receipts before it is copied off 133.

Usage: runtime/bin/python -I -B tools/verify_seg_133.py RUNTIME SEG_DIR
Checks: the latest END_*.json says range_complete; for each kind the LEDGER.jsonl lines cover exactly the expected
windows of the range once each (n2: every window; n1 and n1b: windows with outside candidates), each line's ordinal and
window id agree with INPUT.json, each listed shard exists with that SHA-256, and no shard is unlisted.
Then writes SHA256SUMS.txt (every file of the segment except SHA256SUMS.txt, SEG_VERIFIED.json and
NAS_COPY_VERIFIED.json, relative paths, sorted) and SEG_VERIFIED.json. Refuses when SEG_VERIFIED.json already exists.
Prints SEG_VERIFIED {json}; exit 0 pass, 3 refused or failed.
"""
import hashlib
import json
import os
import sys
import time
from pathlib import Path

KINDS = ("n1", "n1b", "n2")
SKIP = {"SHA256SUMS.txt", "SEG_VERIFIED.json", "NAS_COPY_VERIFIED.json"}


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def atomic(p, text):
    tmp = Path(str(p) + ".tmp")
    with open(tmp, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, p)


def fail(msg):
    print("SEG_VERIFY_FAILED", msg, flush=True)
    return 3


def main():
    runtime, seg = Path(sys.argv[1]), Path(sys.argv[2])
    if (seg / "SEG_VERIFIED.json").exists():
        return fail("SEG_VERIFIED.json already exists")
    ends = sorted(seg.glob("END_*.json"))
    if not ends:
        return fail("no END receipt")
    end = json.loads(ends[-1].read_text())
    if not end.get("range_complete"):
        return fail("latest END receipt is not range_complete: %s" % ends[-1].name)
    lo, hi = end["range"]
    items = json.loads((runtime / "full_inputs" / "INPUT.json").read_text())["windows"]
    first = items[lo:hi]
    want = {"n2": [i["meta"]["window_id"] for i in first]}
    want["n1"] = want["n1b"] = [i["meta"]["window_id"] for i in first if i["meta"]["cand_ids"]]
    per_kind = {}
    for kind in KINDS:
        lines = [json.loads(x) for x in (seg / kind / "LEDGER.jsonl").read_text().splitlines()] \
            if (seg / kind / "LEDGER.jsonl").is_file() else []
        ids = [r["window_id"] for r in lines]
        if len(ids) != len(set(ids)) or set(ids) != set(want[kind]):
            return fail("%s ledger covers %d windows (%d distinct), expected %d" % (kind, len(ids), len(set(ids)), len(want[kind])))
        for r in lines:
            k = r["ordinal"]
            if not lo <= k < hi or items[k]["meta"]["window_id"] != r["window_id"]:
                return fail("%s ordinal %s does not match window %s" % (kind, k, r["window_id"]))
            if sha(seg / kind / r["file"]) != r["sha256"]:
                return fail("%s shard digest differs: %s" % (kind, r["file"]))
        listed = {r["file"] for r in lines}
        present = {"w/" + p.name for p in (seg / kind / "w").iterdir()} if (seg / kind / "w").is_dir() else set()
        if present != listed:
            return fail("%s has %d shards on disk, %d listed" % (kind, len(present), len(listed)))
        per_kind[kind] = {"windows": len(lines), "rows": sum(int(r["n_rows"]) for r in lines)}
    files = sorted(p for p in seg.rglob("*") if p.is_file() and p.name not in SKIP and not p.name.endswith(".tmp"))
    sums = "".join("%s  %s\n" % (sha(p), p.relative_to(seg).as_posix()) for p in files)
    atomic(seg / "SHA256SUMS.txt", sums)
    out = {"segment": seg.name, "range": [lo, hi], "windows": hi - lo, "end_receipt": ends[-1].name, "kinds": per_kind,
           "files": len(files), "bytes": sum(p.stat().st_size for p in files),
           "sha256sums_sha256": hashlib.sha256(sums.encode("utf-8")).hexdigest(),
           "verified_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
    atomic(seg / "SEG_VERIFIED.json", json.dumps(out, sort_keys=True) + "\n")
    print("SEG_VERIFIED", json.dumps(out, sort_keys=True), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
PAYLOADEOF
cat > tools/nas_copy_r2.sh <<'PAYLOADEOF'
set -u
# CL1017-10/14: copy one finished seed-07 noise segment to the long-term store (NAS) and read it back. r2 for 133 and 139
# (r1 nas_copy_133.sh edd6d2e1 had the 133 runtime directory built in; it ran only in the CPU smokes).
# Usage: bash tools/nas_copy_r2.sh RUNTIME_DIR SEG_DIR NAS_PARENT
# Verifies the segment first (tools/verify_seg_133.py, unless SEG_VERIFIED.json exists), copies it to
# NAS_PARENT/<name>.copying, checks every file there against SHA256SUMS.txt and the file count, renames to
# NAS_PARENT/<name>, then writes SEG_DIR/NAS_COPY_VERIFIED.json. Deletes nothing (no deletion permission): the local copy
# stays and the space gate counts it. Refuses when the destination or a .copying directory already exists.
# Limitation: the read-back goes through this host's file cache, so it may not reread the NAS disk itself.
D="${1:?runtime dir}"; S="${2:?segment dir}"; P="${3:?nas parent}"; n=$(basename "$S")
cd "$D" || exit 3
umask 077
echo "NAS_COPY_START $n $(date -Iseconds)"
[ -e "$S/NAS_COPY_VERIFIED.json" ] && { echo "NAS_COPY_ALREADY $n"; exit 0; }
if [ ! -e "$S/SEG_VERIFIED.json" ]; then
  runtime/bin/python -I -B tools/verify_seg_133.py "$D" "$S" || { echo "NAS_COPY_REFUSED $n segment did not verify"; exit 3; }
fi
mkdir -p "$P" || { echo "NAS_COPY_FAILED mkdir"; exit 5; }
[ -e "$P/$n" ] && { echo "NAS_COPY_REFUSED $n destination exists"; exit 3; }
[ -e "$P/$n.copying" ] && { echo "NAS_COPY_REFUSED $n an earlier .copying exists"; exit 3; }
cp -r "$S" "$P/$n.copying" || { echo "NAS_COPY_FAILED cp $(date -Iseconds)"; exit 5; }
echo "NAS_COPY_COPIED $n $(date -Iseconds)"
( cd "$P/$n.copying" && sha256sum -c --quiet --strict SHA256SUMS.txt ) || { echo "NAS_COPY_FAILED readback $(date -Iseconds)"; exit 5; }
nl=$(wc -l < "$S/SHA256SUMS.txt")
nf=$(cd "$P/$n.copying" && find . -type f ! -name SHA256SUMS.txt ! -name SEG_VERIFIED.json ! -name NAS_COPY_VERIFIED.json | wc -l)
[ "$nl" -eq "$nf" ] || { echo "NAS_COPY_FAILED count listed $nl copied $nf"; exit 5; }
mv "$P/$n.copying" "$P/$n" || { echo "NAS_COPY_FAILED rename"; exit 5; }
by=$(du -sb "$P/$n" | cut -f1)
ss=$(sha256sum "$S/SHA256SUMS.txt" | cut -d' ' -f1)
printf '{"segment": "%s", "nas_path": "%s", "files": %d, "nas_bytes": %d, "sha256sums_sha256": "%s", "verified": "%s"}\n' \
  "$n" "$P/$n" "$nl" "$by" "$ss" "$(date -Iseconds)" > "$S/NAS_COPY_VERIFIED.json.tmp" && mv "$S/NAS_COPY_VERIFIED.json.tmp" "$S/NAS_COPY_VERIFIED.json"
echo "NAS_COPY_DONE $n files $nl nas_bytes $by sums $ss $(date -Iseconds)"
PAYLOADEOF
cat > tools/noise_driver_r4.sh <<'PAYLOADEOF'
set -u
# CL1017-14 seed-07 0.1 m noise driver r4, one script for 133 and 139 (r3 noise_driver_133_r3.sh 5101a8b3 ran only in
# the CPU smoke). The two hosts take segments from one plan on the NAS, NAS_ROOT/PLAN.txt (lines "name lo hi", digest
# PLAN_SHA), 139 from the front (asc), 133 from the back (desc). A segment is taken by creating NAS_ROOT/claims/<name>
# (mkdir, atomic; holder.txt inside names the host); a segment held by another host is skipped; one held by this host and
# not yet verified here is resumed. Before taking a segment: no ROOT/HOLD_NEW_SEGMENTS, no ROOT/STOP_NOW, with
# DENSE_CHECK=1 no DenseTNT ledger process seen (supplement CL1017-13; ROOT/DENSE08_SEEN), card free >= 12288 MiB (as
# run_s07.sh), and the space gate tools/space_gate_r2.py (ROOT/RESERVE.json plus this segment's expected bytes). A failed
# check ends the driver before the segment. STOP_NOW also stops a running segment at its next window boundary (reply
# CL1017-15). After a segment process exits 0: ROOT/<name>/SEGMENT_HOST_<time>.json, then a detached tools/nas_copy_r2.sh
# to NAS_ROOT/segments (verify, copy, read back; nothing deleted). A nonzero exit ends the driver (no automatic rerun).
# Environment: NOISE_D, NOISE_HOST, NOISE_ORDER, NAS_ROOT, PLAN_SHA, DENSE_CHECK (0|1), NOISE_ROOT (default noise),
# NOISE_MODE (real; synthetic = CPU stand-in for the mechanics smoke, no card gate).
D=${NOISE_D:?}; HOST=${NOISE_HOST:?}; ORDER=${NOISE_ORDER:-asc}; NASR=${NAS_ROOT:?}; PS=${PLAN_SHA:?}
DC=${DENSE_CHECK:-0}; R=${NOISE_ROOT:-noise}; MODE=${NOISE_MODE:-real}
cd "$D" || exit 3
umask 077
export PYTHONPATH="$D/shared/code/derived:$D/shared/repos/MetaDrive:$D/shared/repos/ScenarioNet:$D/tools"
export CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=20261007 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
G="$(nvidia-smi -i 0 --query-gpu=uuid --format=csv,noheader)"
apps() { nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader | while IFS=, read -r p m; do
  u=$(ps -o user= -p "${p// /}" 2>/dev/null | tr -d ' '); [ "$u" = thsxw ] && o=own || o=other; echo "$1 $p,$m,$o"; done; }
mkdir -p "$R"
[ "$(sha256sum < "$NASR/PLAN.txt" | cut -d' ' -f1)" = "$PS" ] || { echo "NOISE_DRIVER_REFUSED plan digest differs"; exit 3; }
mkdir -p "$NASR/claims" "$NASR/segments"
if [ "$ORDER" = desc ]; then plan=$(tac "$NASR/PLAN.txt"); else plan=$(cat "$NASR/PLAN.txt"); fi
echo "NOISE_DRIVER_START host $HOST mode $MODE order $ORDER root $R nas $NASR plan $PS gpu $G $(date -Iseconds)"
while read -r -u 3 name lo hi; do
  [ -n "$name" ] || continue
  [ -e "$R/$name/SEG_VERIFIED.json" ] && continue
  [ -e "$R/HOLD_NEW_SEGMENTS" ] && { echo "NOISE_DRIVER_HOLD next $name $(date -Iseconds)"; break; }
  [ -e "$R/STOP_NOW" ] && { echo "NOISE_DRIVER_STOP_FILE next $name $(date -Iseconds)"; break; }
  if [ "$DC" = 1 ]; then
    dp=$(pgrep -u thsxw -f "${DENSE_PATTERN:-[r]un_ledger_133|[p]redict_ledger_133}" | tr '\n' ' ')
    [ -n "$dp" ] && [ ! -e "$R/DENSE08_SEEN" ] && echo "first seen $(date -Iseconds) pids $dp" > "$R/DENSE08_SEEN"
    [ -e "$R/DENSE08_SEEN" ] && { echo "NOISE_DRIVER_DENSE_SEEN pids ${dp:-none} next $name $(date -Iseconds)"; break; }
  fi
  holder=$(cat "$NASR/claims/$name/holder.txt" 2>/dev/null || true)
  if [ -d "$NASR/claims/$name" ] && [ "${holder%% *}" != "$HOST" ]; then echo "NOISE_SEGMENT_SKIP $name held by ${holder:-unknown}"; continue; fi
  m=na
  if [ "$MODE" = real ]; then
    m=$(nvidia-smi -i "$G" --query-gpu=memory.free --format=csv,noheader,nounits | tr -d ' ')
    [ "$m" -ge 12288 ] || { echo "NOISE_DRIVER_GPU_LOW free_mib $m next $name $(date -Iseconds)"; break; }
  fi
  runtime/bin/python -I -B tools/space_gate_r2.py "$D" "$R" "$lo" "$hi" || { echo "NOISE_DRIVER_SPACE_LOW next $name $(date -Iseconds)"; break; }
  if [ ! -d "$NASR/claims/$name" ]; then
    mkdir "$NASR/claims/$name" 2>/dev/null || { echo "NOISE_SEGMENT_SKIP $name taken just now by another host"; continue; }
    echo "$HOST $(hostname) $(date -Iseconds)" > "$NASR/claims/$name/holder.txt"
    echo "NOISE_SEGMENT_CLAIMED $name"
  else
    echo "NOISE_SEGMENT_RESUME_OWN_CLAIM $name"
  fi
  t0=$(date -Iseconds)
  echo "NOISE_SEGMENT_START $name range $lo $hi free_mib $m $t0"
  apps APPS_BEFORE
  if [ "$MODE" = real ]; then
    CUDA_VISIBLE_DEVICES="$G" runtime/bin/python -Bu tools/noise_s07_133.py "$D" "$R/$name" "$lo" "$hi" "$R/STOP_NOW"
  else
    CUDA_VISIBLE_DEVICES="" runtime/bin/python -Bu tools/noise_s07_133.py "$D" "$R/$name" "$lo" "$hi" "$R/STOP_NOW" synthetic
  fi
  rc=$?
  apps APPS_AFTER
  echo "NOISE_SEGMENT_EXIT $name rc $rc $(date -Iseconds)"
  [ "$rc" -eq 0 ] || break
  printf '{"host": "%s", "hostname": "%s", "gpu": "%s", "mode": "%s", "segment": "%s", "range": [%d, %d], "started": "%s", "ended": "%s", "rc": %d}\n' \
    "$HOST" "$(hostname)" "$G" "$MODE" "$name" "$lo" "$hi" "$t0" "$(date -Iseconds)" "$rc" > "$R/$name/SEGMENT_HOST_$(date +%Y%m%dT%H%M%S).json"
  nohup setsid bash tools/nas_copy_r2.sh "$D" "$D/$R/$name" "$NASR/segments" > "$R/$name.nascopy.log" 2>&1 < /dev/null &
  echo "NAS_COPY_SUBMITTED $name pid $!"
  [ -e "$R/STOP_NOW" ] && { echo "NOISE_DRIVER_STOP_FILE after $name $(date -Iseconds)"; break; }
done 3<<< "$plan"
echo "NOISE_DRIVER_END $(date -Iseconds)"
PAYLOADEOF
cat > tools/ZERO_N2_WINDOWS_32.json <<'PAYLOADEOF'
{
 "rule": "ordinal = k * 5858 // 32, k = 0..31, in LEDGER.jsonl (manifest) order",
 "count": 32,
 "actions": 11603,
 "windows": [
  {
   "file": "w/decc248ce1d4c41767fbf5cd.npz",
   "n_actions": 931,
   "sha256": "59795dd252b7fe9074f4c55cfc5ad8421d1bf876025a96d9722ecce59c92e58a",
   "window_id": "637f20cafde22ff8",
   "ordinal": 0
  },
  {
   "file": "w/00199423eaf9c6221656562a.npz",
   "n_actions": 311,
   "sha256": "2038e43cd899beea8c62a8738dfe13921af9e015361ef29f16a60e17b7c5dd3c",
   "window_id": "54776d0f36728ab5",
   "ordinal": 183
  },
  {
   "file": "w/f46b36e46ec71c052693bec0.npz",
   "n_actions": 12,
   "sha256": "4d09af3ac68a87fbd162cb8ca7d0f883649ebb05e078a7adc3d44642483eb872",
   "window_id": "347898294e8582e5",
   "ordinal": 366
  },
  {
   "file": "w/0c22cd5cf1ac8f362a965af7.npz",
   "n_actions": 1365,
   "sha256": "88575e1bdd3ee7364a8863fd3b02ad2e4ebd19939bb83546680d84b34e8a0129",
   "window_id": "d5e53097bd4f3342",
   "ordinal": 549
  },
  {
   "file": "w/98bcc5b87525f666fa199c28.npz",
   "n_actions": 14,
   "sha256": "88fa8d29c7740ffe2eaa85e8b7c1c65ab328c97796c79f5421377b6758b73a48",
   "window_id": "b42756f927d6f9a3",
   "ordinal": 732
  },
  {
   "file": "w/fab4a331e90483a395973a3e.npz",
   "n_actions": 29,
   "sha256": "6d557755ca7c07383a56dde28087a19a93e2f0b2aa48f643057b393e4fc9d088",
   "window_id": "323a9d75af3cfcf6",
   "ordinal": 915
  },
  {
   "file": "w/5dff7fb6155cb34fafd10bc6.npz",
   "n_actions": 21,
   "sha256": "f9d07f6d8a0a0cfdeed92a74981c08f7418643fc491378ef7859ca709e825492",
   "window_id": "533e67acf411e35b",
   "ordinal": 1098
  },
  {
   "file": "w/4ea1b22229c65cababed5bf4.npz",
   "n_actions": 29,
   "sha256": "4cae18f8bc1de79711e6c854938366db4e6c59f4795e25340d54c435d08ca274",
   "window_id": "3cac4714c269b8b1",
   "ordinal": 1281
  },
  {
   "file": "w/da05c1696a56f2adcb4386e0.npz",
   "n_actions": 31,
   "sha256": "ade0d204910ed8696e2bee0a7771e1e00edb738e6b723c72aa3005a8489379fd",
   "window_id": "46f51457c8d25082",
   "ordinal": 1464
  },
  {
   "file": "w/7573bb772cf39fdd853c3e40.npz",
   "n_actions": 21,
   "sha256": "d34fa4be5ea08222460370d9054069c5230eab92bae7f5e30b9acadd52e004af",
   "window_id": "c3ba8149e1a09017",
   "ordinal": 1647
  },
  {
   "file": "w/f846e4dd476280085ce493fa.npz",
   "n_actions": 94,
   "sha256": "abed16cbdea7784c0c6c7be54739297ebe5d7390ed858981d25d5dbb0a7a107c",
   "window_id": "2eef15c0db06a40d",
   "ordinal": 1830
  },
  {
   "file": "w/a1d7824d660f91d67653934c.npz",
   "n_actions": 7,
   "sha256": "7e4fe8d870c1e070ae9cf021e446c06ad8bd05b5c856b58424245367eb3f7c03",
   "window_id": "4129fcdd731a7928",
   "ordinal": 2013
  },
  {
   "file": "w/98c6a5cfd87d80d764f505da.npz",
   "n_actions": 652,
   "sha256": "6ae16b7ade9d76eb524a5012ade3c919d209cf3be3cf90774e631995b66701fd",
   "window_id": "18a58e8c7ca59f49",
   "ordinal": 2196
  },
  {
   "file": "w/7cc09cf1a361cfb90bf7f271.npz",
   "n_actions": 19,
   "sha256": "3fb29f74eccf9ae15d3c26e50b2565e9f24b1c61ed01790c650a621ea49d3d45",
   "window_id": "788c1e2b45e26385",
   "ordinal": 2379
  },
  {
   "file": "w/c7a756ca7d687dcebe0a23c8.npz",
   "n_actions": 30,
   "sha256": "aa172efeb41773bd90d1f95f194893377f03d0f58d99d120e28f99ab31291226",
   "window_id": "58d7429800bdbf04",
   "ordinal": 2562
  },
  {
   "file": "w/82e2d9961656137f6a6dc225.npz",
   "n_actions": 466,
   "sha256": "7e56876488809c79cc0adf430341f470e099b031f58095973f4a748080253322",
   "window_id": "14c8dce57c85484a",
   "ordinal": 2745
  },
  {
   "file": "w/28944f06f1327872b3cde092.npz",
   "n_actions": 94,
   "sha256": "c3c43625368735b5f9cf2575c4657995d2b4e25effa6ec68dcf2cfb373dff773",
   "window_id": "a23cfd3f16550ac1",
   "ordinal": 2929
  },
  {
   "file": "w/d0a6ec88c8a547c28ee72ae9.npz",
   "n_actions": 993,
   "sha256": "835317c25c7dfe13a00a7065fc790d6c8f23ec3a005afe6b3f773a4a3745e418",
   "window_id": "ff25357865e5d85b",
   "ordinal": 3112
  },
  {
   "file": "w/21113db39820a58263a0f350.npz",
   "n_actions": 993,
   "sha256": "e9a75e98417643d64a2cab644b5fdc66c83aea026a9c7ae6cfff3b14d49851b4",
   "window_id": "6cdb6055ecc9fde3",
   "ordinal": 3295
  },
  {
   "file": "w/97ebfe245d66589029cc69d6.npz",
   "n_actions": 1024,
   "sha256": "482df33b595f474f98173588cbacd63df44b43a9e1a3a5b22969caa5b7e21d22",
   "window_id": "88db1e8ba679eb53",
   "ordinal": 3478
  },
  {
   "file": "w/3559e3b46f5fc969ac4e9bf5.npz",
   "n_actions": 10,
   "sha256": "582fb01a3bf9f136bde76111c62aef771ae76d587d2f68ecb904e20203767cbe",
   "window_id": "ccd87fd20adf2632",
   "ordinal": 3661
  },
  {
   "file": "w/5c41a12421575bcbbd8dd634.npz",
   "n_actions": 23,
   "sha256": "bd284d3de6e72696ad2c43e99294e4ac447ef65533f5100dc7761e9bc81c8cba",
   "window_id": "3289b6699875c474",
   "ordinal": 3844
  },
  {
   "file": "w/abb8e71225ce87eac21a7e0c.npz",
   "n_actions": 17,
   "sha256": "ff338d9b8c0224ecaa686ce0b3090077cc03db697a7ff4bb5e8a840a8baed79c",
   "window_id": "e222fb711d70146f",
   "ordinal": 4027
  },
  {
   "file": "w/b40e0d7a8c2fb32026574ed6.npz",
   "n_actions": 466,
   "sha256": "ce09b24b0914e875c56f6863623bcce5138952fa489f8c1d8bd1d5711db6cac9",
   "window_id": "e49aa86f13a18a1c",
   "ordinal": 4210
  },
  {
   "file": "w/be44ab10d221b2fb5d98dd8a.npz",
   "n_actions": 3504,
   "sha256": "1161e1fddc1501f7bc3b1720edf896892b7a3984378d95ec85b8a8019aebe41a",
   "window_id": "5b939999a948d17",
   "ordinal": 4393
  },
  {
   "file": "w/1b1ee8f9871a26a3dd1b3569.npz",
   "n_actions": 342,
   "sha256": "670163d780e0b2092fc9fad07ca521ab37b9c30291838893aadbb7af2d10fbe1",
   "window_id": "6cbdfa971d1f6024",
   "ordinal": 4576
  },
  {
   "file": "w/ee592a155af496c23fb87b25.npz",
   "n_actions": 24,
   "sha256": "f476518e21af7362b440ff5236678429377ec17b570fa88e4d26437dbaafd1d1",
   "window_id": "b189872c0f9b816f",
   "ordinal": 4759
  },
  {
   "file": "w/0001dd43bed5f82d73606271.npz",
   "n_actions": 3,
   "sha256": "763a92a29fbd4e198ebf00810aa1ae8de4f3580fb615a2af94181fdc2e6ff016",
   "window_id": "ad5bac333d9d0393",
   "ordinal": 4942
  },
  {
   "file": "w/0db1b69c7da128649b0f320d.npz",
   "n_actions": 14,
   "sha256": "06702dd071f24921396aed63fc970f94437b1dbcbb5327adb50f0b95d5f89be6",
   "window_id": "abd30a744fe94347",
   "ordinal": 5125
  },
  {
   "file": "w/6e98080edb696e5f02f51657.npz",
   "n_actions": 28,
   "sha256": "f61f45006277e111a73fb72ce3fc14156df0e43b7180b3b05daa2292c3cccd3d",
   "window_id": "a741d450d9f2a27f",
   "ordinal": 5308
  },
  {
   "file": "w/cb6d120a93e0b798c4abc746.npz",
   "n_actions": 12,
   "sha256": "5095d253ec02099a7e6313bd20c4af3afdf3ceb5c4e5e9025b7559ace657e7ff",
   "window_id": "54ef0be443e514f7",
   "ordinal": 5491
  },
  {
   "file": "w/468a5289ca74ae2c4e4d4bb6.npz",
   "n_actions": 24,
   "sha256": "9f4a0d0fcc1f439f9b2bcf807b6e86f26d7b0bc348846ef78bac37ebe77db395",
   "window_id": "2690153ab9ac8dce",
   "ordinal": 5674
  }
 ]
}
PAYLOADEOF
cat > tools/PLAN_S07_0P1M.txt <<'PAYLOADEOF'
seg_0000_0750 0 750
seg_0750_1500 750 1500
seg_1500_2250 1500 2250
seg_2250_3000 2250 3000
seg_3000_3750 3000 3750
seg_3750_4500 3750 4500
seg_4500_5250 4500 5250
seg_5250_5858 5250 5858
PAYLOADEOF
cat > tools/PLAN_SMOKE.txt <<'PAYLOADEOF'
seg_0000_0002 0 2
seg_0002_0004 2 4
seg_0004_0006 4 6
seg_0006_0008 6 8
PAYLOADEOF
while read -r f h; do
  test "$(sha256sum "tools/$f" | cut -d' ' -f1)" = "$h" || { echo "SETUP_DIGEST_MISMATCH $f"; exit 3; }
  echo "SETUP_OK $f $h"
done <<'LIST'
zero_n2_s07_133.py 8457db5acce6e4bf2bc462c9af9ced00e10db458081036771d39665fe8779115
noise_s07_133.py b0cc10eb2908bfb997c6e1b0f33e8981c42837e0947e311190c39e1b98138e5a
verify_inputs_133.py 054791633d566cf6b147293d7703dfeea4ceca3a969ddddf369362e96835b085
space_gate_r2.py b4acb186c048196c15e6c9afd1d7de393b29006bef1f594959f5b03fa16b107b
verify_seg_133.py 20bce9723def9b020cb6e16401b4f6fc529c0c0244fc1b499c91316de82522f4
nas_copy_r2.sh f609a5d43fb550484a7df7232b4ed083fe555de28efca9dd2c047931191e3185
noise_driver_r4.sh f00ba7df1b63cfd574856dc1934dc2a03c361bf3d3c412f5b50ebe305bb11398
ZERO_N2_WINDOWS_32.json 4917fe4ed44522453da3e470e1edac5497a75203680a2d523b53b7c17af23baf
PLAN_S07_0P1M.txt 7d99e31465d33832a5b0474a4eeba56cc688074886584a0b1ce5aa26e9c3aabf
PLAN_SMOKE.txt 39fc019f41b47844d49cd914a8a08666eb3357f55c9bd202fdfb2a2ea027de06
LIST
for p in $(grep -o '"w/[0-9a-f]*\.npz"' tools/ZERO_N2_WINDOWS_32.json | tr -d '"' | sort -u); do cp "$R/production/formal/$p" "ref_formal/$p"; done
echo "REF_COPIED $(ls ref_formal/w | wc -l) bytes $(du -sb ref_formal/w | cut -f1)"
mkdir -p "$NASR" "$NASS"
[ -e "$NASR/PLAN.txt" ] || cp tools/PLAN_S07_0P1M.txt "$NASR/PLAN.txt"
[ -e "$NASS/PLAN.txt" ] || cp tools/PLAN_SMOKE.txt "$NASS/PLAN.txt"
echo "NAS_PLAN $(sha256sum < "$NASR/PLAN.txt" | cut -d' ' -f1) SMOKE_PLAN $(sha256sum < "$NASS/PLAN.txt" | cut -d' ' -f1)"
echo '{"components": {"smoke": 1}}' > noise/RESERVE_SMOKE_TEMPLATE.json
cat > setup_job.sh <<'JOBEOF'
N=/var/tmp/thsxw_mtr_womd07_139_noise_20261212
NASS=/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s07_noise_smoke_20261212
cd "$N"
export OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4
echo "JOB_START $(date -Iseconds)"
runtime/bin/python -B tools/verify_inputs_133.py full_inputs FULL_INPUTS_VERIFIED_133.json; echo "VERIFY_INPUTS_RC $?"
mkdir -p smoke/h139 smoke/hx133
cp noise/RESERVE_SMOKE_TEMPLATE.json smoke/h139/RESERVE.json; cp noise/RESERVE_SMOKE_TEMPLATE.json smoke/hx133/RESERVE.json
PS=39fc019f41b47844d49cd914a8a08666eb3357f55c9bd202fdfb2a2ea027de06
NOISE_D="$N" NOISE_HOST=139 NOISE_ORDER=asc NAS_ROOT="$NASS" PLAN_SHA=$PS NOISE_ROOT=smoke/h139 NOISE_MODE=synthetic bash tools/noise_driver_r4.sh > smoke/driver_h139.log 2>&1 &
p1=$!
NOISE_D="$N" NOISE_HOST=x133 NOISE_ORDER=desc NAS_ROOT="$NASS" PLAN_SHA=$PS NOISE_ROOT=smoke/hx133 NOISE_MODE=synthetic bash tools/noise_driver_r4.sh > smoke/driver_hx133.log 2>&1 &
p2=$!
wait $p1; echo "DRIVER_H139_RC $?"; wait $p2; echo "DRIVER_HX133_RC $?"
for i in $(seq 1 60); do c=$(ls smoke/h139/*/NAS_COPY_VERIFIED.json smoke/hx133/*/NAS_COPY_VERIFIED.json 2>/dev/null | wc -l); [ "$c" -ge 4 ] && break; sleep 5; done
for l in smoke/driver_h139.log smoke/driver_hx133.log; do echo "-- $l"; grep -E '^(NOISE_DRIVER|NOISE_SEGMENT|NAS_COPY_SUBMITTED|SPACE_GATE_REFUSED)' "$l" | cut -c1-200; done
echo "-- claims"; for c in "$NASS"/claims/*; do echo "$(basename "$c") $(cat "$c/holder.txt")"; done
echo "-- local segments"; ls -d smoke/h139/seg_* smoke/hx133/seg_* 2>/dev/null | grep -v nascopy
echo "-- nas segments"; ls "$NASS/segments"
grep -h NAS_COPY_DONE smoke/h139/*.nascopy.log smoke/hx133/*.nascopy.log | cut -c1-200
echo "-- host receipts"; cat smoke/h139/seg_*/SEGMENT_HOST_*.json smoke/hx133/seg_*/SEGMENT_HOST_*.json
echo "-- second pass of host 139 must take nothing"
NOISE_D="$N" NOISE_HOST=139 NOISE_ORDER=asc NAS_ROOT="$NASS" PLAN_SHA=$PS NOISE_ROOT=smoke/h139 NOISE_MODE=synthetic bash tools/noise_driver_r4.sh 2>&1 | grep -E '^(NOISE_DRIVER|NOISE_SEGMENT)' | cut -c1-200
echo "-- wrong plan digest must refuse"
NOISE_D="$N" NOISE_HOST=139 NOISE_ORDER=asc NAS_ROOT="$NASS" PLAN_SHA=0000 NOISE_ROOT=smoke/h139 NOISE_MODE=synthetic bash tools/noise_driver_r4.sh; echo "WRONG_PLAN_RC $?"
echo "JOB_DONE $(date -Iseconds)"
JOBEOF
nohup setsid nice -n 10 ionice -c 3 bash setup_job.sh > setup_job.log 2>&1 < /dev/null &
echo "SETUP_JOB_SUBMITTED $!"
df -B1 --output=avail "$N" | tail -n 1 | sed 's/^/VARTMP_AVAIL /'
echo CL1017_14_SETUP_END
