"""Run v4 preflight and the true G3 gate/runner with an injected SSH Popen."""
import copy
import json
import subprocess
import sys
import tempfile
from datetime import timedelta
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from prepare_a4_codec1_launch_v1 import GAPS, POLICY_SHA, PREREG_SHA, c, load, pin, save, sha
from a4_action_wire_v2 import now, timeouts
from a4_action_remote_v2 import package
from test_a4_action_chain_v2 import ChainCase, modules, synthetic_task_return


def preflight(spec):
    return subprocess.run([sys.executable, "-I", "-B", str(GAPS / "a4_remote_stage_v4.py"),
                           "codec-1", "--spec", spec["path"], "--spec-sha256", spec["sha256"], "--preflight-only"],
                          capture_output=True, text=True, timeout=45)


def authorization(policy, request, controls, request_sha):
    return {"role_freeze": policy["role_freeze"],
            "calibration_pilot": {"authorized": True, "purpose": "A4_calibration_only",
                                  "roles": ["D0", "V0"], "request_sha256": request_sha,
                                  "control_sha256": {k: controls[k]["sha256"] for k in ("freeze", "parents", "contract")},
                                  "preregistration_sha256": controls["preregistration"]["sha256"],
                                  "old_assets_sha256": controls["old_assets"]["sha256"],
                                  "expires_at": (now() + timedelta(hours=9)).isoformat(),
                                  "tool_sha256": request["code_sha256"],
                                  "training_tool_sha256": request["training_code_sha256"],
                                  "calibration_tool_sha256": request["calibration_code_sha256"],
                                  "limits": request["limits"], "device": request["training"]["device"],
                                  "gpu_startup_queries_and_run_authorized": True}}


