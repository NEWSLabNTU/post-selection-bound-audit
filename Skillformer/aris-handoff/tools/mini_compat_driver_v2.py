"""MINI_ENGINEERING compatibility smoke driver v2; not a formal R03 entry.

Reads at most three input-only records from the single nuPlan-mini engineering
pilot parent selected by the recorded rule (first in sorted order among pilot
parents that are in no run03 role and not in the historical 100). It reuses
the reviewed R03 v3 timeline, nearest_grid_v3, processor and input functions
unchanged, and has no role, target, future, training, K or formal-artifact
capability. The output is one summary of shapes, bytes, timings, memory and
environment, labelled EXPLORATORY_MINI_COMPATIBILITY; formal tools must not
consume it.

v2 (review 057): every check runs in the parent before spawn; the exact output
directory is claimed there; the approved shard set is bound by count, regular
file, realpath and size/mtime; ledger/CSV contents are validated; code identity
is re-verified in the child; summary.json appears only after supervisor success.
"""
from __future__ import annotations

import argparse
import csv
import io
import json
import math
import os
import platform
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

from formal_data_boundary_v3 import PARENT, BoundaryError, Scope, canonical, digest, read_verified, require
from formal_data_extract_v3 import anchors, input_row
from formal_data_supervisor_v3 import bounded_call
from formal_nuplan_source_v3 import NuPlanInputs, make_processor
from formal_time_grid_v3 import sample_grid, validate_times

NAMESPACE = "MINI_ENGINEERING"
LABEL = "EXPLORATORY_MINI_COMPATIBILITY"
AUTHORIZATION_KEY = "mini_compat_smoke"
CONTROLS = ("policy", "request", "exposure", "parents")
TOOLS = Path(__file__).resolve().parent
REUSED_CODE = frozenset({
    "mini_compat_driver_v2.py", "formal_data_boundary_v3.py", "formal_data_extract_v3.py",
    "formal_data_load_v3.py", "formal_data_supervisor_v3.py", "formal_nuplan_source_v3.py",
    "formal_nuplan_sql_v3.py", "formal_nuplan_processor_v3.py", "formal_time_grid_v3.py"})
REQUEST_KEYS = frozenset({
    "schema", "namespace", "parent_log", "parent_shard_count", "db_files", "map_files", "map_metadata",
    "map_version", "processor_sources", "processor_config", "sampling_rule", "max_records", "max_seconds",
    "output_dir", "code_sha256"})
DB_KEYS = frozenset({"path", "size_bytes", "mtime_ns", "parent_log", "map_name"})
PACKAGES = ("numpy", "torch", "nuplan-devkit", "pyogrio", "geopandas", "shapely")
MAX_RECORDS = 3
MAX_SECONDS = 600


def verify_code(code):
    """Bound files must be the ones actually loaded from the tools directory."""
    require(set(code) == REUSED_CODE, "mini code binding differs")
    for name, expected in sorted(code.items()):
        module = sys.modules.get(name[:-3])
        loaded = Path(__file__) if name == Path(__file__).name else Path(getattr(module, "__file__", None) or ".")
        require(loaded.resolve() == TOOLS / name, "loaded module is not the verified tools file: " + name)
        read_verified(TOOLS / name, expected)


def eligible_parents(exposure, parents_csv):
    require(exposure.get("schema") == "skillformer_p0_history_exposure_v1", "exposure ledger schema differs")
    pilot = exposure["engineering_pilot_parents"]
    source = exposure["historical_exclusion_source"]
    historical = source["excluded_parents"]
    require(len(set(pilot)) == len(pilot) == exposure["engineering_pilot_parent_count"],
            "pilot exposure ledger is inconsistent")
    require(len(set(historical)) == len(historical) == source["excluded_parent_count"],
            "historical exclusion list is inconsistent")
    rows = list(csv.DictReader(io.StringIO(parents_csv.decode("utf-8-sig"))))
    ids = [row.get("recording_id") or "" for row in rows]
    require(rows and len(set(ids)) == len(ids) and all(row.get("role") in {"D0", "V0", "A", "B"} for row in rows),
            "parents CSV is empty, duplicated or has an invalid role")
    require(all(PARENT.fullmatch(name or "") for name in list(pilot) + list(historical) + ids),
            "parent name format differs")
    return sorted(set(pilot) - set(ids) - set(historical))


