"""MINI_ENGINEERING compatibility smoke driver; not a formal R03 entry.

Reads at most three input-only records from the single nuPlan-mini engineering
pilot parent selected by the recorded rule (first in sorted order among pilot
parents that are in no run03 role and not in the historical 100). It reuses
the reviewed R03 v3 timeline, nearest_grid_v3, processor and input functions
unchanged. It has no role, target, future, training, K or formal-artifact
capability. The output is one summary of shapes, validity, bytes, time and
memory, labelled EXPLORATORY_MINI_COMPATIBILITY; formal tools must not consume it.
"""
from __future__ import annotations

import argparse
import csv
import io
import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

from formal_data_boundary_v3 import BoundaryError, Scope, canonical, digest, read_verified, require
from formal_data_extract_v3 import anchors, input_row
from formal_data_supervisor_v3 import bounded_call
from formal_nuplan_source_v3 import NuPlanInputs, make_processor
from formal_time_grid_v3 import sample_grid, validate_times

NAMESPACE = "MINI_ENGINEERING"
LABEL = "EXPLORATORY_MINI_COMPATIBILITY"
AUTHORIZATION_KEY = "mini_compat_smoke"
CONTROLS = ("policy", "request", "exposure", "parents")
REUSED_CODE = frozenset({
    "mini_compat_driver_v1.py", "formal_data_boundary_v3.py", "formal_data_extract_v3.py",
    "formal_data_load_v3.py", "formal_data_supervisor_v3.py", "formal_nuplan_source_v3.py",
    "formal_nuplan_sql_v3.py", "formal_nuplan_processor_v3.py", "formal_time_grid_v3.py"})
MAX_RECORDS = 3
MAX_SECONDS = 600


def eligible_parents(exposure, parents_csv):
    pilot = exposure["engineering_pilot_parents"]
    require(len(set(pilot)) == len(pilot) == exposure["engineering_pilot_parent_count"],
            "pilot exposure ledger is inconsistent")
    roles = {row["recording_id"] for row in csv.DictReader(io.StringIO(parents_csv.decode("utf-8-sig")))}
    historical = set(exposure["historical_exclusion_source"]["excluded_parents"])
    return sorted(set(pilot) - roles - historical)


def validate_request(data, hashes, output):
    """All checks run before any source, map or DB is opened."""
    policy, request, exposure = (json.loads(data[name]) for name in ("policy", "request", "exposure"))
    auth = policy.get(AUTHORIZATION_KEY, {})
    require(auth.get("authorized") is True and auth.get("request_sha256") == hashes["request"],
            "exact mini request is not authorized")
    require(auth.get("control_sha256") == {name: hashes[name] for name in ("exposure", "parents")},
            "mini authorization binds different exposure/parent controls")
    expiry = datetime.fromisoformat(auth.get("expires_at", ""))
    require(expiry.tzinfo is not None and datetime.now(timezone.utc) < expiry, "mini authorization expired")
    code = auth.get("code_sha256", {})
    require(set(code) == REUSED_CODE and request.get("code_sha256") == code, "mini code binding differs")
    for name, expected in sorted(code.items()):
        read_verified(Path(__file__).resolve().parent / name, expected)
    require(request.get("schema") == "skillformer_mini_compat_request_v1" and request.get("namespace") == NAMESPACE,
            "not a MINI_ENGINEERING request")
    parent = request.get("parent_log")
    eligible = eligible_parents(exposure, data["parents"])
    require(eligible and parent == eligible[0], "parent is not the first eligible engineering-pilot parent")
    rows = request.get("db_files", [])
    require(rows and len({row["path"] for row in rows}) == len(rows), "DB paths missing/duplicated")
    for row in rows:
        path = Path(row["path"])
        require(row.get("parent_log") == parent and path.is_absolute() and path.suffix == ".db"
                and path.name.startswith(parent + "_"), "DB is not an explicit file of the mini parent")
        require(type(row.get("size_bytes")) is int and type(row.get("mtime_ns")) is int, "DB size/mtime missing")
        require(row.get("map_name") in request.get("map_files", {}), "DB map is outside the map whitelist")
    budget, limit = request.get("max_records"), request.get("max_seconds")
    require(type(budget) is int and 1 <= budget <= MAX_RECORDS, "mini record budget must be 1-3")
    require(type(limit) in (int, float) and 0 < limit <= MAX_SECONDS, "mini time budget must be (0, 600] s")
    output = Path(output)
    require(output.is_absolute() and str(output.parent) == auth.get("output_root") and output.parent.is_dir()
            and not output.exists(), "output must be a new directory directly under the approved root")
    return Scope(NAMESPACE, (parent,), tuple(rows), request, dict(hashes), auth["expires_at"]), output


