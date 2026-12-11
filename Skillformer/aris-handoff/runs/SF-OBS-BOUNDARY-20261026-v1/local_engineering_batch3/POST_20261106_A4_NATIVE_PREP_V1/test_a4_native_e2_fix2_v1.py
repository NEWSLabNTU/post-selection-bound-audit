"""Exercise the exact B1 suffix and the v6 chain on local policy copies."""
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

import test_a4_native_e1_e2_v1 as legacy
from prepare_a4_native_v2 import prior, render
import a4_action_common_v6 as c
import a4_action_gate_v6 as gate
import a4_action_remote_v6 as remote
import a4_action_runner_v6 as runner
from a4_action_wire_v3 import canonical, digest, now

OBSERVED_LINE = (
    legacy.WARNING_LINE.replace(
        b"/tmp/torch/",
        b"/home/thsxw/skillformer_envs/sf_server_cu128/lib/python3.9/site-packages/torch/",
    )
    + b" (Triggered internally at /pytorch/aten/src/ATen/NestedTensorImpl.cpp:178.)"
)
OBSERVED = OBSERVED_LINE + b"\n" + legacy.SOURCE_LINE + b"\n"


def warning_cases(base):
    base.mkdir()
    assert not legacy.remote.allowed_task_stderr(OBSERVED)
    cases = (
        ("observed_suffix", 0, OBSERVED, True),
        ("different_cpp", 0, OBSERVED.replace(b"NestedTensorImpl.cpp", b"Other.cpp"), False),
        ("text_after_suffix", 0, OBSERVED_LINE + b" extra\n" + legacy.SOURCE_LINE + b"\n", False),
        ("original_exact", 0, legacy.WARNING, True),
        ("original_extra_line", 0, legacy.WARNING + b"unrelated diagnostic\n", False),
        ("original_exit_two", 2, legacy.WARNING, False),
        ("original_changed_wording", 0, legacy.WARNING.replace(b"prototype", b"preview"), False),
        ("two_pairs", 0, legacy.WARNING * 2, True),
        ("three_pairs", 0, legacy.WARNING * 3, False),
    )
    rows = []
    for label, code, raw, passed in cases:
        folder = base / label
        folder.mkdir()
        path = folder / "stderr.bin"
        path.write_bytes(raw)
        try:
            assert remote.check_task_child(folder, code, []) == raw
            outcome = "PASS"
        except ValueError as exc:
            assert "remote task stderr or bounded child failure" in str(exc)
            outcome = "REFUSED"
        assert (outcome == "PASS") == passed and path.read_bytes() == raw
        rows.append({"case": label, "child_exit": code, "result": outcome,
                     "stderr": prior.pin(path)})
    return rows


class Case(legacy.NativeV5Case):
    def action(self, mode, *args):
        return gate.main([mode, *self.args, "--before-sha256", c.sha(self.policy),
                          "--audit", str(self.root / (mode + "_audit.json")), *args])

    def check_payload(self, script):
        tree = ast.parse(script)
        source = (c.HERE / "a4_action_remote_v6.py").read_bytes()
        assert repr(source).encode("ascii") in script and b"a4_action_remote_v6.py" in script
        config = json.loads(ast.literal_eval(tree.body[-1].exc.args[0].args[0].args[0]))
        payload = self.plan["payload"]
        assert config["entry"] == self.plan["entry"] and config["remote_root"] == self.plan["remote_root"]
        assert config["plan_sha256"] == self.plan_pin["sha256"]
        assert {name: digest(raw) for name, raw in remote.package(config).items()} == c.file_shas(payload["files"])
        if self.plan["action"] == "task":
            assert config["limits"] == self.plan["limits"] and config["gpu_memory_cap_mib"] == 7168
            assert config["bundle_root"] == payload["bundle"]["root"]
            assert config["bundle_files"] == c.file_shas(payload["bundle"]["files"])
            assert config["codec_roots"] == [payload["codec_task"][key] for key in ("root", "bundle_root")]
        else:
            assert len(config["files"]) == 31 and "training_request.json" not in config["files"]
        self.payload_bytes = len(script)

    def run_v6(self, wire):
        def popen(argv, **kwargs):
            assert kwargs["shell"] is False and argv[-1] == runner.command(self.plan)
            self.calls.append(argv)
            return legacy.FakePopen(wire, b"", 0, self.check_payload)

        assert runner.main(self.args, popen=popen) == 0 and len(self.calls) == 1
        opened = self.root / "open_audit.json"
        assert self.action("close", "--open-audit", str(opened), "--open-audit-sha256", c.sha(opened),
                           "--execution-started", "yes") == 0
        assert self.action("record-result") == 0
        row = json.loads(self.policy.read_bytes())[self.plan["entry"]]
        assert row["status"] == "PASS" and row["execution_forbidden"] and not any(row[key] for key in c.ALL_AUTH)
        record = c.record_path(self.plan, self.plan_pin, self.policy)
        return row, record, json.loads((record / "SUMMARY.json").read_bytes())

    def wire_value(self, *, checkpoint_size=None, stderr=b""):
        if stderr == legacy.WARNING:
            stderr = OBSERVED
        return super().wire_value(checkpoint_size=checkpoint_size, stderr=stderr)


