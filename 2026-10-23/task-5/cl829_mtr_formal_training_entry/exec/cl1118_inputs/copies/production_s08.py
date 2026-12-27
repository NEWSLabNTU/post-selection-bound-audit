"""CL829 seed 08 WOMD formal and single-action certificate, r2 for 139 and 133; no labels or scoring.

r2 supersedes s08_r1/womd_production_s08_r1_TEMPLATE.py (52179a33; never run or sent): part B takes --a-start-epoch
(A's expected start on B's clock) instead of --a-delay-s, for the r2 floor rule of s08_parts.py; S07 is the resolved
target of RUNTIME/s07, because the entry package's bound() refuses a bound path that passes through a symlink (the
12-12 00:09 zero check on 139 was refused at shared/intention_A.pkl for that reason).
r1 was made from templates/womd_production_s08_139_TEMPLATE.py (66d20fbe). Changes: the runtime folder is the folder of this file
and the seed-07 environment is RUNTIME/s07 (a link to the host's seed-07 runtime), so the same bytes run on both hosts;
the certificate can be made in two parts (certificate_part --role A on 139 ascending, --role B on 133 descending,
coordinated by s08_parts.py through an event file on the NAS) and merged (merge_certificate) into production/certificate,
which verify_certificate reads back exactly as before. The formal ledger and the one-host certificate are unchanged.
"""
import argparse
import io
import json
import os
import socket
from pathlib import Path

import womd_throughput_gpu0 as b
import s08_parts as parts

WINDOWS = 5858
ACTIONS = 3150786
b.SEED = 20261008
b.RUN_IDENTITY = "cl829-mtr-womd-s20261008-a0004"
b.REGISTERED_IDENTITY = "cl829-mtr-womd-s20261008"
RUN_SHA = "b89c43346325a79f3722abbe6c8c5701104aea4a18188d5a80c0ff1f6c5bef5b"
CKPT_SHA = "372280801a46eed81cde5e510be8a49da1ec0ef8799114e4146cd62e699751f6"
RUNTIME = Path(__file__).resolve().parent
S07 = (RUNTIME / "s07").resolve(strict=True)  # bound() in the entry package requires resolve(path) == path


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


def build(inputs, manifest):
    cfg = RUNTIME / "config_s08_a0004.json"
    _, values, _ = b.load_run_config(str(cfg), RUN_SHA)
    expected = {k:v for k,v in values["required_process_env"].items() if k != "CUDA_VISIBLE_DEVICES"}
    if {k:os.environ.get(k) for k in expected} != expected:
        raise b.Refused("production environment differs")
    shared = S07 / "shared"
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
    path = RUNTIME / "epoch=040-bc75ecbce4eb34e50.ckpt.replica"
    receipt_path = path.with_name(path.name + ".tensor_digests.json")
    receipt = json.loads(receipt_path.read_bytes())
    if b.sha256_file(str(path)) != CKPT_SHA or receipt["identity"] != b.REGISTERED_IDENTITY:
        raise b.Refused("checkpoint digest or seed identity differs")
    ckpt = {"checkpoint_path": str(path)}
    run_record = {"terminal_native_seed": b.SEED, "completed_epochs": 40, "global_step": 76040,
                  "source_receipt": "NAS replica epoch=040-bc75ecbce4eb34e50.ckpt.replica sha256 372280801a46eed81cde5e510be8a49da1ec0ef8799114e4146cd62e699751f6, tensor receipt sha256 96dccc6b15c56b5b2808817e44e2b6bd71ca0cff3e1715be5e54d5b413e4dba7; terminal judged from the NAS replica and receipt (CL1017-17)", "tensor_receipt_sha256": b.sha256_file(str(receipt_path))}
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
    m, a, _, _ = b.load_window(inputs, manifest["windows"][0])
    s4b = b.s4b_check(adapter, m, a)
    if s4b['verdict'] != 'pass':
        raise b.Refused('existing S4b equivalence check did not pass')
    return adapter, ident, entry_code, run_record, s4b


