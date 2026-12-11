"""a4_action_runner_v26j (chain s2ej: amendment v6.4 cap; package 2j, 2026-11-19; PACKAGE2J_V64_CAP_DESIGN_V3.md section 3, design PASS CODEX_REVIEW_ATTEMPT64).
Derived from the frozen a4_action_runner_v26i (e14bdb21...) by P2J_BUILD_PARTS/derive_chain_s2ej.py.
Changes: chain s2ej names in the code body (common/gate/runner v26j, accept v17j, accept_evidence v2j, bindings v2j, executor v16j, finisher v1j, prepare_step2_v2d); supervisor v17i and remote v18i are byte copies under their own names; provenance comments unchanged; nothing else.
Predecessor text follows.

a4_action_runner_v26i (chain s2ei: watchdog receipt budget; package 2i, 2026-11-17; PACKAGE2I_RECEIPT_BUDGET_DESIGN_V2.md section 2, design PASS CODEX_REVIEW_ATTEMPT57).
Derived from the frozen a4_action_runner_v26f (3a9731a1...) by P2I_BUILD_PARTS/derive_chain_s2ei.py.
Changes: chain s2ei names in the code body (common/gate/runner v26i, accept v17i, accept_evidence v2i, bindings v2i, remote v18i, supervisor v17i, executor v16i, finisher v1i); provenance comments unchanged; nothing else.
Predecessor text follows.

a4_action_runner_v26f (chain s2ef: batch-E launch fix; package 2f, 2026-11-16; PACKAGE2F_LAUNCH_FIX_DESIGN_V3.md section 2, design PASS CODEX_REVIEW_ATTEMPT42).
Derived from the frozen a4_action_runner_v26c (616a709e..., chain s2ec, frozen) by P2F_BUILD_PARTS/derive_chain_s2ef.py.
Changes: chain s2ef names in the code body (common/gate/runner v26f, accept v17f, accept_evidence_v2f, executor v16f, bindings_s2_v2f, remote v18f); supervisor v17 unchanged (byte-identical copy beside this file); nothing else.
Predecessor text follows.

a4_action_runner_v26c (chain s2ec: batch E under amendment v6.3; package 2e, 2026-11-16; PACKAGE2E_RUNCAP_DESIGN_V2.md section 3.2, design PASS CODEX_REVIEW_ATTEMPT40).
Derived from the frozen a4_action_runner_v26 (8a0a96ef..., chain s2e, frozen) by P2E_BUILD_PARTS/derive_chain_s2ec.py.
Changes: chain s2ec names in the code body (common/gate/runner v26c, accept v17c, accept_evidence_v2c, executor v16c, bindings_s2_v2c, prepare_step2_v2c); supervisor v17 and remote v18 unchanged (byte-identical copies beside this file); nothing else.
Predecessor text follows.

a4_action_runner_v26 (chain s2e, batch E; package 2b, 2026-11-14; PACKAGE2B_DESIGN_ADDENDUM_V3.md section 7, design PASS CODEX_REVIEW_ATTEMPT20).
Derived from the frozen a4_action_runner_v25 (4f8db69c..., chain s2, still serving the pre-U calibration batch) by
P2B_BUILD_PARTS/derive_chain_s2e.py. Changes: common v26, accept v17, accept_evidence_v2, the payload sources supervisor v17 and remote v18; launch registration uses common v26 batch_row; nothing else.
Predecessor text follows.

One detached launch, stage-1 readback, evidence readback, or static upload under an exact local gate (runner v25,
chain s2; package 2a). Derived from the reviewed 241 runner v24; design PACKAGE2_DESIGN_ADDENDUM_V2 sections 3.3,
3.4, 3.7 (design PASS CODEX_REVIEW_ATTEMPT14). Differences from v24:
- common v25, accept v16 (stage 1), accept_evidence_v1 (C7); remote v17 / supervisor v16 / artifacts v8 sources;
- the upload payload carries the 241 wire (as v24); task-evidence-readback runs remote v17's read-only C7 mode;
- immediately before SSH: a launch re-checks the ledger admission (every run launchable, attempt id = next) and then
  registers the launch in the attempt ledger for every run (register_launch, the single history producer) right
  before its single SSH call; the summary records `ledger_launch_registered` and `transport_started` so that a launch
  refused before its SSH call can be withdrawn and one whose call was made stays pending (design 3.7);
- readbacks and evidence readbacks re-check their sequence (common v25) on the post-open state;
- record_result also returns the failure phase of a failed readback (transport_connect / transport_timeout / other,
  common v25 failure_phase on the pinned streams) for the gate's transport events.
"""
from __future__ import annotations

