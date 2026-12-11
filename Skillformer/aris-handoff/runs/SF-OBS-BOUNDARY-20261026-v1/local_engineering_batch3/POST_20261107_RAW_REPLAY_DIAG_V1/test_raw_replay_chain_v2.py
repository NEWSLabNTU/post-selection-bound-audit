"""Real v13 gate and runner on policy copies; only SSH Popen is injected."""
import ast
import copy
import json
import sys
import time
from datetime import timedelta
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import a4_action_common_v13 as c
import a4_action_gate_v13 as gate
import a4_action_runner_v13 as runner
import a4_detached_remote_v6 as remote
import a4_detached_supervisor_v5 as supervisor
import test_a4_detached_chain_v1 as fixtures
import test_a4_diag_readback_draft_v1 as readback_fixture
from a4_action_wire_v3 import canonical, digest, now
from prepare_raw_replay_drafts_v2 import DRAFTS, READY, make_readback, pin, save
from derive_raw_replay_binding_v1 import derive
from raw_replay_scope_v2 import CAP, SNAPSHOT, SNAPSHOT_SCOPE

EMPTY = {"matches": [], "unknown": 0, "unreadable": 0, "excluded": []}
REPORT = canonical({"schema": "skillformer_raw_replay_diag_v2", "reproduction": "INCOMPLETE",
                    "diagnostic_only": True, "eligible_for_u": False, "unlocks_output_only": False, "retry": False})
DIAGNOSTICS = {"replay/diag.json": REPORT, "replay/steps.jsonl": b'{"step":14401}\r\n'}
SNAPSHOT_FIXTURE = {"path": SNAPSHOT, "sha256": digest(b"SYNTHETIC SNAPSHOT"), "size_bytes": 18, "mtime_ns": 1}


class Case(fixtures.Case):
    def action(self, mode, *args):
        return gate.main([mode, *self.args, "--before-sha256", c.sha(self.policy),
                          "--audit", str(self.root / (mode + "_audit.json")), *args])

    def prepare_approval(self, scope=True):
        expiry = (now() + timedelta(hours=12)).isoformat()
        self.approval.update(expires_at=expiry, server_expires_at=expiry)
        self.approval[c.QUIET] = 720
        self.approval["user_approval_verbatim"] += " ".join(
            ("", c.PROC_SCOPE, c.SIGNAL_SCOPE, c.SCOPE, c.INTEGRITY_SCOPE, c.RETURN_SCOPE,
             SNAPSHOT_SCOPE if scope else ""))

    def run_case(self, receipt, code):
        self.prepare_approval()
        self.open()
        sizes = []

        def injected(argv, **kwargs):
            assert argv[-1] == runner.command(self.plan) and kwargs["shell"] is False
            self.calls.append(argv)
            policy = c.read_policy(self.policy)[0]

            def inspect(script):
                args = ast.parse(script).body[-1].exc.args[0].args
                cfg = json.loads(ast.literal_eval(args[0].args[0]))
                assert cfg["entry"] == self.plan["entry"] and cfg["plan_sha256"] == self.plan_pin["sha256"]
                if self.plan["action"] == "upload":
                    assert {name: digest(raw) for name, raw in remote.base.package(cfg).items()} == cfg["files"]
                    assert len(cfg["files"]) == 44 and cfg["snapshot_source"] == SNAPSHOT
                    assert b"a4_replay_upload_remote_v1.py" in script and "CUDA_VISIBLE_DEVICES=" in argv[-1]
                else:
                    assert b"a4_detached_remote_v6.py" in script
                    if self.plan["action"] == "task-launch":
                        assert len(cfg["role_roots"]) == 1 and cfg["role_roots"][0].endswith("/D0")
                        assert cfg["gpu_memory_cap_mib"] == 7168 and cfg["limits"]["action_seconds"] == 3600
                        req = json.loads(remote.base.package(cfg)["training_request.json"])
                        assert req["diag_replay"]["snapshot"]["sha256"] == digest(b"SYNTHETIC SNAPSHOT")
                        assert req["diag_replay"]["snapshot_upload"] == policy[c.REPLAY_BUNDLE]["snapshot_source"]
                    else:
                        assert cfg["diag_replay"] is True and cfg["return_bytes"] == remote.DIAGNOSTIC_RETURN_CAP
                        assert "package_b64" not in cfg and "role_roots" not in cfg
                sizes.append(len(script))

            return fixtures.legacy.FakePopen(receipt(self, policy), b"", 0, inspect)

        assert runner.main(self.args, popen=injected) == code and len(self.calls) == len(sizes) == 1
        opened = self.root / "open_audit.json"
        assert self.action("close", "--open-audit", str(opened), "--open-audit-sha256", c.sha(opened),
                           "--execution-started", "yes") == 0
        assert self.action("record-result") == 0
        return c.read_policy(self.policy)[0][self.plan["entry"]], sizes[0]


