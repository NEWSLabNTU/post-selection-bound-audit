"""Real A4 gate/runner on policy copies, with an injected SSH Popen only."""
import ast
import base64
import copy
import io
import json
import subprocess
import sys
import tempfile
import time
import unittest
from datetime import timedelta
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import a4_action_common_v2 as c
import a4_action_gate_v2 as gate
import a4_action_remote_v2 as remote
import a4_action_runner_v2 as runner
import a4_remote_stage_v4 as stage
from a4_action_wire_v2 import WORK, REMOTE_PYTHON, canonical, digest, now, timeouts, WIRE_BYTES_PER_SECOND
from test_a4_phases_v2 import fixture, modules, phased, pinned
from formal_training_run_v4 import accept_candidate


def write(path, value):
    return pinned(path, canonical(value))


def from_pin(pin):
    return json.loads(Path(pin["path"]).read_bytes())


def work(name):
    return WORK + "/" + name


def plan_for(action, name, payload, action_seconds=120, return_bytes=2 << 20, output_bytes=None):
    return {"schema": c.PLAN_SCHEMA, "contract_id": c.CONTRACT, "status": "READY_FOR_SEPARATE_USER_APPROVAL",
            "action": action, "entry": name, "remote_root": work(name + "_20261106_local_test"),
            "chain_sha256": c.chain_pins(),
            "limits": {"action_seconds": action_seconds, "gate_overhead_seconds": c.GATE_OVERHEAD_SECONDS,
                       "return_bytes": return_bytes, "output_bytes": output_bytes}, "payload": payload}


class Input(io.BytesIO):
    def __init__(self, accept):
        super().__init__()
        self.accept = accept

    def close(self):
        if not self.closed:
            self.accept(self.getvalue())
        super().close()


class FakePopen:
    def __init__(self, stdout, stderr, code, accept, timeout=False, simulated_wait=0):
        self.stdout, self.stderr, self.stdin = io.BytesIO(stdout), io.BytesIO(stderr), Input(accept)
        self.code, self.timed_out, self.killed = code, timeout, False
        self.simulated_wait = simulated_wait

    def wait(self, timeout):
        if not self.killed and (self.timed_out or timeout < self.simulated_wait):
            self.timed_out = False
            raise subprocess.TimeoutExpired("synthetic fixed SSH", timeout)
        return -9 if self.killed else self.code

    def kill(self):
        self.killed = True


def config_from_payload(script):
    parsed = ast.parse(script)
    source_calls = [node.value for node in parsed.body if isinstance(node, ast.Expr)]
    for node, name in zip(source_calls, ("a4_action_wire_v2.py", "a4_action_remote_v2.py")):
        assert ast.literal_eval(node.args[0].args[0]) == (HERE / name).read_bytes()
    raw = ast.literal_eval(parsed.body[-1].exc.args[0].args[0].args[0])
    return json.loads(raw)


