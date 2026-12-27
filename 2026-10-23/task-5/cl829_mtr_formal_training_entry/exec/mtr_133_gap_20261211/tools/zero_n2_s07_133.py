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