def validate_db(row, parent, map_files):
    require(isinstance(row, dict) and set(row) == DB_KEYS, "DB entry fields differ")
    path = Path(row["path"])
    require(row["parent_log"] == parent and path.is_absolute() and path.suffix == ".db"
            and path.name.startswith(parent + "_") and not path.is_symlink() and path.is_file()
            and Path(os.path.realpath(path)).name.startswith(parent + "_"),
            "DB is not an explicit regular file of the mini parent")
    require(type(row["size_bytes"]) is int and row["size_bytes"] > 0 and type(row["mtime_ns"]) is int,
            "DB size/mtime missing")
    info = path.stat()
    require(info.st_size == row["size_bytes"] and info.st_mtime_ns == row["mtime_ns"],
            "DB size/mtime differs from the request")
    require(row["map_name"] in map_files, "DB map is outside the map whitelist")


def validate_request(data, hashes):
    """Every check runs in the parent, before any child, source, map or DB content is opened."""
    policy, request, exposure = (json.loads(data[name]) for name in ("policy", "request", "exposure"))
    require(all(isinstance(value, dict) for value in (policy, request, exposure)), "controls must be JSON objects")
    auth = policy.get(AUTHORIZATION_KEY, {})
    require(auth.get("authorized") is True and auth.get("request_sha256") == hashes["request"],
            "exact mini request is not authorized")
    require(auth.get("control_sha256") == {name: hashes[name] for name in ("exposure", "parents")},
            "mini authorization binds different exposure/parent controls")
    expiry = datetime.fromisoformat(auth.get("expires_at", ""))
    require(expiry.tzinfo is not None and datetime.now(timezone.utc) < expiry, "mini authorization expired")
    require(set(request) == REQUEST_KEYS, "mini request has missing or extra fields")
    require(request["schema"] == "skillformer_mini_compat_request_v2" and request["namespace"] == NAMESPACE
            and request["sampling_rule"] == "nearest_grid_v3", "not a MINI_ENGINEERING nearest_grid_v3 request")
    require(auth.get("code_sha256") == request["code_sha256"], "mini code binding differs")
    verify_code(request["code_sha256"])
    parent = request["parent_log"]
    eligible = eligible_parents(exposure, data["parents"])
    require(eligible and parent == eligible[0], "parent is not the first eligible engineering-pilot parent")
    rows, count = request["db_files"], request["parent_shard_count"]
    require(type(count) is int and count == auth.get("parent_shard_count") and isinstance(rows, list)
            and len(rows) == count > 0 and len({str(row.get("path")) for row in rows}) == count,
            "DB list must be exactly the approved shard set")
    for row in rows:
        validate_db(row, parent, request["map_files"])
    budget, limit = request["max_records"], request["max_seconds"]
    require(type(budget) is int and 1 <= budget <= MAX_RECORDS, "mini record budget must be 1-3")
    require(type(limit) in (int, float) and math.isfinite(limit) and 0 < limit <= MAX_SECONDS,
            "mini time budget must be (0, 600] s")
    output = Path(request["output_dir"])
    require(auth.get("output_dir") == request["output_dir"] and output.is_absolute() and output.parent.is_dir()
            and not output.exists(), "output must be the approved new directory")
    return Scope(NAMESPACE, (parent,), tuple(rows), request, dict(hashes), auth["expires_at"]), output


def record_summary(row, extracted, seconds, warmup):
    agents, matrix, agent_mask = (np.asarray(value) for value in extracted[:3])
    return {"anchor_timestamp_us": row["anchor_timestamp_us"], "record_id": row["record_id"],
            "agents_shape": list(agents.shape), "matrix_shape": list(matrix.shape),
            "agent_valid_points": int(agent_mask.sum()), "map_lanes": int(matrix.shape[0]),
            "formal_json_bytes": len(canonical(row)), "seconds": round(seconds, 6), "includes_warmup": warmup}


