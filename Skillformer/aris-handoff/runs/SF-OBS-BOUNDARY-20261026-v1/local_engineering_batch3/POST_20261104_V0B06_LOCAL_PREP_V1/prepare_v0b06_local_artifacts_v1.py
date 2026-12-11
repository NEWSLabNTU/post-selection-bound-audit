"""Prepare the local-only v0b06 normal V0 bundle and review package.

No network, real-policy mutation, initialization, or authorization is performed.
The maximum lexicographic prefix of the fixed 65 NOT_STARTED parents that fits
the reviewed 1 MiB control-upload ceiling is found with preparer v6 itself.
"""
from __future__ import annotations

import csv
import hashlib
import importlib.util
import json
import math
import shutil
import tempfile
from collections import Counter
from datetime import datetime
from pathlib import Path


HERE = Path(__file__).resolve().parent
ENGINEERING = HERE.parent
HANDOFF = HERE.parents[3]
TOOLS = HANDOFF / "tools"
BATCHES = ENGINEERING / "SCALEOUT_BATCHES_20261031"
LEDGER = BATCHES / "ledgers" / "V0" / "ledger_revision_000136.json"
SOURCES = BATCHES / "batch_sources_v5.json"
SELECTION = (ENGINEERING / "POST_20261104_RECEIPT_V6_FIX_V1" /
             "V0_REMAINING_NORMAL_SELECTION_V1.json")
CLOCK = (ENGINEERING / "CLOCK_GENERIC_V1" /
         "scaleout_clock_remeasure_wk1103b" /
         "CLOCK_MEASURE_ATTEMPT1" / "clock_measurement.json")
PARENTS_CSV = (ENGINEERING.parent / "roles" / "role_allocation_run03" /
               "parents.csv")
BATCH_ID = "v0b06"
START = "2026-11-04T12:00:00+08:00"
NEXT = "2026-11-04T14:00:00+08:00"
CUTOFF = "2026-11-04T11:55:00+08:00"
EXPIRY = "2026-11-04T12:45:00+08:00"
RATIO = 1.35558785353449


def load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


preparer = load("v0b06_preparer_v6", TOOLS / "prepare_scaleout_batch_v6.py")
verifier = load("v0b06_verifier_v3", TOOLS / "validate_scaleout_bundle_v3.py")
static = load("v0b06_static_v3", TOOLS / "validate_scaleout_batch_static_v3.py")


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def canonical(value) -> bytes:
    return (json.dumps(value, sort_keys=True, separators=(",", ":"),
                       ensure_ascii=True) + "\n").encode("ascii")


def pretty(value) -> bytes:
    return (json.dumps(value, indent=2, ensure_ascii=False) + "\n").encode("utf-8")


