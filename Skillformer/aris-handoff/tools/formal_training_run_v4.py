"""R06 authenticated codec-1 / formal S6 command entry; no real run authorized.
v4/v3 (review 062): bound to the v5 data layer; logic unchanged.
v3 (scale-up 2026-10-29): D0/V0 inputs memory-mapped from the v4 store; training unchanged.

All numeric inputs use R03's reviewed loaders. One bounded child covers source
initialization, loading, training and unique output commit. Failures never retry;
the caller must preserve the nonzero exit and request identity in its job log.
"""
import argparse
import io
import json
import os
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

from formal_data_boundary_v5 import (BoundaryError, add_control_arguments, argument_entries,
                                     canonical, digest, require)
from formal_data_supervisor_v3 import bounded_call
from formal_training_boundary_v4 import read_training_controls, formal_gate, load_codec_checkpoint, check_budget


def gpu_idle_check():
    """Called only inside an operation explicitly approving these two queries."""
    command = ["nvidia-smi", "--query-gpu=memory.used", "--format=csv,noheader,nounits"]
    memory = subprocess.run(command, check=True, capture_output=True, text=True, timeout=10).stdout.strip().splitlines()
    processes = subprocess.run(["nvidia-smi", "--query-compute-apps=pid", "--format=csv,noheader,nounits"],
                               check=True, capture_output=True, text=True, timeout=10).stdout.strip()
    require(len(memory) == 1 and int(memory[0]) < 1024 and not processes,
            "shared GPU is not idle; do not start or retry")
    return {"other_compute_processes": 0, "memory_used_MiB": int(memory[0]),
            "checked_at": datetime.now(timezone.utc).isoformat(), "shared": True}


def load_d0_v0(scope):
    import torch
    from formal_data_load_v5 import InputSequence, load_targets
    datasets = {}
    for role in ("D0", "V0"):
        kwargs = dict(role=role, authorization_key=scope["authorization_key"])
        rows = InputSequence(scope["data"], scope["hashes"], **kwargs)  # Memory-mapped, v3 record order.
        require(len(rows) > 0, role + " has no records")
        values = load_targets(scope["data"], scope["hashes"], inputs=rows, **kwargs)
        datasets[role] = (rows, torch.as_tensor(values, dtype=torch.float32))
    return datasets


def training_worker(scope, deadline):
    # Threads are bounded in the child before importing numerical dependencies.
    os.environ["OMP_NUM_THREADS"] = "1"
    os.environ["MKL_NUM_THREADS"] = "1"
    import torch
    from formal_native_model_v2 import native_types
    from formal_codec_train_v2 import train_codec
    from formal_s6_train_v2 import train_s6
    torch.set_num_threads(1)
    torch.set_float32_matmul_precision("highest")
    torch.backends.cuda.matmul.allow_tf32 = False
    check = lambda: check_budget(deadline, scope["auth"]["expires_at"])
    started = time.monotonic()
    check()
    spec = scope["request"]["training"]
    ns, config = native_types(scope["request"]["model_sources"], codec_only=spec["kind"] == "codec-1")
    datasets = load_d0_v0(scope)
    check()
    codec = None
    if spec["kind"] == "s6" and spec["head"] != "raw_waypoint":
        codec = load_codec_checkpoint(scope, ns["TrajectoryVAE"](), scope["request"]["codec"])
    check()
    gpu = gpu_idle_check() if spec["device"] == "cuda:0" else None
    device = torch.device(spec["device"])
    if gpu is not None:
        require(spec["shared_resource_timing"] is True, "laboratory GPU timing must disclose shared use")
    d0, d0_targets = datasets["D0"]
    v0, v0_targets = datasets["V0"]
    if spec["kind"] == "codec-1":
        state, result = train_codec(ns, d0_targets, v0_targets, spec["epochs"], device, check)
    else:
        state, result = train_s6(ns, config, d0, d0_targets, v0, v0_targets, spec, codec, device, check)
    check()
    for rows, _ in datasets.values():
        rows.recheck()  # Memory-mapped inputs must be the files verified at load time.
    buffer = io.BytesIO()
    torch.save(state, buffer)
    checkpoint = buffer.getvalue()
    request = scope["request"]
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
              "gpu_startup": gpu, "shared_resource_timing": spec["shared_resource_timing"],
              "total_worker_seconds": time.monotonic() - started,
              "completion_condition": "parent success and child exit0; provenance is written last"}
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


def accept_candidate(scope, candidate, deadline):
    """Parent-only final step after bounded_call observed child exit0 and success.

    A failed/expired candidate remains unconsumable. A pending receipt filename
    is rejected by the loader. The rename is the final commit operation.
    """
    require(candidate.get("status") == "CANDIDATE_WRITTEN", "child did not produce a pending candidate")
    receipt = {"schema": "skillformer_training_completion_v3", "status": "ACCEPTED_BY_PARENT_SUPERVISOR",
               "parent_supervision": "SUCCESS", "child_exit_code": 0,
               "attempt_id": scope["request"]["attempt_id"], "request_sha256": scope["hashes"]["request"],
               "contract_id": scope["request"]["contract_id"], "freeze_sha256": scope["hashes"]["freeze"],
               "checkpoint_sha256": candidate["checkpoint_sha256"],
               "provenance_sha256": candidate["provenance_sha256"]}
    encoded = canonical(receipt)
    require(candidate["artifact_bytes"] + len(encoded) <= scope["request"]["limits"]["output_bytes"],
            "completion receipt exceeds training output budget")
    output = Path(scope["output"])
    pending, final = output / ".completion.pending", output / "completion.json"
    require(not pending.exists() and not final.exists(), "completion receipt already exists")
    result = dict(candidate, status="COMPLETE", completion_sha256=digest(encoded),
                  producer_attempt_id=receipt["attempt_id"], producer_request_sha256=receipt["request_sha256"])
    check_budget(deadline, scope["auth"]["expires_at"])
    with pending.open("xb") as stream:
        stream.write(encoded)
    check_budget(deadline, scope["auth"]["expires_at"])
    pending.rename(final)
    return result


def run(entries, extra_entries, output):
    started = time.monotonic()
    data, hashes = read_training_controls(entries, extra_entries)
    scope = formal_gate(data, hashes, output)
    expiry = datetime.fromisoformat(scope["auth"]["expires_at"])
    seconds_left = (expiry - datetime.now(timezone.utc)).total_seconds()
    deadline = min(started + scope["request"]["limits"]["seconds"], time.monotonic() + seconds_left)
    candidate = bounded_call(training_worker, (scope, deadline), deadline)
    return accept_candidate(scope, candidate, deadline)


def parser():
    result = argparse.ArgumentParser(description=__doc__)
    add_control_arguments(result)
    for name in ("preregistration", "old_assets"):
        result.add_argument("--" + name.replace("_", "-"), required=True, type=Path)
        result.add_argument("--" + name.replace("_", "-") + "-sha256", required=True)
    result.add_argument("--output", required=True, type=Path)
    return result


def main(argv=None):
    args = parser().parse_args(argv)
    extras = {name: (getattr(args, name), getattr(args, name + "_sha256"))
              for name in ("preregistration", "old_assets")}
    try:
        report = run(argument_entries(args), extras, args.output)
    except (BoundaryError, KeyError, ValueError, OSError) as exc:
        print(str(exc), file=sys.stderr)
        return 2
    sys.stdout.buffer.write(canonical(report))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