def check_draft_rebind():
    for name in ("upload_plan.json", "raw/task_plan.json", "output_only/task_plan.json"):
        old, new = (c.json_pin(prior.pin(HERE / directory / name)) for directory in ("DRAFTS_V2", "DRAFTS_V3"))
        assert new == dict(old, chain_sha256=c.chain_pins()) and new["status"] == "DRAFT"
        bundle = new["payload"] if new["action"] == "upload" else new["payload"]["bundle"]
        assert len(bundle["files"]) == 31
        c.bundle(bundle["files"])
        if new["action"] == "task":
            spec = c.json_pin(new["payload"]["files"]["task_spec.json"])
            assert spec["status"] == "DRAFT" and spec["per_task_user_execution_authorized"] is False


def main():
    stamp = str(time.time_ns())
    base = HERE / "test-evidence" / ("FIX2_" + stamp)
    base.mkdir(parents=True)
    live = c.LIVE_POLICY.read_bytes()
    policy = json.loads(live)
    warnings = warning_cases(base / "warnings")
    check_draft_rebind()
    upload, tasks, previous, producer, results = render(
        base / "fixture", project_test_policy=lambda req, ctl, sha: legacy.task_projection(policy, req, ctl, sha))
    legacy.assert_drafts(upload, tasks)
    for plan in (upload, *tasks.values()):
        plan["chain_sha256"] = c.chain_pins()
        c.validate_plan(plan)

    preflight = []
    for stage, task in tasks.items():
        folder = base / ("pf_" + stage)
        spec, req = legacy.localize(folder, task, policy, previous, producer, results)
        preflight.append(legacy.preflight(folder, copy.deepcopy(spec), req, policy, "accepted"))

    wire_root = c.HERE / "test-evidence" / ("FIX2_" + stamp)
    wire_root.mkdir(parents=True)
    state, actions = live, []
    for label, plan in zip(("up", "raw", "out"), (upload, *tasks.values())):
        case = Case(wire_root / label, state, plan)
        expiry = (now() + timedelta(hours=12)).isoformat()
        case.approval.update(expires_at=expiry, server_expires_at=expiry)
        case.approval[c.QUIET] = 720
        case.open()
        if label == "raw":
            # Reuse the original integration harness with the v6 driver and the observed warning.
            with patch.multiple(legacy, remote=remote, runner=runner, WARNING=OBSERVED):
                remote_proofs = legacy.remote_warning_envelopes(base / "remote", case)
            wire = case.large_wire()
        elif label == "out":
            wire = canonical(case.wire_value(checkpoint_size=100))
        else:
            wire = canonical(case.wire_value())
        row, record, summary = case.run_v6(wire)
        assert summary["stderr_allowlisted"] == (label == "raw") and (record / "stderr.bin").read_bytes() == b""
        if label == "raw":
            assert (record / "RETURNED" / runner.TASK_STDERR).read_bytes() == OBSERVED
            assert summary["task_stderr_sha256"] == digest(OBSERVED)
            assert set(row["training_evidence_sha256"]) == set(c.TRAINING_FILES)
        actions.append({"entry": plan["entry"], "status": "SYNTHETIC_PASS", "ssh_popen_calls": len(case.calls),
                        "wire_payload_bytes": case.payload_bytes, "wire_return_bytes": len(wire),
                        "stderr_allowlisted": summary["stderr_allowlisted"],
                        "task_stderr_sha256": summary["task_stderr_sha256"], "record": str(record)})
        state = case.policy.read_bytes()
    assert c.LIVE_POLICY.read_bytes() == live
    summary = prior.save(base / "SUMMARY.json", {"status": "PASS_LOCAL_ONLY", "warnings": warnings,
                         "remote_warning_envelopes": remote_proofs, "actions": actions, "preflight": preflight,
                         "live_policy_before_after_sha256": digest(live)})
    print(json.dumps(summary))


if __name__ == "__main__":
    main()
