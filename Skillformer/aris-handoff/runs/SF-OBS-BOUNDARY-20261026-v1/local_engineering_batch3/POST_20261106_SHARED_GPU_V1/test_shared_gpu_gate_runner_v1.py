"""Real v3 gate/runner on policy copies; only SSH Popen is injected."""
import base64
import copy
import json
import shutil
import subprocess
import sys
import time
from datetime import timedelta
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOLS = HERE.parents[3] / "tools"
GAPS = HERE.parent / "POST_20261106_A4_GAPS_V1"
PREP = HERE.parent / "POST_20261106_A4_CODEC1_LAUNCH_PREP_V1"
DRAFTS = HERE / "CODEC1_SHARED_GPU_DRAFTS_V1"
sys.path[:0] = [str(HERE), str(TOOLS), str(GAPS), str(PREP)]

import a4_action_common_v3 as c
import a4_action_gate_v3 as gate
import a4_action_runner_v3 as runner
import a4_remote_stage_v5 as stage
from a4_action_wire_v3 import canonical, digest, GPU_STAGE_STATUS, GPU_STATUS, gpu_artifact_name, now
from test_a4_action_chain_v2 import FakePopen
from test_a4_codec1_launch_v1 import authorization


def save(path, value):
    with path.open("xb") as stream:
        stream.write(canonical(value))
    return {"path": str(path), "sha256": c.sha(path)}


def read(name):
    return json.loads((DRAFTS / name).read_bytes())


def preflight(spec):
    command = [sys.executable, "-I", "-B", str(HERE / "a4_remote_stage_v5.py"), "codec-1",
               "--spec", spec["path"], "--spec-sha256", spec["sha256"], "--preflight-only"]
    return subprocess.run(command, capture_output=True, text=True, timeout=45)


def local_render(base, spec, bundle, original_policy):
    modules = base / "module_closure"
    modules.mkdir()
    for name, expected in stage.REVIEWED.items():
        source = Path(bundle[name]["path"])
        assert expected == c.sha(source)
        shutil.copyfile(source, modules / name)
    local = copy.deepcopy(spec)
    local.update(module_root=str(modules), output_dir=str(base / "training"), plan=bundle["phase_plan.json"])
    for key, name in c.BUNDLE_CONTROLS.items():
        local["controls"][key] = bundle[name]
    request = c.json_pin(bundle["training_request.json"])
    request["output_dir"] = local["output_dir"]
    reuse = read("CODEC1_REUSE_CONDITION2_SHARED_GPU_PINS_V1.json")
    for role, parts in request["data_artifacts"].items():
        for kind, row in parts.items():
            artifact = reuse["role_stores"][role]["local_manifest_pins"][kind]
            assert row["sha256"] == artifact["sha256"]
            c.read_pin(artifact)
            row["path"] = artifact["path"]
    request["model_sources"] = {k: bundle[v] for k, v in c.BUNDLE_MODELS.items()}
    req = save(base / "preflight_request.json", request)
    local["controls"]["request"] = req
    local["controls"]["policy"] = save(base / "preflight_policy_projection.json",
                                       authorization(original_policy, request, local["controls"], req["sha256"]))
    return save(base / "preflight_spec.json", local)


def refused_preflights(base, local_spec):
    original_spec = c.json_pin(local_spec)
    original_request = c.json_pin(original_spec["controls"]["request"])
    original_policy = c.json_pin(original_spec["controls"]["policy"])
    cases = (
        ("missing", None, None, "shared GPU task needs an exact authorized integer cap"),
        ("float", 4096.0, 4096.0, "shared GPU task needs an exact authorized integer cap"),
        ("auth_mismatch", 4096, 6144, "finite explicit task time/storage limits required"),
        ("plan_mismatch", 6144, 6144, "task/plan limits differ"),
    )
    for label, request_cap, auth_cap, expected in cases:
        spec = copy.deepcopy(original_spec)
        request = copy.deepcopy(original_request)
        policy = copy.deepcopy(original_policy)
        auth = policy["calibration_pilot"]
        for limits, cap in ((request["limits"], request_cap), (auth["limits"], auth_cap)):
            if cap is None:
                del limits["gpu_memory_cap_mib"]
            else:
                limits["gpu_memory_cap_mib"] = cap
        spec["controls"]["request"] = save(base / ("bad_request_" + label + ".json"), request)
        auth["request_sha256"] = spec["controls"]["request"]["sha256"]
        spec["controls"]["policy"] = save(base / ("bad_projection_" + label + ".json"), policy)
        result = preflight(save(base / ("bad_spec_" + label + ".json"), spec))
        assert result.returncode == 2 and expected in result.stderr, (label, result.stderr)
    return [label for label, *_ in cases]