def peak_memory():
    try:
        for line in Path("/proc/self/status").read_text().splitlines():
            if line.startswith("VmHWM:"):
                return {"source": "VmHWM", "kib": int(line.split()[1])}
    except OSError:
        pass
    try:
        import resource
    except ImportError:
        return None
    return {"source": "ru_maxrss", "value": int(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss),
            "units": "KiB on Linux, bytes on macOS"}


def environment():
    from importlib import metadata
    versions = {}
    for name in PACKAGES:
        try:
            versions[name] = metadata.version(name)
        except metadata.PackageNotFoundError:
            versions[name] = None
    return {"python": platform.python_version(), "platform": platform.platform(), "packages": versions}


def _worker(scope, output, deadline, input_factory=None):
    child_started = time.perf_counter()
    verify_code(scope.request["code_sha256"])
    require(output.is_dir() and not any(output.iterdir()), "claimed output directory must be empty")
    parent, budget = scope.parents[0], scope.request["max_records"]

    def check_limits():
        scope.check_live()
        require(time.monotonic() < deadline, "mini time budget exceeded")

    started = time.perf_counter()
    inputs = NuPlanInputs(scope, make_processor(scope.request)) if input_factory is None else input_factory(scope)
    setup_seconds = time.perf_counter() - started
    check_limits()
    started = time.perf_counter()
    frames = inputs.timeline(parent)
    timeline_seconds = time.perf_counter() - started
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
        extracted = inputs.read_inputs(anchor, history)
        row = input_row(parent, anchor, history, extracted)
        records.append(record_summary(row, extracted, time.perf_counter() - started, warmup=not records))
    for item in scope.db_files:
        scope.check_db(item)
    summary = {"schema": "skillformer_mini_compat_summary_v2", "label": LABEL, "namespace": NAMESPACE,
               "parent_log": parent, "db_basenames": [Path(item["path"]).name for item in scope.db_files],
               "shard_count": len(scope.db_files), "timeline_frames": len(frames),
               "timeline_first_last_us": [frames[0]["timestamp_us"], frames[-1]["timestamp_us"]] if frames else None,
               "records": records, "skipped_grid_points": skipped,
               "setup_seconds": round(setup_seconds, 6), "timeline_seconds": round(timeline_seconds, 6),
               "child_elapsed_seconds": round(time.perf_counter() - child_started, 6),
               "peak_memory": peak_memory(), "environment": environment(),
               "control_sha256": scope.input_hashes, "code_sha256": scope.request["code_sha256"],
               "future_pose_values_or_targets_read": False,
               "timeline_metadata_note": "the timeline reads every lidar/ego_pose timestamp of the listed shards, "
                                         "as formal A does; no future pose value, target or label is read",
               "numeric_arrays_saved": False, "formal_use": "forbidden; engineering compatibility evidence only"}
    check_limits()
    data = canonical(summary)
    (output / "summary.json.partial").write_bytes(data)
    return {"records": len(records), "skipped": len(skipped), "summary_sha256": digest(data)}


def run(entries, input_factory=None):
    started = time.monotonic()
    data = {name: read_verified(*entries[name]) for name in CONTROLS}
    hashes = {name: entries[name][1] for name in CONTROLS}
    scope, output = validate_request(data, hashes)
    deadline = started + scope.request["max_seconds"]
    output.mkdir()  # Atomic claim: a repeated or concurrent attempt is refused before any data access.
    result = bounded_call(_worker, (scope, output, deadline, input_factory), deadline)
    partial = output / "summary.json.partial"
    require(digest(partial.read_bytes()) == result["summary_sha256"], "summary differs from the child report")
    partial.rename(output / "summary.json")
    return result


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    for name in CONTROLS:
        parser.add_argument("--" + name, nargs=2, metavar=("PATH", "SHA256"), required=True)
    args = parser.parse_args(argv)
    try:
        report = run({name: tuple(getattr(args, name)) for name in CONTROLS})
    except (BoundaryError, KeyError, ValueError, TypeError, OSError) as exc:
        print(type(exc).__name__ + ": " + str(exc), file=sys.stderr)
        return 2
    sys.stdout.buffer.write(canonical(report))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
