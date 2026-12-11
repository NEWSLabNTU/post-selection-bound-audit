"""One detached launch, readback, or static upload under an exact local gate.
v24 (diagnostic reruns, design RERUN_CHAIN_DESIGN_V10_1.md): common v24, accept v15, remote v16 / supervisor v15
sources; immediately before SSH the run-wide reservation rules (launch, with the ledger view) or the readback
sequence (readback) are checked on the post-open state; the summary records the transport helper's raw error list
(`transport_errors`) so the gate can re-derive a predecessor's failure phase.

v23 (2026-11-08 diagnostic batch): common v23, accept v14, remote v15 / supervisor v14 / artifacts v6 sources;
the batch launch takes its GPU cap from the batch spec's run requests (one cap for all runs)."""
from __future__ import annotations

import argparse
import json
import shlex
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import a4_action_common_v24 as c
import a4_action_runner_v7 as sync
import a4_detached_accept_v15 as accept
from a4_action_wire_v3 import (
    REMOTE_PYTHON, SCRIPT_CAP, STDERR_CAP, WORK, canonical, digest, new_file, now, read_file, require,
    transport_once,
)

POPEN = subprocess.Popen
SOURCES = {
    "a4_action_wire_v3": HERE / "a4_action_wire_v3.py",  # 241 site WORK
    "a4_action_remote_v7": c.SHARED / "a4_action_remote_v7.py",
    "a4_detached_process_v3": c.DETACHED / "a4_detached_process_v3.py",
    "a4_detached_supervisor_scan_v1": c.DEPLOY / "a4_detached_supervisor_scan_v1.py",
    "stabilization_artifacts_v6": c.DIAG / "stabilization_artifacts_v6.py",
    "a4_detached_supervisor_v15": HERE / "a4_detached_supervisor_v15.py",
    "a4_detached_remote_v16": HERE / "a4_detached_remote_v16.py",
}


def target_identity(plan, target, plan_sha, marker):
    return {"entry": target["entry"], "plan_sha256": (
        plan["payload"]["target_plan_sha256"] if plan["action"] == "task-readback" else plan_sha),
        "remote_root": target["remote_root"], "marker": marker}


def config_for(plan, sha, cutoff, target_plan, marker, *, launch_sha=None):
    action = plan["action"]
    if action == "upload":
        return sync.make_config(plan, sha, cutoff)
    config = {"action": action, "entry": plan["entry"], "plan_sha256": sha,
              "target": target_identity(plan, target_plan, sha, marker),
              "transport_seconds": c.transport_seconds(plan), "return_bytes": plan["limits"]["return_bytes"],
              "cutoff": cutoff.isoformat()}
    task = target_plan["payload"]
    _, requests, _ = c.task_config(target_plan)
    caps = {request["limits"]["gpu_memory_cap_mib"] for request in requests.values()}
    require(len(caps) == 1, "batch runs must share one GPU cap")
    config.update(files=c.file_shas(task["files"]), gpu_memory_cap_mib=caps.pop())
    if action == "task-launch":
        bundle = task["bundle"]
        config.update(limits=target_plan["limits"], stage=task["stage"],
                      bundle_root=bundle["root"], bundle_files=c.file_shas(bundle["files"]),
                      package_b64=sync.package(task["files"]),
                      role_roots=[task["role_stores"][role]["root"] for role in ("D0", "V0")],
                      codec_roots=[] if task["codec_task"] is None else [
                          task["codec_task"][key] for key in ("root", "bundle_root")])
    else:
        config.update(task_return_bytes=target_plan["limits"]["return_bytes"],
                      output_bytes=target_plan["limits"]["output_bytes"], task_limits=target_plan["limits"],
                      bundle_files=c.file_shas(task["bundle"]["files"]), launch_sha256=launch_sha)
    return config