class Case:
    def __init__(self, root, policy_bytes, plan):
        self.root, self.plan = root, plan
        root.mkdir()
        self.policy = root / "policy_copy.json"
        self.policy.write_bytes(policy_bytes)
        self.plan_pin = save(root / "plan.json", plan)
        self.request = root / "SYNTHETIC_ONLY_request.md"
        self.request.write_bytes(b"SYNTHETIC ONLY; NO SERVER AUTHORIZATION\n")
        self.review = root / "SYNTHETIC_ONLY_review.md"
        self.review.write_bytes(b"VERDICT: PASS\nSYNTHETIC ONLY\n")
        self.args = ["--policy", str(self.policy), "--plan", self.plan_pin["path"],
                     "--plan-sha256", self.plan_pin["sha256"]]
        stamp = now()
        self.approval = {
            "schema": c.APPROVAL_SCHEMA, "contract_id": c.CONTRACT,
            "entry": plan["entry"], "action": plan["action"], "attempt_number": 1,
            "plan_sha256": self.plan_pin["sha256"], "request_document_sha256": c.sha(self.request),
            "review_status": "PASS", "review_response": {"path": str(self.review), "sha256": c.sha(self.review)},
            "user_approval_verbatim": "SYNTHETIC ONLY", "occupancy_window_id": "synthetic-local",
            "occupancy_hold_user_guaranteed": True, "occupancy_released_user_confirmed": False,
            "vpn_connected_user_confirmed": True, "local_awake_user_confirmed": True,
            "K_mainline_mutex_released_user_confirmed": True,
            "expires_at": (stamp + timedelta(hours=10)).isoformat(),
            "server_expires_at": (stamp + timedelta(hours=10)).isoformat(),
            "vpn_evidence": save(root / "synthetic_vpn.json", {
                "argv": ["rasdial"], "exit_code": 0, "stdout": "Connected to\nNEWSLAB442\n",
                "require_escalated": True, "observed_at_utc": stamp.isoformat(), "method_sha256": c.VPN_METHOD_SHA}),
            "clock_measurement": save(root / "synthetic_clock.json", {
                "schema": "skillformer_server_clock_offset_measurement_v1", "contract_id": c.CONTRACT,
                "round_trip_seconds": 1, "server_clock_offset_seconds": 0, "local_before_utc": stamp.isoformat()}),
            c.QUIET: 491, c.RUNNING: False, c.GPU_QUIET: False, **{field: None for field in c.COEXISTENCE},
        }
        self.calls = []

    def action(self, mode, *args):
        return gate.main([mode, *self.args, "--before-sha256", c.sha(self.policy),
                          "--audit", str(self.root / (mode + "_audit.json")), *args])

    def open(self, expected=0):
        assert self.action("init", "--request", str(self.request), "--request-sha256", c.sha(self.request)) == 0
        ap = save(self.root / "approval.json", self.approval)
        assert self.action("open", "--approval", ap["path"], "--approval-sha256", ap["sha256"]) == expected
        if expected:
            entry = json.loads(self.policy.read_bytes())[self.plan["entry"]]
            assert entry["status"] == "LOCKED_NOT_STARTED" and entry["attempts_started"] == 0
            assert entry["execution_forbidden"] and not any(entry[key] for key in c.ALL_AUTH)

    def envelope(self, *, refusal=False):
        payload = self.plan["payload"]
        proof = c.file_shas(payload["bundle"]["files"] if refusal else payload["files"])
        stamp = now().isoformat()
        envelope = {
            "schema": c.RESULT_SCHEMA, "entry": self.plan["entry"], "action": self.plan["action"],
            "plan_sha256": self.plan_pin["sha256"], "remote_root": self.plan["remote_root"],
            "server_started_at": stamp, "server_finished_at": stamp,
            "child_started_at": None, "child_finished_at": None, "child_exit": None,
            "status": "UPLOAD_VERIFIED", "error": None, "details": None, "verified_files": proof,
            "artifacts": {},
        }
        if refusal:
            observation = {"schema": "skillformer_gpu_capacity_observation_v1", "phase": "startup",
                           "checked_at_utc": stamp, "gpu_count": 1, "memory_used_mib": 26625,
                           "memory_total_mib": 32768, "utilization_gpu_pct": 87, "compute_process_count": 2,
                           "free_mib": 6143, "cap_mib": 4096, "required_free_mib": 6144,
                           "decision": "INSUFFICIENT", "reason": "insufficient_free_memory", "unknown_fields": []}
            raw = canonical(observation)
            envelope.update(child_started_at=stamp, child_finished_at=stamp, child_exit=3, status=GPU_STATUS,
                            details={"status": GPU_STAGE_STATUS, "phase": "startup",
                                     "retry": False, "observation": observation},
                            artifacts={gpu_artifact_name("startup"): {
                                "size_bytes": len(raw), "sha256": digest(raw),
                                "b64": base64.b64encode(raw).decode("ascii")}})
        return canonical(envelope)

    def run(self, return_code, wire):
        def popen(argv, **kw):
            assert kw["shell"] is False and argv[-1] == runner.command(self.plan)
            self.calls.append(argv)
            return FakePopen(wire, b"", return_code, lambda data: self.check_payload(data))
        assert runner.main(self.args, popen=popen) == return_code
        assert len(self.calls) == 1
        opened = self.root / "open_audit.json"
        assert self.action("close", "--open-audit", str(opened), "--open-audit-sha256", c.sha(opened),
                           "--execution-started", "yes") == 0
        assert self.action("record-result") == 0
        entry = json.loads(self.policy.read_bytes())[self.plan["entry"]]
        assert entry["execution_forbidden"] is True and not any(entry[key] for key in c.ALL_AUTH)
        return entry

    def check_payload(self, payload):
        assert b"a4_action_remote_v3.py" in payload and b"a4_codec1_bundle_20261106_v4" in payload
        assert b"a4_codec1_bundle_20261106_v3" not in payload
        if self.plan["action"] == "task":
            assert b"gpu_memory_cap_mib" in payload