class ChainCase:
    def __init__(self, root, original_policy, plan, predecessors=None, *, expired=False):
        self.root, self.plan = root, plan
        self.policy = root / "policy-copy.json"
        self.policy.write_bytes(original_policy)
        if predecessors:
            self.policy.write_bytes(canonical(dict(json.loads(original_policy), **predecessors)))
        self.plan_pin = write(root / "plan.json", plan)
        self.request = pinned(root / "request.md", b"# SYNTHETIC ONLY A4 test request\n")
        timestamp = now()
        self.approval_value = {
            "schema": c.APPROVAL_SCHEMA, "contract_id": c.CONTRACT, "attempt_number": 1,
            "action": plan["action"], "entry": plan["entry"], "plan_sha256": self.plan_pin["sha256"],
            "request_document_sha256": self.request["sha256"], "review_status": "PASS",
            "review_response": pinned(root / "review.md", b"VERDICT: PASS\nSYNTHETIC TEST ONLY\n"),
            "user_approval_verbatim": "SYNTHETIC ONLY -- no server authorization",
            "occupancy_window_id": "synthetic-local-only", "occupancy_hold_user_guaranteed": True,
            "occupancy_released_user_confirmed": False, "vpn_connected_user_confirmed": True,
            "vpn_evidence": write(root / "rasdial-evidence.json", {
                "argv": ["rasdial"], "exit_code": 0, "method_sha256": c.VPN_METHOD_SHA,
                "require_escalated": True, "stdout": "Connected to\r\nNEWSLAB442\r\nCommand completed\r\n",
                "observed_at_utc": timestamp.isoformat()}),
            "local_awake_user_confirmed": True, "K_mainline_mutex_released_user_confirmed": True,
            "expires_at": (timestamp + timedelta(seconds=-10 if expired else 7200)).isoformat(),
            "server_expires_at": (timestamp + timedelta(seconds=-10 if expired else 7200)).isoformat(),
            "clock_measurement": write(root / "clock.json", {
                "schema": "skillformer_server_clock_offset_measurement_v1", "contract_id": c.CONTRACT,
                "round_trip_seconds": 1.0, "server_clock_offset_seconds": 0,
                "local_before_utc": timestamp.isoformat()}),
            c.QUIET: 120, c.RUNNING: False, **{name: None for name in c.COEXISTENCE},
        }
        self.calls = []
        self.script = None

    def args(self):
        return ["--policy", str(self.policy), "--plan", self.plan_pin["path"],
                "--plan-sha256", self.plan_pin["sha256"]]

    def gate_args(self, mode, extra):
        audit = self.root / (mode + ".json")
        args = [mode, *self.args(), "--before-sha256", c.sha(self.policy), "--audit", str(audit), *extra]
        return args, audit

    def open(self, expected=0):
        args, _ = self.gate_args("init", ["--request", self.request["path"],
                                         "--request-sha256", self.request["sha256"]])
        assert gate.main(args) == 0
        approval = write(self.root / "approval.json", self.approval_value)
        args, self.open_audit = self.gate_args("open", ["--approval", approval["path"],
                                                        "--approval-sha256", approval["sha256"]])
        assert gate.main(args) == expected

    def envelope(self, status, *, details=None, verified=None, code=None, child=False):
        timestamp = now().isoformat()
        return canonical({
            "schema": c.RESULT_SCHEMA, "entry": self.plan["entry"], "action": self.plan["action"],
            "plan_sha256": self.plan_pin["sha256"], "remote_root": self.plan["remote_root"],
            "server_started_at": timestamp, "server_finished_at": timestamp,
            "child_started_at": timestamp if child else None, "child_finished_at": timestamp if child else None,
            "child_exit": code, "status": status, "error": None, "details": details,
            "verified_files": verified or {}, "artifacts": {},
        })

    def execute(self, stdout, code, *, stderr=b"", timeout=False, delayed_return=False):
        def accept(script):
            self.script = script

        def popen(argv, **kw):
            self.calls.append((argv, kw))
            assert kw["shell"] is False
            assert argv[-1] == runner.command(self.plan) and REMOTE_PYTHON in argv[-1]
            raw = stdout() if callable(stdout) else stdout
            delay = 0
            if delayed_return:
                return_delay = len(raw) / WIRE_BYTES_PER_SECOND
                assert return_delay > 55  # Exceeds the old fixed transfer allowance.
                delay = timeouts(self.plan["limits"])["remote_hard"] + 15 + return_delay
            return FakePopen(raw, stderr, code, accept, timeout, delay)

        return runner.main(self.args(), popen=popen)

    def close(self):
        # The next gate call uses start fact only, before any result bytes are opened.
        args, _ = self.gate_args("close", ["--open-audit", str(self.open_audit),
                                          "--open-audit-sha256", c.sha(self.open_audit),
                                          "--execution-started", "yes"])
        assert gate.main(args) == 0
        args, _ = self.gate_args("record-result", [])
        assert gate.main(args) == 0
        entry = json.loads(self.policy.read_bytes())[self.plan["entry"]]
        assert entry["execution_forbidden"] and entry["attempts_started"] == 1
        assert not any(entry[key] for key in c.ALL_AUTH)
        record = c.record_path(self.plan, self.plan_pin, self.policy)
        method = json.loads((record / "METHOD.json").read_bytes())
        assert method["payload_sha256"] == digest(self.script)
        assert len(self.calls) == 1 and method["ssh_launches_max"] == 1
        return entry, json.loads((record / "SUMMARY.json").read_bytes()), config_from_payload(self.script)


