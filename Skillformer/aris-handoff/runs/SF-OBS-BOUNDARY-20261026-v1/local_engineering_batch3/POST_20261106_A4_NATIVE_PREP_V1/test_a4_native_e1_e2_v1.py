"""Use real v5 gate/runner on copies, and exercise the remote child stderr check."""
import ast
import base64
import copy
import io
import json
import os
import sys
import time
from datetime import timedelta
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from prepare_a4_native_v2 import LIMITS, RETURN_BYTES, c, prior, render
from test_a4_native_prep_v1 import localize, preflight, tamper
from test_shared_gpu_v3_2_reuse_v1 import V4Case, FakePopen, authorization
import a4_action_gate_v5 as gate
import a4_action_remote_v5 as remote
import a4_action_runner_v5 as runner
from a4_action_wire_v3 import GPU_PHASES, canonical, digest, now

WARNING_LINE = (
    b"/tmp/torch/nn/modules/transformer.py:505: UserWarning: The PyTorch API of nested tensors "
    b"is in prototype stage and will change in the near future."
)
SOURCE_LINE = b"  output = torch._nested_tensor_from_mask("
WARNING = WARNING_LINE + b"\n" + SOURCE_LINE + b"\n"
ENVELOPE_BYTES = 44 << 20


def warning_cases(root):
    root.mkdir()
    with_suffix = WARNING_LINE + b" (Triggered internally at /pytorch/aten/src/ATen/NestedTensorImpl.cpp:178.)"
    cases = (
        ("exact", 0, WARNING, True),
        ("extra_line", 0, WARNING + b"unrelated diagnostic\n", False),
        ("exit_two", 2, WARNING, False),
        ("changed_wording", 0, WARNING.replace(b"prototype", b"preview"), False),
        ("two_pairs", 0, WARNING * 2, True),
        ("three_pairs", 0, WARNING * 3, False),
        ("observed_suffix", 0, with_suffix + b"\n" + SOURCE_LINE + b"\n", False),
    )
    rows = []
    for name, code, stderr, should_pass in cases:
        path = root / name
        path.mkdir()
        (path / "stderr.bin").write_bytes(stderr)
        try:
            assert remote.check_task_child(path, code, []) == stderr
            outcome = "PASS"
        except ValueError as exc:
            assert "remote task stderr or bounded child failure" in str(exc)
            outcome = "REFUSED"
        assert (outcome == "PASS") == should_pass and (path / "stderr.bin").read_bytes() == stderr
        rows.append({"case": name, "child_exit": code, "status": outcome, "stderr_sha256": digest(stderr)})
    return rows


def task_projection(policy, request, controls, request_sha):
    projection = authorization(policy, request, controls, request_sha)
    projection["calibration_pilot"]["expires_at"] = (now() + timedelta(hours=11)).isoformat()
    return projection


