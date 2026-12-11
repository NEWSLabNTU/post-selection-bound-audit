"""Run one authorized A4 SSH action and preserve bounded evidence."""
from __future__ import annotations

import argparse
import base64
import gzip
import json
import math
import shlex
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import a4_action_common_v5 as c
from a4_action_remote_v5 import allowed_task_stderr
from a4_action_wire_v3 import (
    PACKAGE_CAP, REMOTE_PYTHON, SCRIPT_CAP, STDERR_CAP, WORK, canonical, digest, instant,
    new_file, now, read_file, require, transport_once, timeouts, REAP_SECONDS,
    GPU_OBSERVATION_CAP, GPU_PHASES, GPU_STAGE_STATUS, GPU_STATUS, GPU_SUCCESS_FIELDS,
    gpu_artifact_name, validate_gpu_observation, validate_gpu_sequence,
)

PASS = "PASS"
BUSY = "GPU_BUSY_DO_NOT_START"
FAILURE = "FAILED_NO_RETRY"
ORIGINAL_POPEN = subprocess.Popen
TASK_STDERR = "task_stderr.bin"


def package(files):
    raw = canonical({name: base64.b64encode(c.read_pin(pin)).decode("ascii") for name, pin in files.items()})
    require(len(raw) <= PACKAGE_CAP, "encoded upload package exceeds cap")
    return base64.b64encode(gzip.compress(raw, mtime=0)).decode("ascii")


def make_config(plan, plan_sha, cutoff):
    action, payload = plan["action"], plan["payload"]
    config = {"entry": plan["entry"], "action": action, "remote_root": plan["remote_root"],
              "plan_sha256": plan_sha, "limits": plan["limits"], "timeouts": timeouts(plan["limits"]),
              "cutoff": cutoff.isoformat()}
    if action == "probe":
        probe = c.read_pin({"path": str(c.PROBE_PATH), "sha256": c.PROBE_SHA})
        config.update(probe_source_sha256=c.PROBE_SHA, probe_source_b64=base64.b64encode(probe).decode("ascii"),
                      probe_approval_b64=base64.b64encode(c.read_pin(payload["probe_approval"])).decode("ascii"))
    elif action == "aggregate":
        config.update(role=payload["role"], files=payload["files"], ledger_name=payload["ledger_name"],
                      package_b64=base64.b64encode(c.read_pin(payload["metadata_package"], c.ROLE_PACKAGE_CAP)).decode("ascii"),
                      expected_manifests=c.file_shas(payload["expected_manifests"]))
    else:
        config.update(files=c.file_shas(payload["files"]), package_b64=package(payload["files"]))
        if action == "task":
            previous = payload["codec_task"]
            _, request, _ = c.task_config(plan)
            config.update(stage=payload["stage"], gpu_memory_cap_mib=request["limits"]["gpu_memory_cap_mib"],
                          bundle_root=payload["bundle"]["root"],
                          bundle_files=c.file_shas(payload["bundle"]["files"]),
                          role_roots=[payload["role_stores"][role]["root"] for role in ("D0", "V0")],
                          codec_roots=[] if previous is None else [previous["root"], previous["bundle_root"]])
    return config


def make_payload(config):
    # Execute these exact reviewed sources without installing or writing a remote driver.
    wire = (HERE / "a4_action_wire_v3.py").read_bytes()
    remote = (HERE / "a4_action_remote_v5.py").read_bytes()
    payload = (
        "import json,sys,types\n"
        "wire=types.ModuleType('a4_action_wire_v3')\n"
        "sys.modules[wire.__name__]=wire\n"
        f"exec(compile({wire!r}, 'a4_action_wire_v3.py', 'exec'), wire.__dict__)\n"
        "remote=types.ModuleType('_a4_action_remote')\n"
        f"exec(compile({remote!r}, 'a4_action_remote_v5.py', 'exec'), remote.__dict__)\n"
        f"raise SystemExit(remote.run(json.loads({canonical(config)!r})))\n"
    ).encode("ascii")
    require(len(payload) <= SCRIPT_CAP, "SSH payload exceeds byte cap")
    return payload