def gpu_probe_plan(root, name, *, return_bytes=2 << 20):
    approval = write(root / "probe-approval.json", {
        "gpu_status_read_authorized": True, "training_authorized": False,
        "user_approval_verbatim": "SYNTHETIC ONLY -- no server authorization",
        "expires_at": (now() + timedelta(seconds=6000)).isoformat(),
    })
    return plan_for("probe", name, {"probe_approval": approval}, return_bytes=return_bytes)


def task_fixture(root):
    local = root / "g1"
    local.mkdir()
    module_root = root / "module_bundle"
    modules(module_root)
    stage_plan, _ = phased()
    stage_plan["stages"][0]["limits"] = {"seconds": 120, "output_bytes": 16 << 20}
    spec, base = fixture(local, module_root, stage_plan, "codec-1")
    task_name, upload_name = "a4_test_codec1_action", "a4_test_codec1_bundle"
    task_root, bundle_root = work(task_name + "_20261106_local_test"), work(upload_name + "_20261106_local_test")
    controls = {name: Path(pin["path"]).read_bytes() for name, pin in spec["controls"].items()}
    request = json.loads(controls["request"])
    request["training"].update(device="cuda:0", shared_resource_timing=True)
    projected = json.loads(controls["policy"])
    projected["calibration_pilot"].update(device="cuda:0", gpu_startup_queries_and_run_authorized=True,
                                         expires_at=(now() + timedelta(seconds=6000)).isoformat())
    auth = projected["calibration_pilot"]
    # A local rendering exercises the G1 worker's authenticated metadata and
    # its busy branch. It uses the same frozen config and no real data paths.
    spec["per_task_user_execution_authorized"] = True
    spec["controls"]["request"] = pinned(local / "request.control.json", canonical(request))
    auth["request_sha256"] = spec["controls"]["request"]["sha256"]
    spec["controls"]["policy"] = pinned(local / "policy.control.json", canonical(projected))
    local_spec = write(local / "spec.json", spec)

    bundle_files = {name: {"path": str(module_root / name), "sha256": sha}
                    for name, sha in stage.REVIEWED.items()}
    bundle_files["a4_remote_stage_v4.py"] = {"path": str(HERE / "a4_remote_stage_v4.py"),
                                            "sha256": c.sha(HERE / "a4_remote_stage_v4.py")}
    bundle_files["phase_plan.json"] = spec["plan"]
    posix = copy.deepcopy(spec)
    stores = {}
    for role, parts in request["data_artifacts"].items():
        entry = "a4_test_role_" + role.lower()
        role_root = work(entry) + "/" + role
        stores[role] = {"entry": entry, "root": role_root, "manifests": {}}
        for kind, item in parts.items():
            item["path"] = role_root + "/" + kind + "_manifest.json"
            stores[role]["manifests"][kind] = item["sha256"]
    for key, name in c.BUNDLE_MODELS.items():
        bundle_files[name] = request["model_sources"][key]
        request["model_sources"][key] = dict(bundle_files[name], path=bundle_root + "/" + name)
    request["output_dir"] = task_root + "/training"
    bundle_files["training_request.json"] = write(root / "training_request.json", request)
    auth["request_sha256"] = bundle_files["training_request.json"]["sha256"]
    for key, name in c.BUNDLE_CONTROLS.items():
        if key != "request":
            bundle_files[name] = spec["controls"][key]
        posix["controls"][key] = dict(bundle_files[name], path=bundle_root + "/" + name)
    policy = write(root / "task_policy.json", projected)
    posix["controls"]["policy"] = dict(policy, path=task_root + "/task_policy.json")
    posix["plan"] = dict(spec["plan"], path=bundle_root + "/phase_plan.json")
    posix["module_root"], posix["output_dir"] = bundle_root, request["output_dir"]
    files = {"task_spec.json": write(root / "task_spec.json", posix), "task_policy.json": policy}
    task = plan_for("task", task_name, {"stage": "codec-1",
                    "bundle": {"entry": upload_name, "root": bundle_root, "files": bundle_files},
                    "role_stores": stores, "codec_task": None, "raw_task_entry": None, "files": files},
                    action_seconds=request["limits"]["seconds"], output_bytes=request["limits"]["output_bytes"],
                    return_bytes=32 << 20)
    upload = plan_for("upload", upload_name, {"kind": "a4_bundle", "files": bundle_files})
    return task, upload, local_spec


