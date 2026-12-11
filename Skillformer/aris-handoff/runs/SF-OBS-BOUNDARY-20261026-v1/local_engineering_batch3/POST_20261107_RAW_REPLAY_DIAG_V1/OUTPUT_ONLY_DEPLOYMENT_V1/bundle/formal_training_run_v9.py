"""R06 authenticated codec-1 / formal S6 command entry; no real run authorized.
v4/v3 (review 062): bound to the v5 data layer; logic unchanged.
v3 (scale-up 2026-10-29): D0/V0 inputs memory-mapped from the v4 store; training unchanged.

All numeric inputs use R03's reviewed loaders. One bounded child covers source
initialization, loading, training and unique output commit. Failures never retry;
the caller must preserve the nonzero exit and request identity in its job log.
"""
import argparse
import io
import re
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
from formal_training_boundary_v9 import (read_training_controls, formal_gate, load_codec_checkpoint,
                                         check_budget, require_nonfinite_alignment)


GPU_MARGIN_MIB = 2048
GPU_OBSERVATION_SCHEMA = "skillformer_gpu_capacity_observation_v1"


class GpuCapacityError(ValueError):
    def __init__(self, observation):
        super().__init__("shared GPU capacity check rejected " + observation["phase"])
        self.observation = observation


def _gpu_query(field, option):
    try:
        result = subprocess.run(
            ["nvidia-smi", option, "--format=csv,noheader,nounits"],
            check=True, capture_output=True, text=True, timeout=10)
    except subprocess.TimeoutExpired:
        return None, field + "_query_timeout"
    except (OSError, subprocess.SubprocessError, UnicodeError):
        return None, field + "_query_failed"
    return result.stdout.strip().splitlines(), None


def _reported_int(text, minimum, maximum):
    token = text.strip()
    if re.fullmatch(r"[0-9]{1,9}", token):
        number = int(token)
        if minimum <= number <= maximum:
            return number
    return None


def gpu_capacity_check(cap_mib, phase):
    require(type(cap_mib) is int and 256 <= cap_mib <= 32768
            and phase in {"startup", "post_load"}, "invalid shared GPU check controls")
    gpu_rows, gpu_error = _gpu_query("gpu", "--query-gpu=memory.used,memory.total,utilization.gpu")
    proc_rows, proc_error = _gpu_query("compute", "--query-compute-apps=pid")
    gpu_count = len(gpu_rows) if gpu_rows is not None else None
    used = total = utilization = processes = free = None
    reasons = []
    if gpu_error:
        reasons.append(gpu_error)
    elif gpu_count != 1:
        reasons.append("gpu_count_not_one")
    else:
        fields = gpu_rows[0].split(",")
        if len(fields) == 3:
            used = _reported_int(fields[0], 0, 999999999)
            total = _reported_int(fields[1], 1, 999999999)
            utilization = _reported_int(fields[2], 0, 100)
        if None in (used, total, utilization):
            reasons.append("gpu_output_format")
        if used is not None and total is not None:
            if used <= total:
                free = total - used
            else:
                reasons.append("gpu_used_exceeds_total")
    if proc_error:
        reasons.append(proc_error)
    elif all(_reported_int(row, 1, 999999999) is not None for row in proc_rows):
        processes = len(proc_rows)
    else:
        reasons.append("compute_output_format")
    required = cap_mib + GPU_MARGIN_MIB
    values = {"gpu_count": gpu_count, "memory_used_mib": used, "memory_total_mib": total,
              "utilization_gpu_pct": utilization, "compute_process_count": processes, "free_mib": free}
    decision = "UNKNOWN" if reasons else ("PASS" if free >= required else "INSUFFICIENT")
    observation = {"schema": GPU_OBSERVATION_SCHEMA, "phase": phase,
                   "checked_at_utc": datetime.now(timezone.utc).isoformat(), **values,
                   "cap_mib": cap_mib, "required_free_mib": required, "decision": decision,
                   "reason": "+".join(reasons) if reasons else (
                       "capacity_sufficient" if decision == "PASS" else "insufficient_free_memory"),
                   "unknown_fields": sorted(key for key, value in values.items() if value is None)}
    if decision != "PASS":
        raise GpuCapacityError(observation)
    return observation