class NativeV5Case(V4Case):
    def action(self, mode, *args):
        return gate.main([mode, *self.args, "--before-sha256", c.sha(self.policy),
                          "--audit", str(self.root / (mode + "_audit.json")), *args])

    def check_payload(self, script):
        tree = ast.parse(script)
        config = json.loads(ast.literal_eval(tree.body[-1].exc.args[0].args[0].args[0]))
        assert b"a4_action_remote_v5.py" in script and b"a4_native_bundle_20261106_v2" in script
        assert config["remote_root"] == self.plan["remote_root"]
        assert {name: digest(raw) for name, raw in remote.package(config).items()} == c.file_shas(
            self.plan["payload"]["files"])
        if self.plan["action"] == "task":
            payload = self.plan["payload"]
            assert config["stage"] == payload["stage"]
            assert config["bundle_root"] == payload["bundle"]["root"]
            assert config["bundle_files"] == c.file_shas(payload["bundle"]["files"])
            assert config["limits"] == self.plan["limits"] and config["gpu_memory_cap_mib"] == 7168
            assert config["codec_roots"] == [payload["codec_task"][key] for key in ("root", "bundle_root")]
        else:
            assert len(config["files"]) == 31 and "training_request.json" not in config["files"]
        self.payload_bytes = len(script)

    def close_and_record(self, wire, *, stderr=b"", expect=0):
        def popen(argv, **kwargs):
            assert kwargs["shell"] is False and argv[-1] == runner.command(self.plan)
            self.calls.append(argv)
            return FakePopen(wire, stderr, 0, self.check_payload)

        assert runner.main(self.args, popen=popen) == expect and len(self.calls) == 1
        record = c.record_path(self.plan, self.plan_pin, self.policy)
        opened = self.root / "open_audit.json"
        assert self.action("close", "--open-audit", str(opened), "--open-audit-sha256", c.sha(opened),
                           "--execution-started", "yes") == 0
        assert self.action("record-result") == 0
        row = json.loads(self.policy.read_bytes())[self.plan["entry"]]
        assert row["execution_forbidden"] and not any(row[key] for key in c.ALL_AUTH)
        return row, record, json.loads((record / "SUMMARY.json").read_bytes())

    def wire_value(self, *, checkpoint_size=None, stderr=b""):
        value = json.loads(self.envelope())
        value.update(schema=c.RESULT_SCHEMA, task_stderr=remote.encode_artifact(stderr) if stderr else None)
        if checkpoint_size is None:
            return value
        spec, request, _ = c.task_config(self.plan)
        hashes = c.file_shas(spec["controls"])
        stamp = now().replace(microsecond=0).isoformat(timespec="microseconds")
        cap = LIMITS["gpu_memory_cap_mib"]
        checks = {phase: {
            "schema": "skillformer_gpu_capacity_observation_v1", "phase": phase,
            "checked_at_utc": stamp, "cap_mib": cap, "required_free_mib": cap + 2048,
            "gpu_count": 1, "memory_used_mib": 0, "memory_total_mib": 32768, "free_mib": 32768,
            "utilization_gpu_pct": 0, "compute_process_count": 0,
            "decision": "PASS", "reason": "capacity_sufficient", "unknown_fields": [],
        } for phase in GPU_PHASES}
        checkpoint = (b"SYNTHETIC NO WEIGHTS\n" * ((checkpoint_size + 19) // 20))[:checkpoint_size]
        assert len(checkpoint) == checkpoint_size
        binding = {"attempt_id": request["attempt_id"], "request_sha256": hashes["request"],
                   "contract_id": c.CONTRACT, "freeze_sha256": hashes["freeze"],
                   "checkpoint_sha256": digest(checkpoint)}
        provenance = canonical(dict(binding, schema="skillformer_training_provenance_v3",
            status="PENDING_PARENT_ACCEPTANCE", authorization_key="calibration_pilot", input_control_sha256=hashes,
            training_request=request["training"], code_sha256=request["training_code_sha256"],
            R03_code_sha256=request["code_sha256"], model_sources=request["model_sources"],
            data_sha256={role: c.file_shas(group) for role, group in request["data_artifacts"].items()},
            gpu_checks=checks, gpu_memory_cap_mib=cap, peak_allocated_bytes=1, peak_reserved_bytes=1,
            shared_resource_timing=True, synthetic_test_only=True))
        completion = canonical(dict(binding, schema="skillformer_training_completion_v3",
            status="ACCEPTED_BY_PARENT_SUPERVISOR", parent_supervision="SUCCESS", child_exit_code=0,
            provenance_sha256=digest(provenance)))
        artifacts = {"checkpoint.pt": checkpoint, "provenance.json": provenance, "completion.json": completion}
        value.update(status="TASK_COMPLETE", server_started_at=stamp, server_finished_at=stamp,
                     child_started_at=stamp, child_finished_at=stamp, child_exit=0,
                     verified_files=c.file_shas(self.plan["payload"]["bundle"]["files"]),
                     artifacts={name: remote.encode_artifact(raw) for name, raw in artifacts.items()},
                     details={"status": "COMPLETE", "checkpoint_sha256": digest(checkpoint),
                              "provenance_sha256": digest(provenance), "completion_sha256": digest(completion),
                              "kind": "s6", "artifact_bytes": len(checkpoint) + len(provenance),
                              "producer_attempt_id": request["attempt_id"], "producer_request_sha256": hashes["request"],
                              "gpu_checks_sha256": {phase: digest(canonical(obs)) for phase, obs in checks.items()}})
        return value

    def large_wire(self):
        # Base64 grows in groups of four bytes. Use equivalent ISO timestamps
        # with/without the zero microseconds to cover the remaining residues.
        size = 33 << 20
        value = self.wire_value(checkpoint_size=size, stderr=WARNING)
        delta = ENVELOPE_BYTES - len(canonical(value))
        fields = ("server_started_at", "server_finished_at", "child_started_at")
        short_count = next(count for count in range(4) if (delta + 7 * count) % 4 == 0)
        value = self.wire_value(checkpoint_size=size + 3 * ((delta + 7 * short_count) // 4), stderr=WARNING)
        for name in fields[:short_count]:
            value[name] = value[name].replace(".000000", "")
        assert (32 << 20) < sum(item["size_bytes"] for item in value["artifacts"].values()) <= LIMITS["output_bytes"]
        wire = canonical(value)
        assert len(wire) == ENVELOPE_BYTES
        return wire


def assert_drafts(upload, tasks):
    draft_root = HERE / "DRAFTS_V2"
    draft_upload = c.json_pin(prior.pin(draft_root / "upload_plan.json"))
    assert draft_upload["status"] == "DRAFT" and draft_upload["chain_sha256"] == upload["chain_sha256"]
    assert c.file_shas(draft_upload["payload"]["files"]) == c.file_shas(upload["payload"]["files"])
    for stage, fixture in tasks.items():
        draft = c.json_pin(prior.pin(draft_root / stage / "task_plan.json"))
        spec = c.json_pin(draft["payload"]["files"]["task_spec.json"])
        projection = c.json_pin(draft["payload"]["files"]["task_policy.json"])
        assert draft["status"] == spec["status"] == "DRAFT"
        assert spec["per_task_user_execution_authorized"] is False
        assert projection["calibration_pilot"]["authorized"] is False
        assert draft["limits"] == fixture["limits"]
        assert (draft["payload"]["files"]["training_request.json"]["sha256"]
                == fixture["payload"]["files"]["training_request.json"]["sha256"])


def remote_warning_envelopes(base, case):
    """Run the actual transmitted driver locally with a synthetic child boundary."""
    base.mkdir()
    good = case.wire_value(checkpoint_size=100)
    returns = []
    for name, code, stderr, expected in (
        ("exact", 0, WARNING, 0),
        ("extra_line", 0, WARNING + b"unrelated diagnostic\n", 2),
        ("exit_two", 2, WARNING, 2),
        ("changed_wording", 0, WARNING.replace(b"prototype", b"preview"), 2),
    ):
        work = base / name
        work.mkdir()
        config = runner.make_config(case.plan, case.plan_pin["sha256"], now() + timedelta(hours=11))
        root, bundle = (work / name for name in ("a4_task_fixture", "a4_bundle_fixture"))
        config.update(remote_root=str(root), bundle_root=str(bundle), role_roots=[], codec_roots=[])
        files = case.plan["payload"]["bundle"]["files"]
        remote.write_files(bundle, {name: c.read_pin(item) for name, item in files.items()}, config["bundle_files"])

        def synthetic_child(argv, *, record, **kwargs):
            assert argv[3] == str(bundle / "a4_remote_stage_v6.py") and kwargs["process_group"] is True
            (record / "stderr.bin").write_bytes(stderr)
            training = record / "training"
            training.mkdir()
            for artifact, item in good["artifacts"].items():
                (training / artifact).write_bytes(base64.b64decode(item["b64"]))
            gpu = record / "gpu_checks"
            gpu.mkdir()
            provenance = json.loads((training / "provenance.json").read_bytes())
            for phase in GPU_PHASES:
                observation = provenance["gpu_checks"][phase]
                observation["checked_at_utc"] = now().isoformat()
                # Build matching immutable training evidence for the local driver.
                observation_raw = canonical(observation)
                (gpu / (phase + ".json")).write_bytes(observation_raw)
            details = copy.deepcopy(good["details"])
            details["gpu_checks_sha256"] = {phase: digest(canonical(obs))
                                             for phase, obs in provenance["gpu_checks"].items()}
            provenance_raw = canonical(provenance)
            (training / "provenance.json").write_bytes(provenance_raw)
            completion = json.loads((training / "completion.json").read_bytes())
            completion["provenance_sha256"] = digest(provenance_raw)
            completion_raw = canonical(completion)
            (training / "completion.json").write_bytes(completion_raw)
            details.update(provenance_sha256=digest(provenance_raw), completion_sha256=digest(completion_raw),
                           artifact_bytes=len(provenance_raw) + 100)
            (record / "stdout.bin").write_bytes(canonical(details))
            return code, []

        stdout = io.BytesIO()
        with patch.object(remote, "WORK", str(work)), patch.object(remote, "transport_once", synthetic_child), \
                patch.dict(os.environ, {"SF_A4_MONOTONIC_ORIGIN": str(time.monotonic())}), \
                patch.object(sys, "stdout", SimpleNamespace(buffer=stdout)):
            result = remote.run(config)
        wire = json.loads(stdout.getvalue())
        assert result == expected and wire["child_exit"] == code, wire
        if expected == 0:
            assert wire["status"] == "TASK_COMPLETE" and wire["task_stderr"] == remote.encode_artifact(stderr)
        else:
            assert wire["status"] == "FAILED_NO_RETRY" and wire["task_stderr"] is None
            assert "remote task stderr or bounded child failure" in wire["error"], wire
        assert (root / "stderr.bin").read_bytes() == stderr
        envelope = prior.save(work / "envelope.json", wire)
        returns.append({"case": name, "driver_exit": result, "envelope": envelope})
    return returns


def main():
    test_id = str(time.time_ns())
    base = HERE / "test-evidence" / ("E12_" + test_id)
    base.mkdir(parents=True)
    live = c.LIVE_POLICY.read_bytes()
    policy = json.loads(live)
    warnings = warning_cases(base / "warnings")
    upload, tasks, previous, producer, results = render(
        base / "fixture", project_test_policy=lambda req, ctrl, sha: task_projection(policy, req, ctrl, sha))
    assert_drafts(upload, tasks)
    proofs = []
    for stage, task in tasks.items():
        directory = base / ("pf_" + stage)
        spec, req = localize(directory, task, policy, previous, producer, results)
        proofs.append(preflight(directory, copy.deepcopy(spec), req, policy, "accepted"))
        for target in ("checkpoint", "completion", "producer_request"):
            proofs.append(tamper(directory, spec, req, policy, target))

    wire_root = c.HERE / "test-evidence" / ("E12_" + test_id)
    wire_root.mkdir(parents=True)
    state, actions = live, []
    for label, plan in zip(("up", "raw", "out"), (upload, *tasks.values())):
        case = NativeV5Case(wire_root / label, state, plan)
        expiry = (now() + timedelta(hours=12)).isoformat()
        case.approval.update(expires_at=expiry, server_expires_at=expiry)
        case.approval[c.QUIET] = 720
        case.open()
        if label == "raw":
            remote_proofs = remote_warning_envelopes(base / "remote", case)
            wire = case.large_wire()
        elif label == "out":
            wire = canonical(case.wire_value(checkpoint_size=100))
        else:
            wire = canonical(case.wire_value())
        row, record, summary = case.close_and_record(wire)
        assert row["status"] == "PASS" and summary["stderr_allowlisted"] == (label == "raw")
        assert (record / "stderr.bin").read_bytes() == b""
        if label == "raw":
            assert (record / "RETURNED" / runner.TASK_STDERR).read_bytes() == WARNING
            assert summary["task_stderr_sha256"] == digest(WARNING)
            assert set(row["training_evidence_sha256"]) == set(c.TRAINING_FILES)
        actions.append({"entry": plan["entry"], "status": "SYNTHETIC_PASS", "ssh_popen_calls": len(case.calls),
                        "wire_payload_bytes": case.payload_bytes, "wire_return_bytes": len(wire),
                        "stderr_allowlisted": summary["stderr_allowlisted"],
                        "task_stderr_sha256": summary["task_stderr_sha256"],
                        "record": str(record), "policy_after_sha256": c.sha(case.policy)})
        state = case.policy.read_bytes()
    assert c.LIVE_POLICY.read_bytes() == live
    summary = prior.save(base / "SUMMARY.json", {"status": "PASS_LOCAL_ONLY", "actions": actions,
                  "preflight": proofs, "warnings": warnings, "remote_warning_envelopes": remote_proofs,
                  "live_policy_before_after_sha256": digest(live)})
    print(json.dumps(summary))


if __name__ == "__main__":
    main()
