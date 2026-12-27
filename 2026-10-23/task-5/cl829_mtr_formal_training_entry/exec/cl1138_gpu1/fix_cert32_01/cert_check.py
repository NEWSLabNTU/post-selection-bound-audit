"""CL1133 H-2: on this host, the 32 reference windows of a seed's main certificate computed again one action per model call and compared bit
for bit with the main certificate's own shards. The comparison, the window rule and the two negative controls are those of the
zero-amplitude check of the formal ledger (zero_n2_s0X.py: compare(); k * 5858 // 32; one flipped bit; the registered 0.01 m on one window).
Usage (from the runtime directory; PYTHONPATH and process env as the driver sets them, CURVE_SEED names the seed):
  runtime/bin/python -Bu cert_check.py RUNTIME REF_CERT_DIR OUT_DIR SEED
REF_CERT_DIR holds CERT_WINDOWS_32.json and the 32 shards (w/*.npz); OUT_DIR must not exist. Writes CERT32_RESULT.json.
No labels, no scoring. Exit 0 all bitwise equal and both controls found, 4 not so, 3 refused.
"""
import io
import json
import os
import socket
import sys
import time
from pathlib import Path

argv, sys.argv = sys.argv, sys.argv[:1]   # noise_curve.py takes argument 3 for the seed when it is imported; without arguments it reads CURVE_SEED
import host_check
import noise_share as w
sys.argv = argv

b, z, np = w.b, w.z, w.np


def load_ref(ref, pick):
    raw = (ref / pick["file"]).read_bytes()
    if b.sha_bytes(raw) != pick["sha256"]:
        raise b.Refused("certificate shard digest differs: %s" % pick["file"])
    with np.load(io.BytesIO(raw), allow_pickle=False) as x:
        a = {k: x[k] for k in x.files}
    side = json.loads(bytes(a.pop("side_json")).decode("utf-8"))
    if side["packing"] != "certificate" or side["checkpoint_sha256"] != z.CKPT_SHA or side["window_id"] != pick["window_id"]:
        raise b.Refused("reference shard is not of this seed's main certificate: %s" % pick["file"])
    return a, side


