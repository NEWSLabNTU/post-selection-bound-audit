"""Exercise v9 with the two actual drafts, and v2 readback on a synthetic Linux root."""
import ast
import base64
import copy
import io
import json
import os
import sys
import tempfile
import time
from datetime import timedelta
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import a4_action_common_v10 as c
import a4_detached_remote_v3 as remote
from a4_action_wire_v3 import canonical, digest, now
from prepare_a4_detached_r1_drafts_v1 import BUNDLE_ENTRY, DIAG_ENTRY, READY, save

DRAFTS = HERE / "SCAN_DRAFTS_V1"
PROGRESS, NONFINITE = remote.DIAGNOSTIC_FILES
RAW = {PROGRESS: b'{"event":"update"}\r\n\xff', NONFINITE: b'{"phase":"gradient_norm"}\n'}


def remote_cases():
    """Run the actual remote handler without network, using only temp files."""
    import a4_detached_process_v2 as proc
    import a4_detached_supervisor_v2 as sup

    with tempfile.TemporaryDirectory(prefix="a4_r1_fixture_") as scratch:
        work = Path(scratch)
        root = work / "a4_r1_remote"
        root.mkdir()
        progress = root / "progress"
        progress.mkdir()
        target = {"entry": root.name, "plan_sha256": "3" * 64, "remote_root": str(root),
                  "marker": root.name + ":1:" + "a" * 32}
        limits = {"action_seconds": 36000, "output_bytes": 44 << 20,
                  "return_bytes": 60 << 20, "gate_overhead_seconds": 60}
        launch = dict(target, attempt=1, schema=remote.LAUNCH_SCHEMA, limits=limits,
                      timeouts=remote.timeouts(limits), verified_files={}, gpu_memory_cap_mib=7168)
        config = {"entry": "a4_r1_test_read", "action": "task-readback", "plan_sha256": "4" * 64,
                  "target": target, "diagnostic_observation": True, "bundle_files": {},
                  "gpu_memory_cap_mib": 7168, "task_limits": limits, "output_bytes": limits["output_bytes"],
                  "task_return_bytes": limits["return_bytes"], "transport_seconds": 15,
                  "return_bytes": remote.DIAGNOSTIC_RETURN_CAP, "cutoff": "2099-01-01T00:00:00+00:00"}
        proof = dict(target, schema=sup.WATCHDOG_SCHEMA, attempt=1, status="CLEARED",
                     signals=[{"status": "SENT"}], scans=[],
                     watchdog={"pid": 101, "session": 101, "starttime": 10})
        (root / "watchdog.json").write_bytes(canonical(proof))
        (progress / "last_validation_state.pt").write_bytes(b"synthetic excluded bytes")

        def read(flag):
            launch["files"] = {}
            for name in remote.CONTROLS:
                raw = canonical({"diagnostic_observation": flag} if name == "training_request.json" else {})
                (root / name).write_bytes(raw)
                launch["files"][name] = digest(raw)
            launch_raw = canonical(launch)
            (root / "launch.json").write_bytes(launch_raw)
            config.update(files=launch["files"], launch_sha256=digest(launch_raw))
            stdout = io.BytesIO()
            real_scan = proc.scan
            with patch.object(remote.base, "WORK", str(work)), patch.object(
                    proc, "scan", lambda *args, **kwargs: real_scan(*args, **kwargs, session=-1)), \
                    patch.dict(os.environ, {"SF_A4_MONOTONIC_ORIGIN": str(time.monotonic())}), \
                    patch.object(sys, "stdout", SimpleNamespace(buffer=stdout)):
                assert remote.run(config) == 0
            return json.loads(stdout.getvalue())

        exact = {name: (raw * cap)[:cap] for (name, raw), cap in zip(RAW.items(), remote.DIAGNOSTIC_FILES.values())}
        for name, data in exact.items():
            (root / name).write_bytes(data)
        both = read(True)
        assert both["outcome"] == "WATCHDOG_KILLED"
        assert set(both["diagnostic_evidence"]) == set(RAW)
        for name, data in exact.items():
            item = both["diagnostic_evidence"][name]
            assert item["size_bytes"] == len(data) and item["sha256"] == digest(data)
            assert base64.b64decode(item["b64"], validate=True) == data
        assert "diagnostic_evidence" not in read(False)
        config["diagnostic_observation"] = False
        assert "diagnostic_evidence" not in read(True)
        config["diagnostic_observation"] = True
        (root / PROGRESS).write_bytes(exact[PROGRESS] + b"!")
        oversized = read(True)
        assert oversized["outcome"] == both["outcome"]
        assert set(oversized["diagnostic_evidence"]) == {NONFINITE}
        (root / NONFINITE).unlink()
        (root / NONFINITE).symlink_to(progress / "last_validation_state.pt")
        assert "diagnostic_evidence" not in read(True)
        assert read(True)["outcome"] == both["outcome"]
        config["target"] = dict(target, marker=None)
        (root / "stderr.bin").write_bytes(b"extraction child failed: RuntimeError: synthetic\n")
        legacy = read(True)
        assert legacy["outcome"] == "FAILED_CONFIRMED_BY_READBACK" and "diagnostic_evidence" not in legacy
    evidence = HERE / "test-evidence" / f"SCAN_R1_WSL_{time.time_ns()}.json"
    print(json.dumps(save(evidence, {"status": "PASS", "actual_remote_entry": True,
        "exact_caps_and_raw_bytes": True, "diagnostic_false": True, "unsigned_flag": True,
        "legacy_excluded": True, "oversize_symlink_and_state_excluded": True,
        "task_outcome_unchanged": True})))


