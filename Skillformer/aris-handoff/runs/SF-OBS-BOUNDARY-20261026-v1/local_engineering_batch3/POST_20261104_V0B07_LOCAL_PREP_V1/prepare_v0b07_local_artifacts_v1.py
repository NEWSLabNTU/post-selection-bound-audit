"""Build the local-only v0b07 bundle and provisional-review package.

No network, real-policy mutation, initialization, or authorization is performed.
"""
from __future__ import annotations

import csv
import hashlib
import importlib.util
import json
import math
from collections import Counter
from datetime import datetime
from pathlib import Path


HERE = Path(__file__).resolve().parent
ENGINEERING = HERE.parent
HANDOFF = HERE.parents[3]
TOOLS = HANDOFF / "tools"
BATCHES = ENGINEERING / "SCALEOUT_BATCHES_20261031"
LEDGER = BATCHES / "ledgers" / "V0" / "ledger_revision_000240.json"
SOURCES = BATCHES / "batch_sources_v5.json"
CLOCK = (ENGINEERING / "CLOCK_GENERIC_V1" /
         "scaleout_clock_remeasure_wk1103b" /
         "CLOCK_MEASURE_ATTEMPT1" / "clock_measurement.json")
PARENTS_CSV = (ENGINEERING.parent / "roles" / "role_allocation_run03" /
               "parents.csv")
VALIDATOR_V5 = (ENGINEERING /
                "POST_20261104_V0B06_ACCEPTANCE_V5_FIX_V1" /
                "validate_full_batch_acceptance_v5.py")
BATCH_ID = "v0b07"
START = "2026-11-04T17:00:00+08:00"
NEXT = "2026-11-05T00:00:00+08:00"
CUTOFF = "2026-11-04T16:55:00+08:00"
EXPIRY = "2026-11-04T17:45:00+08:00"
RATIO = 1.35558785353449
EXPECTED_LEDGER_SHA = "91ff19d236346e9bd68af34df22c74fa9010f93acdf9df568467296b2df2dc3e"
EXPECTED_SOURCES_SHA = "716fcbc719fb59d980e0eb08b0f6caaaa17b45fd7aec17f1c31b35825f30b6ca"
EXPECTED_CLOCK_SHA = "31cc7acfb57da235e036c584b07f240d21ef85a130f9807a6d231782aeee9056"


def load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


preparer = load("v0b07_preparer_v6", TOOLS / "prepare_scaleout_batch_v6.py")
verifier = load("v0b07_verifier_v3", TOOLS / "validate_scaleout_bundle_v3.py")
static = load("v0b07_static_v3", TOOLS / "validate_scaleout_batch_static_v3.py")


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


