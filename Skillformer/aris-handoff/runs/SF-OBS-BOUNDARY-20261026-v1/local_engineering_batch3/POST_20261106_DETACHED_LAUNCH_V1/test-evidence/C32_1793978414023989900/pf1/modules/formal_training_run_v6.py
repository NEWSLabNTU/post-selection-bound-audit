"""Raw diagnostic worker for a future separately reviewed execution chain.

This is a worker library. Existing gates and standalone v5 execution do not
dispatch it. Its data loader, GPU checks and completion writer remain pinned
to the v5 implementations.
"""
import io
import os
import time
from pathlib import Path

from formal_data_boundary_v5 import canonical, digest, require
from formal_training_boundary_v5 import check_budget
from formal_training_run_v5 import accept_candidate, GpuCapacityError, load_d0_v0, observe_gpu


def training_worker(scope, deadline):
    request = scope["request"]
    spec = request["training"]
    require(scope["authorization_key"] == "calibration_pilot"
            and scope["auth"].get("authorized") is True
            and scope["auth"].get("purpose") == "A4_calibration_only"
            and request.get("calibration_stage") == "raw"
            and spec["kind"] == "s6" and spec["head"] == "raw_waypoint",
            "diagnostic worker requires a separately approved raw calibration scope")
    codes = request["training_code_sha256"]
    require(codes == scope["auth"].get("training_tool_sha256"), "diagnostic training authorization differs")
    for name in ("formal_training_run_v6.py", "formal_s6_train_v3.py",
                 "formal_training_run_v5.py", "formal_s6_train_v2.py"):
        require(codes.get(name) == digest((Path(__file__).resolve().parent / name).read_bytes()),
                "diagnostic training code pin differs: " + name)

    # Threads are bounded in the child before importing numerical dependencies.
    os.environ["OMP_NUM_THREADS"] = "1"
    os.environ["MKL_NUM_THREADS"] = "1"
    import torch
    from formal_native_model_v2 import native_types
    from formal_s6_train_v3 import train_s6
    torch.set_num_threads(1)
    torch.set_float32_matmul_precision("highest")
    torch.backends.cuda.matmul.allow_tf32 = False
    check = lambda: check_budget(deadline, scope["auth"]["expires_at"])
    started = time.monotonic()
    check()
    ns, config = native_types(request["model_sources"], codec_only=False)
    datasets = load_d0_v0(scope)
    check()
    check()
    gpu = None
    if spec["device"] == "cuda:0":
        require(spec["shared_resource_timing"] is True, "laboratory GPU timing must disclose shared use")
        cap = scope["request"]["limits"]["gpu_memory_cap_mib"]
        startup = scope["gpu_startup_observation"]
        require(startup["decision"] == "PASS" and startup["phase"] == "startup"
                and startup["cap_mib"] == cap, "worker startup GPU observation differs")
        gpu = observe_gpu(cap, "post_load", scope["gpu_evidence_dir"])
        check()
        torch.cuda.init()
        torch.cuda.set_per_process_memory_fraction(cap / gpu["memory_total_mib"], 0)
    device = torch.device(spec["device"])
    d0, d0_targets = datasets["D0"]
    v0, v0_targets = datasets["V0"]
    progress_dir = Path(scope["output"]).parent / "progress"
    state, result = train_s6(ns, config, d0, d0_targets, v0, v0_targets, spec, None, device, check,
                             progress_dir=progress_dir)
    check()
    for rows, _ in datasets.values():
        rows.recheck()  # Memory-mapped inputs must be the files verified at load time.
    buffer = io.BytesIO()
    torch.save(state, buffer)
    checkpoint = buffer.getvalue()
    report = {"schema": "skillformer_training_provenance_v3", "status": "PENDING_PARENT_ACCEPTANCE",
              "attempt_id": request["attempt_id"],
              "contract_id": request["contract_id"], "freeze_sha256": scope["hashes"]["freeze"],
              "input_control_sha256": scope["hashes"], "request_sha256": scope["hashes"]["request"],
              "code_sha256": request["training_code_sha256"], "R03_code_sha256": request["code_sha256"],
              "model_sources": request["model_sources"], "authorization_key": scope["authorization_key"],
              "training_request": spec, "codec_asset": request.get("codec"),
              "data_sha256": {role: {kind: entry["sha256"] for kind, entry in parts.items()}
                             for role, parts in request["data_artifacts"].items()},
              "record_ids": {role: list(item[0].record_ids) for role, item in datasets.items()},
              "checkpoint_sha256": digest(checkpoint), "result": result,
              "shared_resource_timing": spec["shared_resource_timing"],
              "total_worker_seconds": time.monotonic() - started,
              "completion_condition": "parent success and child exit0; provenance is written last"}
    if gpu is not None:
        report.update(gpu_checks={"startup": startup, "post_load": gpu}, gpu_memory_cap_mib=cap,
                      peak_allocated_bytes=torch.cuda.max_memory_allocated(0),
                      peak_reserved_bytes=torch.cuda.max_memory_reserved(0))
    encoded = canonical(report)
    require(len(checkpoint) + len(encoded) <= request["limits"]["output_bytes"], "training output budget exceeded")
    check()
    output = Path(scope["output"])
    output.mkdir(parents=True, exist_ok=False)
    (output / "checkpoint.pt").write_bytes(checkpoint)
    check()
    (output / "provenance.json").write_bytes(encoded)
    check()
    return {"status": "CANDIDATE_WRITTEN", "checkpoint_sha256": digest(checkpoint),
            "provenance_sha256": digest(encoded), "artifact_bytes": len(checkpoint) + len(encoded),
            "kind": spec["kind"]}


if __name__ == "__main__":
    raise SystemExit("diagnostic worker requires a separately reviewed and approved gate")
