"""Inspect bounded runner evidence only after the action gate is closed."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent))
import a4_action_common_v10 as c
import a4_action_runner_v10 as runner
from a4_detached_remote_v3 import OLD_FAILURE
from prepare_a4_detached_r1_drafts_v1 import save


def accept(stage, cli_exit):
    directory = ROOT / stage
    binding = json.loads((directory / "EXECUTION_BINDINGS_V1.json").read_bytes())
    pin = binding["final"]
    plan = c.load_plan(pin)
    policy, _ = c.read_policy(c.LIVE_POLICY)
    row = policy[plan["entry"]]
    c.require(row["status"] in {"CLOSED_PENDING_RESULT", "NOT_RUN_NO_RETRY"}
              and row["execution_forbidden"], "acceptance requires a closed and locked gate")
    record = c.record_path(plan, pin, c.LIVE_POLICY.resolve())
    summary_file = record / "SUMMARY.json"
    if not summary_file.is_file():
        evidence = {"status": row["status"], "runner_exit": cli_exit, "verified": False}
        save(directory / "ACCEPTANCE_V1.json", evidence)
        return evidence
    summary = json.loads(summary_file.read_bytes())
    target, marker = c.readback_target(policy, plan) if stage == "READBACK" else (plan, row.get("task_marker"))
    result = runner.record_result(record, plan, pin, summary, target_plan=target, marker=marker)
    method_file = record / "METHOD.json"
    method = json.loads(method_file.read_bytes())
    wire_file = record / "stdout.bin"
    wire = json.loads(wire_file.read_bytes()) if summary["stdout_sha256"] else {}
    summary_fields = ("status", "ssh_exit", "error", "local_started_at", "local_finished_at",
                      "server_started_at", "server_finished_at", "stdout_sha256")
    evidence = {"entry": plan["entry"], **{name: summary[name] for name in summary_fields},
                "runner_exit": cli_exit, "summary_sha256": c.sha(summary_file),
                "method_sha256": c.sha(method_file), "plan_sha256": pin["sha256"],
                "payload_bytes": method["payload_size"], "payload_sha256": method["payload_sha256"],
                "return_bytes": wire_file.stat().st_size if wire_file.is_file() else None}
    if stage == "READBACK":
        proof = result.get("readback_result", {})
        outcome = proof.get("outcome")
        census = wire.get("census")
        counts = (None if census is None else {"matches": len(census["matches"]),
                  "unreadable": census["unreadable"], "unknown": census["unknown"],
                  "excluded": len(census["excluded"])})
        stderr = record / "RETURNED" / "stderr.bin"
        lines = stderr.read_bytes().rstrip(b"\r\n").splitlines() if stderr.is_file() else []
        last_line = bool(lines and OLD_FAILURE.fullmatch(lines[-1]))
        eligible = (outcome == "FAILED_CONFIRMED_BY_READBACK" and wire["completion_absent"] is True
                    and last_line and counts is not None
                    and all(counts[name] == 0 for name in ("matches", "unreadable", "unknown")))
        c.require(outcome != "FAILED_CONFIRMED_BY_READBACK" or eligible, "legacy terminal proof differs")
        evidence.update(outcome=outcome, census_counts=counts, completion_absent=wire.get("completion_absent"),
                        bounded_call_failure_line=last_line, reconcile_eligible=eligible,
                        artifact_sha256=proof.get("evidence_sha256", {}), remote_error=wire.get("error"))
    elif stage == "UPLOAD":
        files = result.get("file_sha256", {})
        expected = c.file_shas(plan["payload"]["files"])
        evidence.update(verified_file_count=len(files), verified_files=files,
                        upload_pass=(summary["status"] == "PASS" and cli_exit == 0
                                     and len(files) == 38 and files == expected))
    else:
        launch = result.get("launch_result", {})
        startup = record / "RETURNED" / "gpu_checks" / "startup.json"
        evidence.update(marker=marker, launch_result=launch,
                        startup=(json.loads(startup.read_bytes()) if startup.is_file() else None),
                        startup_sha256=(c.sha(startup) if startup.is_file() else None),
                        remote_occupancy_before_record=row.get("remote_occupancy"),
                        remote_error=wire.get("error"))
    save(directory / "ACCEPTANCE_V1.json", evidence)
    return evidence


if __name__ == "__main__":
    print(json.dumps(accept(sys.argv[1], int(sys.argv[2])), indent=2))
