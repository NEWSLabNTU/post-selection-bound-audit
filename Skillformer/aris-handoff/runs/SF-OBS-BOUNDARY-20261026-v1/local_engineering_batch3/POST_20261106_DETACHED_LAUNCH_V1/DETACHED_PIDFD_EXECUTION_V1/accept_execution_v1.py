"""Inspect bounded runner evidence only after the action gate is closed."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent))
import a4_action_common_v11 as c
import a4_action_runner_v11 as runner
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
    target, marker = plan, row.get("task_marker")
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
    if stage == "UPLOAD":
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
