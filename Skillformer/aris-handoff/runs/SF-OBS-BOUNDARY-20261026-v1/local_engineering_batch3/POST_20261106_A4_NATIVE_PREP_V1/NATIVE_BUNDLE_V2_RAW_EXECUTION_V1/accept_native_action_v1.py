"""Read immutable runner evidence after gate close and verify the A4 result."""
import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from prepare_native_execution_v1 import HERE, c, pin, save
import a4_action_runner_v6 as runner
from a4_action_wire_v3 import GPU_PHASES, GPU_STATUS, gpu_artifact_name


def main(label, exit_code):
    assert label in ("UPLOAD", "RAW")
    method = c.json_pin(pin(HERE / (label + "_EXECUTION_METHOD_V1.json")))
    close_pin = pin(HERE / (label + "_CLOSE_AUDIT_V1.json"))
    close = c.json_pin(close_pin)
    live, live_sha = c.read_policy(c.LIVE_POLICY)
    plan = c.load_plan(method["plan"])
    entry = live[plan["entry"]]
    assert close["policy_sha256_after"] == live_sha and close["non_target_entries_equal"] is True
    assert entry["execution_forbidden"] is True and not any(entry[key] for key in c.ALL_AUTH)
    record = c.record_path(plan, method["plan"], c.LIVE_POLICY.resolve())
    result = {"entry": plan["entry"], "launcher_exit": exit_code, "close_audit": close_pin,
              "status": entry["status"], "record_directory": str(record), "hold_released": False}
    summary_path = record / "SUMMARY.json"
    if not summary_path.is_file():
        assert entry["status"] in ("CLOSED_PENDING_RESULT", "NOT_RUN_NO_RETRY")
        result["status"] = "UNKNOWN_NO_RETRY" if record.is_dir() else "NOT_RUN_NO_RETRY"
    else:
        summary_pin = pin(summary_path)
        summary = c.json_pin(summary_pin)
        status = summary["status"]
        expected = {"PASS": 0, GPU_STATUS: 3, "FAILED_NO_RETRY": 2}
        assert expected[status] == exit_code or (status == "FAILED_NO_RETRY" and exit_code != 0)
        verified = runner.record_result(record, plan, method["plan"], summary)
        result.update(status=status, summary=summary_pin, verified=verified, error=summary["error"],
                      runner_exit_expected_from_status=expected[status],
                      launcher_exit_matches_status=expected[status] == exit_code,
                      **{key: summary[key] for key in (
                          "local_started_at", "local_finished_at", "server_started_at", "server_finished_at",
                          "server_time_unavailable_reason", "ssh_exit", "stderr_allowlisted", "task_stderr_sha256")})
        stdout = record / "stdout.bin"
        result["return_bytes"] = stdout.stat().st_size if stdout.is_file() else 0
        stderr = record / "stderr.bin"
        if stderr.is_file() and stderr.stat().st_size:
            result["ssh_stderr"] = pin(stderr)
        runner_method = c.json_pin(pin(record / "METHOD.json"))
        result["payload_bytes"] = runner_method["payload_size"]
        if status == "PASS" and label == "UPLOAD":
            assert verified["file_sha256"] == c.file_shas(plan["payload"]["files"])
            assert len(verified["file_sha256"]) == 31
            result["verified_file_count"] = 31
        elif status == "PASS" and label == "RAW":
            returned = record / "RETURNED"
            prov = c.json_pin(pin(returned / "provenance.json", cap=plan["limits"]["output_bytes"]),
                              cap=plan["limits"]["output_bytes"])
            stats = prov["result"]
            assert stats["actual_updates"] == 19200 and stats["head"] == "raw_waypoint"
            assert stats["q"] == "full" and stats["seed"] == 1001 and stats["learning_rate"] == 3e-4
            points = stats["validations"]
            assert [p["update"] for p in points] == list(range(960, 19201, 960))
            assert all(type(p["V0_ADE"]) in (float, int) and math.isfinite(p["V0_ADE"]) and p["V0_ADE"] >= 0
                       for p in points)
            best = min(points, key=lambda p: p["V0_ADE"])
            assert (stats["best_update"], stats["best_V0_ADE"]) == (best["update"], best["V0_ADE"])
            result.update(validation_points=points, best_validation=best, gpu_checks=prov["gpu_checks"],
                          gpu_memory_cap_mib=prov["gpu_memory_cap_mib"],
                          peak_allocated_bytes=prov["peak_allocated_bytes"], peak_reserved_bytes=prov["peak_reserved_bytes"],
                          training_seconds=stats["training_seconds"], total_worker_seconds=prov["total_worker_seconds"])
        elif "gpu_observation_sha256" in verified:
            result["gpu_checks"] = {
                phase: c.json_pin({"path": str(record / "RETURNED" / gpu_artifact_name(phase)),
                                   "sha256": verified["gpu_observation_sha256"][gpu_artifact_name(phase)]})
                for phase in GPU_PHASES if gpu_artifact_name(phase) in verified["gpu_observation_sha256"]
            }
    print(json.dumps(save(HERE / (label + "_ACCEPTANCE_V1.json"), result)))
    print(json.dumps(result))


if __name__ == "__main__":
    main(sys.argv[1], int(sys.argv[2]))