def upload(case, _policy, proof=SNAPSHOT_FIXTURE):
    stamp = now().isoformat()
    plan = case.plan
    return canonical({"schema": c.RESULT_SCHEMA, "entry": plan["entry"], "action": "upload",
                      "plan_sha256": case.plan_pin["sha256"], "remote_root": plan["remote_root"],
                      "server_started_at": stamp, "server_finished_at": stamp,
                      "child_started_at": None, "child_finished_at": None, "child_exit": None,
                      "status": "UPLOAD_VERIFIED", "error": None, "details": None, "task_stderr": None,
                      "verified_files": c.file_shas(plan["payload"]["files"]), "artifacts": {},
                      "snapshot_evidence": proof})


def task(root, draft):
    root.mkdir()
    plan = copy.deepcopy(draft)
    plan["status"] = READY
    files = plan["payload"]["files"]
    req, spec, proj = (c.json_pin(files[name])
                       for name in ("training_request.json", "task_spec.json", "task_policy.json"))
    files["training_request.json"] = save(root / "training_request.json", req)
    proj["calibration_pilot"].update(authorized=True, gpu_startup_queries_and_run_authorized=True,
                                    expires_at=(now() + timedelta(hours=10)).isoformat(),
                                    request_sha256=files["training_request.json"]["sha256"])
    files["task_policy.json"] = save(root / "task_policy.json", proj)
    spec.update(status=READY, per_task_user_execution_authorized=True)
    for control, name in (("request", "training_request.json"), ("policy", "task_policy.json")):
        spec["controls"][control]["sha256"] = files[name]["sha256"]
    files["task_spec.json"] = save(root / "task_spec.json", spec)
    return plan