def write_new(path: Path, raw: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("xb") as handle:
        handle.write(raw)


def request_spec(parents: list[str]) -> dict:
    return {
        "schema": "skillformer_scaleout_batch_request_spec_v1",
        "batch_id": BATCH_ID,
        "role": "V0",
        "parents": parents,
        "clock_offset_measurement": {"path": str(CLOCK), "sha256": sha(CLOCK)},
        "true_start_deadline_utc": START,
        "true_next_mainline_action_utc": NEXT,
        "mainline_time_clock_basis": "local",
        "policy_expires_at": EXPIRY,
    }


def trial_fits(parents: list[str], sources: dict, created_at: str) -> bool:
    with tempfile.TemporaryDirectory(prefix="v0b06_fit_", dir=HERE) as temp:
        root = Path(temp)
        ledger_dir = root / "ledgers" / "V0"
        ledger_dir.mkdir(parents=True)
        shutil.copy2(LEDGER, ledger_dir / LEDGER.name)
        try:
            preparer.prepare(request_spec(parents), sources, root=root,
                             created_at=created_at)
        except Exception as exc:
            if "control upload script exceeds its size limit" in str(exc):
                return False
            raise
        return (root / BATCH_ID / "control_upload.sh").stat().st_size <= (1 << 20)


def main() -> int:
    batch = BATCHES / BATCH_ID
    if batch.exists():
        raise RuntimeError("v0b06 already exists")
    ledger = json.loads(LEDGER.read_bytes())
    selection = json.loads(SELECTION.read_bytes())
    sources = json.loads(SOURCES.read_bytes())
    parents = sorted(row["parent_log"] for row in ledger["entries"]
                     if row["state"] == "NOT_STARTED")
    if parents != selection["normal_not_started_parents"] or len(parents) != 65:
        raise RuntimeError("fixed 65-parent NOT_STARTED selection differs")
    if any(row["parent_log"] in selection["deferred_failed_preserved_retries"]
           and row["state"] == "NOT_STARTED" for row in ledger["entries"]):
        raise RuntimeError("FAILED_PRESERVED parent leaked into normal selection")
    created_at = datetime.now().astimezone().isoformat()

    lo, hi, best = 1, len(parents), 0
    while lo <= hi:
        mid = (lo + hi) // 2
        if trial_fits(parents[:mid], sources, created_at):
            best = mid
            lo = mid + 1
        else:
            hi = mid - 1
    if best == 0:
        raise RuntimeError("even one parent exceeds upload ceiling")
    chosen = parents[:best]
    if best < len(parents) and trial_fits(parents[:best + 1], sources, created_at):
        raise RuntimeError("maximum-prefix search was not maximal")

    batch_request = HERE / "V0B06_BATCH_REQUEST_SPEC_V1.json"
    write_new(batch_request, pretty(request_spec(chosen)))
    preparer.prepare(request_spec(chosen), sources, root=BATCHES,
                     created_at=created_at)
    bundle = batch / "bundle"
    plan_path = bundle / "plan.json"
    plan = json.loads(plan_path.read_bytes())
    script = batch / "control_upload.sh"
    manifest = batch / "control_upload_manifest.json"
    if script.stat().st_size > (1 << 20):
        raise RuntimeError("actual upload exceeds 1 MiB")

    canonical_spec = {
        "schema": "skillformer_scaleout_batch_spec_v1",
        "batch_id": BATCH_ID,
        "role": "V0",
        "parents": chosen,
        "clock_offset_measurement": request_spec(chosen)["clock_offset_measurement"],
        "true_start_deadline_utc": START,
        "true_next_mainline_action_utc": NEXT,
        "mainline_time_clock_basis": "local",
        "server_clock_offset_seconds": plan["server_clock_offset_seconds"],
        "policy_expires_at": EXPIRY,
        "role_ledger": {"path": str(LEDGER), "sha256": sha(LEDGER)},
        "created_at_utc": plan["created_at_utc"],
    }
    canonical_path = HERE / "V0B06_CANONICAL_BATCH_SPEC_V1.json"
    write_new(canonical_path, canonical(canonical_spec))
    validation_spec = {
        "schema": "skillformer_scaleout_bundle_validation_spec_v2",
        "contract_id": "SF-OBS-BOUNDARY-20261026-v1",
        "batch_sources": {"path": str(SOURCES), "sha256": sha(SOURCES)},
        "batch_spec": {"path": str(canonical_path), "sha256": sha(canonical_path)},
        "plan": {"path": str(plan_path), "sha256": sha(plan_path)},
        "bundle_root": str(bundle),
        "upload_list": {"path": str(bundle / "upload_list.json"),
                        "sha256": sha(bundle / "upload_list.json")},
        "control_upload_script": {"path": str(script), "sha256": sha(script)},
        "control_upload_manifest": {"path": str(manifest), "sha256": sha(manifest)},
        "record_root": str(batch / "BATCH_EXTRACT_ATTEMPT1"),
        "max_local_evidence_path_length": 240,
        "created_at_utc": created_at,
    }
    validation_path = HERE / "V0B06_BUNDLE_VALIDATION_SPEC_V1.json"
    write_new(validation_path, canonical(validation_spec))
    verifier_out = HERE / "V0B06_BUNDLE_VALIDATION_RESULT_V1.json"
    static_out = HERE / "V0B06_STATIC_VALIDATION_RESULT_V1.json"
    verifier.validate(str(validation_path), sha(validation_path), str(verifier_out))
    static.validate(str(validation_path), sha(validation_path), str(static_out))

    with PARENTS_CSV.open("r", encoding="utf-8", newline="") as handle:
        rows = {row["recording_id"]: row for row in csv.DictReader(handle)}
    cities = Counter(rows[parent]["city"] for parent in chosen)
    totals = Counter()
    per_parent = []
    for parent in chosen:
        row = rows[parent]
        worker_request = json.loads((bundle / parent / "worker_request.json").read_bytes())
        limits = worker_request["expected_limits"]
        if worker_request["parent_receipt_tool"]["sha256"] != "03d37853e80be5528a71c34dc318bc37da4cc516b8d1db3aa29b5d592448d191":
            raise RuntimeError("worker request does not pin receipt v6")
        active = max(20, math.ceil(10 + 0.25 * int(row["valid_anchors_provisional"])))
        item = {
            "parent_log": parent, "city": row["city"],
            "grid_points": int(row["grid_points"]),
            "valid_anchors_provisional": int(row["valid_anchors_provisional"]),
            "db_shards": int(row["db_shards"]),
            "shard_bytes": int(limits["shard_bytes"]),
            "map_bytes": int(limits["map_bytes"]),
            "read_bytes_limit": int(limits["read_bytes_limit"]),
            "rchar_limit": int(limits["rchar_limit"]),
            "output_cap_bytes": int(limits["output_cap_bytes"]),
            "active_extraction_planning_seconds": active,
        }
        per_parent.append(item)
        for key in item:
            if key not in {"parent_log", "city"}:
                totals[key] += item[key]
    totals["estimated_physical_read_bytes"] = round(
        (totals["shard_bytes"] + totals["map_bytes"]) * RATIO)
    totals["no_extra_gate_wait_seconds"] = (
        totals["active_extraction_planning_seconds"] + best * 30 + best * 60)
    metrics = {
        "schema": "skillformer_local_batch_planning_metrics_v2",
        "batch_id": BATCH_ID, "role": "V0",
        "ledger_revision": ledger["revision"], "ledger_sha256": sha(LEDGER),
        "selection": {
            "fixed_available_not_started": len(parents), "selected": best,
            "sort": "lexicographic_ascending", "upload_limit_bytes": 1 << 20,
            "upload_script_bytes": script.stat().st_size,
            "next_parent_would_exceed": best < len(parents),
            "deferred_failed_preserved": selection["deferred_failed_preserved_retries"],
        },
        "city_distribution": dict(sorted(cities.items())),
        "totals": dict(totals), "parents": per_parent,
        "limitations": [
            "grid_points and valid_anchors_provisional are planning fields, not extractor-grid results",
            "physical-read estimate is historical and is not a threshold or guarantee",
            "cutoff can leave a suffix NOT_STARTED",
        ],
    }
    metrics_path = HERE / "V0B06_PLANNING_METRICS_V1.json"
    write_new(metrics_path, pretty(metrics))

    parent_lines = "\n".join(f"{index + 1}. `{parent}`"
                              for index, parent in enumerate(chosen))
    request_text = f"""# v0b06 V0 execution request v1 (unapproved)

Status: `LOCAL_PREPARED / VALIDATORS_PASS / PENDING_CLAUDE_REVIEW / NOT_INITIALIZED / NOT_AUTHORIZED`.

## Fixed bindings

- batch / role / future entry: `v0b06` / `V0` / `scaleout_batch_v0b06`
- ledger revision 136 SHA: `{sha(LEDGER)}`
- batch_sources v5 SHA: `{sha(SOURCES)}`
- clock wk1103b SHA: `{sha(CLOCK)}`
- preparer v6 / verifier v3 / static v3: `{sha(TOOLS/'prepare_scaleout_batch_v6.py')}` / `{sha(TOOLS/'validate_scaleout_bundle_v3.py')}` / `{sha(TOOLS/'validate_scaleout_batch_static_v3.py')}`
- gate v10 / runner v5 / driver v14 / worker v14: `{sha(TOOLS/'update_execution_policy_gate_v10.py')}` / `{sha(TOOLS/'scaleout_batch_runner_v5.py')}` / `{sha(TOOLS/'formal_scaleout_driver_v14.py')}` / `{sha(TOOLS/'formal_scaleout_remote_worker_v14.py')}`
- remote tools: `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tools/scaleout_rchar_v5_v2`
- receipt v6 SHA: `03d37853e80be5528a71c34dc318bc37da4cc516b8d1db3aa29b5d592448d191`
- plan / script / manifest: `{sha(plan_path)}` / `{sha(script)}` / `{sha(manifest)}`
- script bytes: `{script.stat().st_size}` < 1 MiB; selected `{best}` of fixed `{len(parents)}` NOT_STARTED parents.

## Parents (lexicographic order)

{parent_lines}

The two preserved failures `2021.07.22.17.54.22_veh-17` and `2021.07.23.00.10.00_veh-47` are excluded and remain on the separate retry path.

## Time

- start deadline: `{START}`
- next mainline action: `{NEXT}`
- cutoff: `{CUTOFF}`
- policy expiry: `{EXPIRY}`
- clock basis: local; each future action must verify that the fixed clock record is still under 24 hours old.

## Execution and stop rules

A future approval must fix `control-upload -> engineering acceptance and record-result PASS -> batch-extract`. Each action is single-use; no retry, cleanup, automatic reconnect, or threshold relaxation. Coexistence fields must reflect the facts at approval time. VPN, hold, quiet window, and awake state require explicit user confirmation. CPU only; do not read B, use GPU, or write another mainline's paths.

Every started parent must pass receipt v6 and `validate_full_batch_acceptance_v4.py`. A suffix not started by cutoff remains NOT_STARTED; a failed parent becomes FAILED_PRESERVED and stops the batch. Record the result and confirm full lock before any hold release.

Fixed commands (not authorized now):

`python.exe -I -B D:\\Codex\\Skillformer\\aris-handoff\\tools\\scaleout_batch_runner_v5.py v0b06 control-upload`

`python.exe -I -B D:\\Codex\\Skillformer\\aris-handoff\\tools\\scaleout_batch_runner_v5.py v0b06 batch-extract`
"""
    request_path = HERE / "V0B06_FULL_BATCH_EXECUTION_REQUEST_V1.md"
    write_new(request_path, request_text.encode("utf-8"))
    init = {
        "schema": "skillformer_scaleout_batch_init_v1", "batch_id": BATCH_ID,
        "approved_gate_sha256": sha(TOOLS / "update_execution_policy_gate_v10.py"),
        "approved_runner_sha256": sha(TOOLS / "scaleout_batch_runner_v5.py"),
        "approved_plan_sha256": sha(plan_path),
        "approved_driver_sha256": sha(TOOLS / "formal_scaleout_driver_v14.py"),
        "approved_ledger_v2_sha256": sha(TOOLS / "formal_extraction_ledger_v2.py"),
        "approved_role": "V0", "approved_upload_manifest_sha256": sha(manifest),
        "request_document_sha256": sha(request_path),
    }
    init_path = HERE / "V0B06_RUNTIME_POLICY_INIT_DRAFT_V1.json"
    write_new(init_path, canonical(init))
    report = f"""# v0b06 local preparation report v1

Preparer v6 selected the maximum lexicographic prefix of the fixed 65 NOT_STARTED V0 parents. The selected count is {best}; control-upload script size is {script.stat().st_size} B (<1 MiB). {'The next parent would exceed the fixed ceiling.' if best < len(parents) else 'All fixed NOT_STARTED parents fit.'}

Verifier v3 and static checker v3 both PASS. City distribution: {json.dumps(dict(sorted(cities.items())), ensure_ascii=False)}. Every generated worker request pins receipt v6 in the accepted `scaleout_rchar_v5_v2` directory. Detailed planning quantities are in `V0B06_PLANNING_METRICS_V1.json`.

Both FAILED_PRESERVED parents remain excluded for the separate retry path. No server connection, real-policy mutation, initialization, real-data read, or GPU use occurred.
"""
    report_path = HERE / "V0B06_LOCAL_PREPARATION_REPORT_V1.md"
    write_new(report_path, report.encode("utf-8"))
    review = f"""# Claude limited review request: v0b06

Please verify the preparer-v6 maximum 1 MiB prefix selection from the fixed revision-136 65-parent NOT_STARTED set; exclusion of both FAILED_PRESERVED parents; batch_sources-v5 pins to accepted `scaleout_rchar_v5_v2` and receipt v6; static-checker v3 changes only the fixed batch-sources identity while preserving v2 checks; V0 rchar x1.1; clock/time/cutoff/expiry; plan to worker_request to expected argv and empty CUDA token; verifier-v3/static-v3 results; execution request and init bindings. Return PASS/BLOCK, blocking/non-blocking, reviewer identity/family/freshness. Local PASS is not server authorization.

- request SHA: `{sha(request_path)}`
- init SHA: `{sha(init_path)}`
- plan SHA: `{sha(plan_path)}`
- script SHA: `{sha(script)}`
- manifest SHA: `{sha(manifest)}`
- validation result SHA: `{sha(verifier_out)}`
- static result SHA: `{sha(static_out)}`
"""
    review_path = HERE / "CLAUDE_V0B06_LIMITED_REVIEW_REQUEST_V1.md"
    write_new(review_path, review.encode("utf-8"))
    rows_out = []
    for path in sorted(HERE.iterdir()):
        if path.is_file() and path.name != "V0B06_REVIEW_INPUT_MANIFEST_V1.json":
            rows_out.append({"path": str(path), "sha256": sha(path),
                             "size_bytes": path.stat().st_size})
    for path in (plan_path, script, manifest, bundle / "upload_list.json"):
        rows_out.append({"path": str(path), "sha256": sha(path),
                         "size_bytes": path.stat().st_size})
    review_manifest = HERE / "V0B06_REVIEW_INPUT_MANIFEST_V1.json"
    write_new(review_manifest, pretty({
        "schema": "skillformer_review_input_manifest_v1", "batch_id": BATCH_ID,
        "status": "PENDING_CLAUDE_REVIEW", "files": rows_out,
        "server_connected": False, "real_policy_modified": False,
    }))
    print(json.dumps({
        "status": "LOCAL_PREPARED_NOT_AUTHORIZED", "selected": best,
        "available": len(parents), "script_bytes": script.stat().st_size,
        "plan_sha256": sha(plan_path), "request_sha256": sha(request_path),
        "init_sha256": sha(init_path), "review_request_sha256": sha(review_path),
    }, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
