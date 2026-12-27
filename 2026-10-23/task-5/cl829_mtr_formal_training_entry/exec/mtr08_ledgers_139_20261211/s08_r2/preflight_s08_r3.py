"""r3 supersedes preflight_s08_r2.py (52a7f1d6): r2 loaded the unfilled template, whose RUN_IDENTITY ends in
'__ATTEMPT__', so load_run_config refused both modes on 139 at 12-12 00:49 before any path was checked. r3 sets
b.RUN_IDENTITY from STAGED.json (the filled production script carries it in its own source).
CL1017-17 acceptance plan r2 P8-1: CPU path preflight of the seed-08 runtime folder. No card, no forward pass, no
ledger, no labels; writes nothing (run with -B).

usage, from RUNTIME8 with the run script's environment and CUDA_VISIBLE_DEVICES="":
  python -B preflight_s08_r2.py resolved|unresolved CONFIG RUN_SHA REPLICA RECEIPT
Loads womd_production_s08_r2_TEMPLATE.py of this folder as a module (its S07 is the resolved RUNTIME/s07) and mirrors its
build() up to the model and the tensor-receipt check: inputs, run configuration digest, process environment, shared
paths, anchors digest, Torch and CUDA build, bound entry package, receipt seed identity, model built from the replica on
the CPU with the recomputed per-tensor digests compared with the receipt. 'unresolved' uses the symlink path RUNTIME/s07
instead, and must be refused by the entry package's bound() check (the 12-12 00:09 failure on 139).
"""
import importlib.util
import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("tpl_s08_r2", HERE / "womd_production_s08_r2_TEMPLATE.py")
tpl = importlib.util.module_from_spec(spec)
spec.loader.exec_module(tpl)
b = tpl.b
b.RUN_IDENTITY = "cl829-mtr-womd-s20261008-" + json.loads((HERE / "STAGED.json").read_text())["attempt"]


def main():
    mode, cfg, run_sha, replica, receipt_path = sys.argv[1:6]
    s07 = tpl.S07 if mode == "resolved" else tpl.RUNTIME / "s07"
    print("PF8_S07", mode, s07, b.RUN_IDENTITY, flush=True)
    manifest, chosen, digests = tpl.load_inputs(s07 / "full_inputs")
    print("PF8_INPUTS", len(chosen), digests[0], digests[1], flush=True)
    _, values, _ = b.load_run_config(cfg, run_sha)
    expected = {k: v for k, v in values["required_process_env"].items() if k != "CUDA_VISIBLE_DEVICES"}
    observed = {k: os.environ.get(k) for k in expected}
    if observed != expected:
        raise b.Refused("production environment differs: %r vs %r" % (observed, expected))
    shared = s07 / "shared"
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
    receipt = json.loads(Path(receipt_path).read_bytes())
    if receipt["identity"] != b.REGISTERED_IDENTITY:
        raise b.Refused("receipt seed identity differs")
    model, nms, info = b.build_route_model(mods, values, replica, receipt)
    keep = ("route_loaded_modules", "bound_sources", "mtr_source_sha256", "nms_source_sha256", "num_future_frames")
    print("PF8_MODEL", json.dumps({k: info.get(k) for k in keep}, sort_keys=True), flush=True)
    print("PF8_CODE", json.dumps(tpl.code_digests(), sort_keys=True), flush=True)
    print("PF8_ENTRY", json.dumps(entry_code, sort_keys=True)[:400], flush=True)
    print("PF8_PASS", mode, flush=True)


if __name__ == "__main__":
    main()