import argparse
import json
import shlex
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import a4_action_common_v26j as c  # noqa: E402
import a4_action_runner_v7 as sync  # noqa: E402
import a4_detached_accept_v17j as accept  # noqa: E402
import accept_evidence_v2j as evidence_accept  # noqa: E402
from a4_action_wire_v3 import (  # noqa: E402
    REMOTE_PYTHON, SCRIPT_CAP, STDERR_CAP, WORK, canonical, digest, new_file, now, read_file, require,
    transport_once,
)

POPEN = subprocess.Popen
SOURCES = {
    "a4_action_wire_v3": c.SITE241 / "a4_action_wire_v3.py",  # 241 site WORK
    "a4_action_remote_v7": c.SHARED / "a4_action_remote_v7.py",
    "a4_detached_process_v3": c.DETACHED / "a4_detached_process_v3.py",
    "a4_detached_supervisor_scan_v1": c.DEPLOY / "a4_detached_supervisor_scan_v1.py",
    "formal_data_boundary_v3": c.closure_path("formal_data_boundary_v3.py"),  # B1: artifacts v8's closure,
    "failure_kind_v1": c.closure_path("failure_kind_v1.py"),  # in dependency order
    "stabilization_artifacts_v8": c.P1 / "stabilization_artifacts_v8.py",
    "a4_detached_supervisor_v17i": HERE / "a4_detached_supervisor_v17i.py",
    "a4_detached_remote_v18i": HERE / "a4_detached_remote_v18i.py",
}
FAILURE = {"task-launch": "LAUNCH_UNKNOWN", "task-readback": "READBACK_FAILED",
           "task-evidence-readback": "READBACK_FAILED", "upload": "FAILED_NO_RETRY"}
READBACKS = ("task-readback", "task-evidence-readback")


def check_payload_closure():
    """Code review round 1 B1: every project module a payload module imports (at any depth of its code) must be
    injected before it; anything else it imports must be the standard library. Fails closed."""
    import ast
    project = {p.stem for folder in (c.HERE, c.STEP2, c.P1, c.SITE241, c.SHARED, c.DETACHED, c.DEPLOY, *c.CLOSURE_FOLDERS)
               for p in Path(folder).glob("*.py")}
    seen = set()
    for name, path in SOURCES.items():
        tree = ast.parse(Path(path).read_bytes().decode("utf-8"))
        for node in ast.walk(tree):
            names = [a.name for a in node.names] if isinstance(node, ast.Import) else (
                [node.module] if isinstance(node, ast.ImportFrom) and node.module and not node.level else [])
            for imported in names:
                top = imported.split(".")[0]
                require(top not in project or top in seen,
                        "payload module %s imports %s, which is not injected before it" % (name, top))
        seen.add(name)
    return list(SOURCES)


def target_identity(plan, target, plan_sha, marker):
    return {"entry": target["entry"], "plan_sha256": (
        plan["payload"]["target_plan_sha256"] if plan["action"] in READBACKS else plan_sha),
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
                      codec_roots=[task["codec_task"][key] for key in ("root", "bundle_root")])
    elif action == "task-readback":
        config.update(task_return_bytes=target_plan["limits"]["return_bytes"],
                      output_bytes=target_plan["limits"]["output_bytes"], task_limits=target_plan["limits"],
                      bundle_files=c.file_shas(task["bundle"]["files"]), launch_sha256=launch_sha)
    else:
        payload = plan["payload"]
        config.update(task_return_bytes=target_plan["limits"]["return_bytes"],
                      terminal_sha256=payload["terminal_sha256"], launch_sha256=payload["launch_sha256"],
                      evidence_files=c.evidence_names(payload["evidence_files"]))
    return config


