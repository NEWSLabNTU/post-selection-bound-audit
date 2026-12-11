"""Build one scale-out batch bundle locally: requests, controls and the driver plan.

Writes files only under a new local directory; it connects to nothing, opens no DB, map
or array, and uploads nothing.  Each parent gets the extraction request and control
policy the real extractor reads, plus the worker request.  Every value that the worker
and driver later compare is derived here from the accepted stat and map reports, so a
bundle that this tool can build is one those checks should accept.  The control policy
keeps the template's execution meaning: its candidate field is a label that the extractor
does not check.  The driver's batch gate and the user's approval are what stop it being
used; building one authorizes nothing.  The worker creates the batch's attempt directory.
"""
from __future__ import annotations

import csv
import hashlib
import io
import json
import os
import re
import sys
from pathlib import Path, PurePosixPath

import formal_extraction_ledger_v2 as ledger_v2
import formal_scaleout_driver_v11 as driver
import formal_scaleout_remote_worker_v11 as worker
from formal_frozen_parents_v1 import load_frozen_parents, role_parents


SOURCE_KEYS = frozenset({
    "schema", "local_work_root", "parents_csv", "freeze", "contract", "stat_report", "map_reports",
    "template_request", "template_policy", "remote_tools", "remote_controls", "remote_stat_report",
    "remote_map_reports", "map_recheck_request_sha256",
})
BATCH_KEYS = frozenset({
    "schema", "batch_id", "role", "parents", "role_ledger", "clock_offset_measurement",
    "true_start_deadline_utc", "true_next_mainline_action_utc", "mainline_time_clock_basis",
    "server_clock_offset_seconds", "policy_expires_at", "created_at_utc",
})
REMOTE_TOOL_KEYS = frozenset({"python", "worker", "supervisor", "receipt", "extractor"})
BATCH_ID = re.compile(r"[a-z0-9][a-z0-9_]{0,40}")
ROLES = ("D0", "V0", "A")
CANDIDATE_STATUS = "PROPOSED_CONTROL_ONLY_NOT_CURRENT_EXECUTION_AUTHORIZATION"


class Refused(ValueError):
    pass


def require(condition, message):
    if not condition:
        raise Refused(message)


