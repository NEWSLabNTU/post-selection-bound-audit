"""Test the actual upload draft on policy copies, with SSH Popen injected."""
import ast
import json
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import a4_action_common_v10 as c
import a4_action_gate_v10 as gate
import a4_action_runner_v10 as runner
from a4_action_remote_v7 import package
from a4_action_wire_v3 import canonical, digest, now
from prepare_a4_detached_r1_drafts_v1 import READY, save
from test_a4_detached_chain_v1 import Case, legacy

DRAFTS = HERE / "SCAN_DRAFTS_V1"
PLAN = DRAFTS / "DIAGNOSTIC_BUNDLE_UPLOAD_PLAN_DRAFT_V2.json"
TEXT = DRAFTS / "DIAGNOSTIC_BUNDLE_UPLOAD_APPROVAL_REQUEST_DRAFT_V2.md"
PREREQ = DRAFTS / "DIAGNOSTIC_BUNDLE_PREREQUISITE_V2.json"


class UploadCase(Case):
    def action(self, mode, *args):
        return gate.main([mode, *self.args, "--before-sha256", c.read_policy(self.policy)[1],
                          "--audit", str(self.root / (mode + "_audit.json")), *args])

    def execute(self, mismatch):
        self.request.write_bytes(TEXT.read_bytes())
        self.approval["request_document_sha256"] = c.sha(self.request)
        self.prepare()
        hashes = c.file_shas(self.plan["payload"]["files"])
        receipt_hashes = dict(hashes)
        if mismatch:
            receipt_hashes[next(iter(hashes))] = "0" * 64
        stamp = now().isoformat()
        receipt = canonical({"schema": c.RESULT_SCHEMA, "entry": self.plan["entry"], "action": "upload",
            "plan_sha256": self.plan_pin["sha256"], "remote_root": self.plan["remote_root"],
            "server_started_at": stamp, "server_finished_at": stamp,
            "child_started_at": None, "child_finished_at": None, "child_exit": None,
            "status": "UPLOAD_VERIFIED", "error": None, "details": None, "verified_files": receipt_hashes,
            "artifacts": {}, "task_stderr": None})
        observed = []

        def injected(argv, **kwargs):
            assert argv[-1] == runner.command(self.plan) and kwargs["shell"] is False
            assert "CUDA_VISIBLE_DEVICES=" in argv[-1]
            self.calls.append(argv)

            def inspect(script):
                expr = ast.parse(script).body[-1].exc.args[0]
                config = json.loads(ast.literal_eval(expr.args[0].args[0]))
                assert config["entry"] == self.plan["entry"] and config["action"] == "upload"
                assert config["plan_sha256"] == self.plan_pin["sha256"]
                assert config["remote_root"] == self.plan["remote_root"] and config["limits"] == self.plan["limits"]
                unpacked = package(config)
                assert len(unpacked) == 38 and {name: digest(raw) for name, raw in unpacked.items()} == hashes
                observed.append(len(script))

            return legacy.FakePopen(receipt, b"", 0, inspect)

        assert runner.main(self.args, popen=injected) == (2 if mismatch else 0)
        assert len(self.calls) == len(observed) == 1
        opened = self.root / "open_audit.json"
        assert self.action("close", "--open-audit", str(opened), "--open-audit-sha256", c.sha(opened),
                           "--execution-started", "yes") == 0
        assert self.action("record-result") == 0
        row = c.read_policy(self.policy)[0][self.plan["entry"]]
        assert row["execution_forbidden"] and not any(row[name] for name in c.ALL_AUTH)
        assert row["status"] == ("FAILED_NO_RETRY" if mismatch else "PASS")
        if mismatch:
            assert "file_sha256" not in row
        else:
            assert row["file_sha256"] == hashes
        return {"runner_ssh_popen_calls": len(self.calls), "payload_bytes": observed[0],
                "receipt_bytes": len(receipt), "recorded_status": row["status"]}


def main():
    raw = PLAN.read_bytes()
    plan = json.loads(raw)
    prereq = json.loads(PREREQ.read_bytes())
    assert plan["status"] == "DRAFT"
    assert plan["limits"] == {"action_seconds": 120, "gate_overhead_seconds": 60,
                              "return_bytes": 2 << 20, "output_bytes": None}
    assert plan["payload"]["files"] == prereq["bundle"]["files"]
    c.validate_plan(plan, ready=False)
    plan["status"] = READY
    base = HERE / "test-evidence" / f"SCAN_DU_{time.time_ns()}"
    base.mkdir()
    live = c.LIVE_POLICY.read_bytes()
    positive = UploadCase(base / "ok", live, plan).execute(False)
    mismatch = UploadCase(base / "bad", live, plan).execute(True)
    assert c.LIVE_POLICY.read_bytes() == live and PLAN.read_bytes() == raw
    print(json.dumps(save(base / "SUMMARY.json", {
        "status": "PASS", "scope": "LOCAL_SYNTHETIC_SSH", "file_count": 38,
        "draft_sha256": digest(raw), "request_sha256": c.sha(TEXT), "prerequisite_sha256": c.sha(PREREQ),
        "live_policy_sha256": digest(live), "positive": positive, "mismatched_sha": mismatch})))


if __name__ == "__main__":
    main()