def windows_cases():
    import a4_action_gate_v10 as gate
    import a4_action_runner_v10 as runner
    import a4_detached_supervisor_v2 as supervisor
    import test_a4_detached_chain_v1 as earlier
    excluded = {"pid": 101, "comm": "(sd-pam)", "ppid": 99, "starttime": 1234}

    class Case(earlier.Case):
        def action(self, mode, *args):
            return gate.main([mode, *self.args, "--before-sha256", c.read_policy(self.policy)[1],
                              "--audit", str(self.root / (mode + "_audit.json")), *args])

        def __init__(self, root, policy, plan, request):
            super().__init__(root, policy, plan)
            self.request.write_bytes(request.read_bytes())
            self.approval["request_document_sha256"] = c.sha(self.request)
            self.approval["user_approval_verbatim"] += " " + " ".join(
                (c.PROC_SCOPE, c.DIAGNOSTIC_SCOPE, c.SIGNAL_SCOPE))

        def invoke(self, fixture, inspect, expected=0):
            def injected(argv, **kwargs):
                assert kwargs["shell"] is False and argv[-1] == runner.command(self.plan)
                self.calls.append(argv)
                def check(script):
                    assert b"a4_detached_remote_v3.py" in script
                    tree = ast.parse(script)
                    config = json.loads(ast.literal_eval(tree.body[-1].exc.args[0].args[0].args[0]))
                    assert config["entry"] == self.plan["entry"] and config["plan_sha256"] == self.plan_pin["sha256"]
                    inspect(config)
                with patch.multiple(earlier, c=c, runner=runner, remote=remote, sup=supervisor,
                                    EMPTY=dict(earlier.EMPTY, excluded=[excluded])):
                    raw = fixture(self, c.read_policy(self.policy)[0])
                return earlier.legacy.FakePopen(raw, b"", 0, check)

            assert runner.main(self.args, popen=injected) == expected and len(self.calls) == 1
            opened = self.root / "open_audit.json"
            assert self.action("close", "--open-audit", str(opened), "--open-audit-sha256", c.sha(opened),
                               "--execution-started", "yes") == 0
            assert self.action("record-result") == 0
            return c.read_policy(self.policy)[0][self.plan["entry"]]

    def read_config(config, diagnostic):
        assert config["diagnostic_observation"] is diagnostic
        assert "package_b64" not in config and "role_roots" not in config

    def launch_config(config):
        assert config["gpu_memory_cap_mib"] == 7168 and config["limits"] == launch["limits"]
        packed = remote.base.package(config)
        assert {name: digest(raw) for name, raw in packed.items()} == c.file_shas(launch["payload"]["files"])
        assert json.loads(packed["training_request.json"])["diagnostic_observation"] is True

    def extra(case, policy, *, bad=False, disallowed=False, leaked=False):
        if leaked:
            census = dict(earlier.EMPTY, excluded=[dict(excluded, environ="synthetic forbidden field")])
            return earlier.wire(case, policy, outcome="UNRESOLVED", census=census)
        name = "progress/last_validation_state.pt" if disallowed else PROGRESS
        item = remote.base.encode_artifact(RAW[PROGRESS])
        if bad:
            item["sha256"] = "f" * 64
        return earlier.wire(case, policy, outcome="UNRESOLVED",
                            diagnostic_evidence={name: item, NONFINITE: remote.base.encode_artifact(RAW[NONFINITE])})

    base = HERE / "test-evidence" / f"SCAN_R1_{time.time_ns()}"
    base.mkdir()
    live = c.LIVE_POLICY.read_bytes()
    legacy_draft = DRAFTS / "LEGACY_READBACK_PLAN_DRAFT_V2.json"
    launch_draft = DRAFTS / "DIAGNOSTIC_RAW_LAUNCH_PLAN_DRAFT_V2.json"
    legacy_text = DRAFTS / "LEGACY_READBACK_APPROVAL_REQUEST_DRAFT_V2.md"
    launch_text = DRAFTS / "DIAGNOSTIC_RAW_LAUNCH_APPROVAL_REQUEST_DRAFT_V2.md"
    legacy = json.loads(legacy_draft.read_bytes())
    assert legacy["status"] == "DRAFT"
    legacy["status"] = READY
    original = json.loads(live)
    rb = Case(base / "legacy", live, legacy, legacy_text)
    rb.prepare()
    result = rb.invoke(earlier.legacy_result, lambda cfg: read_config(cfg, False))
    assert result["readback_result"]["outcome"] == "FAILED_CONFIRMED_BY_READBACK"
    assert rb.action("reconcile") == 0
    after = c.read_policy(rb.policy)[0]
    assert all(after[c.LEGACY_RAW][key] == value for key, value in original[c.LEGACY_RAW].items())

    launch = json.loads(launch_draft.read_bytes())
    assert launch["status"] == "DRAFT" and launch["entry"] == DIAG_ENTRY
    files = launch["payload"]["files"]
    request = c.json_pin(files["training_request.json"])
    old_plan = c.json_pin(original[c.LEGACY_RAW]["plan"])
    old_request = c.json_pin(old_plan["payload"]["files"]["training_request.json"])
    for field in ("training", "data_artifacts", "limits", "a4_plan_sha256", "codec", "preregistration_sha256"):
        assert request[field] == old_request[field], field
    spec = c.json_pin(files["task_spec.json"])
    projection = c.json_pin(files["task_policy.json"])
    assert spec["status"] == "DRAFT" and not spec["per_task_user_execution_authorized"]
    assert not projection["calibration_pilot"]["authorized"]
    projection["calibration_pilot"].update(authorized=True, gpu_startup_queries_and_run_authorized=True,
                                           expires_at=(now() + timedelta(hours=11)).isoformat())
    files["task_policy.json"] = save(base / "tp.json", projection)
    spec.update(status=READY, per_task_user_execution_authorized=True)
    spec["controls"]["policy"]["sha256"] = files["task_policy.json"]["sha256"]
    files["task_spec.json"] = save(base / "ts.json", spec)
    launch["status"] = READY
    pending_bundle = json.loads((DRAFTS / "DIAGNOSTIC_BUNDLE_PREREQUISITE_V2.json").read_bytes())
    assert pending_bundle["bundle"] == launch["payload"]["bundle"]
    bundle_pass = pending_bundle["required_policy_result"]
    missing = Case(base / "missing", rb.policy.read_bytes(), launch, launch_text)
    missing.prepare(expected=2)
    assert not missing.calls
    blocked = Case(base / "blocked", canonical(dict(original, **{BUNDLE_ENTRY: bundle_pass})), launch, launch_text)
    blocked.prepare(expected=2)
    assert not blocked.calls
    go = Case(base / "launch", canonical(dict(after, **{BUNDLE_ENTRY: bundle_pass})), launch, launch_text)
    go.prepare()
    result = go.invoke(earlier.launch_result, launch_config)
    assert result["remote_occupancy"] == "LAUNCHED"

    with patch.object(earlier, "c", c):
        read = earlier.read_plan(go.plan_pin, "a4_r1_test_diag_read")
    read["limits"]["return_bytes"] = remote.DIAGNOSTIC_RETURN_CAP
    rb_diag = Case(base / "diag", go.policy.read_bytes(), read, launch_text)
    rb_diag.prepare()
    result = rb_diag.invoke(extra, lambda cfg: read_config(cfg, True))
    record = c.record_path(read, rb_diag.plan_pin, rb_diag.policy)
    assert result["readback_result"]["outcome"] == "UNRESOLVED" and rb_diag.action("reconcile") == 2
    for name, data in RAW.items():
        assert (record / "RETURNED" / name).read_bytes() == data
        assert result["readback_result"]["evidence_sha256"][name] == digest(data)
    for label, variant in (("tampered", {"bad": True}), ("unlisted", {"disallowed": True}),
                           ("leaked", {"leaked": True})):
        plan = dict(read, entry="a4_r1_test_" + label)
        bad = Case(base / label, go.policy.read_bytes(), plan, launch_text)
        bad.prepare()
        result = bad.invoke(lambda case, policy: extra(case, policy, **variant),
                            lambda cfg: read_config(cfg, True), expected=2)
        assert result["status"] == "READBACK_FAILED"
    old_scope = Case(base / "legacy_extra", live, legacy, legacy_text)
    old_scope.prepare()
    assert old_scope.invoke(extra, lambda cfg: read_config(cfg, False), expected=2)["status"] == "READBACK_FAILED"
    assert c.LIVE_POLICY.read_bytes() == live
    print(json.dumps(save(base / "SUMMARY.json", {
        "status": "PASS", "local_only": True, "draft_sha256": {"legacy": c.sha(legacy_draft), "launch": c.sha(launch_draft)},
        "legacy_ssh_popen_calls": len(rb.calls), "diagnostic_launch_ssh_popen_calls": len(go.calls),
        "launch_blocked_by_legacy_occupancy": True, "launch_blocked_without_bundle": True,
        "diagnostic_bytes_and_sha_saved": True, "tampered_unlisted_and_legacy_rejected": True,
        "excluded_stat_only_evidence_enforced": True,
        "live_policy_sha256": digest(live)})))


if __name__ == "__main__":
    if sys.argv[1:] == ["--remote-local"]:
        remote_cases()
    else:
        windows_cases()
