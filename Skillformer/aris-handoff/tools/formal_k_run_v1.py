"""Bounded CPU-only input K entry; no data or actual K freeze authorized yet.

Read-only D0/A inputs are handled by reviewed R03 loaders. The parent writes
results only after a successful bounded child; scientific selection failures
are retained with failed status/exit2 and can never constitute a K freeze.
"""
import argparse
import os
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

from formal_data_boundary_v3 import (BoundaryError, add_control_arguments, argument_entries,
                                     canonical, digest, require)
from formal_data_supervisor_v3 import bounded_call
from formal_k_boundary_v1 import check_budget, k_gate, read_k_controls


def selection_worker(scope, deadline):
    os.environ["OMP_NUM_THREADS"] = "1"
    os.environ["MKL_NUM_THREADS"] = "1"
    from formal_data_load_v3 import load_inputs
    from formal_k_select_v1 import feature_functions, select_k
    check = lambda: check_budget(deadline, scope["auth"]["expires_at"])
    check()
    functions = feature_functions(scope["request"]["feature_source"], scope["feature_bytes"])
    d0 = load_inputs(scope["data"], scope["hashes"], role="D0", authorization_key="input_only_K")
    check()
    a = load_inputs(scope["data"], scope["hashes"], role="A", authorization_key="input_only_K")
    check()
    result = select_k(d0, a, scope["request"]["feature_source"], check, functions=functions)
    check()
    return result


def commit_selection(scope, result, deadline):
    request = scope["request"]
    success = result["status"] == "SELECTED_PENDING_USER_FREEZE"
    report = {"schema": "skillformer_K_selection_v1", "contract_id": request["contract_id"],
              "attempt_id": request["attempt_id"], "request_sha256": scope["hashes"]["request"],
              "input_control_sha256": scope["hashes"], "K_code_sha256": request["K_code_sha256"],
              "R03_code_sha256": request["code_sha256"], "feature_source": request["feature_source"],
              "data_sha256": {role: item["inputs"]["sha256"] for role, item in request["data_artifacts"].items()},
              "actual_K_frozen": False, "result": result}
    encoded = canonical(report)
    receipt = {"schema": "skillformer_K_completion_v1", "child_exit_code": 0,
               "status": "COMPLETED_SELECTION" if success else "BLOCKED_SELECTION",
               "attempt_id": request["attempt_id"], "request_sha256": scope["hashes"]["request"],
               "selection_sha256": digest(encoded), "actual_K_frozen": False}
    completed = canonical(receipt)
    require(len(encoded) + len(completed) <= request["limits"]["output_bytes"], "K output budget exceeded")
    summary = dict(status=receipt["status"], selection_sha256=digest(encoded), completion_sha256=digest(completed),
                   exit_code=0 if success else 2, actual_K_frozen=False)
    check_budget(deadline, scope["auth"]["expires_at"])
    output = Path(scope["output"])
    output.mkdir(parents=True, exist_ok=False)
    (output / "selection.json").write_bytes(encoded)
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
    result = bounded_call(selection_worker, (scope, deadline), deadline)
    return commit_selection(scope, result, deadline)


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