def sha256_file(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def pin_file(path):
    return {"path": str(path), "sha256": sha256_file(path)}


def read_pinned(pin, what):
    path = Path(pin["path"])
    require(path.is_absolute() and path.is_file() and not path.is_symlink(), what + " is not a plain file")
    raw = path.read_bytes()
    require(hashlib.sha256(raw).hexdigest() == pin["sha256"], what + " SHA differs")
    return raw


def write_new(path, raw):
    with open(path, "xb") as handle:
        handle.write(raw)
    return pin_file(path)


def posix_under(value, root, what):
    """A server path as text: the local OS must not reinterpret or normalize it."""
    require(isinstance(value, str) and value.startswith(root + "/")
            and driver.SAFE_REMOTE_TOKEN.fullmatch(value) is not None
            and "/../" not in value and "/./" not in value and not value.endswith("/"),
            what + " is not a safe path under the server work root")
    return value


def validate_sources(sources):
    require(isinstance(sources, dict) and set(sources) == SOURCE_KEYS
            and sources["schema"] == "skillformer_scaleout_batch_sources_v1", "sources fields differ")
    require(set(sources["remote_tools"]) == REMOTE_TOOL_KEYS, "remote tool fields differ")
    require(set(sources["map_reports"]) == set(sources["remote_map_reports"])
            == set(sources["map_recheck_request_sha256"]), "map report cities differ")
    for city, pin in sources["map_reports"].items():
        require(sources["remote_map_reports"][city]["sha256"] == pin["sha256"],
                "local and server map report SHA differ: " + city)
    require(sources["remote_stat_report"]["sha256"] == sources["stat_report"]["sha256"],
            "local and server stat report SHA differ")
    require(set(sources["remote_controls"]) == {"freeze", "parents", "contract"}, "remote control fields differ")
    for name in ("freeze", "contract"):
        require(sources["remote_controls"][name]["sha256"] == sources[name]["sha256"],
                "local and server control SHA differ: " + name)
    require(sources["remote_controls"]["parents"]["sha256"] == sources["parents_csv"]["sha256"],
            "local and server parents.csv SHA differ")


def validate_batch(batch, frozen, ledger):
    require(isinstance(batch, dict) and set(batch) == BATCH_KEYS
            and batch["schema"] == "skillformer_scaleout_batch_spec_v1", "batch fields differ")
    require(isinstance(batch["batch_id"], str) and BATCH_ID.fullmatch(batch["batch_id"]) is not None,
            "batch id differs")
    role = batch["role"]
    require(role in ROLES, "role differs; B is never buildable")
    parents = batch["parents"]
    require(isinstance(parents, list) and parents and len(set(parents)) == len(parents), "parent list differs")
    require(all(frozen.get(parent, {}).get("role") == role for parent in parents),
            "a parent is outside the selected frozen role")
    require(ledger["role"] == role, "role ledger belongs to another role")
    states = {row["parent_log"]: row["state"] for row in ledger["entries"]}
    require(all(states.get(parent) == "NOT_STARTED" for parent in parents),
            "a parent is not NOT_STARTED in the role ledger")


def stat_rows(stat):
    parents = {row["parent_log"]: row for row in stat["parents"]}
    require(len(parents) == len(stat["parents"]), "stat report repeats a parent")
    return parents


def extraction_request(template, role, parent, stat_row, map_row, limits, frozen_row, recheck_sha):
    location = map_row["location"]
    require(frozen_row["archive"] == stat_row["archive"] and frozen_row["city"] == stat_row["city"]
            and frozen_row["db_shards"] == stat_row["shard_count"] == len(stat_row["db_files"]),
            "frozen parent differs from the stat report: " + parent)
    value = dict(template)
    value.update({
        "role": role, "parent_logs": [parent], "archive": stat_row["archive"],
        "targets": role in {"D0", "V0"}, "max_records": limits["max_records"],
        "all_registered_shards_included": True,
        "hard_limit_inputs": {"shard_bytes": limits["shard_bytes"], "map_bytes": limits["map_bytes"]},
        "db_files": [{"map_name": location, "mtime_ns": row["mtime_ns"], "parent_log": parent,
                      "path": row["path"], "size_bytes": row["size_bytes"]}
                     for row in sorted(stat_row["db_files"], key=lambda item: item["path"])],
        "map_files": {location: {"mtime_ns": map_row["mtime_ns"], "path": map_row["path"],
                                 "size_bytes": map_row["size_bytes"], "version": map_row["version"]}},
        "map_recheck_request_sha256": recheck_sha,
        "map_recheck_required_status": "PASS_RECORDED_REVIEW_101_AND_CITY_RESULT",
    })
    return value


def control_policy(template, request_sha, role, expires_at):
    value = json.loads(json.dumps(template))
    value["candidate_status"] = CANDIDATE_STATUS
    value["formal_data_extraction"].update(
        {"request_sha256": request_sha, "roles": [role], "expires_at": expires_at})
    return value


def worker_request(sources, batch, parent, limits, stat_map_pins, extraction_pins, control_sha, work):
    attempt = PurePosixPath(work) / "runs" / batch["batch_id"] / parent
    role_dir = attempt / "formal_output" / batch["role"]
    evidence = {name: str(attempt / filename) for name, filename in (
        ("supervisor_receipt", "supervisor_receipt.json"), ("stdout", "stdout.bin"), ("stderr", "stderr.bin"),
        ("gnu_time", "gnu_time.txt"), ("exit_code", "supervisor_exit_code.txt"))}
    tools = sources["remote_tools"]
    value = {
        "schema": "skillformer_scaleout_remote_worker_request_v6", "contract_id": worker.CONTRACT,
        "role": batch["role"], "parent_log": parent, "attempt_id": batch["batch_id"] + "-" + parent,
        "work_root": work, "attempt_root": str(attempt), "role_output_dir": str(role_dir),
        "expected_limits": {key: limits[key] for key in worker.LIMIT_KEYS},
        "evidence": evidence, "stat_report": stat_map_pins["stat"], "map_report": stat_map_pins["map"],
        "control_sha256": control_sha, "parent_receipt_tool": tools["receipt"],
        "supervisor_tool": tools["supervisor"], "extraction_tool": tools["extractor"],
        "extraction_controls": extraction_pins, "gates": worker.GATES,
        "true_start_deadline_utc": batch["true_start_deadline_utc"],
        "true_next_mainline_action_utc": batch["true_next_mainline_action_utc"],
        "mainline_time_clock_basis": batch["mainline_time_clock_basis"],
        "server_clock_offset_seconds": batch["server_clock_offset_seconds"],
        "clock_safety_margin_seconds": worker.CLOCK_SAFETY_MARGIN_SECONDS,
        "disk_reserve_bytes": worker.FIXED_DISK_RESERVE_BYTES, "created_at_utc": batch["created_at_utc"],
    }
    value["extraction_argv"] = worker.expected_extraction_argv(
        value, limits, PurePosixPath(work), attempt, role_dir, evidence)
    return value


def build(sources, batch, output_dir, work=driver.transport.WORK):
    """Build into a new ``output_dir``; returns the plan pin and the upload list."""
    validate_sources(sources)
    work_root = Path(sources["local_work_root"])
    output_dir = Path(output_dir)
    require(output_dir.is_absolute() and output_dir.parent.is_dir() and not os.path.lexists(output_dir),
            "output directory must be new")
    require(os.path.commonpath((str(output_dir), str(work_root))) == str(work_root),
            "output directory is outside the local work root")
    frozen = load_frozen_parents(sources["parents_csv"], str(work_root), require)
    ledger_pin = batch.get("role_ledger") if isinstance(batch, dict) else None
    require(isinstance(ledger_pin, dict), "role ledger pin differs")
    ledger = ledger_v2.validate_ledger_chain(ledger_pin["path"], ledger_pin["sha256"])
    validate_batch(batch, frozen, ledger)
    require(ledger["parents_sha256"] == sources["parents_csv"]["sha256"]
            and ledger["freeze_sha256"] == sources["freeze"]["sha256"], "role ledger controls differ")
    require(ledger["parents_sha256"] == driver.sha256_file(sources["parents_csv"]["path"]),
            "parents.csv differs from the ledger")
    stat = json.loads(read_pinned(sources["stat_report"], "stat report"))
    stats = stat_rows(stat)
    map_reports = {city: json.loads(read_pinned(pin, "map report " + city))
                   for city, pin in sources["map_reports"].items()}
    template = json.loads(read_pinned(sources["template_request"], "template request"))
    template_policy = json.loads(read_pinned(sources["template_policy"], "template policy"))
    tools = sources["remote_tools"]
    for name in ("worker", "supervisor", "receipt", "extractor"):
        posix_under(tools[name]["path"], work, "remote " + name)
    posix_under(tools["python"], work, "remote python")
    output_dir.mkdir()
    remote_root = "%s/requests/%s" % (work, batch["batch_id"])
    uploads, jobs = [], []
    for parent in batch["parents"]:
        require(parent in stats, "parent is absent from the stat report")
        row = stats[parent]
        require(row["role"] == batch["role"], "stat role differs: " + parent)
        city = row["city"]
        require(city in map_reports, "city has no accepted map report: " + city)
        map_row = map_reports[city]["map"]
        limits = driver.derive_limits(batch["role"], frozen[parent]["grid_points"],
                                      row["total_size_bytes"], map_row["size_bytes"])
        request_value = extraction_request(template, batch["role"], parent, row, map_row, limits,
                                           frozen[parent], sources["map_recheck_request_sha256"][city])
        worker.validate_scope_against_reports(request_value, stat, map_reports[city], batch["role"], parent, limits)
        local = output_dir / parent
        local.mkdir()
        request_pin = write_new(local / "extraction_request.json", worker.canonical(request_value))
        policy_pin = write_new(local / "control_policy.json", worker.canonical(
            control_policy(template_policy, request_pin["sha256"], batch["role"], batch["policy_expires_at"])))
        remote_dir = "%s/%s" % (remote_root, parent)
        controls = {"policy": {"path": remote_dir + "/control_policy.json", "sha256": policy_pin["sha256"]},
                    "request": {"path": remote_dir + "/extraction_request.json", "sha256": request_pin["sha256"]},
                    "freeze": sources["remote_controls"]["freeze"],
                    "parents": sources["remote_controls"]["parents"],
                    "contract": sources["remote_controls"]["contract"]}
        control_sha = {name: controls[name]["sha256"] for name in worker.CONTROL_NAMES}
        pins = {"stat": sources["remote_stat_report"], "map": sources["remote_map_reports"][city]}
        worker_value = worker_request(sources, batch, parent, limits, pins, controls, control_sha, work)
        worker_pin = write_new(local / "worker_request.json", worker.canonical(worker_value))
        remote_worker_request = {"path": remote_dir + "/worker_request.json", "sha256": worker_pin["sha256"]}
        for name, pin in (("extraction_request.json", request_pin), ("control_policy.json", policy_pin),
                          ("worker_request.json", worker_pin)):
            uploads.append({"local": pin["path"], "remote": remote_dir + "/" + name, "sha256": pin["sha256"]})
        jobs.append({"parent_log": parent, "attempt_id": worker_value["attempt_id"],
                     "request_sha256": request_pin["sha256"], "policy_sha256": policy_pin["sha256"],
                     "worker_request": remote_worker_request})
    plan = {"schema": "skillformer_scaleout_batch_plan_v6", "contract_id": driver.CONTRACT, "role": batch["role"],
            "work_root": str(work_root), "parents_csv": sources["parents_csv"],
            "freeze_sha256": sources["freeze"]["sha256"], "stat_report": sources["stat_report"],
            "map_reports": sources["map_reports"], "role_ledger": ledger_pin, "jobs": jobs,
            "gates": driver.GATE_VALUES, "true_start_deadline_utc": batch["true_start_deadline_utc"],
            "true_next_mainline_action_utc": batch["true_next_mainline_action_utc"],
            "mainline_time_clock_basis": batch["mainline_time_clock_basis"],
            "server_clock_offset_seconds": batch["server_clock_offset_seconds"],
            "clock_safety_margin_seconds": driver.CLOCK_SAFETY_MARGIN_SECONDS,
            "clock_offset_measurement": batch["clock_offset_measurement"],
            "remote_worker": {"python": tools["python"], "path": tools["worker"]["path"],
                              "sha256": tools["worker"]["sha256"]},
            "disk_reserve_bytes": 8 * driver.GIB, "created_at_utc": batch["created_at_utc"]}
    plan_pin = write_new(output_dir / "plan.json", driver.canonical(plan))
    upload_pin = write_new(output_dir / "upload_list.json", worker.canonical(
        {"schema": "skillformer_scaleout_batch_upload_list_v1", "batch_id": batch["batch_id"], "files": uploads}))
    return {"plan": plan_pin, "upload_list": upload_pin, "jobs": len(jobs)}


def new_role_ledger(sources, role, directory, created_at):
    """The one full-role ledger, revision 0; every frozen parent starts NOT_STARTED."""
    require(role in ROLES, "role differs; B is never buildable")
    frozen = load_frozen_parents(sources["parents_csv"], sources["local_work_root"], require)
    directory = Path(directory)
    directory.mkdir()
    plan = {"schema": "skillformer_extraction_ledger_plan_v2", "contract_id": driver.CONTRACT, "role": role,
            "freeze_sha256": sources["freeze"]["sha256"], "parents_sha256": sources["parents_csv"]["sha256"],
            "parents": role_parents(frozen, role), "created_at_utc": created_at}
    plan_pin = write_new(directory / "ledger_plan.json", driver.canonical(plan))
    output = directory / "ledger_revision_000000.json"
    ledger_v2.init(plan_pin["path"], plan_pin["sha256"], str(output))
    return pin_file(output)


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    try:
        require(len(argv) == 3, "usage: formal_scaleout_batch_builder_v2.py SOURCES BATCH_SPEC OUTPUT_DIR")
        sources = json.loads(Path(argv[0]).read_bytes())
        batch = json.loads(Path(argv[1]).read_bytes())
        print(json.dumps(build(sources, batch, argv[2]), sort_keys=True))
        return 0
    except (Refused, driver.Refused, worker.Refused, OSError, ValueError, KeyError, TypeError) as exc:
        print("REFUSED: %s: %s" % (type(exc).__name__, exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
