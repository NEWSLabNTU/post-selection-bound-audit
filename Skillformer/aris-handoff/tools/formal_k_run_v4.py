"""Bounded CPU-only input K entry; no data or actual K freeze authorized yet.
v4/v3 (review 062): bound to the v5 data layer; logic unchanged.
v3 (scale-up 2026-10-29): D0/A inputs streamed per parent from the v4 store; selection unchanged.

Read-only D0/A inputs and full report serialization/writes stay in the bounded
child. Only a fixed-size candidate summary crosses the pipe. Parent success
commits a small final receipt; failed scientific selection remains exit2.
"""
import argparse
import os
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

from formal_data_boundary_v5 import (BoundaryError, add_control_arguments, argument_entries,
                                     canonical, digest, require)
from formal_data_supervisor_v3 import bounded_call
from formal_k_boundary_v4 import check_budget, k_gate, read_k_controls


def selection_worker(scope, deadline):
    os.environ["OMP_NUM_THREADS"] = "1"
    os.environ["MKL_NUM_THREADS"] = "1"
    from formal_data_load_v5 import iter_input_parents
    from formal_k_select_v3 import feature_functions, select_k
    check = lambda: check_budget(deadline, scope["auth"]["expires_at"])
    check()
    functions = feature_functions(scope["request"]["feature_source"], scope["feature_bytes"])
    # Streams one parent at a time; only features and record IDs are kept.
    d0 = iter_input_parents(scope["data"], scope["hashes"], role="D0", authorization_key="input_only_K")
    a = iter_input_parents(scope["data"], scope["hashes"], role="A", authorization_key="input_only_K")
    check()
    result = select_k(d0, a, scope["request"]["feature_source"], check, functions=functions)
    check()
    return write_candidate(scope, result, deadline)


def write_candidate(scope, result, deadline):
    request = scope["request"]
    success = result["status"] == "SELECTED_PENDING_USER_FREEZE"
    report = {"schema": "skillformer_K_selection_v3", "contract_id": request["contract_id"],
              "attempt_id": request["attempt_id"], "request_sha256": scope["hashes"]["request"],
              "input_control_sha256": scope["hashes"], "K_code_sha256": request["K_code_sha256"],
              "R03_code_sha256": request["code_sha256"], "feature_source": request["feature_source"],
              "data_sha256": {role: item["inputs"]["sha256"] for role, item in request["data_artifacts"].items()},
              "actual_K_frozen": False, "result": result,
              "completion_condition": "PENDING_PARENT_RECEIPT_AND_CHILD_EXIT0"}
    encoded = canonical(report)
    require(len(encoded) <= request["limits"]["output_bytes"], "K output budget exceeded")
    summary = dict(status="CANDIDATE_WRITTEN", selection_sha256=digest(encoded), artifact_bytes=len(encoded),
                   selection_status="COMPLETED_SELECTION" if success else "BLOCKED_SELECTION")
    check_budget(deadline, scope["auth"]["expires_at"])
    output = Path(scope["output"])
    output.mkdir(parents=True, exist_ok=False)
    (output / "selection.json").write_bytes(encoded)
    check_budget(deadline, scope["auth"]["expires_at"])
    return summary


def accept_candidate(scope, candidate, deadline):
    """Only a bounded receipt is committed after observed successful child exit0."""
    require(set(candidate) == {"status", "selection_sha256", "artifact_bytes", "selection_status"}
            and candidate["status"] == "CANDIDATE_WRITTEN"
            and candidate["selection_status"] in {"COMPLETED_SELECTION", "BLOCKED_SELECTION"},
            "K child did not return a bounded candidate summary")
    request = scope["request"]
    receipt = {"schema": "skillformer_K_completion_v3", "child_exit_code": 0,
               "status": candidate["selection_status"], "parent_supervision": "SUCCESS",
               "attempt_id": request["attempt_id"], "request_sha256": scope["hashes"]["request"],
               "selection_sha256": candidate["selection_sha256"], "actual_K_frozen": False}
    completed = canonical(receipt)
    require(candidate["artifact_bytes"] + len(completed) <= request["limits"]["output_bytes"],
            "K completion exceeds output budget")
    summary = dict(status=receipt["status"], selection_sha256=candidate["selection_sha256"],
                   completion_sha256=digest(completed), actual_K_frozen=False,
                   exit_code=0 if receipt["status"] == "COMPLETED_SELECTION" else 2)
    output = Path(scope["output"])
    require(not (output / "completion.json").exists(), "K completion already exists")
    check_budget(deadline, scope["auth"]["expires_at"])
    pending = output / ".completion.pending"
    with pending.open("xb") as stream:
        stream.write(completed)
    check_budget(deadline, scope["auth"]["expires_at"])
    pending.rename(output / "completion.json")
    return summary


def run(entries, extras, output):
    started = time.monotonic()
    data, hashes = read_k_controls(entries, extras)
    scope = k_gate(data, hashes, output)
    remaining = (datetime.fromisoformat(scope["auth"]["expires_at"]) - datetime.now(timezone.utc)).total_seconds()
    deadline = min(started + scope["request"]["limits"]["seconds"], time.monotonic() + remaining)
    candidate = bounded_call(selection_worker, (scope, deadline), deadline)
    return accept_candidate(scope, candidate, deadline)


def parser():
    result = argparse.ArgumentParser(description=__doc__)
    add_control_arguments(result)
    for key in ("preregistration", "decision"):
        result.add_argument("--" + key, type=Path, required=True)
        result.add_argument("--" + key + "-sha256", required=True)
    result.add_argument("--output", type=Path, required=True)
    return result


def main(argv=None):
    args = parser().parse_args(argv)
    extras = {key: (getattr(args, key), getattr(args, key + "_sha256")) for key in ("preregistration", "decision")}
    try:
        result = run(argument_entries(args), extras, args.output)
    except (BoundaryError, KeyError, ValueError, OSError) as exc:
        print(str(exc), file=sys.stderr)
        return 2
    sys.stdout.buffer.write(canonical(result))
    return result["exit_code"]


if __name__ == "__main__":
    raise SystemExit(main())
