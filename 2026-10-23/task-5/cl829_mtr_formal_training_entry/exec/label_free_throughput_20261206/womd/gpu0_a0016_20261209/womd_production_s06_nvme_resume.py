"""CL829 seed 06 WOMD formal and single-action certificate; no labels or scoring."""
import argparse
import io
import json
import os
from pathlib import Path

import womd_throughput_gpu0 as b

WINDOWS = 5858
ACTIONS = 3150786
GPU = "GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f"
RUN_SHA = "efdd98f83af87e7253b69a13630ef39fe98d30afc99f5137bb6b4b13d6fb9548"
CKPT_SHA = "37d9a05ed8f5405be951cd0afd3c4fdd3b0aee9eb7f7b412c3d86d9562b487b9"
RUNTIME = Path("/home/thsxw/mtr_formal_241/evo_nas_cuda_recovery16")


def load_inputs(root):
    receipt = json.loads((root / "BUILD_RECEIPT.json").read_text())
    if (receipt["windows_matched"], receipt["windows_failed"], receipt["prefix_windows"],
        receipt["prefix_actions"], receipt["mtr_actions_formula_all_windows"]) != (WINDOWS, 0, WINDOWS, ACTIONS, ACTIONS):
        raise b.Refused("full input population or action total does not match registration")
    files = root / "INPUT.json", root / "SELECTION.json"
    digests = [b.sha256_file(str(f)) for f in files]
    if digests != [receipt["input_manifest_sha256"], receipt["selection_sha256"]]:
        raise b.Refused("input digest differs from full build receipt")
    manifest, selection = [json.loads(f.read_text()) for f in files]
    items = manifest["windows"]
    windows = selection["windows"]
    pairs = [(i["meta"]["window_id"], i["sha256"]) for i in items]
    if len(pairs) != WINDOWS or len({v[0] for v in pairs}) != WINDOWS or pairs != [
        (w["window_id"], w["npz_sha256"]) for w in windows]:
        raise b.Refused("ordered windows or shard digests differ")
    return manifest, windows, digests


def recover_prefix(folder, manifest, chosen, digests, old_code):
    if (folder / "LEDGER.jsonl").exists() or (folder / "READBACK.json").exists():
        raise b.Refused("existing certificate is already finalized")
    head = json.loads((folder / "HEADER.json").read_text())
    run = json.loads((folder / "RUN_IDENTITY.json").read_text())
    if (head["packing"], head["batch_size"], head["cache_header_sha256"],
            run["input_sha256"], run["selection_sha256"]) != (
            "certificate", 1, digests[0], digests[0], digests[1]):
        raise b.Refused("certificate input or packing differs")
    if (head["window_order"] != [w["window_id"] for w in chosen]
            or head["input_producer"] != manifest["producer"]
            or head["model"] != run["model"]
            or head["model"]["checkpoint_sha256"] != CKPT_SHA
            or head["model"]["run_config_sha256"] != RUN_SHA
            or head["code"] != run["launch_code"] or head["code"] != old_code):
        raise b.Refused("certificate provenance differs")
    names = {p.name for p in (folder / "w").glob("*.npz")}
    expected = [b.shard_key(w["window_id"]) + ".npz" for w in chosen]
    if names != set(expected[:len(names)]):
        raise b.Refused("existing shards are not a contiguous prefix")
    rows = []
    for name, item, w in zip(expected[:len(names)], manifest["windows"], chosen):
        n = w["n_actions"]
        rel = "w/" + name
        row = dict(window_id=w["window_id"], file=rel,
                   sha256=b.sha256_file(str(folder / rel)), n_actions=n)
        arrays, side = b.entry.upstream_ledger.load_shard(str(folder), row)
        if (side["window_id"], side["input_sha256"], side["n_actions"],
                side["seed"], side["packing"], side["checkpoint_sha256"]) != (
                w["window_id"], item["sha256"], n, b.SEED, "certificate", CKPT_SHA
                ) or side["batches"] != [1] * n or len(arrays["a_type"]) != n:
            raise b.Refused("recovered shard differs from registered window")
        b.entry.prediction_view(arrays, side)
        rows.append(row)
    return rows, run


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("step", choices=("check_resume", "resume_certificate", "verify_certificate"))
    ap.add_argument("inputs", type=Path)
    ap.add_argument("root", type=Path)
    args = ap.parse_args()
    verification = args.step.startswith("verify_")
    packing = "certificate"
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
    original = Path(__file__).with_name("womd_production_s06.py")
    old_code = {p.name: b.sha256_file(str(p)) for p in
                (original, Path(b.__file__), b.WORK / "entry.py", b.WORK / "editor.py", b.WORK / "mtr_adapter.py")}
    if old_code[original.name] != "c982acf726d8bd61f37ea6aa67f76a863f8bfff925fc8fc8cd6f6d7f1afed692":
        raise b.Refused("original production entry digest differs")
    rows, prior = recover_prefix(folder, manifest, chosen, digests, old_code)
    print(f"RESUME_PREFIX {len(rows)}/{WINDOWS} {sum(r['n_actions'] for r in rows)}/{ACTIONS}", flush=True)
    if args.step == "check_resume":
        return
    cfg = str(RUNTIME / "MTR_WOMD_S20261006_NAS.json")
    document, values, _ = b.load_run_config(cfg, RUN_SHA)
    expected = dict(values["required_process_env"], CUDA_VISIBLE_DEVICES=GPU)
    if {k: os.environ.get(k) for k in expected} != expected:
        raise b.Refused("production environment or GPU0 UUID differs")
    mods, entry_code = b.import_entry_package(str(RUNTIME / "entry_evo"), values)
    ckpt, receipt = b.resolve_checkpoint(mods, document, values, 40, require_terminal=True)
    if ckpt["checkpoint_sha256"] != CKPT_SHA:
        raise b.Refused("checkpoint digest differs")
    run_record = b.check_run_record(ckpt["run_dir"], values, RUN_SHA)
    model, nms, info = b.build_route_model(mods, values, ckpt["checkpoint_path"], receipt)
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
    if ident != prior["model"] or entry_code != prior["training_entry"] or run_record != prior["training_record"]:
        raise b.Refused("resumed runtime identity differs")
    start = len(rows)
    b.atomic_write_json(str(folder / "NVME_RESUME.json"), {
        "started_utc": b.utc(), "input_root": str(args.inputs.resolve()),
        "input_sha256": digests[0], "selection_sha256": digests[1],
        "reused_windows": start, "reused_actions": sum(r["n_actions"] for r in rows),
        "resume_entry_sha256": b.sha256_file(str(Path(__file__))),
        "original_entry_sha256": old_code[original.name],
    })
    for item, w in zip(manifest["windows"][start:], chosen[start:]):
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