def upload_payload(config):
    """runner v7's make_payload with this profile's 241 wire (2026-11-12 fix; v7 reads its own 243 wire file)."""
    wire = (HERE / "a4_action_wire_v3.py").read_bytes()
    remote = (Path(sync.__file__).resolve().parent / "a4_action_remote_v7.py").read_bytes()
    payload = (
        "import json,sys,types\n"
        "wire=types.ModuleType('a4_action_wire_v3')\n"
        "sys.modules[wire.__name__]=wire\n"
        f"exec(compile({wire!r}, 'a4_action_wire_v3.py', 'exec'), wire.__dict__)\n"
        "remote=types.ModuleType('_a4_action_remote')\n"
        f"exec(compile({remote!r}, 'a4_action_remote_v7.py', 'exec'), remote.__dict__)\n"
        f"raise SystemExit(remote.run(json.loads({canonical(config)!r})))\n"
    ).encode("ascii")
    require(len(payload) <= sync.SCRIPT_CAP, "SSH payload exceeds byte cap")
    return payload


def payload_for(plan, config):
    if plan["action"] == "upload":
        return upload_payload(config)
    code = ["import json,sys,types\n"]
    for name, path in SOURCES.items():
        raw = c.read_pin({"path": str(path), "sha256": plan["chain_sha256"][path.name]})
        code.append(f"m=types.ModuleType({name!r});m.__file__={('/' + path.name)!r};sys.modules[{name!r}]=m\n"
                    f"exec(compile({raw!r},{path.name!r},'exec'),m.__dict__)\n")
    code.append(f"raise SystemExit(m.run(json.loads({canonical(config)!r})))\n")
    raw = "".join(code).encode("ascii")
    require(len(raw) <= SCRIPT_CAP, "detached SSH payload exceeds limit")
    return raw


def command(plan):
    if plan["action"] == "upload":
        return sync.command(plan)
    bootstrap = ("import os,sys,time;os.environ['SF_A4_MONOTONIC_ORIGIN']=repr(time.monotonic());"
                 "os.execv('/usr/bin/timeout',['/usr/bin/timeout',*sys.argv[1:]])")
    cuda = c.GPU0_UUID if plan["action"] == "task-launch" else ""  # 241 site: GPU0 by UUID
    return shlex.join(["/usr/bin/nice", "-n", "19", "/usr/bin/env", "-i",
                       "PATH=" + WORK + "/site_bin:/usr/bin:/bin", "LANG=C.UTF-8", "LC_ALL=C.UTF-8",
                       "HOME=" + WORK, "TMPDIR=" + WORK, "CUDA_VISIBLE_DEVICES=" + cuda,
                       "PYTHONDONTWRITEBYTECODE=1", REMOTE_PYTHON, "-I", "-B", "-c", bootstrap,
                       "-k", "5", str(c.transport_seconds(plan) + 5), REMOTE_PYTHON, "-I", "-B", "-"])


def validate(raw, plan, sha, target_plan, marker, ssh_exit, *, launch_sha=None):
    if plan["action"] == "upload":
        wire, result, artifacts = sync.validate_result(raw, plan, sha, ssh_exit)
        return result, {"outcome": result, "file_sha256": wire["verified_files"]}, artifacts, (
            wire["server_started_at"], wire["server_finished_at"])
    wire = json.loads(raw)
    outcome, artifacts = accept.verify_wire(raw, plan, sha, target_identity(plan, target_plan, sha, marker),
                                           target_plan, ssh_exit, launch_sha=launch_sha)
    status = outcome["outcome"] if plan["action"] == "task-launch" else "READBACK_PASS"
    return status, outcome, artifacts, (wire["started_at_utc"], wire["finished_at_utc"])


def stream_pins(record):
    """Size and SHA of both SSH streams as captured (code review round 1, item 4): an absent capture is recorded as
    not captured, never as empty, so a stream changed after registration can no longer pass."""
    pins = {}
    for name in ("stdout", "stderr"):
        path = record / (name + ".bin")
        if path.is_file():
            raw = path.read_bytes()
            pins[name] = {"captured": True, "bytes": len(raw), "sha256": digest(raw)}
        else:
            pins[name] = {"captured": False, "bytes": None, "sha256": None}
    return pins


