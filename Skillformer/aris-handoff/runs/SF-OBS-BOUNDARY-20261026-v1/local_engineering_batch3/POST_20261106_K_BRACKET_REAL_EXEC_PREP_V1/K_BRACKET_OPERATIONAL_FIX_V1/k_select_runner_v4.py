"""Execute one gate-approved v4 bounded K bracket SSH and preserve evidence."""
import argparse
import base64
import gzip
import json
import math
import subprocess
import sys
import threading
from datetime import timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import k_select_common_v4 as c

RESULT_STATUSES = {
    "K_BRACKET_SENSITIVITY_GO_REQUIRES_USER",
    "K_BRACKET_SENSITIVITY_STOP_REQUIRES_USER",
}


def validate_result(raw, plan):
    c.require(len(raw) <= c.WIRE_CAP, "wire transfer exceeds cap")
    value = json.loads(raw)
    c.require(raw == c.canon(value)
              and value["schema"] == "skillformer_k_bracket_remote_result_v1"
              and value["action"] == plan["action"],
              "remote envelope identity/format differs")
    c.require(c.instant(value["server_finished_at"])
              >= c.instant(value["server_started_at"]),
              "server time interval differs")
    c.require(value["verified_uploads"] == {
        name: item["sha256"] for name, item in plan["uploads"].items()
    }, "remote file-by-file SHA proof differs")
    samples = value["gate_samples"]
    c.require(2 <= len(samples) <= 61, "gate samples absent or excessive")
    remote = c.load_exact(
        c.HERE / "k_select_remote_v4.py",
        plan["chain_sha256"]["k_select_remote_v4.py"],
        "kbs_remote_validator")
    for row in samples:
        pressure = {key: row[key] for key in (
            "load1", "mem_available_kib", "io_some_avg60", "io_full_avg60")}
        hard, conservative = remote.gate_flags(pressure)
        c.require(row["hard_pass"] == hard
                  and row["conservative_pass"] == conservative,
                  "gate sample flags differ")
    c.require(all(row["hard_pass"] and row["conservative_pass"]
                  for row in samples[-2:]), "final gate samples did not release")
    times = [c.instant(row["at_utc"]) for row in samples]
    c.require(all((right - left).total_seconds() >= 30
                  for left, right in zip(times, times[1:]))
              and (times[-1] - times[0]).total_seconds() < 1800,
              "gate wait timing differs")
    if plan["action"] == "upload":
        c.require(value["status"] == "UPLOAD_VERIFIED"
                  and value["reader_exit"] is None, "upload outcome differs")
        return "PASS", None
    c.require(type(value["report_size"]) is int
              and 0 < value["report_size"] <= c.REPORT_CAP,
              "report return size exceeds cap")
    c.require(isinstance(value["report_b64"], str)
              and len(value["report_b64"])
              <= 4 * ((c.REPORT_CAP + 2) // 3),
              "base64 return size exceeds cap")
    report = base64.b64decode(value["report_b64"], validate=True)
    c.require(len(report) == value["report_size"]
              and c.digest(report) == value["report_sha256"],
              "returned report SHA/size differs")
    result = json.loads(report)
    c.require(result["schema"] == "skillformer_k_select_worker_report_v2"
              and result["status"] in RESULT_STATUSES
              and result["actual_K_frozen"] is False
              and result["registered_K_rule_unchanged"] is True
              and result["spec_sha256"] == plan["reader_spec"]["sha256"]
              and result["B_access"] is False
              and result["A_future_read"] is False
              and value["reader_exit"] == 0,
              "K bracket worker result differs")
    selection = result["selection"]
    sensitivity = selection["result"]["bounded_bracket_sensitivity"]
    registered = result["registered_selection_status"]
    completion_exit = result["completion"]["exit_code"]
    if result["status"] == "K_BRACKET_SENSITIVITY_GO_REQUIRES_USER":
        c.require(registered == "SELECTED_PENDING_USER_FREEZE"
                  and completion_exit == 0,
                  "GO requires a completed registered selection")
    else:
        c.require(
            (registered == "SELECTED_PENDING_USER_FREEZE"
             and completion_exit == 0)
            or (registered == "BLOCKED_MINIMUM_CANDIDATE_INVALID"
                and completion_exit == 2),
            "STOP registered-selection/completion pairing differs")
    c.require(result["completion"]["actual_K_frozen"] is False
              and selection["actual_K_frozen"] is False
              and selection["result"]["actual_K_frozen"] is False
              and sensitivity["actual_K_frozen"] is False
              and sensitivity["status"] == result["status"]
              and sensitivity["registered_K_rule_unchanged"] is True
              and sensitivity["GO_requires_explicit_user_K_freeze"] is True
              and result["completion"]["selection_sha256"]
              == c.digest(c.canon(selection)),
              "selection/completion/sensitivity return differs")
    c.require(c.digest(c.canon(result["A_proxy_decisions"]))
              == selection["A_filter_provenance"]["proxy_decisions_sha256"],
              "returned per-row proxy decisions SHA differs")
    c.require(sensitivity["missing_ego_pose"]["count"] == 0
              and sensitivity["missing_ego_pose"]["clear"] is True,
              "missing-pose sensitivity prerequisite differs")
    return result["status"], report


def transport_once(argv, payload, timeout, record):
    c.require(len(payload) <= c.SCRIPT_CAP, "script exceeds transport cap")
    process = subprocess.Popen(
        argv, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
        stderr=subprocess.PIPE, shell=False)
    errors = []

    def consume(source, name, cap):
        total = 0
        with open(record / name, "xb") as out:
            while True:
                block = source.read(65536)
                if not block:
                    break
                total += len(block)
                if total > cap:
                    errors.append(name + " exceeds cap")
                    process.kill()
                    break
                out.write(block)

    def send():
        try:
            process.stdin.write(payload)
            process.stdin.close()
        except (OSError, ValueError) as exc:
            errors.append("stdin: " + str(exc))

    threads = [
        threading.Thread(target=consume,
                         args=(process.stdout, "stdout.bin", c.WIRE_CAP)),
        threading.Thread(target=consume,
                         args=(process.stderr, "stderr.bin", c.STDERR_CAP)),
        threading.Thread(target=send),
    ]
    for thread in threads:
        thread.start()
    try:
        return_code = process.wait(timeout=timeout)
    except subprocess.TimeoutExpired:
        errors.append("SSH timeout; remote bounded command may preserve partial files")
        process.kill()
        return_code = process.wait(timeout=10)
    for thread in threads:
        thread.join(timeout=10)
    c.require(not any(thread.is_alive() for thread in threads),
              "transport stream did not finish")
    return return_code, errors


def run(policy_path, plan_pin):
    plan, _ = c.load_plan(plan_pin)
    c.require(not plan["entry"].startswith("k_bracket_test_")
              or Path(policy_path).resolve()
              != (c.TOOLS.parent / "config" / "execution_policy.json").resolve(),
              "synthetic entry forbids real policy")
    entry = json.loads(Path(policy_path).read_bytes()).get(plan["entry"], {})
    expected_auth = (c.AUTH if plan["action"] == "read"
                     else c.AUTH - {"real_data_read_authorized",
                                    "numeric_array_read_authorized",
                                    "gpu_execution_authorized"})
    c.require(entry.get("status") == "OPEN_ONCE"
              and entry.get("attempts_started") == 1
              and entry.get("execution_forbidden") is False
              and {key for key, value in entry.items()
                   if key.endswith("_authorized") and value is True}
              == expected_auth
              and entry.get("active_action") == plan["action"]
              and entry.get("plan") == plan_pin,
              "runner gate is not exactly open")
    c.require(entry["gate_sha256"] == c.sha(c.HERE / "k_select_gate_v4.py")
              and entry["chain_sha256"] == plan["chain_sha256"],
              "approved chain differs")
    c.read_pin(entry["request"])
    approval = entry["active_approval"]
    c.validate_approval(approval, plan_pin["sha256"],
                        entry["request"]["sha256"])
    budget = plan["reader_seconds"] if plan["action"] == "read" else 60
    seconds = 1800 + budget + 60
    c.require((c.instant(approval["expires_at"]) - c.instant(c.utc())).total_seconds()
              > seconds + 300
              and approval[
                  "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed"]
              * 60 >= seconds + 300,
              "authorization/quiet window insufficient for bounded action")
    clock = json.loads(c.read_pin(approval["clock_measurement"]))
    server_cutoff = c.instant(approval["server_expires_at"]) - timedelta(
        seconds=math.ceil(clock["round_trip_seconds"]) + 30 + 300)
    config = {
        "action": plan["action"],
        "remote_root": plan["remote_root"],
        "reader_seconds": budget,
        "report_cap_bytes": c.REPORT_CAP,
        "server_expires_at": server_cutoff.isoformat(),
        "files": {name: {"sha256": item["sha256"]}
                  for name, item in plan["uploads"].items()},
    }
    if plan["action"] == "upload":
        package = c.canon({
            name: base64.b64encode(c.read_pin(item, 4 << 20)).decode("ascii")
            for name, item in plan["uploads"].items()
        })
        c.require(len(package) <= c.PACKAGE_CAP,
                  "unpacked package exceeds cap")
        config["package_b64"] = base64.b64encode(
            gzip.compress(package, mtime=0)).decode("ascii")
    payload = (("CONFIG=" + repr(config) + "\n").encode("ascii")
               + (c.HERE / "k_select_remote_v4.py").read_bytes())
    transport = c.load_exact(
        c.TOOLS / "first_d0_server_request_runner_v3.py",
        "2b38c1edd6a266435cbd6ffeab93ab65f34ee325cd6a069b894e910826250b87",
        "kbs_transport")
    transport.validate_runtime()
    command = (
        "/usr/bin/nice -n 19 /usr/bin/timeout -k 5 " + str(seconds)
        + " /usr/bin/env -i PATH=/usr/bin:/bin LANG=C.UTF-8 LC_ALL=C.UTF-8 "
        + "CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1 HOME="
        + plan["remote_root"] + " TMPDIR=" + plan["remote_root"] + " "
        + c.REMOTE_PYTHON + " -E -s -B -")
    argv = [str(item) for item in transport.ssh_argv(command)]
    record = c.record_path(plan)
    record.parent.mkdir(parents=True, exist_ok=True)
    record.mkdir()
    status, error, server = "FAILED_NO_RETRY", None, {}
    started = c.utc()
    c.new_json(record / "METHOD.json", {
        "runner_argv": [sys.executable, "-I", "-B", str(Path(__file__).resolve()),
                        "--policy", str(policy_path), "--plan", plan_pin["path"],
                        "--plan-sha256", plan_pin["sha256"]],
        "ssh_argv": argv,
        "shell": False,
        "ssh_launches_max": 1,
        "retry": False,
        "cleanup": False,
        "operator_escalation_requirement":
            "require_escalated only for this runner command",
        "payload_size": len(payload),
        "payload_sha256": c.digest(payload),
    })
    try:
        current = json.loads(Path(policy_path).read_bytes()).get(plan["entry"])
        c.require(current == entry, "policy changed before SSH")
        c.validate_approval(approval, plan_pin["sha256"],
                            entry["request"]["sha256"])
        return_code, errors = transport_once(argv, payload, seconds + 30, record)
        c.require(return_code == 0 and not errors
                  and (record / "stderr.bin").stat().st_size == 0,
                  "SSH transport failure: " + str(errors)
                  + "; rc=" + str(return_code))
        raw = (record / "stdout.bin").read_bytes()
        server = json.loads(raw)
        status, report = validate_result(raw, plan)
        if report is not None:
            with open(record / "report.json", "xb") as stream:
                stream.write(report)
            c.require(c.sha(record / "report.json") == server["report_sha256"],
                      "local report writeback SHA differs")
    except (OSError, ValueError, KeyError, TypeError, ImportError,
            subprocess.SubprocessError) as exc:
        error = str(exc)
        status = "FAILED_NO_RETRY"
    c.new_json(record / "SUMMARY.json", {
        "schema": "skillformer_k_bracket_runner_summary_v1",
        "entry": plan["entry"],
        "plan_sha256": plan_pin["sha256"],
        "runner_sha256": c.sha(__file__),
        "status": status,
        "error": error,
        "local_started_at": started,
        "local_finished_at": c.utc(),
        "server_started_at": server.get("server_started_at"),
        "server_finished_at": server.get("server_finished_at"),
        "server_time_unavailable_reason":
            None if server else "SSH failed/timeout or invalid envelope",
        "stdout_sha256": (c.sha(record / "stdout.bin")
                          if (record / "stdout.bin").exists() else None),
        "retry_performed": False,
        "automatic_cleanup_performed": False,
    })
    return 0 if status in {"PASS", *RESULT_STATUSES} else 2


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--policy", type=Path, required=True)
    parser.add_argument("--plan", type=Path, required=True)
    parser.add_argument("--plan-sha256", required=True)
    args = parser.parse_args(argv)
    try:
        return run(args.policy, {
            "path": str(args.plan.resolve()),
            "sha256": args.plan_sha256,
        })
    except (ValueError, OSError, KeyError, TypeError) as exc:
        print("REFUSED: " + str(exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