def main() -> int:
    batch = BATCHES / BATCH_ID
    if batch.exists():
        raise RuntimeError("v0b07 already exists")
    if sha(LEDGER) != EXPECTED_LEDGER_SHA:
        raise RuntimeError("fixed V0 ledger differs")
    if sha(SOURCES) != EXPECTED_SOURCES_SHA:
        raise RuntimeError("fixed batch sources differs")
    if sha(CLOCK) != EXPECTED_CLOCK_SHA:
        raise RuntimeError("fixed clock record differs")
    ledger = json.loads(LEDGER.read_bytes())
    sources = json.loads(SOURCES.read_bytes())
    parents = sorted(row["parent_log"] for row in ledger["entries"]
                     if row["state"] == "NOT_STARTED")
    if len(parents) != 13 or len(parents) != len(set(parents)):
        raise RuntimeError("expected exactly 13 unique NOT_STARTED V0 parents")
    created_at = datetime.now().astimezone().isoformat()
    spec = request_spec(parents)
    spec_path = HERE / "V0B07_BATCH_REQUEST_SPEC_V1.json"
    write_new(spec_path, pretty(spec))
    preparer.prepare(spec, sources, root=BATCHES, created_at=created_at)

    bundle = batch / "bundle"
    plan_path = bundle / "plan.json"
    plan = json.loads(plan_path.read_bytes())
    script = batch / "control_upload.sh"
    manifest = batch / "control_upload_manifest.json"
    if script.stat().st_size > (1 << 20):
        raise RuntimeError("13-parent control upload exceeds 1 MiB")
    if [job["parent_log"] for job in plan["jobs"]] != parents:
        raise RuntimeError("plan parent order differs")

    canonical_spec = {
        "schema": "skillformer_scaleout_batch_spec_v1",
        "batch_id": BATCH_ID,
        "role": "V0",
        "parents": parents,
        "clock_offset_measurement": spec["clock_offset_measurement"],
        "true_start_deadline_utc": START,
        "true_next_mainline_action_utc": NEXT,
        "mainline_time_clock_basis": "local",
        "server_clock_offset_seconds": plan["server_clock_offset_seconds"],
        "policy_expires_at": EXPIRY,
        "role_ledger": {"path": str(LEDGER), "sha256": sha(LEDGER)},
        "created_at_utc": plan["created_at_utc"],
    }
    canonical_path = HERE / "V0B07_CANONICAL_BATCH_SPEC_V1.json"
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
    validation_path = HERE / "V0B07_BUNDLE_VALIDATION_SPEC_V1.json"
    write_new(validation_path, canonical(validation_spec))
    verifier_out = HERE / "V0B07_BUNDLE_VALIDATION_RESULT_V1.json"
    static_out = HERE / "V0B07_STATIC_VALIDATION_RESULT_V1.json"
    verifier.validate(str(validation_path), sha(validation_path), str(verifier_out))
    static.validate(str(validation_path), sha(validation_path), str(static_out))

    with PARENTS_CSV.open("r", encoding="utf-8", newline="") as handle:
        rows = {row["recording_id"]: row for row in csv.DictReader(handle)}
    cities = Counter(rows[parent]["city"] for parent in parents)
    totals = Counter()
    per_parent = []
    max_path = 0
    for parent in parents:
        row = rows[parent]
        worker_request = json.loads((bundle / parent / "worker_request.json").read_bytes())
        receipt = worker_request["parent_receipt_tool"]
        if (receipt["sha256"] != "03d37853e80be5528a71c34dc318bc37da4cc516b8d1db3aa29b5d592448d191"
                or "/scaleout_rchar_v5_v2/" not in receipt["path"]):
            raise RuntimeError("worker request does not pin accepted receipt v6")
        if worker_request["extraction_argv"].count("CUDA_VISIBLE_DEVICES=") != 1:
            raise RuntimeError("empty CUDA token count differs")
        limits = worker_request["expected_limits"]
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
        for key, value in item.items():
            if isinstance(value, int):
                totals[key] += value
        record = batch / "BATCH_EXTRACT_ATTEMPT1" / ("000_" + parent + "_v0b07-" + parent)
        for name in ("worker_argv.json", "worker.stdout.bin", "handshake_timing.json", "parent_receipt.json"):
            max_path = max(max_path, len(str(record / name)))
    if max_path >= 240:
        raise RuntimeError("local evidence path reaches 240 characters")
    totals["estimated_physical_read_bytes"] = round(
        (totals["shard_bytes"] + totals["map_bytes"]) * RATIO)
    totals["no_extra_gate_wait_seconds"] = (
        totals["active_extraction_planning_seconds"] + len(parents) * 90)
    metrics = {
        "schema": "skillformer_local_batch_planning_metrics_v2",
        "batch_id": BATCH_ID, "role": "V0",
        "ledger_revision": ledger["revision"], "ledger_sha256": sha(LEDGER),
        "selection": {"fixed_available_not_started": len(parents), "selected": len(parents),
                      "sort": "lexicographic_ascending", "upload_limit_bytes": 1 << 20,
                      "upload_script_bytes": script.stat().st_size,
                      "next_parent_would_exceed": False},
        "city_distribution": dict(sorted(cities.items())),
        "max_local_evidence_path_length": max_path,
        "totals": dict(totals), "parents": per_parent,
        "limitations": [
            "grid_points and valid_anchors_provisional are planning fields, not extractor-grid results",
            "physical-read estimate is historical and is not a threshold or guarantee",
            "cutoff can leave a suffix NOT_STARTED",
        ],
    }
    metrics_path = HERE / "V0B07_PLANNING_METRICS_V1.json"
    write_new(metrics_path, pretty(metrics))

    parent_lines = "\n".join(f"{i + 1}. `{parent}`" for i, parent in enumerate(parents))
    request_text = f"""# v0b07 V0 execution request v1 (unapproved)

Status: `LOCAL_PREPARED / VALIDATORS_PASS / PENDING_FRESH_CODEX_LIMITED_REVIEW / NOT_INITIALIZED / NOT_AUTHORIZED`.

## Fixed bindings

- batch / role / future entry: `v0b07` / `V0` / `scaleout_batch_v0b07`
- ledger revision 240 SHA: `{sha(LEDGER)}`
- batch_sources v5 SHA: `{sha(SOURCES)}`
- clock wk1103b SHA: `{sha(CLOCK)}`; valid until about `2026-11-04T19:14:41+08:00`
- preparer v6 / verifier v3 / static v3: `{sha(TOOLS/'prepare_scaleout_batch_v6.py')}` / `{sha(TOOLS/'validate_scaleout_bundle_v3.py')}` / `{sha(TOOLS/'validate_scaleout_batch_static_v3.py')}`
- gate v10 / runner v5 / driver v14 / worker v14: `{sha(TOOLS/'update_execution_policy_gate_v10.py')}` / `{sha(TOOLS/'scaleout_batch_runner_v5.py')}` / `{sha(TOOLS/'formal_scaleout_driver_v14.py')}` / `{sha(TOOLS/'formal_scaleout_remote_worker_v14.py')}`
- validator v5: `{sha(VALIDATOR_V5)}`
- remote tools: `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tools/scaleout_rchar_v5_v2`
- plan / script / manifest: `{sha(plan_path)}` / `{sha(script)}` / `{sha(manifest)}`
- script bytes: `{script.stat().st_size}` < 1 MiB; all 13 remaining ordinary NOT_STARTED parents fit.

## Parents

{parent_lines}

## Time and coexistence

- user confirmed WK ended at `2026-11-04 05:00` and no other-mainline server action today.
- use `other_mainline_server_action_running_user_confirmed=false`; all five coexistence fields must be `null`.
- conservative earliest next-mainline boundary: `{NEXT}`.
- start deadline `{START}`; cutoff `{CUTOFF}`; policy expiry `{EXPIRY}`; local clock basis.
- before each future action, confirm the clock record remains under 24 hours old.

## Execution and stop rules

A future approval must bind `control-upload -> engineering acceptance and record-result PASS -> batch-extract`. Each action is single-use; no retry, cleanup, automatic reconnect, or threshold relaxation. VPN, occupancy hold, quiet window, and awake state require explicit user confirmation at approval. CPU only; do not read B, use GPU, or write another mainline's paths.

Every started parent must pass receipt v6 and validator v5. A suffix not started by cutoff remains NOT_STARTED; a failed parent becomes FAILED_PRESERVED and stops the batch. Record result and confirm full lock before hold release.

Fixed commands (not authorized now):

`python.exe -I -B D:\\Codex\\Skillformer\\aris-handoff\\tools\\scaleout_batch_runner_v5.py v0b07 control-upload`

`python.exe -I -B D:\\Codex\\Skillformer\\aris-handoff\\tools\\scaleout_batch_runner_v5.py v0b07 batch-extract`
"""
    request_path = HERE / "V0B07_FULL_BATCH_EXECUTION_REQUEST_V1.md"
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
    init_path = HERE / "V0B07_RUNTIME_POLICY_INIT_DRAFT_V1.json"
    write_new(init_path, canonical(init))
    report = f"""# v0b07 local preparation report v1

All 13 ordinary `NOT_STARTED` V0 parents from ledger revision 240 were selected in lexicographic order. The control-upload script is {script.stat().st_size} bytes, below 1 MiB. City distribution is `{json.dumps(dict(sorted(cities.items())), ensure_ascii=False)}`. The maximum modeled local evidence path is {max_path} characters, below 240.

Verifier v3 and static checker v3 both PASS. Every request pins the accepted receipt v6 and `scaleout_rchar_v5_v2`; each extraction argv has exactly one empty `CUDA_VISIBLE_DEVICES=` token. The conservative next-mainline boundary is midnight because the user confirmed there are no other-mainline server actions today. WK ended at 05:00, so running is false and all coexistence fields are null.

The batch is not initialized or authorized. Fresh Codex review is same-family provisional only. No server connection, real-policy mutation, real-data read, or GPU use occurred.
"""
    report_path = HERE / "V0B07_LOCAL_PREPARATION_REPORT_V1.md"
    write_new(report_path, report.encode("utf-8"))
    review = f"""# Fresh Codex limited review request: v0b07

Review this local package read-only. Verify the exact 13-parent revision-240 NOT_STARTED selection and ordering; V0 role; source/tool/ledger/clock SHA pins; 1 MiB upload ceiling; plan/request/manifest/init bindings; cutoff and expiry arithmetic; clock validity; running=false with all coexistence fields null; receipt-v6 and rchar-v5-v2 bindings; one empty CUDA token per extraction argv; verifier/static outputs; local path limit; and stop/partial rules. Run safe local validators if useful. Do not connect to a server, read real data or arrays, use GPU, or modify policy/files.

Return PASS/BLOCK with blocking and non-blocking findings, reviewer identity/model family, and freshness. This review must be recorded as `same-family provisional`; it is not a Claude/cross-family substitute.

- request SHA: `{sha(request_path)}`
- init SHA: `{sha(init_path)}`
- plan SHA: `{sha(plan_path)}`
- script SHA: `{sha(script)}`
- manifest SHA: `{sha(manifest)}`
- verifier result SHA: `{sha(verifier_out)}`
- static result SHA: `{sha(static_out)}`
- metrics SHA: `{sha(metrics_path)}`
"""
    review_path = HERE / "FRESH_CODEX_V0B07_LIMITED_REVIEW_REQUEST_V1.md"
    write_new(review_path, review.encode("utf-8"))
    files = []
    for path in sorted(HERE.iterdir()):
        if path.is_file() and path.name != "V0B07_REVIEW_INPUT_MANIFEST_V1.json":
            files.append({"path": str(path), "sha256": sha(path), "size_bytes": path.stat().st_size})
    for path in (plan_path, script, manifest, bundle / "upload_list.json"):
        files.append({"path": str(path), "sha256": sha(path), "size_bytes": path.stat().st_size})
    review_manifest = HERE / "V0B07_REVIEW_INPUT_MANIFEST_V1.json"
    write_new(review_manifest, pretty({
        "schema": "skillformer_review_input_manifest_v1", "batch_id": BATCH_ID,
        "status": "PENDING_FRESH_CODEX_SAME_FAMILY_PROVISIONAL_REVIEW",
        "files": files, "server_connected": False, "real_policy_modified": False,
    }))
    print(json.dumps({
        "status": "LOCAL_PREPARED_NOT_AUTHORIZED", "selected": len(parents),
        "script_bytes": script.stat().st_size, "max_path": max_path,
        "plan_sha256": sha(plan_path), "request_sha256": sha(request_path),
        "init_sha256": sha(init_path), "review_request_sha256": sha(review_path),
    }, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