def observe_gpu(cap_mib, phase, evidence_dir):
    path = Path(evidence_dir) / (phase + ".json")
    try:
        observation = gpu_capacity_check(cap_mib, phase)
    except GpuCapacityError as exc:
        with path.open("xb") as stream:
            stream.write(canonical(exc.observation))
        raise
    with path.open("xb") as stream:
        stream.write(canonical(observation))
    return observation


def load_d0_v0(scope):
    import torch
    from formal_data_load_v5 import InputSequence, load_targets
    datasets = {}
    for role in ("D0", "V0"):
        kwargs = dict(role=role, authorization_key=scope["authorization_key"])
        rows = InputSequence(scope["data"], scope["hashes"], **kwargs)  # Memory-mapped, v3 record order.
        require(len(rows) > 0, role + " has no records")
        values = load_targets(scope["data"], scope["hashes"], inputs=rows, **kwargs)
        datasets[role] = (rows, torch.as_tensor(values, dtype=torch.float32, device="cpu"))
    return datasets


def training_worker(scope, deadline):
    require_nonfinite_alignment(scope["prereg"])
    # Threads are bounded in the child before importing numerical dependencies.
    os.environ["OMP_NUM_THREADS"] = "1"
    os.environ["MKL_NUM_THREADS"] = "1"
    import torch
    from formal_native_model_v2 import native_types
    from formal_codec_train_v2 import train_codec
    from formal_s6_train_v4 import train_s6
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
    request = scope["request"]
    output = Path(scope["output"])
    zeroed_path = output / "gradient_norm_zeroed.jsonl"
    zeroed_bytes = 0
    zeroed_count = 0

    def record_zeroed(event):
        nonlocal zeroed_bytes, zeroed_count
        raw = canonical(event)
        check()
        require(zeroed_bytes + len(raw) <= request["limits"]["output_bytes"],
                "training output budget exceeded")
        if zeroed_bytes == 0:
            output.mkdir(parents=True, exist_ok=False)
        with zeroed_path.open("xb" if zeroed_bytes == 0 else "ab") as stream:
            stream.write(raw)
            stream.flush()
            os.fsync(stream.fileno())
        zeroed_bytes += len(raw)
        zeroed_count += 1

    if spec["kind"] == "codec-1":
        state, result = train_codec(ns, d0_targets, v0_targets, spec["epochs"], device, check)
    else:
        try:
            state, result = train_s6(ns, config, d0, d0_targets, v0, v0_targets, spec, codec, device, check,
                                     record_zeroed=record_zeroed)
        except BoundaryError as exc:
            raise BoundaryError(f"{exc} (gradient_norm_zeroed_count={zeroed_count})") from exc
        logged = b"".join(canonical(event) for event in result["gradient_norm_zeroed_steps"])
        require(result["gradient_norm_zeroed_count"] == zeroed_count
                and len(logged) == zeroed_bytes and (not logged or zeroed_path.read_bytes() == logged),
                "gradient zeroing log differs")
        result["gradient_norm_zeroed_log"] = {"name": zeroed_path.name, "bytes": zeroed_bytes,
                                               "sha256": digest(logged)} if logged else None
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
    artifact_bytes = len(checkpoint) + len(encoded) + zeroed_bytes
    require(artifact_bytes <= request["limits"]["output_bytes"], "training output budget exceeded")
    check()
    if zeroed_bytes == 0:
        output.mkdir(parents=True, exist_ok=False)
    (output / "checkpoint.pt").write_bytes(checkpoint)
    check()
    (output / "provenance.json").write_bytes(encoded)
    check()
    return {"status": "CANDIDATE_WRITTEN", "checkpoint_sha256": digest(checkpoint),
            "provenance_sha256": digest(encoded), "artifact_bytes": artifact_bytes,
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
