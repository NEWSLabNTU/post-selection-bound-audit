"""CL829 seed 07 WOMD formal and single-action certificate on 139; no labels or scoring."""
import argparse
import io
import json
import os
from pathlib import Path

import womd_throughput_gpu0 as b

WINDOWS = 5858
ACTIONS = 3150786
b.SEED = 20261007
b.RUN_IDENTITY = "cl829-mtr-womd-s20261007-a0008"
b.REGISTERED_IDENTITY = "cl829-mtr-womd-s20261007"
RUN_SHA = "d9edd545fd9221aefc9dddcf1c26357ffecdb98706e9e92a9f910c15d998a56a"
CKPT_SHA = "3886714c215205d82df8a4b611b4bb0212388291361c0106c95ad605ecb0513f"
RUNTIME = Path("/var/tmp/thsxw_mtr_womd07_139_20261210")


def load_inputs(root):
    receipt = json.loads((root / "BUILD_RECEIPT.json").read_text())
    if (receipt["windows_matched"], receipt["windows_failed"], receipt["prefix_windows"],
        receipt["prefix_actions"], receipt["mtr_actions_formula_all_windows"]) != (WINDOWS, 0, WINDOWS, ACTIONS, ACTIONS):
        raise b.Refused("full input population or action total does not match registration")
    files = root / "INPUT.json", root / "SELECTION.json"
    digests = [b.sha256_file(str(f)) for f in files]
    if digests != [receipt["input_manifest_sha256"], receipt["selection_sha256"]]:
        raise b.Refused("input digest differs from full build receipt")
    if digests != ["a49f206229739486bee1567cd0300d64d11fe94b0aac3d77d8259a358b1b4390",
                   "630de8a26781af773940f4c108bb6bab512b44056e968cdc1b889b0d5084b34e"]:
        raise b.Refused("frozen release inputs differ")
    manifest, selection = [json.loads(f.read_text()) for f in files]
    items = manifest["windows"]
    windows = selection["windows"]
    pairs = [(i["meta"]["window_id"], i["sha256"]) for i in items]
    if len(pairs) != WINDOWS or len({v[0] for v in pairs}) != WINDOWS or pairs != [
        (w["window_id"], w["npz_sha256"]) for w in windows]:
        raise b.Refused("ordered windows or shard digests differ")
    return manifest, windows, digests


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("step", choices=("formal", "certificate", "verify_formal", "verify_certificate"))
    ap.add_argument("inputs", type=Path)
    ap.add_argument("root", type=Path)
    args = ap.parse_args()
    verification = args.step.startswith("verify_")
    packing = args.step[7:] if verification else args.step
    size = 128 if packing == "formal" else 1
    folder = args.root / packing
    manifest, chosen, digests = load_inputs(args.inputs)
    if verification:
        result = b.entry.readback(folder)
        if result["labels_read"] or len(result["windows"]) != WINDOWS or sum(w["actions"] for w in result["windows"]) != ACTIONS:
            raise b.Refused("full ledger readback denominator differs")
        b.atomic_write_json(str(folder / "READBACK.json"), result)
        print(f"READBACK_PASS {packing} {WINDOWS} {ACTIONS}", flush=True)
        return
    if packing == "certificate" and not (args.root / "formal/READBACK.json").is_file():
        raise b.Refused("formal must pass the existing readback before certificate")
    cfg = RUNTIME / "config_s07_a0008.json"
    _, values, _ = b.load_run_config(str(cfg), RUN_SHA)
    expected = {k:v for k,v in values["required_process_env"].items() if k != "CUDA_VISIBLE_DEVICES"}
    if {k:os.environ.get(k) for k in expected} != expected:
        raise b.Refused("production environment differs")
    shared = RUNTIME / "shared"
    old = Path(values["unitraj_root"])
    values["unitraj_root"] = str(shared / "src")
    for name in ("upstream_config_yaml", "method_yaml"):
        x = values[name]
        x["path"] = str(shared / "src" / Path(x["path"]).relative_to(old))
    values["mtr"]["anchors"]["path"] = str(shared / "intention_A.pkl")
    if b.sha256_file(values["mtr"]["anchors"]["path"]) != values["mtr"]["anchors"]["sha256"]:
        raise b.Refused("anchor digest differs")
    if (b.torch.__version__, b.torch.version.cuda) != ("2.11.0+cu128", "12.8"):
        raise b.Refused("production Torch or CUDA differs")
    mods, entry_code = b.import_entry_package(str(shared / "entry_evo"), values)
    path = RUNTIME / "epoch=040-bc707b8aed7014791.ckpt.replica"
    receipt_path = path.with_name(path.name + ".tensor_digests.json")
    receipt = json.loads(receipt_path.read_bytes())
    if b.sha256_file(str(path)) != CKPT_SHA or receipt["identity"] != b.REGISTERED_IDENTITY:
        raise b.Refused("checkpoint digest or seed identity differs")
    ckpt = {"checkpoint_path": str(path)}
    run_record = {"terminal_native_seed": b.SEED, "completed_epochs": 40, "global_step": 76040,
                  "source_receipt": "241 SSH #6681/#6697", "tensor_receipt_sha256": b.sha256_file(str(receipt_path))}
    model, nms, info = b.build_route_model(mods, values, str(path), receipt)
    b.torch.cuda.set_device("cuda:0")
    ident = {"seed": b.SEED, "mode": "real", "device": "cuda:0", "torch": b.torch.__version__,
             "matmul_precision": b.torch.get_float32_matmul_precision(), "prediction_entry": "trial_eval.mtr_predictions",
             "entry_sha256": b.sha256_file(str(b.CODE / "cl722_mtr_trial_dispatch/trial_eval.py")),
             "checkpoint_sha256": CKPT_SHA, "checkpoint": ckpt["checkpoint_path"], "epoch": 40,
             "run_identity": b.RUN_IDENTITY, "mtr_source_sha256": info["mtr_source_sha256"],
             "nms_source_sha256": info["nms_source_sha256"], "anchors_sha256": values["mtr"]["anchors"]["sha256"],
             "run_config_sha256": RUN_SHA}
    adapter = b.mtr_adapter.Adapter(model, nms, b.mtr_predictions, ident, "cuda:0")
    m, a, _, _ = b.load_window(args.inputs, manifest["windows"][0])
    s4b = b.s4b_check(adapter, m, a)
    if s4b['verdict'] != 'pass':
        raise b.Refused('existing S4b equivalence check did not pass')
    folder.mkdir()
    (folder / "w").mkdir()
    code = {p.name: b.sha256_file(str(p)) for p in
            (Path(__file__), Path(b.__file__), b.WORK / "entry.py", b.WORK / "editor.py", b.WORK / "mtr_adapter.py")}
    b.atomic_write_json(str(folder / "RUN_IDENTITY.json"),
        {"model": ident, "launch_code": code, "input_sha256": digests[0], "selection_sha256": digests[1],
         "training_entry": entry_code, "training_record": run_record, "s4b": s4b, "started_utc": b.utc()})
    b.atomic_write_json(str(folder / "HEADER.json"),
        {"version": "mtr-query-ledger-1", "packing": packing, "batch_size": size, "cache_header_sha256": digests[0],
         "model": ident, "frame": b.entry.FRAME, "window_order": [w["window_id"] for w in chosen],
         "code": code, "input_producer": manifest["producer"], "scientific_ledger": False})
    rows = []
    for item, w in zip(manifest["windows"], chosen):
        meta, arrays, digest, _ = b.load_window(args.inputs, item)
        out, side = b.entry.run_window(adapter, meta, arrays, size)
        n = len(out["a_type"])
        if n != w["n_actions"] or side["batches"] != (w["formal_batches"] if size == 128 else [1] * n):
            raise b.Refused("registered window count or batch order differs")
        side.update(input_sha256=digest, seed=b.SEED, packing=packing, checkpoint_sha256=CKPT_SHA)
        payload = io.BytesIO()
        b.np.savez(payload, side_json=b.np.frombuffer(b.canonical_json(side).encode(), dtype=b.np.uint8), **out)
        rel = "w/" + b.shard_key(meta["window_id"]) + ".npz"
        sha = b.atomic_write_bytes(str(folder / rel), payload.getvalue())
        rows.append({"window_id": meta["window_id"], "file": rel, "sha256": sha, "n_actions": n})
        if len(rows) == 1 or len(rows) % 100 == 0:
            print(f"LEDGER_PROGRESS {packing} {len(rows)}/{WINDOWS}", flush=True)
    if sum(r["n_actions"] for r in rows) != ACTIONS:
        raise b.Refused("full ledger action total differs")
    b.atomic_write_bytes(str(folder / "LEDGER.jsonl"), "".join(b.canonical_json(r) + "\n" for r in rows).encode())
    print(f"LEDGER_SAVED {packing} {len(rows)} {ACTIONS}", flush=True)


if __name__ == "__main__":
    main()