def command(plan):
    budget = timeouts(plan["limits"])
    cuda = "0" if plan["action"] == "task" else ""
    bootstrap = ("import os,sys,time;os.environ['SF_A4_MONOTONIC_ORIGIN']=repr(time.monotonic());"
                 "os.execv('/usr/bin/timeout',['/usr/bin/timeout',*sys.argv[1:]])")
    return shlex.join(["/usr/bin/nice", "-n", "19", "/usr/bin/env", "-i",
                       "PATH=/usr/bin:/bin", "LANG=C.UTF-8", "LC_ALL=C.UTF-8",
                       "HOME=" + WORK, "TMPDIR=" + WORK, "CUDA_VISIBLE_DEVICES=" + cuda,
                       "PYTHONDONTWRITEBYTECODE=1", REMOTE_PYTHON, "-I", "-B", "-c", bootstrap,
                       "-k", str(REAP_SECONDS), str(budget["remote_term"]),
                       REMOTE_PYTHON, "-I", "-B", "-"])


def validate_interval(value, plan):
    start = instant(value["server_started_at"])
    end = instant(value["server_finished_at"])
    budget = timeouts(plan["limits"])
    require(0 <= (end - start).total_seconds() <= budget["remote_hard"], "server wall-clock interval differs")
    first, last = value["child_started_at"], value["child_finished_at"]
    if first is not None or last is not None:
        require(first is not None and last is not None
                and start <= instant(first) <= instant(last) <= end
                and (instant(last) - instant(first)).total_seconds() <= budget["child_hard"],
                "remote task child interval differs")


