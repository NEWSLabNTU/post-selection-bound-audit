"""Exercise v11 drafts, historical blocking and nonstart proofs on policy copies."""
import ast
import json
import sys
import time
from datetime import timedelta
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import a4_action_common_v11 as c
import a4_action_gate_v11 as gate
import a4_action_runner_v11 as runner
import a4_detached_remote_v4 as remote
import a4_detached_supervisor_v3 as sup
import test_a4_detached_chain_v1 as earlier
import test_a4_diag_bundle_upload_draft_v2 as upload_test
from a4_action_wire_v3 import canonical, digest, now
from prepare_a4_detached_pidfd_drafts_v1 import BUNDLE, DRAFTS, OLD_TASK, SOURCE, TASK
from prepare_a4_detached_r1_drafts_v1 import READY, save


class LaunchCase(earlier.Case):
    def action(self, mode, *args):
        return gate.main([mode, *self.args, "--before-sha256", c.read_policy(self.policy)[1],
                          "--audit", str(self.root / (mode + "_audit.json")), *args])

    def execute(self, scenario, expected):
        inspected = []

        def injected(argv, **kwargs):
            assert argv[-1] == runner.command(self.plan) and kwargs["shell"] is False
            self.calls.append(argv)
            policy = c.read_policy(self.policy)[0]

            def inspect(script):
                assert b"a4_detached_remote_v4.py" in script and b"a4_detached_process_v3.py" in script
                expr = ast.parse(script).body[-1].exc.args[0]
                config = json.loads(ast.literal_eval(expr.args[0].args[0]))
                assert config["entry"] == TASK and config["plan_sha256"] == self.plan_pin["sha256"]
                assert config["bundle_root"] == self.plan["payload"]["bundle"]["root"]
                assert config["bundle_files"] == c.file_shas(self.plan["payload"]["bundle"]["files"])
                assert config["limits"] == self.plan["limits"] and config["gpu_memory_cap_mib"] == 7168
                assert config["transport_seconds"] == 300
                files = remote.base.package(config)
                assert {name: digest(raw) for name, raw in files.items()} == c.file_shas(self.plan["payload"]["files"])
                assert json.loads(files["training_request.json"])["diagnostic_observation"] is True
                inspected.append(len(script))

            with patch.multiple(earlier, c=c, runner=runner, remote=remote, sup=sup):
                if scenario == "running":
                    raw, code = earlier.launch_result(self, policy), 0
                else:
                    value = json.loads(earlier.wire(self, policy, outcome="LAUNCH_REFUSED",
                                                   error="synthetic preflight refusal"))
                    if scenario != "missing":
                        value["never_started"] = {"schema": remote.NEVER_STARTED_SCHEMA, "phase": "PIDFD_PREFLIGHT",
                                                  "task_root_absent": scenario != "root_present",
                                                  "marker_child_spawned": scenario == "spawned"}
                    if scenario == "wrong_marker":
                        value["target"]["marker"] = TASK + ":1:" + "f" * 32
                    if scenario == "unknown_with_proof":
                        value["outcome"] = "LAUNCH_UNKNOWN"
                    raw, code = canonical(value), 0 if scenario == "unknown_with_proof" else 2
            return earlier.legacy.FakePopen(raw, b"", code, inspect)

        assert runner.main(self.args, popen=injected) == (0 if scenario == "running" else 2)
        assert len(self.calls) == len(inspected) == 1
        opened = self.root / "open_audit.json"
        assert self.action("close", "--open-audit", str(opened), "--open-audit-sha256", c.sha(opened),
                           "--execution-started", "yes") == 0
        assert c.read_policy(self.policy)[0][TASK]["remote_occupancy"] == "LAUNCH_UNKNOWN"
        assert self.action("record-result") == 0
        row = c.read_policy(self.policy)[0][TASK]
        assert row["execution_forbidden"] and row["hold_released_by_gate"] is False
        assert (row["status"], row["remote_occupancy"]) == expected
        return {"status": row["status"], "remote_occupancy": row["remote_occupancy"],
                "payload_bytes": inspected[0], "runner_ssh_popen_calls": len(self.calls)}

    def bind_approval(self, text):
        self.request.write_bytes(text.read_bytes())
        self.approval["request_document_sha256"] = c.sha(self.request)
        self.approval["user_approval_verbatim"] += " " + c.SIGNAL_SCOPE


def finalized_launch(base, plan):
    files = plan["payload"]["files"]
    spec, projection = (c.json_pin(files[name]) for name in ("task_spec.json", "task_policy.json"))
    assert plan["status"] == spec["status"] == "DRAFT" and spec["per_task_user_execution_authorized"] is False
    assert projection["calibration_pilot"]["authorized"] is False
    projection["calibration_pilot"].update(authorized=True, gpu_startup_queries_and_run_authorized=True,
                                           expires_at=(now() + timedelta(hours=11)).isoformat())
    files["task_policy.json"] = save(base / "tp.json", projection)
    spec.update(status=READY, per_task_user_execution_authorized=True)
    spec["controls"]["policy"]["sha256"] = files["task_policy.json"]["sha256"]
    files["task_spec.json"] = save(base / "ts.json", spec)
    plan["status"] = READY
    c.validate_plan(plan)
    return plan


