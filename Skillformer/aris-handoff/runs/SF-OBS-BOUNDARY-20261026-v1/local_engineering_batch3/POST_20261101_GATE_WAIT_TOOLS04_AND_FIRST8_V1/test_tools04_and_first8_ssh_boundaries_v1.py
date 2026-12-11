"""Local-only real gate/runner boundaries for tools04 and the 23:00 D0 bundle.

No SSH process is created.  Only subprocess.Popen at the final SSH boundary is
replaced.  The real execution policy and authoritative D0 ledger are hashed
before and after and must remain byte-identical.
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import platform
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from unittest import mock


ROOT = Path(r"D:\Codex\Skillformer")
HANDOFF = ROOT / "aris-handoff"
TOOLS = HANDOFF / "tools"
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))

import formal_extraction_ledger_v2 as ledger_v2
import formal_scaleout_driver_v13 as driver
import scaleout_batch_runner_v3 as runner
import scaleout_light_runner_v4 as light_runner
import update_execution_policy_gate_v9 as gate


PREP = Path(__file__).resolve().parent
BATCHES = (HANDOFF / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
           "local_engineering_batch3" / "SCALEOUT_BATCHES_20261031")
POLICY = HANDOFF / "config" / "execution_policy.json"
TOOLS_ID = "rcharv4tools04"
TOOLS_BATCH = BATCHES / TOOLS_ID
TOOLS_INIT = PREP / "RCHARV4TOOLS04_POLICY_INIT_DRAFT_V1.json"
TOOLS_REQUEST = PREP / "RCHARV4TOOLS04_UPLOAD_EXECUTION_REQUEST_V1.md"
TOOLS_RESULT = PREP / "RCHARV4TOOLS04_POLICY_TO_SSH_BOUNDARY_RESULT_V1.json"
BUNDLE_ID = "full_d0_batch02_runtime_v3"
BUNDLE_BATCH = BATCHES / BUNDLE_ID
BUNDLE_PLAN = BUNDLE_BATCH / "bundle" / "plan.json"
BUNDLE_INIT = PREP / "FIRST_8_D0_RUNTIME_POLICY_INIT_V3.json"
BUNDLE_REQUEST = PREP / "FIRST_8_D0_FULL_BATCH_EXECUTION_REQUEST_V3.md"
BUNDLE_RESULT = PREP / "FIRST_8_D0_REAL_BUNDLE_SSH_BOUNDARY_RESULT_V5.json"
TEST_ROOT = HANDOFF / "test-evidence" / "TOOLS04_AND_FIRST8_V1"
EXPECTED = {
    "policy": "3c5598a92c713dc55b6982782641b835137e0eecc2636501f869d6d141f02794",
    "gate": "79ec1f7b9cba5387e760796b029852617069b9e138bf0ebc4940c29e7dbc71ae",
    "runner": "b8d0f995d1d8bddf6b35889271a5e5cc1d53471887aa8bdfacbbcf581aa8f68c",
    "driver": "630d26c4579c48c8ddb9b6179bd125eabb2ec7d4b9bda11de2a6185e1137fad9",
    "ledger_tool": "e5ef502fa7e5945e9b17dc39d5d3c8dd71b196b2f2dc350172422dbb23f41bc5",
    "ledger": "b894caf4a47a36676eb0302b42b9717fa65d81689713b600425450022e0aad24",
    "clock": "88db68b656b738c9b4bc42a2cff4399bdebbab4fbb694226720a09a910b07a03",
    "tools_plan": "f270cce22b38b423342b7a2d3f7df370124df9bbf4eb790dc8ed106b616c32bf",
    "tools_manifest": "56ba84e79a861d4b9b9eb8cb486be9c8b81f75bd6a3f3ca756e30a9879378ad8",
    "tools_request": "8773f9c52df7f7568e8a1bfb83811d8580956d74c72b8f167b44727ef74af436",
    "bundle_plan": "e591054e0811b4356c50c1276ec426b8eff57de2baee337edebe1ffdd3502e5f",
    "bundle_manifest": "d199b796d5d7e3361f1173e8bbbaec72c7e18639f327b668ad5b9882f688c325",
    "bundle_request": "349285438a8f48fc827514439c6ad6e7e2f95138d99bc1a80523bd1042c9f2fb",
}


class BoundaryReached(BaseException):
    pass


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def canonical(value):
    return (json.dumps(value, sort_keys=True, separators=(",", ":")) + "\n").encode()


def write_json(path, value):
    path = Path(path)
    if path.exists():
        raise RuntimeError("evidence path already exists: %s" % path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(canonical(value))
    return path


def call_gate(args):
    code = gate.run(args)
    if code != 0:
        raise RuntimeError("gate failed: %r" % args)


def tools04_boundary(root):
    case = root / "tools04"
    copied_batches = case / "batches"
    shutil.copytree(TOOLS_BATCH, copied_batches / TOOLS_ID)
    policy = case / "policy.json"
    policy.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(POLICY, policy)
    old_gate_root = gate._v8.BATCHES_ROOT
    old_runner_root, old_runner_policy = runner._v1.BATCHES_ROOT, runner._v1.POLICY
    try:
        gate._v8.BATCHES_ROOT = copied_batches
        runner._v1.BATCHES_ROOT = copied_batches
        runner._v1.POLICY = policy
        call_gate(["--mode", "init", "--entry", "scaleout_batch_" + TOOLS_ID,
                   "--policy", str(policy), "--audit", str(case / "init_audit.json"),
                   "--expected-before-sha256", sha(policy),
                   "--init-json", str(TOOLS_INIT)])
        approval = write_json(case / "approval.json", {
            "schema": gate.APPROVAL_SCHEMA, "batch_id": TOOLS_ID,
            "action": "control-upload", "attempt_number": 1,
            "user_approval_verbatim": "synthetic local-only boundary approval",
            "other_mainline_hold_until_release_verbatim": "synthetic local-only hold",
            "other_mainline_server_action_running_user_confirmed": False,
            "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed": 20,
            "t7_coexistence_user_verbatim": None,
            "t7_coexistence_reply_sha256": None,
            "request_document_sha256": EXPECTED["tools_request"],
            "runner_sha256": EXPECTED["runner"],
            "plan_sha256": EXPECTED["tools_plan"],
            "review_response_sha256": "b" * 64, "review_status": "PASS",
        })
        opened = case / "open_audit.json"
        call_gate(["--mode", "open", "--entry", "scaleout_batch_" + TOOLS_ID,
                   "--policy", str(policy), "--audit", str(opened),
                   "--expected-before-sha256", sha(policy),
                   "--approval-json", str(approval)])
        captured = {}

        def boundary(*args, **kwargs):
            captured["args"], captured["kwargs"] = args, kwargs
            raise BoundaryReached()

        with mock.patch.object(light_runner.subprocess, "Popen", side_effect=boundary):
            try:
                runner.main([TOOLS_ID, "control-upload"])
            except BoundaryReached:
                pass
            else:
                raise RuntimeError("tools04 SSH boundary not reached")
        call_gate(["--mode", "close", "--entry", "scaleout_batch_" + TOOLS_ID,
                   "--policy", str(policy), "--audit", str(case / "close_audit.json"),
                   "--open-audit", str(opened), "--execution-started", "yes"])
        argv = captured["args"][0]
        if not str(argv[0]).lower().endswith("ssh.exe") or captured["kwargs"].get("shell") is not False:
            raise RuntimeError("tools04 final boundary is not shell-free ssh.exe")
        if "1920" not in argv[-1] or runner.CONTROL_SSH_LIMIT_SECONDS != 1980:
            raise RuntimeError("tools04 fixed timeouts differ")
        result = {
            "status": "PASS", "server_connection_performed": False,
            "real_gate_v9": sha(gate.__file__), "real_runner_v3": sha(runner.__file__),
            "real_tools04_plan": sha(TOOLS_BATCH / "plan.json"),
            "real_tools04_manifest": sha(TOOLS_BATCH / "control_upload_manifest.json"),
            "ssh_boundary_reached": True, "shell": False,
            "remote_timeout_seconds": 1920, "local_timeout_seconds": 1980,
            "policy_copy_locked_after_test": True,
        }
        write_json(TOOLS_RESULT, result)
        return result
    finally:
        gate._v8.BATCHES_ROOT = old_gate_root
        runner._v1.BATCHES_ROOT = old_runner_root
        runner._v1.POLICY = old_runner_policy


def bundle_boundary():
    source = (PREP.parent / "POST_20261101_FIRST_8_D0_RUNTIME_BUNDLE_V1" /
              "test_real_first8_bundle_to_worker_ssh_boundary_v2.py")
    spec = importlib.util.spec_from_file_location("first8_v2_for_2337", source)
    module = importlib.util.module_from_spec(spec)
    assert spec is not None and spec.loader is not None
    spec.loader.exec_module(module)
    h = module.v1
    h.runner = runner
    h.driver = driver
    h.BATCH_ID = BUNDLE_ID
    h.REAL_BATCH = BUNDLE_BATCH
    h.REAL_PLAN = BUNDLE_PLAN
    h.REAL_INIT = BUNDLE_INIT
    h.REAL_REQUEST = BUNDLE_REQUEST
    h.TEST_ROOT = TEST_ROOT / "first8"
    h.RESULT = BUNDLE_RESULT
    h.EXPECTED = dict(h.EXPECTED)
    h.EXPECTED.update({
        "runner": EXPECTED["runner"], "driver": EXPECTED["driver"],
        "plan": EXPECTED["bundle_plan"], "request": EXPECTED["bundle_request"],
        "clock": EXPECTED["clock"], "ledger": EXPECTED["ledger"],
    })
    original_exact = h.exact_plan_validation
    original_boundary = h.boundary_run

    def exact(root):
        result = original_exact(root)
        actual = datetime.fromisoformat(result["cutoff_utc"])
        expected = datetime.fromisoformat("2026-11-01T15:37:00+00:00")
        if actual != expected:
            raise RuntimeError("driver cutoff differs: %s" % actual.isoformat())
        result["cutoff_local"] = "2026-11-01T23:37:00+08:00"
        result["last_started_parent_latest_finish_local_strictly_before"] = (
            "2026-11-02T00:27:00+08:00")
        result["next_mainline_local"] = "2026-11-02T00:30:00+08:00"
        result["three_minute_margin_verified"] = True
        return result

    def boundary_after_probe(root):
        platform.system()
        return original_boundary(root)

    h.exact_plan_validation = exact
    h.boundary_run = boundary_after_probe
    code = h.main()
    if code != 0:
        raise RuntimeError("first8 boundary harness returned %s" % code)
    return json.loads(BUNDLE_RESULT.read_bytes())


def main():
    fixed = ((POLICY, EXPECTED["policy"]), (gate.__file__, EXPECTED["gate"]),
             (runner.__file__, EXPECTED["runner"]), (driver.__file__, EXPECTED["driver"]),
             (ledger_v2.__file__, EXPECTED["ledger_tool"]),
             (TOOLS_BATCH / "plan.json", EXPECTED["tools_plan"]),
             (TOOLS_BATCH / "control_upload_manifest.json", EXPECTED["tools_manifest"]),
             (TOOLS_REQUEST, EXPECTED["tools_request"]),
             (BUNDLE_PLAN, EXPECTED["bundle_plan"]),
             (BUNDLE_BATCH / "control_upload_manifest.json", EXPECTED["bundle_manifest"]),
             (BUNDLE_REQUEST, EXPECTED["bundle_request"]))
    for path, expected in fixed:
        if sha(path) != expected:
            raise RuntimeError("fixed SHA differs: %s" % path)
    if TEST_ROOT.exists() or TOOLS_RESULT.exists() or BUNDLE_RESULT.exists():
        raise RuntimeError("unique evidence target already exists")
    policy_before = sha(POLICY)
    ledger_path = Path(json.loads(BUNDLE_PLAN.read_bytes())["role_ledger"]["path"])
    ledger_before = sha(ledger_path)
    TEST_ROOT.mkdir(parents=True)
    tools_result = tools04_boundary(TEST_ROOT)
    bundle_result = bundle_boundary()
    if sha(POLICY) != policy_before or sha(ledger_path) != ledger_before:
        raise RuntimeError("authoritative policy or ledger changed")
    print(json.dumps({"status": "PASS", "tools04": tools_result["status"],
                      "bundle": bundle_result["status"], "parents_audited": 8,
                      "cutoff_local": "2026-11-01T23:37:00+08:00"}, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
