"""Test-only raw launch plan for the v11 tests and dry walk (never used against the live policy).

The real raw launch (BINDINGS_V3–V10 RAW_LAUNCH_FINAL.json, 8d6c25c3…) was executed on 2026-11-08 and its projected
authorization expires_at 2026-11-08T17:00Z is now too close for a 36,575 s action window, so tests that walk a launch
use this plan instead. It is built exactly like build_bindings_v3.py builds the real one (reviewed DRAFT in
DEPLOY_DRAFTS_V5, status READY, authorized, GPU startup queries, spec READY with the policy SHA), with one difference:
expires_at is `days` ahead of now. The task policy and spec copies are written into `out`.
"""
from __future__ import annotations

import copy
from datetime import timedelta
from pathlib import Path

import a4_action_common_v20 as c
from a4_action_wire_v3 import canonical, digest, now

HERE = Path(__file__).resolve().parent
READY = "READY_FOR_SEPARATE_USER_APPROVAL"


def make(out, *, days=3):
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    manifest_path = (HERE / "DEPLOY_DRAFTS_V5/MANIFEST_V1.json").resolve()
    manifest = c.json_pin({"path": str(manifest_path), "sha256": c.sha(manifest_path)})
    launch = copy.deepcopy(c.json_pin(manifest["plans"]["raw_launch"]))
    launch["status"] = READY
    files = launch["payload"]["files"]
    spec, auth = (c.json_pin(files[name]) for name in ("task_spec.json", "task_policy.json"))
    expires = (now() + timedelta(days=days)).replace(microsecond=0).isoformat()
    auth["calibration_pilot"].update(authorized=True, gpu_startup_queries_and_run_authorized=True, expires_at=expires)
    raw = canonical(auth)
    (out / "test_raw_task_policy.json").write_bytes(raw)
    files["task_policy.json"] = {"path": str((out / "test_raw_task_policy.json").resolve()), "sha256": digest(raw)}
    spec.update(status=READY, per_task_user_execution_authorized=True)
    spec["controls"]["policy"]["sha256"] = files["task_policy.json"]["sha256"]
    raw = canonical(spec)
    (out / "test_raw_task_spec.json").write_bytes(raw)
    files["task_spec.json"] = {"path": str((out / "test_raw_task_spec.json").resolve()), "sha256": digest(raw)}
    c.validate_plan(launch)
    return canonical(launch), expires