def synthetic_task_return(case, proof):
    """Return synthetic artifacts committed with the production completion writer."""
    spec, request, auth = c.task_config(case.plan)
    output = case.root / "synthetic-producer-output"
    output.mkdir()
    checkpoint = b"SYNTHETIC CHECKPOINT ONLY\n" + b"x" * (14 << 20)
    (output / "checkpoint.pt").write_bytes(checkpoint)
    hashes = {key: pin["sha256"] for key, pin in spec["controls"].items()}
    history = [{"epoch": i, "updates": i, "D0_loss": 1.0, "V0_ADE": 1.0} for i in range(1, 401)]
    provenance = canonical({
        "schema": "skillformer_training_provenance_v3", "status": "PENDING_PARENT_ACCEPTANCE",
        "authorization_key": "calibration_pilot", "attempt_id": request["attempt_id"],
        "request_sha256": hashes["request"], "contract_id": c.CONTRACT,
        "freeze_sha256": hashes["freeze"], "checkpoint_sha256": digest(checkpoint),
        "input_control_sha256": hashes, "training_request": request["training"],
        "code_sha256": request["training_code_sha256"], "R03_code_sha256": request["code_sha256"],
        "model_sources": request["model_sources"],
        "data_sha256": {role: {kind: pin["sha256"] for kind, pin in parts.items()}
                        for role, parts in request["data_artifacts"].items()},
        "result": {"codec_id": "codec-1", "seed": 1, "epochs": 400,
                   "training_role": "D0", "selection_role": "V0", "normalization_role": "D0",
                   "history": history, "best_epoch": 1, "best_V0_ADE": 1.0,
                   "selection": "posterior_mean_reconstruction_record_weighted_ADE_meters"},
    })
    (output / "provenance.json").write_bytes(provenance)
    result = accept_candidate(
        {"request": request, "hashes": hashes, "output": str(output), "auth": auth},
        {"status": "CANDIDATE_WRITTEN", "checkpoint_sha256": digest(checkpoint),
         "provenance_sha256": digest(provenance), "artifact_bytes": len(checkpoint) + len(provenance)},
        time.monotonic() + 10)
    envelope = json.loads(case.envelope("TASK_COMPLETE", code=0, child=True, details=result, verified=proof))
    result["startup_gpu"] = {"other_compute_processes": 0, "memory_used_MiB": 512, "shared": True,
                             "checked_at": envelope["child_started_at"]}
    envelope["details"] = result
    for name in c.TRAINING_FILES:
        raw = (output / name).read_bytes()
        envelope["artifacts"][name] = {"size_bytes": len(raw), "sha256": digest(raw),
                                       "b64": base64.b64encode(raw).decode("ascii")}
    return canonical(envelope)


class QueryPopen:
    """Strict synthetic nvidia-smi commands for the real G1 busy branch."""
    def __init__(self, argv, **kwargs):
        assert argv[0] == "nvidia-smi" and len(argv) == 3
        self.args = argv
        values = {"--query-gpu=memory.used": "1024\n", "--query-compute-apps=pid": ""}
        self.stdout, self.stderr, self.returncode = values[argv[1]], "", 0

    def __enter__(self):
        return self

    def __exit__(self, *args):
        return False

    def communicate(self, input=None, timeout=None):
        return self.stdout, self.stderr

    def poll(self):
        return self.returncode


