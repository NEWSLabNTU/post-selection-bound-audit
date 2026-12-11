"""Exercise the V2 parameter values with real entrypoints and synthetic metadata."""
import json
import subprocess
import sys
import tempfile
from datetime import timedelta
from pathlib import Path

HERE = Path(__file__).resolve().parent
GAPS = HERE.parent / "POST_20261106_A4_GAPS_V1"
sys.path.insert(0, str(GAPS))
from test_a4_action_chain_v2 import ChainCase, c, from_pin, synthetic_task_return, task_fixture, write
from a4_action_wire_v2 import digest, now, timeouts
from test_a4_phases_v2 import pinned

PREREG_SHA = "d9d617a75a55c6161451d46f799bd632b14bcb7080d90b3b821051d6fff99809"


def preflight(pin):
    return subprocess.run([sys.executable, "-I", "-B", str(GAPS / "a4_remote_stage_v4.py"),
                           "codec-1", "--spec", pin["path"], "--spec-sha256", pin["sha256"], "--preflight-only"],
                          capture_output=True, text=True, timeout=45)


def rebind(base, task, upload, local_spec, prereg_bytes, draft, phase_draft):
    spec = from_pin(local_spec)
    local = base / "g1"
    phase = from_pin(spec["plan"])
    phase["u_rule"] = phase_draft["u_rule"]
    phase["k_freeze"] = phase_draft["k_freeze"]
    phase["preregistration_sha256"] = PREREG_SHA
    phase["stages"][0]["limits"] = phase_draft["stages"][0]["limits"]
    phase_pin = write(base / "bound_phase.json", phase)
    prereg = pinned(base / "bound_prereg.json", prereg_bytes)
    limits = phase["stages"][0]["limits"]
    task["limits"] = draft["limits"]
    bundle = task["payload"]["bundle"]
    files = bundle["files"]
    files.update({"phase_plan.json": phase_pin, "preregistration.json": prereg})
    task_files = task["payload"]["files"]
    remote = from_pin(task_files["task_spec.json"])
    for side, target, request_pin, policy_pin in (
        ("local", spec, spec["controls"]["request"], spec["controls"]["policy"]),
        ("remote", remote, files["training_request.json"], task_files["task_policy.json"]),
    ):
        request = from_pin(request_pin)
        request.update(a4_plan_sha256=phase_pin["sha256"], preregistration_sha256=PREREG_SHA, limits=limits)
        new_request = write(local / (side + "_request.json"), request)
        policy = from_pin(policy_pin)
        policy["calibration_pilot"].update(request_sha256=new_request["sha256"], limits=limits,
                                          expires_at=(now() + timedelta(hours=9)).isoformat(),
                                          preregistration_sha256=PREREG_SHA)
        new_policy = write(local / (side + "_policy.json"), policy)
        target["paired_provisional_updates"] = target["stage2_update_budget_cap"] = 19200
        if side == "local":
            target["plan"] = phase_pin
            target["controls"].update(preregistration=prereg, request=new_request, policy=new_policy)
        else:
            for key, item in (("preregistration", prereg), ("request", new_request), ("policy", new_policy)):
                target["controls"][key]["sha256"] = item["sha256"]
            target["plan"]["sha256"] = phase_pin["sha256"]
            files["training_request.json"] = new_request
            task_files["task_policy.json"] = new_policy
            task_files["task_spec.json"] = write(base / "bound_remote_spec.json", remote)
    upload["payload"]["files"] = files
    return write(local / "bound_local_spec.json", spec)


def main():
    prereg_path = c.LIVE_POLICY.parent / "preregistration.json"
    prereg_bytes = prereg_path.read_bytes()
    policy_bytes = c.LIVE_POLICY.read_bytes()
    assert digest(prereg_bytes) == PREREG_SHA
    src = HERE / "PARAM_BOUND_DRAFTS_V2"
    draft = json.loads((src / "G3_CODEC1_TASK_PLAN_V2_DRAFT.json").read_bytes())
    phase_draft = from_pin(draft["payload"]["bundle"]["files"]["phase_plan.json"])
    refusal = preflight(draft["payload"]["files"]["task_spec.json"])
    assert refusal.returncode == 2 and "A4 draft/identity differs" in refusal.stderr
    assert draft["status"] == phase_draft["status"] == "DRAFT"
    assert phase_draft["u_rule"]["updates"] == 19200
    assert draft["limits"] == dict(action_seconds=28800, gate_overhead_seconds=60,
                                  output_bytes=16777216, return_bytes=25165824)
    # The historical gate explicitly accepts copy tests only under its own
    # test-evidence root. No actual role artifacts or SSH are used.
    evidence = GAPS / "test-evidence"
    with tempfile.TemporaryDirectory(prefix="parameter_v2_", dir=evidence) as directory:
        root = Path(directory)
        build, upload_dir, task_dir = (root / name for name in ("build", "upload", "task"))
        for path in (build, upload_dir, task_dir):
            path.mkdir()
        task, upload, local_spec = task_fixture(build)
        local_spec = rebind(build, task, upload, local_spec, prereg_bytes, draft, phase_draft)
        u = ChainCase(upload_dir, policy_bytes, upload)
        u.open()
        proof = c.file_shas(upload["payload"]["files"])
        assert u.execute(u.envelope("UPLOAD_VERIFIED", verified=proof), 0) == 0
        accepted, _, _ = u.close()
        predecessors = {upload["entry"]: accepted}
        for store in task["payload"]["role_stores"].values():
            predecessors[store["entry"]] = {"status": "PASS", "completed_action": "aggregate",
                                            "role_store": {"root": store["root"], "manifests": store["manifests"]}}
        t = ChainCase(task_dir, policy_bytes, task, predecessors)
        outer_expiry = (now() + timedelta(hours=10)).isoformat()
        t.approval_value.update(expires_at=outer_expiry, server_expires_at=outer_expiry, **{c.QUIET: 600})
        t.open()

        def at_boundary():
            result = preflight(local_spec)
            assert result.returncode == 0, result.stderr
            assert json.loads(result.stdout)["status"] == "A4_PREFLIGHT_ONLY_NO_EXECUTION"
            return synthetic_task_return(t, proof)

        assert t.execute(at_boundary, 0, delayed_return=True) == 0
        entry, _, config = t.close()
        assert entry["status"] == "PASS"
        assert config["limits"] == draft["limits"]
        assert config["timeouts"] == timeouts(draft["limits"])
        assert proof["preregistration.json"] == PREREG_SHA
    assert prereg_path.read_bytes() == prereg_bytes and c.LIVE_POLICY.read_bytes() == policy_bytes
    print(json.dumps({"status": "PASS_SYNTHETIC", "real_draft_refused_exit": refusal.returncode,
                      "real_g1_preflight_exit": 0, "g3_upload_injected_ssh_popen_calls": len(u.calls),
                      "g3_task_injected_ssh_popen_calls": len(t.calls), "hold_released": False,
                      "live_policy_sha256": digest(policy_bytes), "preregistration_sha256": PREREG_SHA,
                      "H": 19200, "pilot_cap_per_arm": 19200, "limits": config["limits"],
                      "timeouts": config["timeouts"]}, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