def upload_payload(config):
    """runner v7's make_payload with the 241 wire (as runner v24)."""
    wire = (c.SITE241 / "a4_action_wire_v3.py").read_bytes()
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
    check_payload_closure()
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
    identity = target_identity(plan, target_plan, sha, marker)
    if plan["action"] == "task-evidence-readback":
        outcome, artifacts = evidence_accept.verify_wire(raw, plan, sha, identity, target_plan, ssh_exit)
        return "READBACK_PASS", outcome, artifacts, (wire["started_at_utc"], wire["finished_at_utc"])
    outcome, artifacts = accept.verify_wire(raw, plan, sha, identity, target_plan, ssh_exit, launch_sha=launch_sha)
    status = outcome["outcome"] if plan["action"] == "task-launch" else "READBACK_PASS"
    return status, outcome, artifacts, (wire["started_at_utc"], wire["finished_at_utc"])


def stream_pins(record):
    pins = {}
    for name in ("stdout", "stderr"):
        path = record / (name + ".bin")
        if path.is_file():
            raw = path.read_bytes()
            pins[name] = {"captured": True, "bytes": len(raw), "sha256": digest(raw)}
        else:
            pins[name] = {"captured": False, "bytes": None, "sha256": None}
    return pins


def summary_failure_phase(record, summary):
    """The failure phase re-derived from the pinned streams (an absent capture proves nothing: 'other')."""
    data = {}
    for name, item in summary["streams"].items():
        path = record / (name + ".bin")
        if item.get("captured") is not True:
            return "other"
        body = path.read_bytes()
        require(len(body) == item["bytes"] and digest(body) == item["sha256"], "saved %s differs from its pin" % name)
        data[name] = body
    return c.failure_phase(summary["ssh_exit"], len(data["stdout"]), data["stderr"], summary["transport_errors"])


def record_result(record, plan, plan_pin, summary, *, target_plan, marker, launch_sha=None):
    require(summary["schema"] == c.SUMMARY_SCHEMA and summary["entry"] == plan["entry"]
            and summary["plan_sha256"] == plan_pin["sha256"] and summary["runner_sha256"] == c.sha(__file__)
            and summary["marker"] == marker, "detached summary binding differs")
    if summary["stdout_sha256"] is None:
        require(summary["status"] == FAILURE[plan["action"]], "missing wire cannot establish success")
        return {"failure_phase": summary_failure_phase(record, summary)} if plan["action"] in READBACKS else {}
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
    if plan["action"] == "task-evidence-readback":
        return {"evidence_result": dict(outcome, evidence_sha256={name: digest(data) for name, data in artifacts.items()})}
    if plan["action"] == "task-launch":
        return {"launch_result": outcome}
    return {}


def target_and_marker(policy, plan):
    """(target launch plan, marker) of an action, the one choice used by run() and by the gate's result recording:
    a stage-1 or evidence readback binds the batch's locked launch marker (code review round 1 B2), a launch its own
    reserved marker, an upload none."""
    action = plan["action"]
    if action == "task-readback":
        return c.readback_target(policy, plan)
    if action == "task-evidence-readback":
        target = c.evidence_target(policy, plan)
        return target, c.task_marker(policy, target)
    return plan, (policy.get(plan["entry"]) or {}).get("task_marker")


def register_launches(plan, led, method_sha256):
    """register_launch for every run of the batch, with the frozen snapshot's tier-B rulings (code review round 1 B4).
    Called by run() right before its single SSH call; returns the number of runs registered."""
    spec, requests, _ = c.task_config(plan)
    files = plan["payload"]["files"]
    rulings = c.plan_rulings(plan)
    count = 0
    for run_row in spec["runs"]:
        rid = run_row["run_id"]
        led.register_launch(c.batch_row(rid, requests), requests[rid]["attempt_id"], files["request_%s.json" % rid]["sha256"],
                            plan["entry"], method_sha256, rulings.get(rid))
        count += 1
    return count


def ledger_roots(policy_path, ledger_root, entries_root):
    if policy_path == c.LIVE_POLICY.resolve():
        require(ledger_root is None and entries_root is None, "the live policy uses the project ledger")
        return c.LEDGER_ROOT, c.ENTRIES_ROOT
    require(ledger_root is not None and entries_root is not None, "a policy copy needs its own ledger")
    return Path(ledger_root).resolve(), Path(entries_root).resolve()