def main():
    base = HERE / "test-evidence" / f"PIDFD_{time.time_ns()}"
    base.mkdir()
    live = c.LIVE_POLICY.read_bytes()
    historical = json.loads(live)[OLD_TASK]
    assert historical["remote_occupancy"] == "LAUNCH_UNKNOWN" and historical["launch_result"] == {"outcome": "LAUNCH_REFUSED"}
    upload_path = DRAFTS / "DIAGNOSTIC_BUNDLE_UPLOAD_PLAN_DRAFT_V3.json"
    launch_path = DRAFTS / "DIAGNOSTIC_RAW_LAUNCH_PLAN_DRAFT_V3.json"
    upload, launch = (json.loads(path.read_bytes()) for path in (upload_path, launch_path))
    prereq = json.loads((DRAFTS / "DIAGNOSTIC_BUNDLE_PREREQUISITE_V3.json").read_bytes())
    assert upload["status"] == "DRAFT" and upload["payload"]["files"] == prereq["bundle"]["files"]
    assert launch["payload"]["bundle"] == prereq["bundle"]
    request = c.json_pin(launch["payload"]["files"]["training_request.json"])
    previous = json.loads((SOURCE / "DIAGNOSTIC_RAW_LAUNCH_PLAN_DRAFT_V2.json").read_bytes())
    previous_request = c.json_pin(previous["payload"]["files"]["training_request.json"])
    assert all(request[key] == previous_request[key] for key in request
               if key not in {"attempt_id", "output_dir", "model_sources"})
    assert {key: row["sha256"] for key, row in request["model_sources"].items()} == {
        key: row["sha256"] for key, row in previous_request["model_sources"].items()}
    assert launch["limits"] == previous["limits"] and launch["entry"] == TASK and upload["entry"] == BUNDLE
    upload["status"] = READY
    upload_copy = None
    uploads = {}
    upload_text = DRAFTS / "DIAGNOSTIC_BUNDLE_UPLOAD_APPROVAL_REQUEST_DRAFT_V3.md"
    with patch.multiple(upload_test, c=c, gate=gate, runner=runner, TEXT=upload_text):
        for key, mismatch in (("pass", False), ("bad", True)):
            case = upload_test.UploadCase(base / ("up_" + key), live, upload)
            uploads[key] = case.execute(mismatch)
            if not mismatch:
                upload_copy = case.policy.read_bytes()
    assert upload_copy is not None
    launch = finalized_launch(base, launch)
    launch_text = DRAFTS / "DIAGNOSTIC_RAW_LAUNCH_APPROVAL_REQUEST_DRAFT_V3.md"
    blocked = LaunchCase(base / "blocked", upload_copy, launch)
    blocked.bind_approval(launch_text)
    blocked.prepare(expected=2)
    assert not blocked.calls

    # This synthetic fixture alone simulates a resolved predecessor, solely
    # to test the new launch. The actual v1 receipt cannot authorize release.
    test_policy = json.loads(upload_copy)
    test_policy[OLD_TASK]["remote_occupancy"] = "RELEASED_NEVER_STARTED"
    results = {}
    scenarios = {
        "running": ("LAUNCHED", "LAUNCHED"),
        "proved": ("LAUNCH_REFUSED", "RELEASED_NEVER_STARTED"),
        "missing": ("LAUNCH_REFUSED", "LAUNCH_UNKNOWN"),
        "root_present": ("LAUNCH_UNKNOWN", "LAUNCH_UNKNOWN"),
        "spawned": ("LAUNCH_UNKNOWN", "LAUNCH_UNKNOWN"),
        "wrong_marker": ("LAUNCH_UNKNOWN", "LAUNCH_UNKNOWN"),
        "unknown_with_proof": ("LAUNCH_UNKNOWN", "LAUNCH_UNKNOWN"),
    }
    for scenario, expected in scenarios.items():
        case = LaunchCase(base / scenario, canonical(test_policy), launch)
        case.bind_approval(launch_text)
        case.prepare()
        results[scenario] = case.execute(scenario, expected)
    assert c.LIVE_POLICY.read_bytes() == live
    print(json.dumps(save(base / "SUMMARY.json", {
        "status": "PASS", "draft_sha256": {"upload": c.sha(upload_path), "launch": c.sha(launch_path)},
        "uploads": uploads, "launch": results, "historical_refusal_still_blocks": True,
        "synthetic_predecessor_release_only": True, "live_policy_sha256": digest(live)})))


if __name__ == "__main__":
    main()