def main():
    base = HERE / "test-evidence" / f"R2_{time.time_ns():x}"
    base.mkdir()
    live = c.LIVE_POLICY.read_bytes()
    up, launch, readback = [c.json_pin(pin(DRAFTS / f"REPLAY_{name}_DRAFT_V2.json"))
                            for name in ("BUNDLE_UPLOAD", "LAUNCH", "READBACK")]
    for draft in (up, launch, readback):
        c.validate_plan(draft, ready=False)
    try:
        c.validate_plan(task(base / "null", launch))
    except ValueError as exc:
        assert "actual SHA" in str(exc), exc
    else:
        raise AssertionError("unbound snapshot was accepted")
    up["status"] = READY
    denied = Case(base / "missing_scope", live, up)
    denied.prepare_approval(scope=False)
    denied.open(expected=2)
    assert not denied.calls
    bad = Case(base / "bad_proof", live, up)
    row, _ = bad.run_case(lambda case, policy: upload(case, policy, None), 2)
    assert row["status"] == "FAILED_NO_RETRY" and "snapshot_source" not in row
    u = Case(base / "upload", live, up)
    row, upload_bytes = u.run_case(upload, 0)
    assert row["status"] == "PASS" and len(row["file_sha256"]) == 44
    up_record = c.record_path(up, u.plan_pin, u.policy)
    raw_pin = pin(up_record / "stdout.bin")
    assert row["snapshot_source"]["receipt_sha256"] == raw_pin["sha256"]
    draft_pin = pin(DRAFTS / "REPLAY_LAUNCH_DRAFT_V2.json")
    bound, _, proof_pin = derive(c.read_policy(u.policy)[0], u.plan_pin, raw_pin, draft_pin, base / "bound")
    report = c.json_pin(proof_pin)
    assert report["status"] == "BOUND_DRAFT_ONLY"
    assert set(report["changes"]) == {"request", "policy", "spec", "launch", "readback"}
    assert {row["category"] for rows in report["changes"].values() for row in rows} == {
        "a_snapshot", "a_snapshot_receipt", "d_derived_path", "d_derived_pin"}
    value = json.loads(c.read_pin(raw_pin))
    value["snapshot_evidence"]["mtime_ns"] = 2
    changed_pin = save(base / "forged_receipt.json", value)
    try:
        derive(c.read_policy(u.policy)[0], u.plan_pin, changed_pin, draft_pin, base / "forged")
    except ValueError as exc:
        assert "authenticated recorded PASS" in str(exc), exc
    else:
        raise AssertionError("changed upload receipt was accepted")
    ready = task(base / "controls", c.json_pin(bound))
    tampered = c.read_policy(u.policy)[0]
    tampered[c.REPLAY_BUNDLE]["snapshot_source"]["receipt_sha256"] = "3" * 64
    mismatch = Case(base / "mismatch", canonical(tampered), ready)
    mismatch.prepare_approval()
    mismatch.open(expected=2)
    assert not mismatch.calls
    l = Case(base / "launch", u.policy.read_bytes(), ready)
    with patch.multiple(fixtures, c=c, runner=runner, remote=remote, sup=supervisor):
        row, launch_bytes = l.run_case(fixtures.launch_result, 0)
    assert row["status"] == row["remote_occupancy"] == "LAUNCHED"
    rb = make_readback(l.plan_pin, ready, READY)
    launched = c.read_policy(l.policy)[0]
    with patch.multiple(readback_fixture, c=c, remote=remote, supervisor=supervisor, TARGET=ready["entry"]):
        proof = readback_fixture.terminal_fixture(ready, launched[ready["entry"]])
    # Bind the synthetic terminal launch receipt to the test copy, never the live policy.
    launched[ready["entry"]]["launch_result"]["launch_sha256"] = proof["launch_sha256"]
    fixture_policy = canonical(launched)

    def receipt(data):
        def emit(case, policy):
            wire = dict(proof, diagnostic_evidence={name: remote.base.encode_artifact(raw)
                                                    for name, raw in data.items()})
            with patch.multiple(fixtures, c=c, runner=runner, remote=remote, sup=supervisor):
                return fixtures.wire(case, policy, **wire)
        return emit

    positive = Case(base / "readback", fixture_policy, rb)
    row, read_bytes = positive.run_case(receipt(DIAGNOSTICS), 0)
    assert row["status"] == "READBACK_PASS" and row["readback_result"]["outcome"] == "WATCHDOG_KILLED"
    record = c.record_path(rb, positive.plan_pin, positive.policy)
    for name, raw in DIAGNOSTICS.items():
        assert (record / "RETURNED" / name).read_bytes() == raw
        assert row["readback_result"]["evidence_sha256"][name] == digest(raw)
    assert positive.action("reconcile") == 0
    assert c.read_policy(positive.policy)[0][ready["entry"]]["remote_occupancy"] == "RELEASED"
    for name, injected in (("weights", {"last_validation_state.pt": b"forbidden"}),
                           ("combined", {"replay/steps.jsonl": b" " * CAP})):
        negative = Case(base / name, fixture_policy, rb)
        row, _ = negative.run_case(receipt({**DIAGNOSTICS, **injected}), 2)
        assert row["status"] == "READBACK_FAILED" and negative.action("reconcile") == 2
        assert c.read_policy(negative.policy)[0][ready["entry"]]["remote_occupancy"] == "LAUNCHED"
    assert c.LIVE_POLICY.read_bytes() == live
    print(json.dumps(save(base / "SUMMARY.json", {"status": "PASS", "real_gate_runner": "v13",
        "live_policy_sha256": digest(live), "popen_calls": 6, "verified_upload_files": 44,
        "payload_bytes": {"upload": upload_bytes, "launch": launch_bytes, "readback": read_bytes},
        "null_snapshot_refused": True, "diagnostic_original_bytes": True, "binding_derivation": proof_pin,
        "missing_scope_and_proof_refused": True, "changed_receipt_and_launch_predecessor_refused": True,
        "terminal_release_on_policy_copy": True, "unlisted_and_combined_cap_refused": True})))


if __name__ == "__main__":
    main()