def decode_artifacts(value, allowed, cap):
    c.exact(value, allowed, "remote return artifacts")
    decoded = {}
    for name, item in value.items():
        c.exact(item, {"size_bytes", "sha256", "b64"}, "remote artifact pin")
        size = item["size_bytes"]
        require(type(size) is int and 0 < size <= cap and len(item["b64"]) == 4 * ((size + 2) // 3),
                "returned artifact size exceeds cap or encoding differs: " + name)
        raw = base64.b64decode(item["b64"], validate=True)
        require(len(raw) == size and digest(raw) == item["sha256"], "returned artifact SHA/size differs: " + name)
        cap -= size
        decoded[name] = raw
    return decoded


def returned_gpu_checks(value, plan):
    _, request, _ = c.task_config(plan)
    cap = request["limits"]["gpu_memory_cap_mib"]
    phases = [phase for phase in GPU_PHASES if gpu_artifact_name(phase) in value["artifacts"]]
    artifacts = decode_artifacts(value["artifacts"], {gpu_artifact_name(p) for p in phases},
                                 len(GPU_PHASES) * GPU_OBSERVATION_CAP)
    observations = {}
    for phase in phases:
        raw = artifacts[gpu_artifact_name(phase)]
        require(len(raw) <= GPU_OBSERVATION_CAP, "GPU observation exceeds byte cap")
        obs = validate_gpu_observation(json.loads(raw), phase, cap)
        require(raw == canonical(obs), "GPU observation is not canonical")
        observations[phase] = obs
    validate_gpu_sequence(observations, value["child_started_at"], value["child_finished_at"])
    return observations, artifacts


def validate_training(value, plan, artifacts):
    spec, request, _ = c.task_config(plan)
    details, status = value["details"], value["child_exit"]
    require(type(status) is int and status == 0 and details["status"] == "COMPLETE"
            and value["child_started_at"] is not None, "task completion status differs")
    c.exact(details, GPU_SUCCESS_FIELDS, "task completion details")
    require(details["kind"] == request["training"]["kind"]
            and details["producer_attempt_id"] == request["attempt_id"]
            and details["producer_request_sha256"] == spec["controls"]["request"]["sha256"]
            and type(details["artifact_bytes"]) is int
            and details["artifact_bytes"] == len(artifacts["checkpoint.pt"]) + len(artifacts["provenance.json"]),
            "task completion details do not bind producer artifacts")
    completion = json.loads(artifacts["completion.json"])
    provenance = json.loads(artifacts["provenance.json"])
    require(artifacts["completion.json"] == canonical(completion)
            and artifacts["provenance.json"] == canonical(provenance), "training result format differs")
    require(completion["schema"] == "skillformer_training_completion_v3"
            and completion["contract_id"] == c.CONTRACT and completion["status"] == "ACCEPTED_BY_PARENT_SUPERVISOR"
            and completion["parent_supervision"] == "SUCCESS"
            and type(completion["child_exit_code"]) is int and completion["child_exit_code"] == 0
            and completion["attempt_id"] == request["attempt_id"]
            and completion["request_sha256"] == spec["controls"]["request"]["sha256"]
            and completion["freeze_sha256"] == spec["controls"]["freeze"]["sha256"]
            and completion["checkpoint_sha256"] == details["checkpoint_sha256"] == digest(artifacts["checkpoint.pt"])
            and completion["provenance_sha256"] == details["provenance_sha256"] == digest(artifacts["provenance.json"])
            and details["completion_sha256"] == digest(artifacts["completion.json"]),
            "accepted completion/request/artifact binding differs")
    require(provenance["schema"] == "skillformer_training_provenance_v3"
            and provenance["status"] == "PENDING_PARENT_ACCEPTANCE"
            and provenance["authorization_key"] == "calibration_pilot"
            and all(provenance[key] == completion[key] for key in
                    ("attempt_id", "request_sha256", "contract_id", "freeze_sha256", "checkpoint_sha256"))
            and provenance["input_control_sha256"] == {name: item["sha256"] for name, item in spec["controls"].items()}
            and provenance["training_request"] == request["training"]
            and provenance["code_sha256"] == request["training_code_sha256"]
            and provenance["R03_code_sha256"] == request["code_sha256"]
            and provenance["model_sources"] == request["model_sources"]
            and provenance["data_sha256"] == {
                role: {kind: pin["sha256"] for kind, pin in group.items()}
                for role, group in request["data_artifacts"].items()},
            "training provenance/data/code binding differs")
    cap = request["limits"]["gpu_memory_cap_mib"]
    c.exact(provenance["gpu_checks"], GPU_PHASES, "training provenance GPU observations")
    checks = {phase: validate_gpu_observation(provenance["gpu_checks"][phase], phase, cap) for phase in GPU_PHASES}
    validate_gpu_sequence(checks, value["child_started_at"], value["child_finished_at"])
    allocated, reserved = provenance["peak_allocated_bytes"], provenance["peak_reserved_bytes"]
    require(all(obs["decision"] == "PASS" for obs in checks.values())
            and details["gpu_checks_sha256"] == {phase: digest(canonical(obs)) for phase, obs in checks.items()}
            and type(provenance["gpu_memory_cap_mib"]) is int and provenance["gpu_memory_cap_mib"] == cap
            and type(allocated) is int and type(reserved) is int and 0 <= allocated <= reserved <= cap * (1 << 20)
            and provenance["shared_resource_timing"] is True, "training GPU evidence differs")
    if spec["stage"] == "codec-1":
        result = provenance["result"]
        history = result["history"]
        require(result["codec_id"] == "codec-1" and result["seed"] == 1 and result["epochs"] == 400
                and result["training_role"] == result["normalization_role"] == "D0"
                and result["selection_role"] == "V0" and len(history) == 400
                and [item["epoch"] for item in history] == list(range(1, 401))
                and all(type(item["V0_ADE"]) in (float, int) and math.isfinite(item["V0_ADE"])
                        for item in history), "codec-1 400-epoch provenance differs")
        best = min(history, key=lambda item: item["V0_ADE"])
        require(best["epoch"] == result["best_epoch"] and best["V0_ADE"] == result["best_V0_ADE"]
                and result["selection"] == "posterior_mean_reconstruction_record_weighted_ADE_meters",
                "codec-1 best epoch/criterion differs")


def validate_result(raw, plan, plan_sha, return_code):
    require(0 < len(raw) <= plan["limits"]["return_bytes"], "SSH return exceeds cap")
    value = json.loads(raw)
    c.exact(value, {"schema", "entry", "action", "plan_sha256", "remote_root", "server_started_at",
                    "server_finished_at", "child_started_at", "child_finished_at", "child_exit",
                    "status", "error", "details", "verified_files", "artifacts", "task_stderr"}, "remote envelope")
    require(canonical(value) == raw and value["schema"] == c.RESULT_SCHEMA
            and value["entry"] == plan["entry"] and value["plan_sha256"] == plan_sha
            and value["action"] == plan["action"] and value["remote_root"] == plan["remote_root"],
            "SSH envelope identity/format differs")
    validate_interval(value, plan)
    status, action, payload = value["status"], plan["action"], plan["payload"]
    task_stderr = value["task_stderr"]
    require(task_stderr is None or (action == "task" and status == "TASK_COMPLETE" and return_code == 0
                                    and type(value["child_exit"]) is int and value["child_exit"] == 0),
            "task stderr evidence requires a successful task")
    if status == FAILURE:
        require(return_code == 2 and isinstance(value["error"], str) and 0 < len(value["error"]) <= 4096,
                "remote failure envelope differs")
        if action == "task" and value["artifacts"]:
            require(value["verified_files"] == c.file_shas(payload["bundle"]["files"]),
                    "failed task bundle SHA differs")
            checks, artifacts = returned_gpu_checks(value, plan)
            require(value["details"] == {"gpu_checks_sha256": {phase: digest(canonical(obs))
                                                              for phase, obs in checks.items()}},
                    "failed task GPU evidence pins differ")
            return value, FAILURE, artifacts
        require(value["artifacts"] == {} and value["details"] is None, "unexpected failure evidence")
        return value, FAILURE, {}
    require(value["error"] is None, "unexpected remote error")
    if action == "upload":
        require(return_code == 0 and status == "UPLOAD_VERIFIED" and value["child_exit"] is None
                and value["details"] is None and not value["artifacts"]
                and value["verified_files"] == c.file_shas(payload["files"]), "remote upload SHA readback differs")
        return value, PASS, {}
    if action == "probe":
        probe = value["details"]
        require(not value["verified_files"] and not value["artifacts"]
                and probe["schema"] == "skillformer_a4_gpu_idle_probe_v1"
                and type(probe["memory_used_MiB"]) is int and probe["memory_used_MiB"] >= 0
                and type(probe["compute_process_count"]) is int and probe["compute_process_count"] >= 0
                and probe["cuda_context_created"] is False and probe["retry"] is False
                and instant(value["server_started_at"]) <= instant(probe["observed_at_utc"])
                <= instant(value["server_finished_at"]), "GPU status proof differs")
        idle = probe["compute_process_count"] == 0 and probe["memory_used_MiB"] < 1024
        require((status, return_code, value["child_exit"], probe["status"])
                == (("GPU_IDLE", 0, 0, "IDLE") if idle else (BUSY, 3, 3, "BUSY_DO_NOT_START")),
                "GPU status/exit pairing differs")
        return value, PASS if idle else BUSY, {}
    if action == "aggregate":
        require(return_code == 0 and status == "ROLE_FINALIZED" and value["child_exit"] == 0
                and value["child_started_at"] is not None and value["verified_files"] == payload["files"],
                "role finalization exit/file readback differs")
        artifacts = decode_artifacts(value["artifacts"], c.ROLE_OUTPUTS, plan["limits"]["return_bytes"])
        validate_role_aggregate(value, plan, artifacts)
        return value, PASS, artifacts
    require(value["verified_files"] == c.file_shas(payload["bundle"]["files"]), "task bundle SHA readback differs")
    if status == GPU_STATUS:
        checks, artifacts = returned_gpu_checks(value, plan)
        phase = list(checks)[-1] if checks else None
        require(return_code == value["child_exit"] == 3 and phase is not None
                and checks[phase]["decision"] in {"INSUFFICIENT", "UNKNOWN"}
                and value["details"] == {"status": GPU_STAGE_STATUS, "phase": phase, "retry": False,
                                        "observation": checks[phase]}
                and value["details"]["retry"] is False, "task GPU capacity rejection differs")
        return value, GPU_STATUS, artifacts
    require(return_code == 0 and status == "TASK_COMPLETE", "task exit/status differs")
    artifacts = decode_artifacts(value["artifacts"], c.TRAINING_FILES, plan["limits"]["output_bytes"])
    validate_training(value, plan, artifacts)
    if task_stderr is not None:
        stderr = decode_artifacts({TASK_STDERR: task_stderr}, {TASK_STDERR}, STDERR_CAP)[TASK_STDERR]
        require(allowed_task_stderr(stderr), "returned task stderr is outside the exact allowlist")
        artifacts[TASK_STDERR] = stderr
    return value, PASS, artifacts


def validate_role_aggregate(value, plan, artifacts):
    payload = plan["payload"]
    request = c.aggregate_config(plan)
    role_root = plan["remote_root"] + "/" + payload["role"]
    manifest_pins = c.file_shas(payload["expected_manifests"])
    for kind, pin in payload["expected_manifests"].items():
        require(artifacts[kind + "_manifest.json"] == c.read_pin(pin), "returned aggregate manifest bytes differ")
    receipt = json.loads(artifacts["finalization_receipt.json"])
    summary = json.loads(artifacts["summary.json"])
    summary_sha = digest(artifacts["summary.json"])
    require(canonical(receipt) == artifacts["finalization_receipt.json"]
            and canonical(summary) == artifacts["summary.json"]
            and receipt["schema"] == "skillformer_extraction_finalization_receipt_v2"
            and receipt["contract_id"] == c.CONTRACT and receipt["role"] == payload["role"]
            and receipt["aggregation_scope"] == c.AGGREGATE_SCOPE
            and receipt["loader_authorization_eligible"] is True and receipt["numeric_arrays_read"] is False
            and receipt["summary_written_last"] is True and receipt["link_mode"] == c.AGGREGATE_LINK_MODE
            and receipt["request_sha256"] == payload["finalizer_request"]["sha256"]
            and receipt["ledger_sha256"] == request["ledger_sha256"] and receipt["parents_csv"] == request["parents_csv"]
            and receipt["finalizer_sha256"] == c.FINALIZER_FILES["formal_extraction_finalizer_v2.py"]
            and receipt["output"] == role_root
            and receipt["summary_sha256"] == summary_sha
            and value["details"] == {"role": payload["role"], "output": role_root,
                                     "aggregation_scope": c.AGGREGATE_SCOPE, "summary_sha256": summary_sha},
            "role finalization receipt or stdout binding differs")
    require(summary["schema"] == "skillformer_formal_extract_summary_v5" and summary["role"] == payload["role"]
            and summary["records"] == payload["records"] and summary["parents"] == len(request["expected_parents"])
            and summary["input_sha256"] == request["aggregate_control_sha256"]
            and summary["A_future_read"] is False and summary["B_access"] is False,
            "role finalization summary differs")
    for kind, expected in manifest_pins.items():
        name = kind + "_manifest_sha256"
        require(receipt[name] == summary[name] == expected, "role receipt/summary manifest SHA differs")


def record_result(record, plan, plan_pin, summary):
    """Re-read the immutable evidence only after the operator closes the gate."""
    require(summary["schema"] == c.SUMMARY_SCHEMA and summary["entry"] == plan["entry"]
            and summary["plan_sha256"] == plan_pin["sha256"] and summary["runner_sha256"] == c.sha(__file__)
            and summary["status"] in {PASS, BUSY, GPU_STATUS, FAILURE}, "runner summary binding differs")
    stderr_sha = summary["task_stderr_sha256"]
    require(type(summary["stderr_allowlisted"]) is bool
            and summary["stderr_allowlisted"] == (stderr_sha is not None)
            and (stderr_sha is None or (summary["status"] == PASS and plan["action"] == "task"
                                        and c.valid_sha(stderr_sha))), "task stderr summary differs")
    if summary["status"] == FAILURE and (summary["ssh_exit"] != 2 or summary["server_started_at"] is None
                                         or (record / "stderr.bin").stat().st_size != 0):
        return {}
    require((record / "stderr.bin").stat().st_size == 0, "SSH stderr is nonempty")
    raw = read_file(record / "stdout.bin", plan["limits"]["return_bytes"])
    require(digest(raw) == summary["stdout_sha256"], "saved SSH envelope changed")
    envelope, status, artifacts = validate_result(raw, plan, plan_pin["sha256"], summary["ssh_exit"])
    require(status == summary["status"], "saved result status differs")
    require(all(read_file(record / "RETURNED" / name, len(data)) == data for name, data in artifacts.items()),
            "returned evidence bytes differ")
    task_stderr = artifacts.pop(TASK_STDERR, None)
    require(stderr_sha == (digest(task_stderr) if task_stderr is not None else None)
            and (task_stderr is not None or not (record / "RETURNED" / TASK_STDERR).exists()),
            "saved task stderr evidence differs")
    if plan["action"] == "task" and status in {GPU_STATUS, FAILURE} and artifacts:
        return {"gpu_observation_sha256": {name: digest(data) for name, data in artifacts.items()}}
    if plan["action"] == "upload" and status == PASS:
        return {"file_sha256": envelope["verified_files"]}
    if plan["action"] == "aggregate" and status == PASS:
        role = plan["payload"]["role"]
        return {"role_store": {"root": plan["remote_root"] + "/" + role,
                               "manifests": {kind: digest(artifacts[kind + "_manifest.json"])
                                             for kind in ("inputs", "targets")}}}
    if plan["action"] == "task" and status == PASS:
        spec, _, _ = c.task_config(plan)
        return {"stage": plan["payload"]["stage"], "bundle_root": spec["module_root"],
                "phase_plan_sha256": spec["plan"]["sha256"], "request_sha256": spec["controls"]["request"]["sha256"],
                "training_evidence_sha256": {name: digest(data) for name, data in artifacts.items()}}
    return {}


def run(policy_path, plan_pin, *, popen=None):
    policy_path = Path(policy_path).resolve()
    is_live = policy_path == c.LIVE_POLICY.resolve()
    require((is_live and popen is None) or (not is_live and popen is not None and popen is not ORIGINAL_POPEN),
            "policy copies may reach only an injected Popen boundary")
    plan = c.load_plan(plan_pin)
    policy, policy_sha = c.read_policy(policy_path)
    entry = policy.get(plan["entry"], {})
    require(entry.get("schema") == c.ENTRY_SCHEMA and entry.get("status") == "OPEN_ONCE"
            and entry.get("attempts_started") == 1 and entry.get("execution_forbidden") is False
            and entry.get("active_action") == plan["action"] and entry.get("plan") == plan_pin
            and entry.get("chain_sha256") == plan["chain_sha256"]
            and {key for key, value in entry.items() if key.endswith("_authorized") and value is True}
            == c.AUTH[plan["action"]], "A4 runner gate is not exactly open")
    c.read_pin(entry["request"])
    c.conflict(policy, plan)
    c.dependencies(policy, plan)
    approval = c.json_pin(entry["active_approval"])
    cutoff = c.validate_approval(approval, plan, plan_pin["sha256"], entry["request"]["sha256"], at_open=False)
    config = make_config(plan, plan_pin["sha256"], cutoff)
    script = make_payload(config)
    transport = c.load_exact(c.TOOLS / "first_d0_server_request_runner_v3.py", c.TRANSPORT_SHA, "_a4_ssh_transport")
    transport.validate_runtime()
    argv = [str(item) for item in transport.ssh_argv(command(plan))]
    record = c.record_path(plan, plan_pin, policy_path)
    record.parent.mkdir(parents=True, exist_ok=True)
    record.mkdir()  # The exclusive attempt marker also prevents concurrent launches.
    started = now().isoformat()
    new_file(record / "METHOD.json", canonical({
        "runner_argv": [sys.executable, "-I", "-B", str(Path(__file__).resolve()), "--policy", str(policy_path),
                        "--plan", plan_pin["path"], "--plan-sha256", plan_pin["sha256"]],
        "ssh_argv": argv, "shell": False, "ssh_launches_max": 1,
        "operator_escalation_requirement": "require_escalated only for this runner command",
        "execution_policy_sha256": policy_sha, "approval": entry["active_approval"],
        "payload_size": len(script), "payload_sha256": digest(script),
        "wall_seconds": c.action_seconds(plan), "timeouts": config["timeouts"],
        "return_bytes": plan["limits"]["return_bytes"],
        "server_cutoff": cutoff.isoformat(), "retry": False, "cleanup": False, "automatic_reconnect": False,
    }))
    status, error, server, code, stdout_sha = FAILURE, None, {}, None, None
    task_stderr_sha = None
    try:
        require(c.read_policy(policy_path)[1] == policy_sha, "policy changed before SSH")
        c.validate_approval(approval, plan, plan_pin["sha256"], entry["request"]["sha256"], at_open=False)
        code, errors = transport_once(argv, payload=script, timeout=c.action_seconds(plan), record=record,
                                      stdout_cap=plan["limits"]["return_bytes"], stderr_cap=STDERR_CAP,
                                      popen=ORIGINAL_POPEN if is_live else popen)
        clean = not errors and (record / "stderr.bin").stat().st_size == 0
        if clean or (not errors and (record / "stdout.bin").stat().st_size > 0):
            try:
                raw = read_file(record / "stdout.bin", plan["limits"]["return_bytes"])
                stdout_sha = digest(raw)
                server, status, artifacts = validate_result(raw, plan, plan_pin["sha256"], code)
            except (OSError, ValueError, KeyError, TypeError):
                if clean:
                    raise
        require(clean, "SSH stderr or bounded transport failure: " + "; ".join(errors))
        error = server["error"]
        if artifacts:
            (record / "RETURNED").mkdir()
        for name, data in artifacts.items():
            saved = record / "RETURNED" / name
            saved.parent.mkdir(exist_ok=True)
            new_file(saved, data)
            require(c.sha(saved, len(data)) == digest(data), "local evidence writeback differs")
        if TASK_STDERR in artifacts:
            task_stderr_sha = digest(artifacts[TASK_STDERR])
    except (OSError, ValueError, KeyError, TypeError, ImportError, subprocess.SubprocessError) as exc:
        error, status = str(exc), FAILURE
    new_file(record / "SUMMARY.json", canonical({
        "schema": c.SUMMARY_SCHEMA, "entry": plan["entry"], "plan_sha256": plan_pin["sha256"],
        "runner_sha256": c.sha(__file__), "status": status, "error": error,
        "local_started_at": started, "local_finished_at": now().isoformat(),
        "server_started_at": server.get("server_started_at"), "server_finished_at": server.get("server_finished_at"),
        "server_time_unavailable_reason": None if server else "no authenticated bounded envelope",
        "ssh_exit": code, "stdout_sha256": stdout_sha, "retry_performed": False,
        "stderr_allowlisted": task_stderr_sha is not None, "task_stderr_sha256": task_stderr_sha,
        "automatic_cleanup_performed": False, "hold_released_by_runner": False,
    }))
    return {PASS: 0, BUSY: 3, GPU_STATUS: 3, FAILURE: 2}[status]


def main(argv=None, *, popen=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--policy", required=True, type=Path)
    parser.add_argument("--plan", required=True, type=Path)
    parser.add_argument("--plan-sha256", required=True)
    args = parser.parse_args(argv)
    try:
        return run(args.policy, {"path": str(args.plan.resolve()), "sha256": args.plan_sha256}, popen=popen)
    except (OSError, ValueError, KeyError, TypeError, ImportError, subprocess.SubprocessError) as exc:
        print("REFUSED: " + str(exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
