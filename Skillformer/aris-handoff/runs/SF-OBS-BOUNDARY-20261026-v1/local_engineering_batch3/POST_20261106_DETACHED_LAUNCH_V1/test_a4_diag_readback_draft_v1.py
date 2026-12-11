"""Run the actual diagnostic readback draft through v11 with injected SSH Popen."""
import ast
import json
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import a4_action_common_v11 as c
import a4_action_gate_v11 as gate
import a4_action_runner_v11 as runner
import a4_detached_remote_v4 as remote
import a4_detached_supervisor_v3 as supervisor
import test_a4_detached_chain_v1 as fixtures
from a4_action_wire_v3 import canonical, digest, now, timeouts
from prepare_a4_detached_r1_drafts_v1 import READY, save

DRAFTS = HERE / "DIAG_READBACK_V1"
PLAN = DRAFTS / "DIAGNOSTIC_READBACK_PLAN_DRAFT_V1.json"
REQUEST = DRAFTS / "DIAGNOSTIC_READBACK_APPROVAL_REQUEST_DRAFT_V1.md"
TARGET = "a4_raw_diag_task_20261106_v2"
ENTRY = "a4_raw_diag_readback_20261107_v1"
EMPTY = {"matches": [], "unknown": 0, "unreadable": 0, "excluded": []}
DIAGNOSTICS = {"progress/progress.jsonl": b'{"event":"synthetic"}\r\n\xff',
               "progress/nonfinite.json": b'{"phase":"synthetic"}\n'}


class Case(fixtures.Case):
    def action(self, mode, *args):
        return gate.main([mode, *self.args, "--before-sha256", c.read_policy(self.policy)[1],
                          "--audit", str(self.root / (mode + "_audit.json")), *args])

    def exercise(self, receipt, runner_exit):
        self.request.write_bytes(REQUEST.read_bytes())
        self.approval["request_document_sha256"] = c.sha(self.request)
        self.approval["user_approval_verbatim"] += " " + c.PROC_SCOPE + " " + c.DIAGNOSTIC_SCOPE
        self.prepare()
        observed = []

        def injected(argv, **kwargs):
            assert argv[-1] == runner.command(self.plan) and kwargs["shell"] is False
            assert "CUDA_VISIBLE_DEVICES=0" not in argv[-1]
            self.calls.append(argv)
            policy = c.read_policy(self.policy)[0]
            target, marker = c.readback_target(policy, self.plan)
            sha = policy[TARGET]["launch_result"]["launch_sha256"]

            def check(script):
                assert b"a4_detached_remote_v4.py" in script
                call = ast.parse(script).body[-1].exc.args[0]
                cfg = json.loads(ast.literal_eval(call.args[0].args[0]))
                assert cfg["action"] == "task-readback" and cfg["entry"] == ENTRY
                assert cfg["plan_sha256"] == self.plan_pin["sha256"]
                assert cfg["target"] == runner.target_identity(self.plan, target, self.plan_pin["sha256"], marker)
                assert cfg["launch_sha256"] == sha and cfg["diagnostic_observation"] is True
                assert cfg["return_bytes"] == remote.DIAGNOSTIC_RETURN_CAP
                assert cfg["transport_seconds"] == c.transport_seconds(self.plan)
                assert "package_b64" not in cfg and "role_roots" not in cfg and "codec_roots" not in cfg
                observed.append(len(script))

            stamp = now().isoformat()
            raw = canonical({"schema": remote.WIRE_SCHEMA, "entry": ENTRY, "action": "task-readback",
                             "plan_sha256": self.plan_pin["sha256"],
                             "target": runner.target_identity(self.plan, target, self.plan_pin["sha256"], marker),
                             "started_at_utc": stamp, "finished_at_utc": stamp, **receipt})
            return fixtures.legacy.FakePopen(raw, b"", 0, check)

        assert runner.main(self.args, popen=injected) == runner_exit
        assert len(observed) == len(self.calls) == 1
        opened = self.root / "open_audit.json"
        assert self.action("close", "--open-audit", str(opened), "--open-audit-sha256", c.sha(opened),
                           "--execution-started", "yes") == 0
        assert self.action("record-result") == 0
        policy = c.read_policy(self.policy)[0]
        assert policy[TARGET]["remote_occupancy"] == "LAUNCHED" and policy[ENTRY]["execution_forbidden"]
        assert policy[ENTRY]["hold_released_by_gate"] is False
        return policy[ENTRY], observed[0]