def record_summary(row, seconds):
    agents, matrix = np.asarray(row["agents"], dtype=np.float32), np.asarray(row["matrix"], dtype=np.float32)
    agent_mask, map_mask = np.asarray(row["agent_valid_mask"]), np.asarray(row["map_valid_mask"])
    return {"anchor_timestamp_us": row["anchor_timestamp_us"], "record_id": row["record_id"],
            "agents_shape": list(agents.shape), "matrix_shape": list(matrix.shape),
            "agent_valid_points": int(agent_mask.sum()), "map_valid_points": int(map_mask.sum()),
            "all_finite": bool(np.isfinite(agents).all() and np.isfinite(matrix).all()),
            "formal_json_bytes": len(canonical(row)), "seconds": round(seconds, 6)}


def peak_rss_kib():
    try:
        import resource
    except ImportError:
        return None
    return int(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)


def _worker(scope, output, deadline, input_factory=None):
    inputs = NuPlanInputs(scope, make_processor(scope.request)) if input_factory is None else input_factory(scope)
    parent, budget = scope.parents[0], scope.request["max_records"]

    def check_limits():
        scope.check_live()
        require(time.monotonic() < deadline, "mini time budget exceeded")

    check_limits()
    frames = inputs.timeline(parent)
    records, skipped = [], []
    for desired, anchor in anchors(frames):
        check_limits()
        if len(records) == budget:
            break
        history = None if anchor is None else sample_grid(
            frames, range(anchor["timestamp_us"] - 2000000, anchor["timestamp_us"], 100000))
        reason = "missing_anchor_grid" if anchor is None else validate_times(anchor, history=history or [])
        if reason is not None:
            skipped.append({"grid_timestamp_us": desired, "reason": reason})
            continue
        started = time.perf_counter()
        row = input_row(parent, anchor, history, inputs.read_inputs(anchor, history))
        records.append(record_summary(row, time.perf_counter() - started))
    for item in scope.db_files:
        scope.check_db(item)
    summary = {"schema": "skillformer_mini_compat_summary_v1", "label": LABEL, "namespace": NAMESPACE,
               "parent_log": parent, "timeline_frames": len(frames), "records": records,
               "skipped_grid_points": skipped, "peak_rss_kib": peak_rss_kib(),
               "control_sha256": scope.input_hashes, "code_sha256": scope.request["code_sha256"],
               "future_or_target_read": False, "numeric_arrays_saved": False,
               "formal_use": "forbidden; engineering compatibility evidence only"}
    check_limits()
    output.mkdir()
    (output / "summary.json").write_bytes(canonical(summary))
    return {"records": len(records), "skipped": len(skipped), "summary_sha256": digest(canonical(summary))}


def run(entries, output, input_factory=None):
    started = time.monotonic()
    data = {name: read_verified(*entries[name]) for name in CONTROLS}
    hashes = {name: entries[name][1] for name in CONTROLS}
    scope, output = validate_request(data, hashes, output)
    deadline = started + scope.request["max_seconds"]
    return bounded_call(_worker, (scope, output, deadline, input_factory), deadline)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    for name in CONTROLS:
        parser.add_argument("--" + name, nargs=2, metavar=("PATH", "SHA256"), required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args(argv)
    try:
        report = run({name: tuple(getattr(args, name)) for name in CONTROLS}, args.output)
    except (BoundaryError, KeyError, ValueError, OSError) as exc:
        print(str(exc), file=sys.stderr)
        return 2
    sys.stdout.buffer.write(canonical(report))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