class ProbePopen:
    commands = []

    def __init__(self, argv, **kwargs):
        assert argv[0] == "nvidia-smi" and kwargs["shell"] is False
        self.commands.append(argv[1])
        self.stdout = {"--query-gpu=memory.used": b"512\n", "--query-compute-apps=pid": b""}[argv[1]]
        self.returncode = 0

    def communicate(self, timeout):
        assert timeout == 10
        return self.stdout, b""


class TestActionChain(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        evidence = HERE / "test-evidence"
        evidence.mkdir(exist_ok=True)
        cls.temp = tempfile.TemporaryDirectory(prefix="a4wire_", dir=evidence)
        cls.root = Path(cls.temp.name)
        cls.policy = c.LIVE_POLICY.read_bytes()
        cls.prereg = (c.LIVE_POLICY.parent / "preregistration.json").read_bytes()

    @classmethod
    def tearDownClass(cls):
        try:
            assert c.LIVE_POLICY.read_bytes() == cls.policy
            assert (c.LIVE_POLICY.parent / "preregistration.json").read_bytes() == cls.prereg
        finally:
            cls.temp.cleanup()

    def case_root(self, name):
        path = self.root / name
        path.mkdir()
        return path

    def test_upload_then_task_preflight_and_real_gpu_busy(self):
        task, upload, spec = task_fixture(self.case_root("bundle_build"))
        first = ChainCase(self.case_root("upload"), self.policy, upload)
        first.open()
        proof = c.file_shas(upload["payload"]["files"])
        self.assertEqual(first.execute(first.envelope("UPLOAD_VERIFIED", verified=proof), 0), 0)
        accepted, summary, config = first.close()
        self.assertEqual(summary["status"], "PASS")
        # The actual transported package decodes and survives a per-file readback.
        remote_root = self.root / "uploaded-fixture"
        self.assertEqual(remote.write_files(remote_root, remote.package(config), config["files"]), proof)
        predecessors = {upload["entry"]: accepted}
        for item in task["payload"]["role_stores"].values():
            predecessors[item["entry"]] = {"status": "PASS", "completed_action": "aggregate",
                                           "role_store": {"root": item["root"], "manifests": item["manifests"]}}
        cli = ["codec-1", "--spec", spec["path"], "--spec-sha256", spec["sha256"]]
        success = ChainCase(self.case_root("task_positive"), self.policy, task, predecessors)
        success.open()

        def positive_at_boundary():
            real_entry = subprocess.run([sys.executable, "-I", "-B", str(HERE / "a4_remote_stage_v4.py"),
                                         *cli, "--preflight-only"], capture_output=True, text=True, timeout=45)
            self.assertEqual(real_entry.returncode, 0, real_entry.stderr)
            self.assertEqual(json.loads(real_entry.stdout)["status"], "A4_PREFLIGHT_ONLY_NO_EXECUTION")
            return synthetic_task_return(success, proof)

        self.assertEqual(success.execute(positive_at_boundary, 0, delayed_return=True), 0)
        entry, summary, config = success.close()
        self.assertEqual(entry["status"], "PASS")
        self.assertEqual(set(entry["training_evidence_sha256"]), set(c.TRAINING_FILES))
        self.assertEqual(config["stage"], "codec-1")
        t = config["timeouts"]
        self.assertLess(t["inner"] + 5, t["child_term"])
        self.assertLess(t["child_hard"], t["remote_term"])
        self.assertLess(t["remote_hard"], t["local_term"])
        self.assertEqual(config["bundle_root"], upload["remote_root"])
        self.assertEqual(set(remote.package(config)), c.TASK_INPUTS)
        next_case = ChainCase(self.case_root("task_busy"), self.policy, task, predecessors)
        next_case.open()

        def busy_at_boundary():
            # Run the original gpu_idle_check with exactly two synthetic process
            # returns at 1024 MiB. The original bounded worker is never reached.
            from contextlib import redirect_stdout
            out = io.StringIO()
            with patch.object(subprocess, "Popen", QueryPopen), redirect_stdout(out):
                self.assertEqual(stage.main([*cli, "--supervised-deadline", str(time.monotonic()+30)]), 3)
            self.assertFalse(Path(from_pin(spec)["output_dir"]).exists())
            return next_case.envelope(runner.BUSY, verified=proof, details=json.loads(out.getvalue()), code=3, child=True)

        self.assertEqual(next_case.execute(busy_at_boundary, 3), 3)
        entry, summary, _ = next_case.close()
        self.assertEqual(entry["status"], runner.BUSY)
        self.assertEqual(summary["ssh_exit"], 3)

    def test_probe_and_transport_failures(self):
        for label, failure in (("idle", None), ("timeout", "timeout"), ("stderr", "stderr"),
                               ("too_large", "exceeds cap")):
            with self.subTest(label=label):
                root = self.case_root(label)
                plan = gpu_probe_plan(root, "a4_test_" + label, return_bytes=2048)
                case = ChainCase(root, self.policy, plan)
                case.open()
                result = case.envelope("GPU_IDLE", code=0, details={
                    "schema": "skillformer_a4_gpu_idle_probe_v1", "status": "IDLE", "memory_used_MiB": 512,
                    "compute_process_count": 0, "cuda_context_created": False, "retry": False,
                    "observed_at_utc": now().isoformat(),
                })
                stdout = result if label != "too_large" else b"x" * 2049
                self.assertEqual(case.execute(stdout, 0, stderr=b"synthetic remote stderr\n" if label == "stderr" else b"",
                                              timeout=label == "timeout"), 2 if failure else 0)
                entry, summary, config = case.close()
                self.assertEqual(entry["status"], runner.FAILURE if failure else runner.PASS)
                if failure:
                    self.assertIn(failure, summary["error"])
                else:
                    ProbePopen.commands.clear()
                    with patch.object(subprocess, "Popen", ProbePopen):
                        status, code, observed = remote.probe(config)
                    self.assertEqual((status, code, observed["compute_process_count"]), ("GPU_IDLE", 0, 0))
                    self.assertEqual(ProbePopen.commands, ["--query-gpu=memory.used", "--query-compute-apps=pid"])

    def test_expiry_and_no_copy_ssh(self):
        root = self.case_root("expired")
        case = ChainCase(root, self.policy, gpu_probe_plan(root, "a4_test_expired"), expired=True)
        case.open(expected=2)
        self.assertEqual(json.loads(case.policy.read_bytes())[case.plan["entry"]]["attempts_started"], 0)
        self.assertEqual(runner.main(case.args()), 2)
        self.assertFalse(case.calls)

    def test_coexistence_validation(self):
        root = self.case_root("coexistence")
        case = ChainCase(root, self.policy, gpu_probe_plan(root, "a4_test_coexistence"))
        approval = case.approval_value
        approval[c.COEXISTENCE[2]] = "SYNTHETIC_JOB"
        with self.assertRaisesRegex(ValueError, "must all be null"):
            c.validate_approval(approval, case.plan, case.plan_pin["sha256"], case.request["sha256"], at_open=True)
        dec = {"schema": "skillformer_cross_mainline_coexistence_decision_v1",
               "other_mainline_job_name": "SYNTHETIC_JOB",
               "user_coexistence_decision_verbatim": "SYNTHETIC TEST ONLY",
               "other_mainline_reply_sha256": "a" * 64}
        dec_pin = write(root / "decision.json", dec)
        approval.update(dict(zip(c.COEXISTENCE, (dec_pin["path"], dec_pin["sha256"], "SYNTHETIC_JOB",
                                              "SYNTHETIC TEST ONLY", "a" * 64))))
        approval[c.RUNNING] = True
        case.open()
        args, _ = case.gate_args("close", ["--open-audit", str(case.open_audit),
                                          "--open-audit-sha256", c.sha(case.open_audit),
                                          "--execution-started", "no"])
        self.assertEqual(gate.main(args), 0)
        args, _ = case.gate_args("record-result", [])
        self.assertEqual(gate.main(args), 0)
        self.assertEqual(json.loads(case.policy.read_bytes())[case.plan["entry"]]["status"], "NOT_RUN_NO_RETRY")


if __name__ == "__main__":
    unittest.main(verbosity=2)
