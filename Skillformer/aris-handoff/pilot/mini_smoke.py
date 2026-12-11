"""Bounded engineering smoke; never a confirmatory SkillFormer experiment.

Reads one existing cache with the project's reviewed restricted unpickler,
binds selected tokens to read-only mini SQLite metadata, and runs the exact
frozen VAE class extracted from inspected source. No scene-model training,
package installation, network calls, or upstream ARIS code execution.
"""
import argparse
import ast
import hashlib
import json
import re
import sqlite3
import sys
import time
import traceback
from datetime import datetime, timezone
from pathlib import Path
from typing import Tuple


EXPECTED_UTILS = "5a45d9f0b448256bf83c01076eed3c5a8f0f36533fc7b1b6a6225309340484b0"
EXPECTED_VAE = "2006c18213da648f06d0cca11e6dda80844906ab33a054d2ca5b4129dc2f0d30"


def sha(path):
    h = hashlib.sha256()
    with Path(path).open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def write_json(path, value):
    text = json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False)
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(text + "\n", encoding="utf-8")
    temporary.replace(path)


def run(args, report, out):
    import numpy as np
    import torch
    from torch import nn, Tensor

    project = Path(args.project).resolve()
    root = Path(args.data_root).resolve()
    cache = project / "temp_config/ex_list_nuplan_val.pkl"
    weights = project / "pth/trajectory_vae_8d_best.pth"
    source = project / "Wayformer/utils.py"
    report["inputs"] = {"project": str(project), "data_root": str(root),
                        "cache": str(cache), "cache_sha256": sha(cache),
                        "vae": str(weights), "vae_sha256": sha(weights),
                        "utils_sha256": sha(source)}
    if report["inputs"]["utils_sha256"] != EXPECTED_UTILS or sha(weights) != EXPECTED_VAE:
        raise ValueError("Source/weight differs from the reviewed snapshot")
    report["environment"] = {"python": sys.version, "numpy": np.__version__,
                             "torch": torch.__version__, "torch_cuda": torch.version.cuda,
                             "cuda_available": torch.cuda.is_available()}
    if not torch.cuda.is_available():
        raise RuntimeError("Local GPU smoke requested, but CUDA is unavailable")
    report["environment"]["gpu"] = torch.cuda.get_device_name(0)
    report["environment"]["gpu_total_bytes"] = torch.cuda.get_device_properties(0).total_memory
    torch.set_num_threads(2)
    torch.manual_seed(20261026)
    torch.cuda.manual_seed_all(20261026)

    # Only these inspected helper modules are imported; no NuPlan dataset class.
    sys.path.insert(0, str(project))
    from mini_training_assets_v1.safe_cache import read_rows, decode, inspect_row
    from mini_training_assets_v1.common import exclusion_contract, parent
    exclusion, _ = exclusion_contract()
    excluded = set(exclusion["excluded_parents"])
    rows, discarded = read_rows(cache)
    selected = []
    trajectories = []
    for index, entry in enumerate(rows[:args.records]):
        item = decode(entry, discarded)
        record = inspect_row(item, index)
        selected.append(record)
        trajectories.append(np.asarray(item["labels"], dtype=np.float32)[:, :2])
    if not selected:
        raise ValueError("No selected cached records")
    report["cache"] = {"rows_in_container": len(rows), "selected_records": len(selected),
                       "selection_rule": "first N rows, fixed before reading outcomes",
                       "discarded_map_types": sorted(discarded),
                       "historical_checkpoint_binding": "unknown",
                       "exposure_policy": "Entire cache was deserialized; selected rows decoded. Do not reuse this cache as unseen B. Selected parent logs are engineering-exposed; full history audit remains required."}
    write_json(out / "partial_exposure.json", {"inputs": report["inputs"], "cache": report["cache"], "records": selected})

    wanted = sorted({r["scenario_token"] for r in selected})
    matches = {key: [] for key in wanted}
    db_inventory = []
    for db_path in sorted(root.glob("*.db")):
        before = (db_path.stat().st_size, db_path.stat().st_mtime_ns)
        conn = sqlite3.connect(db_path.as_uri() + "?mode=ro", uri=True, timeout=5)
        try:
            conn.execute("PRAGMA query_only=ON")
            logs = conn.execute("SELECT token,logfile FROM log").fetchall()
            if len(logs) != 1:
                raise ValueError("Expected one recording identity in " + str(db_path))
            logfile = logs[0][1]
            group = parent(logfile)
            db_inventory.append({"path": str(db_path), "parent": group})
            marks = ",".join("?" for _ in wanted)
            found = conn.execute("SELECT token,timestamp FROM lidar_pc WHERE token IN (" + marks + ")",
                                 [bytes.fromhex(key) for key in wanted]).fetchall()
            for token, stamp in found:
                matches[bytes(token).hex()].append({"parent": group, "database": str(db_path), "seed_timestamp_us": int(stamp)})
        finally:
            conn.close()
        if before != (db_path.stat().st_size, db_path.stat().st_mtime_ns):
            raise RuntimeError("Database changed during read-only metadata binding")
    for record in selected:
        found = matches[record["scenario_token"]]
        identities = {(x["parent"], x["seed_timestamp_us"]) for x in found}
        if len(identities) != 1:
            raise ValueError("Missing or conflicting mini identity for " + record["scenario_token"])
        record["parent"] = found[0]["parent"]
        record["db_matches"] = found
        record["anchor_status"] = "saved_not_equated_with_seed" if record["timestamp_us"] is not None else "unknown"
        if record["parent"] in excluded:
            raise ValueError("Selected record intersects protected historical 100-parent set; no GPU inference performed")
    report["data_identity"] = {"db_files_read_metadata_only": len(db_inventory),
                               "metadata_parent_count": len({x["parent"] for x in db_inventory}),
                               "selected_parents": sorted({r["parent"] for r in selected}),
                               "historical100_overlap": [],
                               "missing_anchor_timestamps": sum(r["timestamp_us"] is None for r in selected),
                               "missing_iterations": sum(r["iteration"] is None for r in selected)}
    write_json(out / "exposure_ledger.json", {"inputs": report["inputs"], "cache": report["cache"],
                                            "data_identity": report["data_identity"], "records": selected,
                                            "database_metadata_inventory": db_inventory,
                                            "confirmation_eligible": False})

    # Use the exact reviewed class, without executing the module's SDK imports.
    tree = ast.parse(source.read_text(encoding="utf-8"))
    nodes = [node for node in tree.body if isinstance(node, ast.ClassDef) and node.name == "_TrajectoryVAE"]
    if len(nodes) != 1:
        raise ValueError("Expected one _TrajectoryVAE definition")
    namespace = {"torch": torch, "nn": nn, "Tensor": Tensor, "Tuple": Tuple}
    module = ast.fix_missing_locations(ast.Module(body=nodes, type_ignores=[]))
    exec(compile(module, str(source) + "::_TrajectoryVAE", "exec"), namespace)
    model = namespace["_TrajectoryVAE"](latent_dim=8, traj_len=30, feature_dim=2)
    state = torch.load(weights, map_location="cpu", weights_only=True)
    model.load_state_dict(state, strict=True)
    model.eval().requires_grad_(False).to("cuda:0")
    initial = {name: value.detach().clone() for name, value in model.state_dict().items()}
    y = torch.from_numpy(np.stack(trajectories)).to("cuda:0")
    torch.cuda.reset_peak_memory_stats()
    with torch.no_grad():
        mu, logvar = model.encode(y)
        recon = model.decode(mu)
        repeated = model.decode(model.encode(y)[0])
    if tuple(mu.shape) != (len(selected), 8) or tuple(recon.shape) != (len(selected), 30, 2):
        raise ValueError("Unexpected VAE shape")
    if not all(torch.isfinite(x).all().item() for x in (mu, logvar, recon)):
        raise ValueError("Nonfinite VAE outputs")
    if not torch.equal(recon, repeated):
        raise ValueError("Posterior-mean inference was not deterministic within this run")

    # This is a gradient connectivity check, NOT the S4 multistart projection.
    z = (mu.detach() + 0.01).requires_grad_(True)
    optimizer = torch.optim.Adam([z], lr=0.001)
    before_z = z.detach().clone()
    initial_objective = None
    for step in range(8):
        optimizer.zero_grad(set_to_none=True)
        loss = ((model.decode(z) - y) ** 2).sum(-1).mean()
        if initial_objective is None:
            initial_objective = loss.item()
        loss.backward()
        if z.grad is None or not torch.isfinite(z.grad).all().item():
            raise ValueError("Latent gradient unavailable or nonfinite")
        optimizer.step()
    with torch.no_grad():
        final_objective = ((model.decode(z) - y) ** 2).sum(-1).mean().item()
    frozen = all(torch.equal(initial[name], value) for name, value in model.state_dict().items())
    if not frozen or any(p.grad is not None for p in model.parameters()):
        raise ValueError("Frozen codec parameter changed or received gradients")
    if torch.equal(before_z, z.detach()):
        raise ValueError("Latent did not update")
    torch.cuda.synchronize()
    timed_start = time.perf_counter()
    with torch.no_grad():
        for _ in range(20):
            model.decode(model.encode(y)[0])
    torch.cuda.synchronize()
    elapsed = time.perf_counter() - timed_start
    report["checks"] = {"strict_weight_load": True, "finite_outputs": True,
                        "posterior_shape": list(mu.shape), "trajectory_shape": list(recon.shape),
                        "deterministic_posterior_mean": True, "latent_gradients_finite": True,
                        "latent_changed": True, "codec_frozen": frozen,
                        "latent_smoke_steps": 8,
                        "initial_smoke_squared_displacement": initial_objective,
                        "final_smoke_squared_displacement": final_objective,
                        "engineering_reconstruction_ADE_meters": torch.linalg.vector_norm(recon-y, dim=-1).mean().item(),
                        "repeated_batch_loops": 20, "repeated_batch_seconds": elapsed,
                        "peak_allocated_bytes": torch.cuda.max_memory_allocated(),
                        "not_S4_projection_or_native_training": True}
    if sha(cache) != report["inputs"]["cache_sha256"] or sha(weights) != EXPECTED_VAE or sha(source) != EXPECTED_UTILS:
        raise RuntimeError("Inputs changed during smoke")
    report["input_hashes_unchanged"] = True
    report["status"] = "ENGINEERING_SMOKE_PASSED"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--project", required=True)
    parser.add_argument("--data-root", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--records", type=int, default=32)
    args = parser.parse_args()
    if not 1 <= args.records <= 32:
        parser.error("records must be in 1..32")
    out = Path(args.output).resolve()
    allowed_root = Path(__file__).resolve().parent
    if allowed_root not in out.parents:
        parser.error("output must be a new directory under this pilot directory")
    out.mkdir(parents=True, exist_ok=False)
    report = {"started_utc": datetime.now(timezone.utc).isoformat(),
              "status": "STARTED", "scope": "bounded engineering smoke only",
              "confirmation_eligible": False, "no_claim_result": True}
    start = time.perf_counter()
    write_json(out / "report.json", report)
    exit_code = 0
    try:
        run(args, report, out)
    except Exception as error:
        report.update(status="ENGINEERING_SMOKE_FAILED", error=type(error).__name__ + ": " + str(error), traceback=traceback.format_exc())
        exit_code = 1
    finally:
        report["wall_seconds"] = time.perf_counter() - start
        report["finished_utc"] = datetime.now(timezone.utc).isoformat()
        write_json(out / "report.json", report)
    print(json.dumps({"status": report["status"], "wall_seconds": report["wall_seconds"],
                      "report": str(out / "report.json"), "error": report.get("error")}, ensure_ascii=False), flush=True)
    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())