def record_result(record, plan, plan_pin, summary, *, target_plan, marker, launch_sha=None):
    require(summary["schema"] == c.SUMMARY_SCHEMA and summary["entry"] == plan["entry"]
            and summary["plan_sha256"] == plan_pin["sha256"] and summary["runner_sha256"] == c.sha(__file__)
            and summary["marker"] == marker, "detached summary binding differs")
    if summary["stdout_sha256"] is None:
        require(summary["status"] == {"task-launch": "LAUNCH_UNKNOWN", "task-readback": "READBACK_FAILED",
                                     "upload": "FAILED_NO_RETRY"}[plan["action"]],
                "missing wire cannot establish success")
        return {}
    raw = read_file(record / "stdout.bin", plan["limits"]["return_bytes"])
    require(digest(raw) == summary["stdout_sha256"] and (record / "stderr.bin").stat().st_size == 0,
            "saved SSH streams differ")
    status, outcome, artifacts, _ = validate(raw, plan, plan_pin["sha256"], target_plan, marker, summary["ssh_exit"],
                                              launch_sha=launch_sha)
    require(status == summary["status"] and outcome == summary["verified"], "saved validation differs")
    require(all((record / "RETURNED" / name).read_bytes() == data for name, data in artifacts.items()),
            "saved detached evidence differs")
    if plan["action"] == "upload" and status == "PASS":
        return {"file_sha256": outcome["file_sha256"]}
    if plan["action"] == "task-readback":
        return {"readback_result": dict(outcome, evidence_sha256={name: digest(data) for name, data in artifacts.items()})}
    if plan["action"] == "task-launch":
        return {"launch_result": outcome}
    return {}


