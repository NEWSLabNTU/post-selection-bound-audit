#!/usr/bin/env python3
"""Local-only tests for SYNCHRONOUS_CALLER_EXIT_NO_PID evidence."""
from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "code"))

from cross_stage_ledger import Budget, LedgerConfig, LedgerScheduler, StateRejected  # noqa: E402


FLOOR = 4_000_000_000_000


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_json(path: Path, value: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def config(root: Path) -> LedgerConfig:
    budgets = {
        "scenes": Budget("scenes", 900_000_000_000, 4_294_967_296),
        "wayformer_h5": Budget("wayformer_h5", 2_250_000_000_000, 4_294_967_296),
        "autobot_h5": Budget("autobot_h5", 1_100_000_000_000, 4_294_967_296),
    }
    return LedgerConfig(
        root, root / "ledger" / "sync-mode.sqlite3", FLOOR, budgets, (),
        {"kind": "tcp", "host": "127.0.0.1", "port": 0}, 4096, 65536,
    )


def spec(path: Path) -> dict[str, str]:
    return {"path": str(path.resolve()), "sha256": sha256(path)}


def reject(callable_) -> str:
    try:
        callable_()
    except StateRejected as exc:
        return str(exc)
    raise AssertionError("expected StateRejected")


def complete_scan(_path: Path, ignore: set[int], watched: tuple[str, ...]) -> dict:
    return {
        "complete": True,
        "scope": "all_visible_same_euid_processes",
        "scanned_process_count": 3,
        "ignored_pids": sorted(ignore),
        "watched_command_paths": list(watched),
        "references": [],
        "unreadable": [],
    }


def reserve_hold_and_evidence(
    scheduler: LedgerScheduler, project: Path, label: str, *, tamper_controller: bool = False
):
    output = (project / "outputs" / label).resolve()
    reservation = scheduler.reserve(
        task_id=f"task-{label}", stage="autobot_h5", component=f"component-{label}",
        output_root=str(output), bytes_requested=1_073_741_824,
    )
    scheduler.hold(
        token=reservation["token"], actual_written_bytes=0,
        reason="synthetic failed before authorization",
    )
    # Keep all evidence paths absolute even when the test's --output is relative;
    # the production verifier intentionally requires exact path binding.
    evidence = (project / "evidence" / label).resolve()
    evidence.mkdir(parents=True)
    controller = (evidence / "run_first_batch.py").resolve()
    gate = (evidence / "run_sample_h5_gate.py").resolve()
    shutil.copyfile(ROOT / "tests" / "fixtures" / "run_first_batch.py", controller)
    shutil.copyfile(ROOT / "tests" / "fixtures" / "run_sample_h5_gate.py", gate)
    if tamper_controller:
        controller.write_bytes(controller.read_bytes() + b"\n# tampered\n")
    failure = evidence / "state.json"
    failure_error = (
        "CalledProcessError: Command ['python', '-B', '" + str(gate) + "', "
        "'--output', '" + str(output) + "', '--reservation-token', '" + reservation["token"] +
        "'] returned non-zero exit status 1."
    )
    write_json(failure, {
        "schema": "task-d-first-batch-live-state-v0.1",
        "phase": "FAILED_NO_CONTINUATION",
        "continuation_authorized": False,
        "error": failure_error,
    })
    controller_stderr = evidence / "controller.stderr"
    controller_stderr.write_text(
        "Traceback (most recent call last):\n"
        f"  File \"{controller}\", line 92, in <module>\n"
        f"    subprocess.run(['python', '{gate}', '--output', '{output}', "
        f"'--reservation-token', '{reservation['token']}'], check=True)\n"
        f"subprocess.CalledProcessError: Command ['python', '{gate}', '--output', "
        f"'{output}', '--reservation-token', '{reservation['token']}'] returned non-zero exit status 1.\n",
        encoding="utf-8",
    )
    gate_stderr = evidence / "gate.stderr"
    gate_stderr.write_text(
        "Traceback (most recent call last):\n"
        f"  File \"{gate}\", line 98, in <module>\n"
        "    session.before_chunk(a.authorized_next_bytes); a.output.mkdir(parents=True)\n"
        "ledger_client.LedgerClientError: EXTENSION_REQUIRED: request at least 65536 additional bytes before writing\n",
        encoding="utf-8",
    )
    manifest = evidence / "sync_exit_evidence.json"
    write_json(manifest, {
        "schema": "task-c-synchronous-exit-evidence-v1",
        "evidence_mode": "SYNCHRONOUS_CALLER_EXIT_NO_PID",
        "token": reservation["token"],
        "expected_task_id": f"task-{label}",
        "expected_output_root": str(output),
        "controller_source": spec(controller),
        "gate_source": spec(gate),
        "failure_record": spec(failure),
        "controller_stderr": spec(controller_stderr),
        "gate_stderr": spec(gate_stderr),
        "controller_exit": {
            "status": "EXITED_AFTER_UNCAUGHT_EXCEPTION",
            "subprocess_exit_code": 1,
            "running_at_evidence_collection": False,
        },
        "controller_invocation_mode": "SUBPROCESS_RUN_CHECK_TRUE",
        "failure_point": "BEFORE_OUTPUT_ROOT_CREATION_AND_BEFORE_LATER_SUBPROCESSES",
    })
    return output, reservation, manifest


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.output.exists():
        raise RuntimeError(f"refuse existing test output: {args.output}")
    project = (args.output / "test_namespace" / "project").resolve()
    project.mkdir(parents=True)
    scans: list[dict] = []

    def recording_scan(path: Path, ignore: set[int], watched: tuple[str, ...]):
        value = complete_scan(path, ignore, watched)
        scans.append(value)
        return value

    scheduler = LedgerScheduler(
        config(project), disk_free=lambda _path: FLOOR + 10_000_000_000,
        process_refs=lambda _path, _ignore: [], sleeper=lambda _seconds: None,
        process_identity=lambda pid: {"pid": pid, "exists": False, "start_ticks": None},
        process_scan=recording_scan,
    )
    try:
        output, reservation, manifest = reserve_hold_and_evidence(scheduler, project, "sync-success")
        missing_both_modes = reject(lambda: scheduler.close_held(
            token=reservation["token"], expected_task_id="task-sync-success",
            expected_output_root=str(output), expect_uncreated=True,
        ))
        result = scheduler.close_held(
            token=reservation["token"], expected_task_id="task-sync-success",
            expected_output_root=str(output), expect_uncreated=True,
            sync_evidence_manifest_path=str(manifest),
            sync_evidence_manifest_sha256=sha256(manifest),
        )
        assert result["state"] == "CLOSED_UNCREATED"
        assert result["worker_exit_proof"]["mode"] == "SYNCHRONOUS_CALLER_EXIT_NO_PID"
        assert result["worker_exit_proof"]["pid_identity_available"] is False
        assert len(result["process_scan_evidence"]) == 2
        assert all(scan["complete"] and not scan["references"] for scan in result["process_scan_evidence"])
        assert not output.exists()
        event = scheduler.db.execute(
            "SELECT payload_json FROM events WHERE kind='held_uncreated_reservation_closed' "
            "AND task_id='task-sync-success'"
        ).fetchone()
        payload = json.loads(event["payload_json"])
        assert payload["worker_exit_proof"]["claim"] == "no PID identity; synchronous caller exit evidence"

        ref_output, ref_reservation, ref_manifest = reserve_hold_and_evidence(
            scheduler, project, "sync-reference"
        )
        scheduler._process_scan = lambda _path, _ignore, _watched: {
            **complete_scan(_path, _ignore, _watched),
            "references": [{"pid": 700, "reasons": ["cmdline"]}],
        }
        reference_rejection = reject(lambda: scheduler.close_held(
            token=ref_reservation["token"], expected_task_id="task-sync-reference",
            expected_output_root=str(ref_output), expect_uncreated=True,
            sync_evidence_manifest_path=str(ref_manifest),
            sync_evidence_manifest_sha256=sha256(ref_manifest),
        ))

        incomplete_output, incomplete_reservation, incomplete_manifest = reserve_hold_and_evidence(
            scheduler, project, "sync-incomplete"
        )
        scheduler._process_scan = lambda _path, _ignore, _watched: {
            **complete_scan(_path, _ignore, _watched),
            "complete": False,
            "unreadable": [{"pid": 701, "surface": "fd_directory", "error": "PermissionError"}],
        }
        incomplete_scan_rejection = reject(lambda: scheduler.close_held(
            token=incomplete_reservation["token"], expected_task_id="task-sync-incomplete",
            expected_output_root=str(incomplete_output), expect_uncreated=True,
            sync_evidence_manifest_path=str(incomplete_manifest),
            sync_evidence_manifest_sha256=sha256(incomplete_manifest),
        ))

        scheduler._process_scan = recording_scan
        tamper_output, tamper_reservation, tamper_manifest = reserve_hold_and_evidence(
            scheduler, project, "sync-tampered-controller", tamper_controller=True
        )
        tampered_source_rejection = reject(lambda: scheduler.close_held(
            token=tamper_reservation["token"], expected_task_id="task-sync-tampered-controller",
            expected_output_root=str(tamper_output), expect_uncreated=True,
            sync_evidence_manifest_path=str(tamper_manifest),
            sync_evidence_manifest_sha256=sha256(tamper_manifest),
        ))

        summary = {
            "schema": "task-c-sync-exit-no-pid-isolated-v1",
            "status": "PASS",
            "success": {
                "state": result["state"],
                "evidence_mode": result["worker_exit_proof"]["mode"],
                "process_scan_count": len(result["process_scan_evidence"]),
                "root_created": output.exists(),
                "external_write_absence_proven": result["external_write_absence_proven"],
            },
            "rejections": {
                "missing_both_exit_modes": missing_both_modes,
                "process_reference_found": reference_rejection,
                "process_scan_incomplete": incomplete_scan_rejection,
                "controller_source_hash_unreviewed": tampered_source_rejection,
            },
            "production_ledger_touched": False,
            "server_touched": False,
            "production_path_used": False,
        }
        write_json(args.output / "RESULT.json", summary)
        print(json.dumps(summary, sort_keys=True))
    finally:
        scheduler.close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
