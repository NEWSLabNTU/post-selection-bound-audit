"""Complete the preserved v0b06 local preparation after static-v2 refusal.

The already generated bundle and verifier result are reused byte-for-byte.
This continuation runs static checker v3 and writes only the missing local
planning, request, init-draft, report, and review artifacts.
"""
from __future__ import annotations

import csv
import hashlib
import importlib.util
import json
import math
from collections import Counter
from pathlib import Path


HERE = Path(__file__).resolve().parent


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


base = load("v0b06_preparation_base", HERE / "prepare_v0b06_local_artifacts_v1.py")


def main():
    batch = base.BATCHES / base.BATCH_ID
    bundle = batch / "bundle"
    plan_path = bundle / "plan.json"
    script = batch / "control_upload.sh"
    manifest = batch / "control_upload_manifest.json"
    validation_path = HERE / "V0B06_BUNDLE_VALIDATION_SPEC_V1.json"
    verifier_out = HERE / "V0B06_BUNDLE_VALIDATION_RESULT_V1.json"
    static_out = HERE / "V0B06_STATIC_VALIDATION_RESULT_V1.json"
    for path in (plan_path, script, manifest, validation_path, verifier_out):
        if not path.is_file():
            raise RuntimeError("preserved partial artifact is missing: " + str(path))
    plan = json.loads(plan_path.read_bytes())
    ledger = json.loads(base.LEDGER.read_bytes())
    selection = json.loads(base.SELECTION.read_bytes())
    parents = selection["normal_not_started_parents"]
    chosen = [job["parent_log"] for job in plan["jobs"]]
    if chosen != parents[:len(chosen)] or len(chosen) != len(set(chosen)):
        raise RuntimeError("preserved bundle is not the fixed lexicographic prefix")
    if any(parent in selection["deferred_failed_preserved_retries"] for parent in chosen):
        raise RuntimeError("preserved failure leaked into normal bundle")
    if static_out.exists():
        raise RuntimeError("static output already exists")
    base.static.validate(str(validation_path), base.sha(validation_path), str(static_out))

    with base.PARENTS_CSV.open("r", encoding="utf-8", newline="") as handle:
        rows = {row["recording_id"]: row for row in csv.DictReader(handle)}
    cities = Counter(rows[parent]["city"] for parent in chosen)
    totals = Counter()
    per_parent = []
    for parent in chosen:
        row = rows[parent]
        worker_request = json.loads((bundle / parent / "worker_request.json").read_bytes())
        receipt = worker_request["parent_receipt_tool"]
        if (receipt["sha256"] != "03d37853e80be5528a71c34dc318bc37da4cc516b8d1db3aa29b5d592448d191"
                or "/scaleout_rchar_v5_v2/" not in receipt["path"]):
            raise RuntimeError("worker request does not pin accepted receipt v6")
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
    totals["estimated_physical_read_bytes"] = round(
        (totals["shard_bytes"] + totals["map_bytes"]) * base.RATIO)
    totals["no_extra_gate_wait_seconds"] = (
        totals["active_extraction_planning_seconds"] + len(chosen) * 90)
    metrics = {
        "schema": "skillformer_local_batch_planning_metrics_v2",
        "batch_id": base.BATCH_ID, "role": "V0",
        "ledger_revision": ledger["revision"], "ledger_sha256": base.sha(base.LEDGER),
        "selection": {
            "fixed_available_not_started": len(parents), "selected": len(chosen),
            "sort": "lexicographic_ascending", "upload_limit_bytes": 1 << 20,
            "upload_script_bytes": script.stat().st_size,
            "next_parent_would_exceed": len(chosen) < len(parents),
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
    base.write_new(metrics_path, base.pretty(metrics))

    parent_lines = "\n".join(f"{index + 1}. `{parent}`"
                              for index, parent in enumerate(chosen))
    request_text = f"""# v0b06 V0 execution request v1 (unapproved)

Status: `LOCAL_PREPARED / VALIDATORS_PASS / PENDING_CLAUDE_REVIEW / NOT_INITIALIZED / NOT_AUTHORIZED`.

## Fixed bindings

- batch / role / future entry: `v0b06` / `V0` / `scaleout_batch_v0b06`
- ledger revision 136 SHA: `{base.sha(base.LEDGER)}`
- batch_sources v5 SHA: `{base.sha(base.SOURCES)}`
- clock wk1103b SHA: `{base.sha(base.CLOCK)}`
- preparer v6 / verifier v3 / static v3: `{base.sha(base.TOOLS/'prepare_scaleout_batch_v6.py')}` / `{base.sha(base.TOOLS/'validate_scaleout_bundle_v3.py')}` / `{base.sha(base.TOOLS/'validate_scaleout_batch_static_v3.py')}`
- gate v10 / runner v5 / driver v14 / worker v14: `{base.sha(base.TOOLS/'update_execution_policy_gate_v10.py')}` / `{base.sha(base.TOOLS/'scaleout_batch_runner_v5.py')}` / `{base.sha(base.TOOLS/'formal_scaleout_driver_v14.py')}` / `{base.sha(base.TOOLS/'formal_scaleout_remote_worker_v14.py')}`
- remote tools: `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tools/scaleout_rchar_v5_v2`
- receipt v6 SHA: `03d37853e80be5528a71c34dc318bc37da4cc516b8d1db3aa29b5d592448d191`
- plan / script / manifest: `{base.sha(plan_path)}` / `{base.sha(script)}` / `{base.sha(manifest)}`
- script bytes: `{script.stat().st_size}` < 1 MiB; selected `{len(chosen)}` of fixed `{len(parents)}` NOT_STARTED parents.

## Parents (lexicographic order)

{parent_lines}

The two preserved failures `2021.07.22.17.54.22_veh-17` and `2021.07.23.00.10.00_veh-47` are excluded and remain on the separate retry path.

## Time

- start deadline: `{base.START}`
- next mainline action: `{base.NEXT}`
- cutoff: `{base.CUTOFF}`
- policy expiry: `{base.EXPIRY}`
- clock basis: local; each future action must verify that the fixed clock record is still under 24 hours old.

## Execution and stop rules

A future approval must fix `control-upload -> engineering acceptance and record-result PASS -> batch-extract`. Each action is single-use; no retry, cleanup, automatic reconnect, or threshold relaxation. Coexistence fields must reflect the facts at approval time. VPN, hold, quiet window, and awake state require explicit user confirmation. CPU only; do not read B, use GPU, or write another mainline's paths.

Every started parent must pass receipt v6 and `validate_full_batch_acceptance_v4.py`. A suffix not started by cutoff remains NOT_STARTED; a failed parent becomes FAILED_PRESERVED and stops the batch. Record the result and confirm full lock before any hold release.

Fixed commands (not authorized now):

`python.exe -I -B D:\\Codex\\Skillformer\\aris-handoff\\tools\\scaleout_batch_runner_v5.py v0b06 control-upload`

`python.exe -I -B D:\\Codex\\Skillformer\\aris-handoff\\tools\\scaleout_batch_runner_v5.py v0b06 batch-extract`
"""
    request_path = HERE / "V0B06_FULL_BATCH_EXECUTION_REQUEST_V1.md"
    base.write_new(request_path, request_text.encode("utf-8"))
    init = {
        "schema": "skillformer_scaleout_batch_init_v1", "batch_id": base.BATCH_ID,
        "approved_gate_sha256": base.sha(base.TOOLS / "update_execution_policy_gate_v10.py"),
        "approved_runner_sha256": base.sha(base.TOOLS / "scaleout_batch_runner_v5.py"),
        "approved_plan_sha256": base.sha(plan_path),
        "approved_driver_sha256": base.sha(base.TOOLS / "formal_scaleout_driver_v14.py"),
        "approved_ledger_v2_sha256": base.sha(base.TOOLS / "formal_extraction_ledger_v2.py"),
        "approved_role": "V0", "approved_upload_manifest_sha256": base.sha(manifest),
        "request_document_sha256": base.sha(request_path),
    }
    init_path = HERE / "V0B06_RUNTIME_POLICY_INIT_DRAFT_V1.json"
    base.write_new(init_path, base.canonical(init))
    report = f"""# v0b06 local preparation report v1

Preparer v6 selected the maximum lexicographic prefix of the fixed 65 NOT_STARTED V0 parents. The selected count is {len(chosen)}; control-upload script size is {script.stat().st_size} B (<1 MiB). {'The next parent would exceed the fixed ceiling.' if len(chosen) < len(parents) else 'All fixed NOT_STARTED parents fit.'}

Verifier v3 and static checker v3 both PASS. City distribution: {json.dumps(dict(sorted(cities.items())), ensure_ascii=False)}. Every generated worker request pins receipt v6 in the accepted `scaleout_rchar_v5_v2` directory. Detailed planning quantities are in `V0B06_PLANNING_METRICS_V1.json`.

The first local preparation attempt preserved its verifier PASS but was fail-closed by static checker v2 because v2 fixed the prior batch-sources-v4 identity. Static checker v3 is versioned separately and changes only that fixed identity to v5 while retaining all v2 checks. The refusal and partial artifacts were not deleted.

Both FAILED_PRESERVED parents remain excluded for the separate retry path. No server connection, real-policy mutation, initialization, real-data read, or GPU use occurred.
"""
    report_path = HERE / "V0B06_LOCAL_PREPARATION_REPORT_V1.md"
    base.write_new(report_path, report.encode("utf-8"))
    review = f"""# Claude limited review request: v0b06 and static checker v3

Please verify the preparer-v6 maximum 1 MiB prefix selection from the fixed revision-136 65-parent NOT_STARTED set; exclusion of both FAILED_PRESERVED parents; batch_sources-v5 pins to the accepted `scaleout_rchar_v5_v2` and receipt v6; static checker v3 changes only the fixed batch-sources identity while preserving exact v2 checks; V0 rchar x1.1; clock/time/cutoff/expiry; plan to worker_request to expected argv and empty CUDA token; verifier-v3/static-v3 results; execution request and init bindings. Run the static-v3 positive/negative test and a real-entry check. Return PASS/BLOCK, blocking/non-blocking, reviewer identity/family/freshness. Local PASS is not server authorization.

- request SHA: `{base.sha(request_path)}`
- init SHA: `{base.sha(init_path)}`
- plan SHA: `{base.sha(plan_path)}`
- script SHA: `{base.sha(script)}`
- manifest SHA: `{base.sha(manifest)}`
- validation result SHA: `{base.sha(verifier_out)}`
- static result SHA: `{base.sha(static_out)}`
"""
    review_path = HERE / "CLAUDE_V0B06_LIMITED_REVIEW_REQUEST_V1.md"
    base.write_new(review_path, review.encode("utf-8"))
    rows_out = []
    for path in sorted(HERE.iterdir()):
        if path.is_file() and path.name != "V0B06_REVIEW_INPUT_MANIFEST_V1.json":
            rows_out.append({"path": str(path), "sha256": base.sha(path),
                             "size_bytes": path.stat().st_size})
    for path in (plan_path, script, manifest, bundle / "upload_list.json",
                 base.TOOLS / "validate_scaleout_batch_static_v3.py"):
        rows_out.append({"path": str(path), "sha256": base.sha(path),
                         "size_bytes": path.stat().st_size})
    review_manifest = HERE / "V0B06_REVIEW_INPUT_MANIFEST_V1.json"
    base.write_new(review_manifest, base.pretty({
        "schema": "skillformer_review_input_manifest_v1", "batch_id": base.BATCH_ID,
        "status": "PENDING_CLAUDE_REVIEW", "files": rows_out,
        "server_connected": False, "real_policy_modified": False,
    }))
    print(json.dumps({
        "status": "LOCAL_PREPARED_NOT_AUTHORIZED", "selected": len(chosen),
        "available": len(parents), "script_bytes": script.stat().st_size,
        "plan_sha256": base.sha(plan_path), "request_sha256": base.sha(request_path),
        "init_sha256": base.sha(init_path), "review_request_sha256": base.sha(review_path),
    }, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