def run(policy_path, plan_pin, *, popen=None, ledger_root=None, entries_root=None):
    policy_path = Path(policy_path).resolve()
    live = policy_path == c.LIVE_POLICY.resolve()
    require((live and popen is None) or (not live and popen is not None and popen is not POPEN),
            "policy copy requires injected SSH Popen")
    ledger_root, entries_root = ledger_roots(policy_path, ledger_root, entries_root)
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
    target, marker = target_and_marker(policy, plan)
    if action == "task-launch":
        require(isinstance(marker, str) and marker.startswith(plan["entry"] + ":1:")
                and entry.get("remote_occupancy") == "LAUNCH_UNKNOWN", "launch reservation is absent")
    record_root = c.record_path(plan, plan_pin, policy_path).parent.parent
    led = None
    if action == "task-launch":
        led = c.check_ledger_admission(plan, ledger_root=ledger_root)
    elif action in READBACKS:
        c.check_readback_sequence(policy, plan, "runner", record_root)
        if action == "task-evidence-readback":
            c.check_evidence_admission(plan, ledger_root, entries_root)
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
    method_raw = canonical({
        "entry": plan["entry"], "plan_sha256": plan_pin["sha256"], "marker": marker,
        "policy_sha256": policy_sha, "approval": entry["active_approval"], "ssh_argv": argv,
        "ssh_launches_max": 1, "shell": False, "wall_seconds": wall,
        "payload_size": len(script), "payload_sha256": digest(script),
        "server_cutoff": cutoff.isoformat(), "retry": False, "cleanup": False, "reconnect": False,
        "ledger_root": str(ledger_root)})
    new_file(record / "METHOD.json", method_raw)
    status, code, sha, verified, timestamps, error = FAILURE[action], None, None, {}, (None, None), None
    errors, registered, started_transport = None, False, False
    try:
        require(c.read_policy(policy_path)[1] == policy_sha, "policy changed before SSH")
        c.validate_approval(approval, plan, plan_pin["sha256"], entry["request"]["sha256"], at_open=False,
                            policy=c.read_policy(policy_path)[0], record_root=record_root)
        if action == "task-launch":  # design 3.7: register right before the single SSH call
            registered = True  # attempted: a partial registration is withdrawn row by row if no SSH call follows
            register_launches(plan, led, digest(method_raw))
        started_transport = True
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
        error, status, verified = str(exc), FAILURE[action], {}
    new_file(record / "SUMMARY.json", canonical({
        "schema": c.SUMMARY_SCHEMA, "entry": plan["entry"], "plan_sha256": plan_pin["sha256"],
        "runner_sha256": c.sha(__file__), "marker": marker, "status": status, "ssh_exit": code,
        "error": error, "verified": verified, "stdout_sha256": sha, "local_started_at": started,
        "local_finished_at": now().isoformat(), "server_started_at": timestamps[0], "server_finished_at": timestamps[1],
        "transport_errors": errors, "streams": stream_pins(record), "hold_released": False,
        "ledger_launch_registered": registered, "transport_started": started_transport,
    }))
    if status == "LAUNCH_TERMINAL" and verified.get("state") == "GPU_INSUFFICIENT":
        return 3
    return 0 if status in {"PASS", "LAUNCHED", "LAUNCH_TERMINAL", "READBACK_PASS"} else 2


def main(argv=None, *, popen=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--policy", type=Path, required=True)
    parser.add_argument("--plan", type=Path, required=True)
    parser.add_argument("--plan-sha256", required=True)
    parser.add_argument("--ledger-root", type=Path)
    parser.add_argument("--entries-root", type=Path)
    args = parser.parse_args(argv)
    try:
        return run(args.policy, {"path": str(args.plan.resolve()), "sha256": args.plan_sha256}, popen=popen,
                   ledger_root=args.ledger_root, entries_root=args.entries_root)
    except (OSError, ValueError, KeyError, TypeError, ImportError, subprocess.SubprocessError) as exc:
        print("REFUSED: " + str(exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