def main():
    live_policy = c.LIVE_POLICY.read_bytes()
    prereg = c.LIVE_POLICY.parent / "preregistration.json"
    assert sha(live_policy) == POLICY_SHA and pin(prereg)["sha256"] == PREREG_SHA
    policy = json.loads(live_policy)
    out = HERE / "LAUNCH_BOUND_V1"
    upload = load(pin(out / "G3_CODEC1_UPLOAD_PLAN_V2_BOUND_DRAFT_V1.json"))
    task = load(pin(out / "G3_CODEC1_TASK_PLAN_V2_BOUND_DRAFT_V1.json"))
    spec_pin = task["payload"]["files"]["task_spec.json"]
    spec = load(spec_pin)
    phase = load(upload["payload"]["files"]["phase_plan.json"])
    request = load(upload["payload"]["files"]["training_request.json"])
    evidence = load(pin(out / "CODEC1_REUSE_CONDITION2_PINS_V1.json"))
    denied = preflight(spec_pin)
    assert denied.returncode == 2 and "A4 draft/identity differs" in denied.stderr
    upload.update(status="READY_FOR_SEPARATE_USER_APPROVAL")
    upload["limits"].update(action_seconds=120, return_bytes=2097152)
    task.update(status="READY_FOR_SEPARATE_USER_APPROVAL")
    assert phase["u_rule"]["updates"] == spec["paired_provisional_updates"] == spec["stage2_update_budget_cap"] == 19200
    assert request["limits"] == {"seconds": 28800, "output_bytes": 16777216}
    assert task["limits"]["return_bytes"] == 25165824
    files = upload["payload"]["files"]

    with tempfile.TemporaryDirectory(prefix="codec1launch_", dir=GAPS / "test-evidence") as td:
        base = Path(td)
        modules(base / "modules")
        local = copy.deepcopy(spec)
        local.update(status="READY_FOR_SEPARATE_USER_APPROVAL", module_root=str(base / "modules"),
                     output_dir=str(base / "training"))
        local["plan"] = files["phase_plan.json"]  # Exact final G1 plan bytes.
        for key, name in c.BUNDLE_CONTROLS.items():
            local["controls"][key] = files[name]
        local_request = copy.deepcopy(request)
        local_request["output_dir"] = local["output_dir"]
        for role, kinds in local_request["data_artifacts"].items():
            for kind, row in kinds.items():
                actual = evidence["role_stores"][role]["local_manifest_pins"][kind]
                assert row["sha256"] == actual["sha256"] == pin(Path(actual["path"]))["sha256"]
                row["path"] = actual["path"]
        for key, name in c.BUNDLE_MODELS.items():
            local_request["model_sources"][key] = files[name]
        req_pin = save(base, "local_preflight_request.json", local_request)
        local["controls"]["request"] = req_pin
        local["controls"]["policy"] = save(base, "local_preflight_policy.json",
            authorization(policy, local_request, local["controls"], req_pin["sha256"]))
        local_spec = save(base, "local_preflight_spec.json", local)
        direct = preflight(local_spec)
        assert direct.returncode == 0, direct.stderr
        preflight_output = json.loads(direct.stdout)
        assert preflight_output == {"arrays_read": False, "gpu_used": False, "stage": "codec-1",
                                    "status": "A4_PREFLIGHT_ONLY_NO_EXECUTION"}

        remote = copy.deepcopy(spec)
        remote.update(status="READY_FOR_SEPARATE_USER_APPROVAL", per_task_user_execution_authorized=True)
        remote_policy = save(base, "synthetic_task_policy.json",
            authorization(policy, request, spec["controls"], spec["controls"]["request"]["sha256"]))
        remote["controls"]["policy"]["sha256"] = remote_policy["sha256"]
        remote_spec = save(base, "synthetic_task_spec.json", remote)
        task["payload"]["files"].update({"task_policy.json": remote_policy, "task_spec.json": remote_spec})
        c.validate_plan(task)
        try:
            c.dependencies(policy, task)
        except ValueError as exc:
            missing = str(exc)
            assert missing == "task needs the exact bundle upload PASS", missing
        else:
            raise AssertionError("task accepted without upload PASS")
        uroot, troot = base / "upload", base / "task"
        uroot.mkdir()
        troot.mkdir()
        u = ChainCase(uroot, live_policy, upload)
        u.open()
        proof = c.file_shas(files)
        assert u.execute(u.envelope("UPLOAD_VERIFIED", verified=proof), 0) == 0
        uploaded, _, upload_config = u.close()
        assert uploaded["status"] == "PASS" and uploaded["file_sha256"] == proof
        assert {name: sha(raw) for name, raw in package(upload_config).items()} == proof
        # Keep the actual PASS role entries intact; only the upload PASS is synthetic.
        t = ChainCase(troot, u.policy.read_bytes(), task)
        cutoff = (now() + timedelta(hours=10)).isoformat()
        t.approval_value.update(expires_at=cutoff, server_expires_at=cutoff, **{c.QUIET: 600})
        t.open()

        def at_boundary():
            result = preflight(local_spec)
            assert result.returncode == 0, result.stderr
            return synthetic_task_return(t, proof)

        assert t.execute(at_boundary, 0, delayed_return=True) == 0
        accepted, _, task_config = t.close()
        assert accepted["status"] == "PASS" and not (base / "training").exists()
        assert task_config["timeouts"] == timeouts(task["limits"])
        actual = json.loads(t.policy.read_bytes())
        for entry in evidence["role_stores"].values():
            assert actual[entry["entry"]] == policy[entry["entry"]]
    assert c.LIVE_POLICY.read_bytes() == live_policy and pin(prereg)["sha256"] == PREREG_SHA
    print(json.dumps({"status": "PASS_LOCAL_ONLY", "draft_refusal_exit": denied.returncode,
                      "v4_preflight": preflight_output, "v4_preflight_exit": direct.returncode,
                      "missing_upload_refusal": missing, "upload_sha_readback_synthetic": proof,
                      "upload_ssh_popen_calls": len(u.calls), "task_ssh_popen_calls": len(t.calls),
                      "upload_payload_bytes": len(u.script), "upload_test_action_seconds": upload["limits"]["action_seconds"],
                      "upload_test_return_bytes": upload["limits"]["return_bytes"],
                      "task_timeouts": task_config["timeouts"], "preregistration_sha256": PREREG_SHA,
                      "live_policy_sha256": POLICY_SHA}, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