def main():
    base = HERE / "test-evidence" / ("BOUNDARY_" + str(time.time_ns()))
    base.mkdir(parents=True)
    live = c.LIVE_POLICY.read_bytes()
    original_policy = json.loads(live)
    up = read("UPLOAD_PLAN_V3_BUNDLE_V4_DRAFT_V1.json")
    up["status"] = "READY_FOR_SEPARATE_USER_APPROVAL"
    task = read("TASK_PLAN_V3_CODEC1_DRAFT_V1.json")
    task["status"] = "READY_FOR_SEPARATE_USER_APPROVAL"
    spec = read("CODEC1_SPEC_V5_DRAFT_V1.json")
    denied = preflight(task["payload"]["files"]["task_spec.json"])
    assert denied.returncode == 2 and "A4 draft/identity differs" in denied.stderr
    spec.update(status="READY_FOR_SEPARATE_USER_APPROVAL", per_task_user_execution_authorized=True)
    bundle = up["payload"]["files"]
    request = c.json_pin(bundle["training_request.json"])
    policy_pin = save(base / "synthetic_task_projection.json",
                      authorization(original_policy, request, spec["controls"], spec["controls"]["request"]["sha256"]))
    spec["controls"]["policy"]["sha256"] = policy_pin["sha256"]
    spec_pin = save(base / "ready_spec_for_test_only.json", spec)
    task["payload"]["files"].update({"task_spec.json": spec_pin, "task_policy.json": policy_pin})
    c.validate_plan(task)
    local_spec = local_render(base, spec, bundle, original_policy)
    checked = preflight(local_spec)
    assert checked.returncode == 0, checked.stderr
    pre = json.loads(checked.stdout)
    assert pre == {"status": "A4_PREFLIGHT_ONLY_NO_EXECUTION", "stage": "codec-1",
                   "arrays_read": False, "gpu_used": False}
    cap_refusals = refused_preflights(base, local_spec)
    upload = Case(base / "upload", live, up)
    upload.open()
    ustate = upload.run(0, upload.envelope())
    assert ustate["status"] == "PASS" and len(ustate["file_sha256"]) == 32
    task_policy = upload.policy.read_bytes()
    negative_cases = {"true": True, "missing": None, "null": None, "string_false": "false", "zero": 0}
    for label, value in negative_cases.items():
        case = Case(base / ("r1_" + label), task_policy, task)
        if label == "missing":
            case.approval.pop(c.GPU_QUIET)
        else:
            case.approval[c.GPU_QUIET] = value
        case.open(expected=2)
    t = Case(base / "task", task_policy, task)
    t.open()
    tstate = t.run(3, t.envelope(refusal=True))
    assert tstate["status"] == GPU_STATUS
    assert set(tstate["gpu_observation_sha256"]) == {gpu_artifact_name("startup")}
    assert not (base / "training").exists() and c.LIVE_POLICY.read_bytes() == live
    results = {"status": "PASS_LOCAL_ONLY", "v5_preflight": pre, "draft_refusal_exit": denied.returncode,
               "upload_ssh_popen_calls": 1, "task_ssh_popen_calls": 1, "v4_upload_file_count": 32,
               "v5_preflight_cap_refusals": cap_refusals,
               "R1_refused": list(negative_cases), "task_refusal_observation_pin": tstate["gpu_observation_sha256"],
               "policy_before_after_sha256": digest(live)}
    save(base / "RESULTS.json", results)
    print(json.dumps({"evidence": str(base), **results}))


if __name__ == "__main__":
    main()