def main():
    runtime, ref, out_dir, seed = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]), sys.argv[4]
    if str(b.SEED) != "202610" + seed:
        raise b.Refused("seed module does not belong to seed " + seed)
    picks = json.loads((ref / "CERT_WINDOWS_32.json").read_text())["windows"]
    if [p["ordinal"] for p in picks] != [k * 5858 // 32 for k in range(32)]:
        raise b.Refused("the reference windows are not those of the rule")
    inputs, t0 = runtime / "full_inputs", time.monotonic()
    if [b.sha256_file(str(inputs / "INPUT.json")), b.sha256_file(str(inputs / "SELECTION.json"))] != [z.INPUT_SHA, z.SELECTION_SHA]:
        raise b.Refused("input manifest or selection digest differs")
    out_dir.mkdir(parents=True)
    items = json.loads((inputs / "INPUT.json").read_text())["windows"]
    adapter, ident, entry_code = z.build_real(runtime)
    m0, a0, _, _ = b.load_window(inputs, items[0])
    s4b = b.s4b_check(adapter, m0, a0)
    if s4b["verdict"] != "pass":
        raise b.Refused("existing S4b equivalence check did not pass")
    code = {p.name: b.sha256_file(str(p)) for p in (Path(__file__), Path(z.__file__), Path(b.__file__), b.WORK / "entry.py", b.WORK / "editor.py", b.WORK / "mtr_adapter.py")}
    print("CERT32_START", json.dumps({"seed": b.SEED, "host": socket.gethostname(), "gpu": os.environ.get("CUDA_VISIBLE_DEVICES"), "init_s": time.monotonic() - t0}), flush=True)
    rows, total, forward, control = [], 0, 0.0, None
    for pick in picks:
        item = items[pick["ordinal"]]
        if item["meta"]["window_id"] != pick["window_id"]:
            raise b.Refused("pick ordinal does not name the same window in INPUT.json")
        meta, arrays, digest, _ = b.load_window(inputs, item)
        t = time.monotonic()
        out, side = b.entry.run_window(adapter, meta, arrays, 1)
        seconds = time.monotonic() - t
        a, aside = load_ref(ref, pick)
        res = z.compare(out, a)
        res["kept_traj_bitwise"] = b.bitwise_equal(out["kept_traj"], a["kept_traj"])
        res.update(ordinal=pick["ordinal"], window_id=pick["window_id"], n_actions=pick["n_actions"], computed_on=pick.get("computed_on"), seconds=seconds, input_sha256=digest,
                   one_action_per_call=side["batches"] == aside["batches"] == [1] * pick["n_actions"], fed_inputs_equal=side["tensor_sha256"] == aside["tensor_sha256"])
        res["pass"] = bool(res["all_equal"] and res["kept_traj_bitwise"] and res["one_action_per_call"] and res["fed_inputs_equal"])
        rows.append(res)
        total, forward = total + pick["n_actions"], forward + seconds
        if control is None and item["meta"]["cand_ids"]:
            control = (pick, item, a)
        print("CERT32_WINDOW", json.dumps({k: res[k] for k in ("ordinal", "n_actions", "pass", "rows_differing", "max_abs_diff", "argmax_probs_flips", "computed_on", "seconds") if k in res}, sort_keys=True), flush=True)
    pick, item, a = control
    flipped = {k: v.copy() for k, v in a.items()}
    flipped["traj"][len(flipped["traj"]) // 2].reshape(-1).view(np.uint32)[0] ^= 1
    c1 = z.compare(flipped, a)
    ok1 = not c1["all_equal"] and c1["rows_differing"]["traj"] == 1 and not any(c1["rows_differing"][k] for k in z.KEYS if k != "traj")
    meta, arrays, _, _ = b.load_window(inputs, item)
    pert, _ = b.n2_perturb(meta, arrays, 0, z.REGISTERED_EPS[0])
    out, _ = b.entry.run_window(adapter, meta, pert, 1)
    c2 = z.compare(out, a)
    ok2 = not c2["all_equal"] and c2["action_keys_equal"]
    bad = [r for r in rows if not r["pass"]]
    summary = {"mode": "real", "windows": len(rows), "windows_pass": len(rows) - len(bad), "actions": total, "all_windows_bitwise_equal": not bad, "controls_failed_as_required": bool(ok1 and ok2),
               "rows_differing_total": {k: sum(r["rows_differing"][k] for r in rows if isinstance(r["rows_differing"][k], int)) for k in z.KEYS},
               "max_abs_diff_overall": {k: max(r["max_abs_diff"].get(k, 0.0) for r in rows) for k in ("traj", "probs")}, "argmax_probs_flips_total": sum(r.get("argmax_probs_flips", 0) for r in rows),
               "first_failing_ordinal": bad[0]["ordinal"] if bad else None, "actions_per_s": total / forward if forward else None, "seconds": time.monotonic() - t0}
    b.atomic_write_json(str(out_dir / "CERT32_RESULT.json"),
                        {"packing": "certificate", "summary": summary, "identity": ident, "training_entry": entry_code, "code": code, "s4b": s4b, "windows": rows, "host": socket.gethostname(),
                         "gpu_uuid": host_check.card_in_use(b), "picks_sha256": b.sha256_file(str(ref / "CERT_WINDOWS_32.json")),
                         "controls": {"comparator_one_bit": ok1, "live_eps_0_01": {"must_fail_and_did": ok2, "rows_differing": c2["rows_differing"], "max_abs_diff": c2["max_abs_diff"]}}})
    print("CERT32_COMPLETE", json.dumps(summary, sort_keys=True), flush=True)
    return 0 if not bad and ok1 and ok2 else 4


if __name__ == "__main__":
    try:
        sys.exit(main())
    except b.Refused as exc:
        print("CERT32_REFUSED", str(exc), flush=True)
        sys.exit(3)
