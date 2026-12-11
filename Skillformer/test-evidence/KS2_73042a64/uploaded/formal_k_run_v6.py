"""Candidate K entry v6: real reviewed A lidar filter is in the A stream.

Production mode preserves v5's bounded child/receipt structure and adds the
v3 filter bridge before ``select_k`` consumes A.  The production gate requires
separately approved zero missing-pose evidence and the completed D0/V0 anchor
comparison.  No policy entry is created by this file.

``synthetic-filter`` is a local-only diagnostic mode for the v6 wiring.  It exercises the exact
``filter_a_for_k`` function called by production on canonical synthetic identity
rows; it never computes or freezes K and cannot open production data controls.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
import time
import types
from datetime import datetime, timezone
from pathlib import Path

from formal_k_filter_bridge_v4 import (IntegrationError, canonical as bridge_canonical,
                                       prepare_binding,
                                       filtered_a_parent_stream)


CONTRACT_ID = "SF-OBS-BOUNDARY-20261026-v1"
SYNTHETIC_SCHEMA = "skillformer_k_filter_synthetic_action_v2"
SYNTHETIC_REPORT_SCHEMA = "skillformer_k_filter_synthetic_report_v2"
SHA256 = re.compile(r"[0-9a-f]{64}")
MAX_SYNTHETIC_SPEC_BYTES = 8 << 20


def _load_exact_dependency(name, path, expected):
    """Compile/execute the exact verified source bytes under the import name."""
    from formal_data_boundary_v5 import digest, read_verified, require
    path = Path(path).resolve()
    data = read_verified(path, expected)
    require(digest(data) == expected, "K dependency bytes differ: " + name)
    module = types.ModuleType(name)
    module.__file__ = str(path)
    module.__package__ = ""
    module.__loader__ = None
    prior = sys.modules.get(name)
    sys.modules[name] = module
    try:
        exec(compile(data, str(path), "exec"), module.__dict__)
    except BaseException:
        if prior is None:
            sys.modules.pop(name, None)
        else:
            sys.modules[name] = prior
        raise
    require(digest(read_verified(path, expected)) == expected,
            "K dependency changed during load: " + name)
    return module


def _production_imports():
    from formal_data_boundary_v5 import (BoundaryError, add_control_arguments,
                                         argument_entries, canonical, digest,
                                         require)
    from formal_data_supervisor_v3 import bounded_call
    from formal_k_boundary_v6 import check_budget, k_gate, read_k_controls
    return {name: value for name, value in locals().items() if name != "name"}


def filter_a_for_k(request, a_parents, deadline):
    """The one filter hook shared by production and synthetic wiring tests."""
    item = request["data_artifacts"]["A"]["inputs"]
    frozen = item["parent_logs"]
    filter_module, timelines, provenance = prepare_binding(
        request["a_filter_binding"],
        a_manifest_sha256=item["sha256"],
        frozen_a_parents=frozen,
        deadline=deadline,
    )
    stream = filtered_a_parent_stream(
        a_parents, filter_module=filter_module, timelines=timelines,
        frozen_a_parents=frozen, deadline=deadline,
    )
    return stream, provenance


def selection_worker(scope, deadline):
    os.environ["OMP_NUM_THREADS"] = "1"
    os.environ["MKL_NUM_THREADS"] = "1"
    from formal_data_load_v5 import iter_input_parents
    from formal_k_boundary_v6 import check_budget
    check = lambda: check_budget(deadline, scope["auth"]["expires_at"])
    check()
    k_math = _load_exact_dependency(
        "formal_k_math_v2",
        scope["K_dependency_paths"]["formal_k_math_v2.py"],
        scope["request"]["K_dependency_files"]["formal_k_math_v2.py"]["sha256"],
    )
    k_select = _load_exact_dependency(
        "formal_k_select_v3",
        scope["K_dependency_paths"]["formal_k_select_v3.py"],
        scope["request"]["K_dependency_files"]["formal_k_select_v3.py"]["sha256"],
    )
    if k_select.select_level.__module__ != "formal_k_math_v2":
        raise ValueError("formal_k_select_v3 did not bind exact formal_k_math_v2")
    functions = k_select.feature_functions(
        scope["request"]["feature_source"], scope["feature_bytes"])
    d0 = iter_input_parents(
        scope["data"], scope["hashes"], role="D0",
        authorization_key="input_only_K")
    raw_a = iter_input_parents(
        scope["data"], scope["hashes"], role="A",
        authorization_key="input_only_K")
    a, filter_provenance = filter_a_for_k(scope["request"], raw_a, deadline)
    check()
    result = k_select.select_k(
        d0, a, scope["request"]["feature_source"], check, functions=functions)
    check()
    return write_candidate(scope, result, filter_provenance, deadline)


def write_candidate(scope, result, filter_provenance, deadline):
    imports = _production_imports()
    canonical, digest, require = (imports[key] for key in
                                  ("canonical", "digest", "require"))
    from formal_k_boundary_v6 import check_budget
    request = scope["request"]
    success = result["status"] == "SELECTED_PENDING_USER_FREEZE"
    report = {
        "schema": "skillformer_K_selection_v6",
        "contract_id": request["contract_id"],
        "attempt_id": request["attempt_id"],
        "request_sha256": scope["hashes"]["request"],
        "input_control_sha256": scope["hashes"],
        "K_code_sha256": request["K_code_sha256"],
        "R03_code_sha256": request["code_sha256"],
        "feature_source": request["feature_source"],
        "data_sha256": {role: item["inputs"]["sha256"]
                        for role, item in request["data_artifacts"].items()},
        "A_filter_provenance": filter_provenance,
        "pre_K_checks": scope["pre_K_checks"],
        "actual_K_frozen": False,
        "result": result,
        "completion_condition": "PENDING_PARENT_RECEIPT_AND_CHILD_EXIT0",
    }
    encoded = canonical(report)
    require(len(encoded) <= request["limits"]["output_bytes"],
            "K output budget exceeded")
    summary = {
        "status": "CANDIDATE_WRITTEN",
        "selection_sha256": digest(encoded),
        "artifact_bytes": len(encoded),
        "selection_status": ("COMPLETED_SELECTION" if success
                             else "BLOCKED_SELECTION"),
    }
    check_budget(deadline, scope["auth"]["expires_at"])
    output = Path(scope["output"])
    output.mkdir(parents=True, exist_ok=False)
    (output / "selection.json").write_bytes(encoded)
    check_budget(deadline, scope["auth"]["expires_at"])
    return summary


def accept_candidate(scope, candidate, deadline):
    imports = _production_imports()
    canonical, digest, require = (imports[key] for key in
                                  ("canonical", "digest", "require"))
    from formal_k_boundary_v6 import check_budget
    require(set(candidate) == {
        "status", "selection_sha256", "artifact_bytes", "selection_status"
    } and candidate["status"] == "CANDIDATE_WRITTEN"
            and candidate["selection_status"] in {
                "COMPLETED_SELECTION", "BLOCKED_SELECTION"
            }, "K child did not return a bounded candidate summary")
    request = scope["request"]
    receipt = {
        "schema": "skillformer_K_completion_v6",
        "child_exit_code": 0,
        "status": candidate["selection_status"],
        "parent_supervision": "SUCCESS",
        "attempt_id": request["attempt_id"],
        "request_sha256": scope["hashes"]["request"],
        "selection_sha256": candidate["selection_sha256"],
        "actual_K_frozen": False,
    }
    completed = canonical(receipt)
    require(candidate["artifact_bytes"] + len(completed)
            <= request["limits"]["output_bytes"],
            "K completion exceeds output budget")
    summary = {
        "status": receipt["status"],
        "selection_sha256": candidate["selection_sha256"],
        "completion_sha256": digest(completed),
        "actual_K_frozen": False,
        "exit_code": 0 if receipt["status"] == "COMPLETED_SELECTION" else 2,
    }
    output = Path(scope["output"])
    require(not (output / "completion.json").exists(),
            "K completion already exists")
    check_budget(deadline, scope["auth"]["expires_at"])
    pending = output / ".completion.pending"
    with pending.open("xb") as stream:
        stream.write(completed)
    check_budget(deadline, scope["auth"]["expires_at"])
    pending.rename(output / "completion.json")
    return summary


def production_run(entries, extras, output):
    imports = _production_imports()
    read_k_controls, k_gate, bounded_call = (imports[key] for key in
                                              ("read_k_controls", "k_gate",
                                               "bounded_call"))
    started = time.monotonic()
    data, hashes = read_k_controls(entries, extras)
    scope = k_gate(data, hashes, output)
    remaining = (datetime.fromisoformat(scope["auth"]["expires_at"])
                 - datetime.now(timezone.utc)).total_seconds()
    deadline = min(started + scope["request"]["limits"]["seconds"],
                   time.monotonic() + remaining)
    candidate = bounded_call(selection_worker, (scope, deadline), deadline)
    return accept_candidate(scope, candidate, deadline)


def _synthetic_read(path, expected):
    if not (isinstance(expected, str) and SHA256.fullmatch(expected)):
        raise IntegrationError("synthetic spec SHA-256 differs")
    path = Path(path)
    if not (path.is_absolute() and path.is_file() and not path.is_symlink()
            and path.stat().st_size <= MAX_SYNTHETIC_SPEC_BYTES):
        raise IntegrationError("synthetic spec path/size differs")
    data = path.read_bytes()
    if hashlib.sha256(data).hexdigest() != expected:
        raise IntegrationError("synthetic spec SHA-256 mismatch")
    payload = json.loads(data)
    if bridge_canonical(payload) != data:
        raise IntegrationError("synthetic spec is not canonical JSON")
    return payload


def synthetic_filter_run(spec):
    if not (isinstance(spec, dict) and set(spec) == {
        "schema", "contract_id", "a_manifest_sha256", "a_parent_logs",
        "a_filter_binding", "parents", "max_seconds", "max_output_bytes",
    }):
        raise IntegrationError("synthetic action fields differ")
    if spec["schema"] != SYNTHETIC_SCHEMA or spec["contract_id"] != CONTRACT_ID:
        raise IntegrationError("synthetic action schema/contract differs")
    if not (type(spec["max_seconds"]) is int and 1 <= spec["max_seconds"] <= 120
            and type(spec["max_output_bytes"]) is int
            and 1 <= spec["max_output_bytes"] <= (8 << 20)):
        raise IntegrationError("synthetic action limits differ")
    request = {
        "data_artifacts": {"A": {"inputs": {
            "sha256": spec["a_manifest_sha256"],
            "parent_logs": spec["a_parent_logs"],
        }}},
        "a_filter_binding": spec["a_filter_binding"],
    }
    rows = []
    for item in spec["parents"]:
        if not (isinstance(item, dict)
                and set(item) == {"parent_log", "rows"}
                and isinstance(item["rows"], list)):
            raise IntegrationError("synthetic parent entry differs")
        rows.append((item["parent_log"], item["rows"]))
    deadline = time.monotonic() + spec["max_seconds"]
    filtered, provenance = filter_a_for_k(request, iter(rows), deadline)
    result = []
    for parent, parent_rows in filtered:
        result.append({"parent_log": parent,
                       "record_ids": [row["record_id"] for row in parent_rows]})
    report = {
        "schema": SYNTHETIC_REPORT_SCHEMA,
        "contract_id": CONTRACT_ID,
        "status": "SYNTHETIC_FILTER_WIRING_PASS",
        "actual_K_computed": False,
        "actual_K_frozen": False,
        "filter_provenance": provenance,
        "filtered_parents": result,
    }
    encoded = bridge_canonical(report)
    if len(encoded) > spec["max_output_bytes"]:
        raise IntegrationError("synthetic report exceeds output limit")
    return encoded


def synthetic_parser():
    result = argparse.ArgumentParser(description="Run synthetic real-filter wiring")
    result.add_argument("--spec", type=Path, required=True)
    result.add_argument("--spec-sha256", required=True)
    return result


def production_parser():
    imports = _production_imports()
    parser = argparse.ArgumentParser(description=__doc__)
    imports["add_control_arguments"](parser)
    for key in ("preregistration", "decision"):
        parser.add_argument("--" + key, type=Path, required=True)
        parser.add_argument("--" + key + "-sha256", required=True)
    parser.add_argument("--output", type=Path, required=True)
    return parser


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] == "synthetic-filter":
        try:
            args = synthetic_parser().parse_args(argv[1:])
            spec = _synthetic_read(args.spec, args.spec_sha256)
            encoded = synthetic_filter_run(spec)
        except (IntegrationError, KeyError, TypeError, ValueError, OSError,
                json.JSONDecodeError) as exc:
            print(str(exc), file=sys.stderr)
            return 2
        sys.stdout.buffer.write(encoded)
        return 0
    imports = _production_imports()
    args = production_parser().parse_args(argv)
    extras = {key: (getattr(args, key), getattr(args, key + "_sha256"))
              for key in ("preregistration", "decision")}
    try:
        result = production_run(imports["argument_entries"](args), extras,
                                args.output)
    except (imports["BoundaryError"], IntegrationError, KeyError, ValueError,
            OSError) as exc:
        print(str(exc), file=sys.stderr)
        return 2
    sys.stdout.buffer.write(imports["canonical"](result))
    return result["exit_code"]


if __name__ == "__main__":
    raise SystemExit(main())