def terminal_fixture(target, row):
    identity = {"entry": TARGET, "marker": row["task_marker"],
                "plan_sha256": row["plan"]["sha256"], "attempt": 1}
    limits = target["limits"]
    timeout = timeouts(limits)
    root = target["remote_root"]
    files = c.file_shas(target["payload"]["files"])
    launch = dict(identity, schema=remote.LAUNCH_SCHEMA, remote_root=root, origin=10.0,
                  server_started_at="2026-11-06T16:41:21.002428+00:00",
                  limits=limits, timeouts=timeout, files=files, stage="raw",
                  bundle_root=target["payload"]["bundle"]["root"], gpu_memory_cap_mib=7168,
                  verified_files=c.file_shas(target["payload"]["bundle"]["files"]))
    watch = {"pid": 110, "session": 110, "starttime": 222}
    proof = dict(identity, schema=supervisor.WATCHDOG_SCHEMA, status="CLEARED", watchdog=watch,
                 written_monotonic=10.0 + timeout["remote_hard"] - 1,
                 signals=[{"pid": 111, "starttime": 223, "status": "SENT", "signal": "SIGKILL"}],
                 scans=[{"census": dict(EMPTY, matches=[watch])}])
    evidence = {name: remote.base.encode_artifact(c.read_pin(pin)) for name, pin in target["payload"]["files"].items()}
    diagnostic = {name: remote.base.encode_artifact(raw) for name, raw in DIAGNOSTICS.items()}
    return {"outcome": "WATCHDOG_KILLED", "census": EMPTY, "state": None, "terminal": None,
            "watchdog": proof, "launch": launch, "launch_sha256": digest(canonical(launch)),
            "failure_schema": supervisor.FAILURE_SCHEMA, "completion_absent": True,
            "evidence": evidence, "diagnostic_evidence": diagnostic}


def main():
    live = c.LIVE_POLICY.read_bytes()
    live_sha = digest(live)
    policy = json.loads(live)
    original = policy[TARGET]
    draft_raw = PLAN.read_bytes()
    plan = json.loads(draft_raw)
    c.validate_plan(plan, ready=False)
    assert plan["entry"] == ENTRY and plan["payload"]["target_plan"] == original["plan"]
    assert c.PROC_SCOPE in REQUEST.read_text(encoding="utf-8")
    assert c.DIAGNOSTIC_SCOPE in REQUEST.read_text(encoding="utf-8")
    assert plan["status"] == "DRAFT" and ENTRY not in policy
    plan["status"] = READY
    target = c.load_plan(original["plan"])
    base = HERE / "test-evidence" / f"DR_{time.time_ns()}"
    base.mkdir()

    unresolved = Case(base / "pending", live, plan)
    result, size = unresolved.exercise({"outcome": "UNRESOLVED", "reason": "launch_identity_absent"}, 0)
    assert result["status"] == "READBACK_PASS" and result["readback_result"]["outcome"] == "UNRESOLVED"
    assert unresolved.action("reconcile") == 2
    assert c.read_policy(unresolved.policy)[0][TARGET] == original

    proof = terminal_fixture(target, original)
    mismatch = Case(base / "mismatch", live, plan)
    result, _ = mismatch.exercise(proof, 2)
    assert result["status"] == "READBACK_FAILED" and mismatch.action("reconcile") == 2
    assert c.read_policy(mismatch.policy)[0][TARGET] == original

    # Only this fixture's policy copy binds the fabricated launch.json SHA.
    policy[TARGET]["launch_result"]["launch_sha256"] = proof["launch_sha256"]
    fixture_policy = canonical(policy)
    terminal = Case(base / "term", fixture_policy, plan)
    result, _ = terminal.exercise(proof, 0)
    assert result["status"] == "READBACK_PASS" and result["readback_result"]["outcome"] == "WATCHDOG_KILLED"
    assert result["readback_result"]["diagnostic_observation"] is True
    record = c.record_path(plan, terminal.plan_pin, terminal.policy)
    for name, data in DIAGNOSTICS.items():
        assert (record / "RETURNED" / name).read_bytes() == data
        assert result["readback_result"]["evidence_sha256"][name] == digest(data)
    assert terminal.action("reconcile") == 0
    after = c.read_policy(terminal.policy)[0][TARGET]
    assert after["remote_occupancy"] == "RELEASED"
    assert after["terminal_by_readback"]["outcome"] == "WATCHDOG_KILLED"
    assert all(after[key] == value for key, value in policy[TARGET].items() if key != "remote_occupancy")

    wrong_file = dict(proof, diagnostic_evidence={
        **proof["diagnostic_evidence"],
        "progress/last_validation_state.pt": remote.base.encode_artifact(b"forbidden synthetic bytes")})
    rejected = Case(base / "unlisted", fixture_policy, plan)
    result, _ = rejected.exercise(wrong_file, 2)
    assert result["status"] == "READBACK_FAILED" and rejected.action("reconcile") == 2
    assert c.read_policy(rejected.policy)[0][TARGET] == policy[TARGET]

    assert c.LIVE_POLICY.read_bytes() == live and PLAN.read_bytes() == draft_raw
    print(json.dumps(save(base / "SUMMARY.json", {
        "status": "PASS", "draft_sha256": digest(draft_raw), "request_sha256": c.sha(REQUEST),
        "live_policy_sha256": live_sha, "target_launch_sha256": json.loads(live)[TARGET]["launch_result"]["launch_sha256"],
        "payload_bytes": size, "real_policy_copy_popen_calls": len(unresolved.calls),
        "unresolved_retains_occupancy": True, "mismatched_launch_sha_refused": True,
        "diagnostic_raw_bytes_and_sha_verified": True, "last_validation_state_refused": True,
        "terminal_released_on_synthetic_bound_policy_copy": True})))


if __name__ == "__main__":
    main()