def run(policy_path, plan_pin, *, popen=None):
    policy_path = Path(policy_path).resolve()
    live = policy_path == c.LIVE_POLICY.resolve()
    require((live and popen is None) or (not live and popen is not None and popen is not POPEN),
            "policy copy requires injected SSH Popen")
    plan = c.load_plan(plan_pin)
    policy, policy_sha = c.read_policy(policy_path)
    entry = policy.get(plan["entry"], {})
    action = plan["action"]
    require(entry.get("schema") == c.ENTRY_SCHEMA and entry.get("status") == "OPEN_ONCE"
            and entry.get("attempts_started") == 1 and entry.get("execution_forbidden") is False
            and entry.get("active_action") == action and entry.get("plan") == plan_pin
            and entry.get("chain_sha256") == plan["chain_sha256"]
            and {key for key, flag in entry.items() if key.endswith("_authorized") and flag is True} == c.AUTH[action],
            "detached gate is not exactly open")
    c.read_pin(entry["request"])
    c.conflict(policy, plan)
    c.dependencies(policy, plan)
    target, marker = c.readback_target(policy, plan) if action == "task-readback" else (
        plan, entry.get("task_marker"))
    if action == "task-launch":
        require(isinstance(marker, str) and marker.startswith(plan["entry"] + ":1:")
                and entry.get("remote_occupancy") == "LAUNCH_UNKNOWN", "launch reservation is absent")
    record_root = c.record_path(plan, plan_pin, policy_path).parent.parent
    if action == "task-launch":
        c.check_reservation(policy, plan, "runner", record_root)
        manifest = c.json_pin(plan["payload"]["manifest"])
        require(c.ledger_view_sha(policy, without=plan["entry"]) == manifest["view_sha256"],
                "the ledger view changed since the manifest was pinned")
    elif action == "task-readback":
        c.check_readback_sequence(policy, plan, "runner", record_root)
    approval = c.json_pin(entry["active_approval"])
    cutoff = c.validate_approval(approval, plan, plan_pin["sha256"], entry["request"]["sha256"], at_open=False,
                                 policy=policy, record_root=record_root)
    launch_sha = policy[target["entry"]].get("launch_result", {}).get("launch_sha256") if action == "task-readback" else None
    script = payload_for(plan, config_for(plan, plan_pin["sha256"], cutoff, target, marker, launch_sha=launch_sha))
    transport = c.load_exact(c.TRANSPORT_DIR / "first_d0_server_request_runner_v3.py", c.TRANSPORT_SHA,
                             "_a4_ssh_transport")  # 241 site transport
    transport.validate_runtime()
    argv = [str(item) for item in transport.ssh_argv(command(plan))]
    record = c.record_path(plan, plan_pin, policy_path)
    record.parent.mkdir(parents=True, exist_ok=True)
    record.mkdir()
    started = now().isoformat()
    wall = c.action_seconds(plan) if action == "upload" else c.transport_seconds(plan) + 45
    new_file(record / "METHOD.json", canonical({
        "entry": plan["entry"], "plan_sha256": plan_pin["sha256"], "marker": marker,
        "policy_sha256": policy_sha, "approval": entry["active_approval"], "ssh_argv": argv,
        "ssh_launches_max": 1, "shell": False, "wall_seconds": wall,
        "payload_size": len(script), "payload_sha256": digest(script),
        "server_cutoff": cutoff.isoformat(), "retry": False, "cleanup": False, "reconnect": False,
    }))
    failure = {"task-launch": "LAUNCH_UNKNOWN", "task-readback": "READBACK_FAILED",
               "upload": "FAILED_NO_RETRY"}[action]
    status, code, sha, verified, timestamps, error = failure, None, None, {}, (None, None), None
    errors = None
    try:
        require(c.read_policy(policy_path)[1] == policy_sha, "policy changed before SSH")
        c.validate_approval(approval, plan, plan_pin["sha256"], entry["request"]["sha256"], at_open=False,
                            policy=c.read_policy(policy_path)[0], record_root=record_root)
        code, errors = transport_once(argv, payload=script, timeout=wall, record=record,
                                      stdout_cap=plan["limits"]["return_bytes"], stderr_cap=STDERR_CAP,
                                      popen=POPEN if live else popen)
        require(not errors and (record / "stderr.bin").stat().st_size == 0,
                "detached transport failed: " + "; ".join(errors))
        raw = read_file(record / "stdout.bin", plan["limits"]["return_bytes"])
        status, verified, artifacts, timestamps = validate(raw, plan, plan_pin["sha256"], target, marker, code,
                                                          launch_sha=launch_sha)
        for name, data in artifacts.items():
            destination = record / "RETURNED" / name
            destination.parent.mkdir(parents=True, exist_ok=True)
            new_file(destination, data)
            require(destination.read_bytes() == data, "evidence writeback differs")
        sha = digest(raw)
    except (OSError, ValueError, KeyError, TypeError, subprocess.SubprocessError) as exc:
        error, status, verified = str(exc), failure, {}
    new_file(record / "SUMMARY.json", canonical({
        "schema": c.SUMMARY_SCHEMA, "entry": plan["entry"], "plan_sha256": plan_pin["sha256"],
        "runner_sha256": c.sha(__file__), "marker": marker, "status": status, "ssh_exit": code,
        "error": error, "verified": verified, "stdout_sha256": sha, "local_started_at": started,
        "local_finished_at": now().isoformat(), "server_started_at": timestamps[0], "server_finished_at": timestamps[1],
        "transport_errors": errors, "streams": stream_pins(record),
        "hold_released": False,
    }))
    if status == "LAUNCH_TERMINAL" and verified.get("state") == "GPU_INSUFFICIENT":
        return 3
    return 0 if status in {"PASS", "LAUNCHED", "LAUNCH_TERMINAL", "READBACK_PASS"} else 2


def main(argv=None, *, popen=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--policy", type=Path, required=True)
    parser.add_argument("--plan", type=Path, required=True)
    parser.add_argument("--plan-sha256", required=True)
    args = parser.parse_args(argv)
    try:
        return run(args.policy, {"path": str(args.plan.resolve()), "sha256": args.plan_sha256}, popen=popen)
    except (OSError, ValueError, KeyError, TypeError, ImportError, subprocess.SubprocessError) as exc:
        print("REFUSED: " + str(exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