def code_digests():
    return {p.name: b.sha256_file(str(p)) for p in
            (Path(__file__), Path(b.__file__), Path(parts.__file__), b.WORK / "entry.py", b.WORK / "editor.py",
             b.WORK / "mtr_adapter.py")}


def header(packing, size, ident, chosen, digests, manifest, code):
    return {"version": "mtr-query-ledger-1", "packing": packing, "batch_size": size, "cache_header_sha256": digests[0],
            "model": ident, "frame": b.entry.FRAME, "window_order": [w["window_id"] for w in chosen],
            "code": code, "input_producer": manifest["producer"], "scientific_ledger": False}


def one_window(adapter, inputs, item, w, size, packing, folder):
    meta, arrays, digest, _ = b.load_window(inputs, item)
    out, side = b.entry.run_window(adapter, meta, arrays, size)
    n = len(out["a_type"])
    if n != w["n_actions"] or side["batches"] != (w["formal_batches"] if size == 128 else [1] * n):
        raise b.Refused("registered window count or batch order differs")
    side.update(input_sha256=digest, seed=b.SEED, packing=packing, checkpoint_sha256=CKPT_SHA)
    payload = io.BytesIO()
    b.np.savez(payload, side_json=b.np.frombuffer(b.canonical_json(side).encode(), dtype=b.np.uint8), **out)
    rel = "w/" + b.shard_key(meta["window_id"]) + ".npz"
    sha = b.atomic_write_bytes(str(folder / rel), payload.getvalue())
    return {"window_id": meta["window_id"], "file": rel, "sha256": sha, "n_actions": n}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("step", choices=("formal", "certificate", "certificate_part", "merge_certificate",
                                     "verify_formal", "verify_certificate"))
    ap.add_argument("inputs", type=Path)
    ap.add_argument("root", type=Path)
    ap.add_argument("--role", choices=("A", "B"))
    ap.add_argument("--coord", type=Path)
    ap.add_argument("--stop-file", type=Path)
    ap.add_argument("--b-copy", type=Path)
    ap.add_argument("--rate-a", type=float, default=28.78)
    ap.add_argument("--a-start-epoch", type=float)
    ap.add_argument("--dense-pattern", default="[r]un_ledger_133|[p]redict_ledger_133")
    ap.add_argument("--rate1h", default="/var/tmp/thsxw_dense08_root_20261211/RATE_1H.json")
    args = ap.parse_args()
    if args.step == "certificate_part" and not (args.role and args.coord and args.stop_file):
        raise b.Refused("certificate_part needs --role, --coord and --stop-file")
    if args.step == "certificate_part" and args.role == "B" and args.a_start_epoch is None:
        raise b.Refused("certificate_part B needs --a-start-epoch")
    if args.step == "merge_certificate" and not args.b_copy:
        raise b.Refused("merge_certificate needs --b-copy")
    verification = args.step.startswith("verify_")
    packing = args.step[7:] if verification else ("certificate" if args.step != "formal" else "formal")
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
    if args.step == "merge_certificate":
        part_a = args.root / "certificate_A"
        ha = json.loads((part_a / "HEADER.json").read_text())
        hb = json.loads((args.b_copy / "HEADER.json").read_text())
        if not parts.header_equal_but_checkpoint_path(ha, hb):
            raise b.Refused("part headers differ beyond the checkpoint path")
        if ha["model"]["checkpoint_sha256"] != CKPT_SHA or hb["model"]["checkpoint_sha256"] != CKPT_SHA:
            raise b.Refused("part checkpoint digest differs")
        rows, src, info = parts.merge_rows([w["window_id"] for w in chosen], [w["n_actions"] for w in chosen],
                                           part_a, args.b_copy, ACTIONS)
        folder.mkdir()
        (folder / "w").mkdir()
        for r, s in zip(rows, src):
            os.link(Path(s) / r["file"], folder / r["file"])
        b.atomic_write_bytes(str(folder / "HEADER.json"), (part_a / "HEADER.json").read_bytes())
        b.atomic_write_json(str(folder / "RUN_IDENTITY.json"),
            {"merged_parts": info, "part_A": json.loads((part_a / "RUN_IDENTITY.json").read_text()),
             "part_B": json.loads((args.b_copy / "RUN_IDENTITY.json").read_text()), "merged_utc": b.utc(),
             "merge_code": code_digests()})
        b.atomic_write_bytes(str(folder / "LEDGER.jsonl"), "".join(b.canonical_json(r) + "\n" for r in rows).encode())
        print(f"LEDGER_MERGED certificate {len(rows)} {ACTIONS} {json.dumps(info, sort_keys=True)}", flush=True)
        return
    if packing == "certificate" and not (args.step == "certificate_part" and args.role == "B") \
            and not (args.root / "formal/READBACK.json").is_file():
        raise b.Refused("formal must pass the existing readback before certificate")
    adapter, ident, entry_code, run_record, s4b = build(args.inputs, manifest)
    code = code_digests()
    head = header(packing, size, ident, chosen, digests, manifest, code)
    if args.step == "certificate_part":
        part = args.root / ("certificate_" + args.role)
        if part.exists():
            if json.loads((part / "HEADER.json").read_text()) != json.loads(json.dumps(head)):
                raise b.Refused("resumed part header differs")
        else:
            part.mkdir(parents=True)
            (part / "w").mkdir()
            b.atomic_write_json(str(part / "RUN_IDENTITY.json"),
                {"model": ident, "launch_code": code, "input_sha256": digests[0], "selection_sha256": digests[1],
                 "training_entry": entry_code, "training_record": run_record, "s4b": s4b, "started_utc": b.utc(),
                 "part": args.role, "host": socket.gethostname()})
            b.atomic_write_json(str(part / "HEADER.json"), head)
        acts = [w["n_actions"] for w in chosen]
        compute = lambda i: one_window(adapter, args.inputs, manifest["windows"][i], chosen[i], 1, "certificate", part)
        log = lambda s: print(s, flush=True)
        if args.role == "B":
            corun = parts.Corun(part, args.dense_pattern, args.rate1h, parts.time.time)
            result = parts.run_b(part, args.coord, acts, compute, args.stop_file, args.a_start_epoch,
                                 rate_a=args.rate_a, corun=corun, log=log)
        else:
            result = parts.run_a(part, args.coord, acts, compute, args.stop_file, log=log)
        print(f"PART_END {args.role} {result[0]} {result[1]}", flush=True)
        if result[0] != "done" and not (args.role == "B" and result[0] == "stopped"):
            raise SystemExit(4)
        return
    folder.mkdir()
    (folder / "w").mkdir()
    b.atomic_write_json(str(folder / "RUN_IDENTITY.json"),
        {"model": ident, "launch_code": code, "input_sha256": digests[0], "selection_sha256": digests[1],
         "training_entry": entry_code, "training_record": run_record, "s4b": s4b, "started_utc": b.utc()})
    b.atomic_write_json(str(folder / "HEADER.json"), head)
    rows = []
    for item, w in zip(manifest["windows"], chosen):
        rows.append(one_window(adapter, args.inputs, item, w, size, packing, folder))
        if len(rows) == 1 or len(rows) % 100 == 0:
            print(f"LEDGER_PROGRESS {packing} {len(rows)}/{WINDOWS}", flush=True)
    if sum(r["n_actions"] for r in rows) != ACTIONS:
        raise b.Refused("full ledger action total differs")
    b.atomic_write_bytes(str(folder / "LEDGER.jsonl"), "".join(b.canonical_json(r) + "\n" for r in rows).encode())
    print(f"LEDGER_SAVED {packing} {len(rows)} {ACTIONS}", flush=True)


if __name__ == "__main__":
    main()
