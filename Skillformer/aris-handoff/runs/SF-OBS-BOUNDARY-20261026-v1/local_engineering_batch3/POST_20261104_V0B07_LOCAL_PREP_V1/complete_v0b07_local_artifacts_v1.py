"""Complete v0b07 after the first local generator stopped on a wrong validator path."""
from __future__ import annotations

import hashlib
import importlib.util
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


base = load("v0b07_preparation_base", HERE / "prepare_v0b07_local_artifacts_v1.py")


def main():
    batch = base.BATCHES / base.BATCH_ID
    bundle = batch / "bundle"
    plan_path = bundle / "plan.json"
    script = batch / "control_upload.sh"
    manifest = batch / "control_upload_manifest.json"
    metrics_path = HERE / "V0B07_PLANNING_METRICS_V1.json"
    verifier_out = HERE / "V0B07_BUNDLE_VALIDATION_RESULT_V1.json"
    static_out = HERE / "V0B07_STATIC_VALIDATION_RESULT_V1.json"
    for path in (plan_path, script, manifest, metrics_path, verifier_out, static_out,
                 base.VALIDATOR_V5):
        if not path.is_file():
            raise RuntimeError("preserved local artifact is missing: " + str(path))
    plan = json.loads(plan_path.read_bytes())
    parents = [job["parent_log"] for job in plan["jobs"]]
    ledger = json.loads(base.LEDGER.read_bytes())
    expected = sorted(row["parent_log"] for row in ledger["entries"]
                      if row["state"] == "NOT_STARTED")
    if parents != expected or len(parents) != 13:
        raise RuntimeError("preserved plan does not contain the exact 13 parents")
    metrics = json.loads(metrics_path.read_bytes())
    parent_lines = "\n".join(f"{i + 1}. `{parent}`" for i, parent in enumerate(parents))
    request_text = f"""# v0b07 V0 execution request v1 (unapproved)

Status: `LOCAL_PREPARED / VALIDATORS_PASS / PENDING_FRESH_CODEX_LIMITED_REVIEW / NOT_INITIALIZED / NOT_AUTHORIZED`.

## Fixed bindings

- batch / role / future entry: `v0b07` / `V0` / `scaleout_batch_v0b07`
- ledger revision 240 SHA: `{base.sha(base.LEDGER)}`
- batch_sources v5 SHA: `{base.sha(base.SOURCES)}`
- clock wk1103b SHA: `{base.sha(base.CLOCK)}`; valid until about `2026-11-04T19:14:41+08:00`
- preparer v6 / verifier v3 / static v3: `{base.sha(base.TOOLS/'prepare_scaleout_batch_v6.py')}` / `{base.sha(base.TOOLS/'validate_scaleout_bundle_v3.py')}` / `{base.sha(base.TOOLS/'validate_scaleout_batch_static_v3.py')}`
- gate v10 / runner v5 / driver v14 / worker v14: `{base.sha(base.TOOLS/'update_execution_policy_gate_v10.py')}` / `{base.sha(base.TOOLS/'scaleout_batch_runner_v5.py')}` / `{base.sha(base.TOOLS/'formal_scaleout_driver_v14.py')}` / `{base.sha(base.TOOLS/'formal_scaleout_remote_worker_v14.py')}`
- validator v5: `{base.sha(base.VALIDATOR_V5)}`
- remote tools: `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tools/scaleout_rchar_v5_v2`
- plan / script / manifest: `{base.sha(plan_path)}` / `{base.sha(script)}` / `{base.sha(manifest)}`
- script bytes: `{script.stat().st_size}` < 1 MiB; all 13 remaining ordinary NOT_STARTED parents fit.

## Parents

{parent_lines}

## Time and coexistence

- user confirmed WK ended at `2026-11-04 05:00` and no other-mainline server action today.
- use `other_mainline_server_action_running_user_confirmed=false`; all five coexistence fields must be `null`.
- conservative earliest next-mainline boundary: `{base.NEXT}`.
- start deadline `{base.START}`; cutoff `{base.CUTOFF}`; policy expiry `{base.EXPIRY}`; local clock basis.
- before each future action, confirm the fixed clock record remains under 24 hours old.

## Execution and stop rules

A future approval must bind `control-upload -> engineering acceptance and record-result PASS -> batch-extract`. Each action is single-use; no retry, cleanup, automatic reconnect, or threshold relaxation. VPN, occupancy hold, quiet window, and awake state require explicit user confirmation at approval. CPU only; do not read B, use GPU, or write another mainline's paths.

Every started parent must pass receipt v6 and validator v5. A suffix not started by cutoff remains NOT_STARTED; a failed parent becomes FAILED_PRESERVED and stops the batch. Record result and confirm full lock before hold release.

Fixed commands (not authorized now):

`python.exe -I -B D:\\Codex\\Skillformer\\aris-handoff\\tools\\scaleout_batch_runner_v5.py v0b07 control-upload`

`python.exe -I -B D:\\Codex\\Skillformer\\aris-handoff\\tools\\scaleout_batch_runner_v5.py v0b07 batch-extract`
"""
    request_path = HERE / "V0B07_FULL_BATCH_EXECUTION_REQUEST_V1.md"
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
    init_path = HERE / "V0B07_RUNTIME_POLICY_INIT_DRAFT_V1.json"
    base.write_new(init_path, base.canonical(init))
    report = f"""# v0b07 local preparation report v1

All 13 ordinary `NOT_STARTED` V0 parents from ledger revision 240 were selected in lexicographic order. The control-upload script is {script.stat().st_size} bytes, below 1 MiB. City distribution is `{json.dumps(metrics['city_distribution'], ensure_ascii=False)}`. The maximum modeled local evidence path is {metrics['max_local_evidence_path_length']} characters, below 240.

Verifier v3 and static checker v3 both PASS. Every request pins the accepted receipt v6 and `scaleout_rchar_v5_v2`; each extraction argv has exactly one empty `CUDA_VISIBLE_DEVICES=` token. The conservative next-mainline boundary is midnight because the user confirmed there are no other-mainline server actions today. WK ended at 05:00, so running is false and all coexistence fields are null.

The first local generator stopped after producing and validating the bundle because it looked for validator v5 in the tools directory instead of its reviewed package directory. No server or policy action occurred. This continuation fixes only that local reference and preserves the generated bundle.

The batch is not initialized or authorized. Fresh Codex review is same-family provisional only. No server connection, real-policy mutation, real-data read, or GPU use occurred.
"""
    report_path = HERE / "V0B07_LOCAL_PREPARATION_REPORT_V1.md"
    base.write_new(report_path, report.encode("utf-8"))
    review = f"""# Fresh Codex limited review request: v0b07

Review this local package read-only. Verify the exact 13-parent revision-240 NOT_STARTED selection and ordering; V0 role; source/tool/ledger/clock SHA pins; 1 MiB upload ceiling; plan/request/manifest/init bindings; cutoff and expiry arithmetic; clock validity; running=false with all coexistence fields null; receipt-v6 and rchar-v5-v2 bindings; one empty CUDA token per extraction argv; verifier/static outputs; local path limit; and stop/partial rules. Confirm that the first generator failure was local-only and the continuation did not alter the preserved bundle. Run safe local validators if useful. Do not connect to a server, read real data or arrays, use GPU, or modify policy/files.

Return PASS/BLOCK with blocking and non-blocking findings, reviewer identity/model family, and freshness. Record this as `same-family provisional`; it is not a Claude/cross-family substitute.

- request SHA: `{base.sha(request_path)}`
- init SHA: `{base.sha(init_path)}`
- plan SHA: `{base.sha(plan_path)}`
- script SHA: `{base.sha(script)}`
- manifest SHA: `{base.sha(manifest)}`
- verifier result SHA: `{base.sha(verifier_out)}`
- static result SHA: `{base.sha(static_out)}`
- metrics SHA: `{base.sha(metrics_path)}`
"""
    review_path = HERE / "FRESH_CODEX_V0B07_LIMITED_REVIEW_REQUEST_V1.md"
    base.write_new(review_path, review.encode("utf-8"))
    files = []
    for path in sorted(HERE.iterdir()):
        if path.is_file() and path.name != "V0B07_REVIEW_INPUT_MANIFEST_V1.json":
            files.append({"path": str(path), "sha256": base.sha(path),
                          "size_bytes": path.stat().st_size})
    for path in (plan_path, script, manifest, bundle / "upload_list.json"):
        files.append({"path": str(path), "sha256": base.sha(path),
                      "size_bytes": path.stat().st_size})
    review_manifest = HERE / "V0B07_REVIEW_INPUT_MANIFEST_V1.json"
    base.write_new(review_manifest, base.pretty({
        "schema": "skillformer_review_input_manifest_v1", "batch_id": base.BATCH_ID,
        "status": "PENDING_FRESH_CODEX_SAME_FAMILY_PROVISIONAL_REVIEW",
        "files": files, "server_connected": False, "real_policy_modified": False,
    }))
    print(json.dumps({
        "status": "LOCAL_PREPARED_NOT_AUTHORIZED", "selected": len(parents),
        "script_bytes": script.stat().st_size,
        "max_path": metrics["max_local_evidence_path_length"],
        "plan_sha256": base.sha(plan_path), "request_sha256": base.sha(request_path),
        "init_sha256": base.sha(init_path), "review_request_sha256": base.sha(review_path),
    }, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
