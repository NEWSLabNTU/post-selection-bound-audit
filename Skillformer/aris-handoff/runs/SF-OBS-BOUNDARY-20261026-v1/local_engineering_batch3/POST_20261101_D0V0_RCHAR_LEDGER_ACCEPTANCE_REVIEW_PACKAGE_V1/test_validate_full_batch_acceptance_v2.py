from __future__ import annotations

import base64
import contextlib
import copy
import hashlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch


HERE = Path(__file__).resolve().parent


def workspace_root():
    for parent in HERE.parents:
        if (parent / "aris-handoff").is_dir():
            return parent
    raise RuntimeError("workspace root not found")


ROOT = workspace_root()
TOOLS = ROOT / "aris-handoff" / "tools"
PLAN_PACKAGE = (ROOT / "aris-handoff" / "runs" / "SF-OBS-BOUNDARY-20261026-v1"
                / "local_engineering_batch3"
                / "POST_20261101_FULL_BATCH_LEDGER_IMPORT_LOCAL_V1")
for item in (str(TOOLS), str(PLAN_PACKAGE), str(HERE)):
    if item not in sys.path:
        sys.path.insert(0, item)

import formal_extraction_ledger_v2 as ledger_tool  # noqa: E402
import formal_full_batch_ledger_plan_v1 as plan_v1  # noqa: E402
import formal_full_batch_ledger_plan_v2 as plan_v2  # noqa: E402
import validate_full_batch_acceptance_v2 as validator  # noqa: E402


P1 = "2021.01.01.00.00.01_veh-01"
P2 = "2021.01.01.00.00.02_veh-02"
P3 = "2021.01.01.00.00.03_veh-03"
NOW = "2026-11-01T00:00:00+00:00"
WORKER_SHA = "a" * 64


def canonical(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=True, allow_nan=False,
                       separators=(",", ":")) + "\n").encode("utf-8")


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def write_bytes(path, raw):
    path = Path(path).resolve()
    path.write_bytes(raw)
    return {"path": str(path), "sha256": sha(path)}


def write_json(path, value):
    return write_bytes(path, canonical(value))


def tool_pin(path):
    path = Path(path).resolve()
    return {"path": str(path), "sha256": sha(path)}


class Fixture:
    def __init__(self, root, accepted_count=2):
        self.root = Path(root)
        self.ledger_dir = self.root / "ledgers"
        self.ledger_dir.mkdir()
        ledger_plan = {
            "schema": "skillformer_extraction_ledger_plan_v2",
            "contract_id": validator.CONTRACT,
            "role": "D0",
            "freeze_sha256": "f" * 64,
            "parents_sha256": "e" * 64,
            "parents": [P1, P2, P3],
            "created_at_utc": NOW,
        }
        ledger_plan_pin = write_json(self.ledger_dir / "ledger_plan.json", ledger_plan)
        genesis = (self.ledger_dir / "ledger_revision_000000.json").resolve()
        ledger_tool.init(ledger_plan_pin["path"], ledger_plan_pin["sha256"], str(genesis))
        self.head = tool_pin(genesis)
        self.pre = dict(self.head)
        self.ledger_pin = tool_pin(TOOLS / "formal_extraction_ledger_v2.py")
        self.receipt_tool_pin = tool_pin(TOOLS / "formal_parent_receipt_v3.py")
        self.plan_tool_pin = tool_pin(PLAN_PACKAGE / "formal_full_batch_ledger_plan_v2.py")
        timeline_records = [{
            "recording_id": parent,
            "timeline": {
                "status": "ok",
                "origin_us": 1_000_000,
                "last_frame_us": 11_000_000,
                "rule": {"stride_us": 5_000_000},
            },
        } for parent in (P1, P2)]
        # P3 represents a non-planned/other-role row.  Its body is deliberately
        # malformed; a D0/V0 batch validator must not validate or retain it.
        timeline_records.append({
            "recording_id": P3,
            "timeline": "poison-non-planned-body",
        })
        self.timeline_payload = write_json(self.root / "fixed_timeline_payload.json", {
            "schema": "skillformer_nuplan_timeline_probe_v2",
            "contract_id": validator.CONTRACT,
            "recordings": timeline_records,
        })
        self.rows = []
        for number, parent in enumerate((P1, P2)[:accepted_count], 1):
            self._accept(parent, number)
        self.post = dict(self.head)
        self.plan_spec = self._plan_spec()
        self.plan_spec_pin = write_json(self.root / "full_batch_plan.json", self.plan_spec)
        self._runtime_evidence(accepted_count)

    def _plan_spec(self):
        return {
            "schema": "skillformer_full_batch_ledger_plan_spec_v1",
            "contract_id": validator.CONTRACT,
            "role": "D0",
            "ledger_tool": self.ledger_pin,
            "authoritative_ledger": self.pre,
            "batches": [{
                "batch_id": "full-001",
                "parents": [P1, P2],
                "estimated_physical_read_bytes": 100,
                "estimated_rchar_bytes": 200,
                "estimated_output_bytes": 300,
                "estimated_peak_rss_kib": 400,
                "estimated_wall_seconds": 500,
                "estimate_basis": "synthetic",
            }],
            "deferred": [{
                "parent_log": P3,
                "state": "NOT_STARTED",
                "reason": "later batch",
                "decision_reference": "synthetic",
            }],
            "invariants": plan_v1.INVARIANTS,
            "created_at_utc": NOW,
        }

    def _transition(self, change, suffix):
        pin = write_json(self.ledger_dir / ("transition_" + suffix + ".json"), change)
        old = json.loads(Path(self.head["path"]).read_text(encoding="utf-8"))
        output = (self.ledger_dir / ("ledger_revision_%06d_%s.json"
                                     % (old["revision"] + 1, suffix))).resolve()
        ledger_tool.transition(self.head["path"], self.head["sha256"],
                               pin["path"], pin["sha256"], str(output))
        self.head = tool_pin(output)

    def _accept(self, parent, number):
        attempt = "attempt-%d" % number
        request_sha = ("%x" % number) * 64
        policy_sha = ("%x" % (number + 8)) * 64
        running = {
            "schema": "skillformer_extraction_ledger_transition_v2",
            "contract_id": validator.CONTRACT,
            "role": "D0",
            "parent_log": parent,
            "from_state": "NOT_STARTED",
            "to_state": "RUNNING",
            "attempt_id": attempt,
            "occurred_at_utc": NOW,
            "request_sha256": request_sha,
            "policy_sha256": policy_sha,
            "record": None,
            "retry_approval": None,
        }
        self._transition(running, "%d_running" % number)
        limits = {
            "schema": "skillformer_parent_hard_limits_v1",
            "contract_id": validator.CONTRACT,
            "role": "D0",
            "parent_log": parent,
            "attempt_id": attempt,
            "fsize_bytes": 4096,
            "grid_points": 3,
            "map_bytes": 20,
            "max_records": 11,
            "output_cap_bytes": 4000,
            "per_record_bytes": 100,
            "rchar_limit": 1000,
            "read_bytes_limit": 2000,
            "shard_bytes": 10,
        }
        limits_pin = write_json(self.root / ("limits_%d.json" % number), limits)
        grid = {
            "schema": "skillformer_extractor_grid_count_v1",
            "contract_id": validator.CONTRACT,
            "role": "D0",
            "parent_log": parent,
            "extractor_grid_count": 3,
            "source_kind": "fixed_sha_full_timeline_payload_v2",
            "source_sha256": self.timeline_payload["sha256"],
        }
        grid_pin = write_json(self.root / ("grid_%d.json" % number), grid)
        receipt = {
            "schema": "skillformer_parent_engineering_receipt_v2",
            "status": "ENGINEERING_ACCEPTED",
            "role": "D0",
            "parent_log": parent,
            "attempt_id": attempt,
            "control_sha256": {"request": request_sha, "policy": policy_sha},
            "records": 2,
            "exclusion_count": 1,
            "limits": {
                "rchar": 1000, "read_bytes": 2000, "output_bytes": 4000,
                "shard_bytes": 10, "map_bytes": 20,
            },
            "resource": {
                "rchar": 500,
                "rchar_limit_ratio": 0.5,
                "read_bytes": 500,
                "read_limit_ratio": 0.25,
                "output_bytes": 1000,
                "output_limit_ratio": 0.25,
                "max_rss_kib": 2048,
                "gnu_time": {"wall_clock_text": "0:10.00", "exit_status": 0,
                             "max_rss_kib": 2048},
            },
        }
        receipt_pin = write_json(self.root / ("receipt_%d.json" % number), receipt)
        terminal = dict(running)
        terminal.update({
            "from_state": "RUNNING",
            "to_state": "ENGINEERING_ACCEPTED",
            "record": receipt_pin,
        })
        self._transition(terminal, "%d_accepted" % number)
        self.rows.append({
            "parent_log": parent,
            "attempt_id": attempt,
            "request_sha256": request_sha,
            "policy_sha256": policy_sha,
            "receipt": receipt_pin,
            "limits": limits_pin,
            "extractor_grid": grid_pin,
        })

    def _runtime_evidence(self, accepted_count):
        self.clock = write_json(self.root / "clock.json", {
            "schema": "skillformer_server_clock_offset_measurement_v1",
            "contract_id": validator.CONTRACT,
            "local_before_utc": "2026-10-31T23:00:00+00:00",
            "measured_at_utc": "2026-10-31T23:00:00.5+00:00",
            "round_trip_seconds": 1.0,
            "server_clock_offset_seconds": 0,
            "server_output": "1793487600.500000000",
        })
        jobs = []
        all_rows = []
        for number, parent in enumerate((P1, P2), 1):
            request_sha = ("%x" % number) * 64
            policy_sha = ("%x" % (number + 8)) * 64
            worker_request_sha = ("%x" % (number + 12)) * 64
            jobs.append({
                "parent_log": parent,
                "attempt_id": "attempt-%d" % number,
                "request_sha256": request_sha,
                "policy_sha256": policy_sha,
                "worker_request": {"path": "/synthetic/%s/worker_request.json" % parent,
                                   "sha256": worker_request_sha},
            })
            all_rows.append((parent, request_sha, policy_sha, worker_request_sha))
        runtime_plan = {
            "schema": "skillformer_scaleout_batch_plan_v6",
            "contract_id": validator.CONTRACT,
            "role": "D0",
            "remote_worker": {"path": "/synthetic/worker.py", "python": "/synthetic/python",
                              "sha256": WORKER_SHA},
            "jobs": jobs,
            "clock_offset_measurement": self.clock,
            "server_clock_offset_seconds": 0,
            "clock_safety_margin_seconds": 300,
            "mainline_time_clock_basis": "local",
            "true_start_deadline_utc": "2026-11-01T12:30:00+00:00",
            "true_next_mainline_action_utc": "2026-11-01T13:30:00+00:00",
            "gates": {
                "consecutive_start_samples": 2,
                "hard_io_full_avg60_max": 5.0,
                "hard_io_some_avg60_max": 10.0,
                "hard_load1_max": 24.0,
                "max_gate_wait_seconds": 1800,
                "mem_available_kib_min": 8388608,
                "minimum_cooldown_seconds": 60,
                "parent_timeout_seconds": 1080,
                "sample_interval_seconds": 30,
                "start_io_full_avg60_max": 1.0,
                "start_io_some_avg60_max": 2.0,
                "stop_before_mainline_seconds": 2880,
            },
        }
        self.runtime_plan = write_json(self.root / "runtime_plan.json", runtime_plan)
        self.runtime_policy = write_json(self.root / "runtime_policy.json", {
            "schema": "synthetic_locked_policy", "execution_forbidden": True,
        })
        gate_samples = [
            {"at_utc": "2026-11-01T11:59:00+00:00", "conservative_pass": True,
             "hard_pass": True, "io_full_avg60": 0.0, "io_some_avg60": 0.0,
             "load1": 1.0, "mem_available_kib": 16_000_000},
            {"at_utc": "2026-11-01T11:59:30+00:00", "conservative_pass": True,
             "hard_pass": True, "io_full_avg60": 0.0, "io_some_avg60": 0.0,
             "load1": 1.0, "mem_available_kib": 16_000_000},
        ]
        events = []
        for index, row in enumerate(self.rows):
            handshake = write_json(self.root / ("handshake_%d.json" % index), {
                "ssh_launch_utc": "2026-11-01T12:00:00+00:00",
                "go_decision_utc": "2026-11-01T12:01:00+00:00",
                "worker_returned_utc": "2026-11-01T12:02:00+00:00",
                "seconds_left_at_go_decision": 1440.0,
            })
            receipt_raw = Path(row["receipt"]["path"]).read_bytes()
            result = {
                "schema": "skillformer_scaleout_worker_result_v3",
                "status": "ENGINEERING_ACCEPTED",
                "role": "D0",
                "parent_log": row["parent_log"],
                "attempt_id": row["attempt_id"],
                "worker_sha256": WORKER_SHA,
                "receipt_sha256": row["receipt"]["sha256"],
                "receipt_b64": base64.b64encode(receipt_raw).decode("ascii"),
                "retry_performed": False,
                "cleanup_performed": False,
                "ssh_connections": 1,
                "server_gate_samples": gate_samples,
            }
            stdout = write_bytes(
                self.root / ("worker_%d.stdout.bin" % index),
                ("SKILLFORMER_READY " + WORKER_SHA + "\n").encode("ascii")
                + canonical(result),
            )
            stderr = write_bytes(self.root / ("worker_%d.stderr.bin" % index), b"")
            row.update({"worker_stdout": stdout, "worker_stderr": stderr,
                        "handshake_timing": handshake})
            events.append({
                "parent_log": row["parent_log"],
                "attempt_id": row["attempt_id"],
                "status": "ENGINEERING_ACCEPTED",
                "worker_exit_code": 0,
                "limits": row["limits"],
                "server_gate_samples": gate_samples,
                "local_cooldown_seconds": 60.0,
            })
        partial = accepted_count < 2
        self.batch_summary = write_json(self.root / "batch_summary.json", {
            "schema": "skillformer_scaleout_batch_driver_summary_v6",
            "contract_id": validator.CONTRACT,
            "role": "D0",
            "status": "STOPPED_AT_START_CUTOFF" if partial else
                      "COMPLETE_ALL_PLANNED_PARENTS_ENGINEERING_ACCEPTED",
            "reason": "start cutoff reached" if partial else None,
            "planned_parents": [P1, P2],
            "accepted_parents": [row["parent_log"] for row in self.rows],
            "events": events,
            "unclosed_running_parent": None,
            "retry_performed": False,
            "automatic_cleanup_performed": False,
            "single_parent_concurrency": 1,
            "plan_sha256": self.runtime_plan["sha256"],
            "policy_sha256": self.runtime_policy["sha256"],
            "server_clock_offset_seconds": 0,
            "clock_safety_margin_seconds": 300,
            "mainline_time_clock_basis": "local",
            "start_cutoff_utc": "2026-11-01T12:25:00+00:00",
        })
        files = []
        stdout_lines = ["PREFLIGHT load1=1 mem_available_kib=16000000 io_some_avg60=0 io_full_avg60=0"]
        for parent, request_sha, policy_sha, worker_sha in all_rows:
            for basename, value in (("extraction_request.json", request_sha),
                                    ("control_policy.json", policy_sha),
                                    ("worker_request.json", worker_sha)):
                remote = "/synthetic/" + parent + "/" + basename
                files.append({"remote": remote, "sha256": value})
                stdout_lines.append("FINAL %s %s mode=400 nlink=1" % (remote, value))
        stdout_lines.append("CONTROL_UPLOAD_COMPLETE files=%d" % len(files))
        control_stdout = write_bytes(self.root / "control.stdout.bin",
                                     ("\n".join(stdout_lines) + "\n").encode("utf-8"))
        control_stderr = write_bytes(self.root / "control.stderr.bin", b"")
        control_outcome = write_json(self.root / "control.outcome.json", {
            "returncode": 0, "stream_complete": True, "transport_error": None,
            "stream_errors": [], "stderr_bytes": 0, "retry_performed": False,
        })
        control_summary = write_json(self.root / "control.summary.json", {
            "schema": "skillformer_scaleout_batch_control_summary_v1",
            "action": "control-upload",
            "status": "CONTROL_UPLOAD_PASS_PENDING_ACCEPTANCE",
            "retry_performed": False,
            "automatic_cleanup_performed": False,
            "steps": [{"returncode": 0, "stream_complete": True,
                       "transport_error": None, "stderr_bytes": 0}],
            "result": {"files": files},
        })
        self.control = {"summary": control_summary, "stdout": control_stdout,
                        "stderr": control_stderr, "outcome": control_outcome}

    def spec(self, mode=None):
        mode = mode or ("COMPLETE" if len(self.rows) == 2 else "PARTIAL_CUTOFF")
        return {
            "schema": "skillformer_full_batch_acceptance_spec_v2",
            "contract_id": validator.CONTRACT,
            "role": "D0",
            "batch_id": "full-001",
            "completion_mode": mode,
            "plan_tool": self.plan_tool_pin,
            "plan_spec": self.plan_spec_pin,
            "ledger_tool": self.ledger_pin,
            "receipt_tool": self.receipt_tool_pin,
            "pre_ledger": self.pre,
            "post_ledger": self.post,
            "runtime_plan": self.runtime_plan,
            "runtime_policy": self.runtime_policy,
            "clock_measurement": self.clock,
            "timeline_payloads": [self.timeline_payload],
            "batch_summary": self.batch_summary,
            "control_upload": self.control,
            "receipts": copy.deepcopy(self.rows),
            "created_at_utc": NOW,
        }


class FullBatchAcceptanceV2Tests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)

    def tearDown(self):
        self.temp.cleanup()

    def run_spec(self, fixture, spec=None, name="spec"):
        spec_pin = write_json(self.root / (name + ".json"), spec or fixture.spec())
        output = (self.root / (name + "_result.json")).resolve()
        result = validator.validate(spec_pin["path"], spec_pin["sha256"], str(output))
        return result, output

    def test_complete_batch_validates_all_v4_section4_evidence(self):
        fixture = Fixture(self.root)
        result, output = self.run_spec(fixture)
        self.assertEqual(result["status"],
                         "BATCH_ENGINEERING_ACCEPTANCE_VALIDATED_LOCAL_ONLY")
        self.assertEqual(result["accepted_parents"], [P1, P2])
        self.assertEqual(len(result["parent_evidence"]), 2)
        self.assertFalse(result["release_decision"]["decided_by_this_validator"])
        self.assertTrue(output.is_file())

    def test_clean_cutoff_prefix_has_explicit_partial_path(self):
        fixture = Fixture(self.root, accepted_count=1)
        result, _ = self.run_spec(fixture)
        self.assertEqual(result["status"],
                         "PARTIAL_BATCH_ACCEPTED_PREFIX_VALIDATED_LOCAL_ONLY")
        self.assertEqual(result["accepted_parents"], [P1])
        self.assertEqual(result["remaining_not_started_parents"], [P2])
        self.assertIn("new plan", result["partial_completion_path"]["next_step"])

    def assert_refused_after_json_change(self, field, mutate, message):
        fixture = Fixture(self.root)
        pin = getattr(fixture, field)
        value = json.loads(Path(pin["path"]).read_text(encoding="utf-8"))
        mutate(value)
        changed = write_json(self.root / (field + "_changed.json"), value)
        spec = fixture.spec()
        spec[field] = changed
        with self.assertRaisesRegex(validator.Refused, message):
            self.run_spec(fixture, spec, "bad_" + field)

    def test_batch_summary_failure_is_nonzero_refusal(self):
        self.assert_refused_after_json_change(
            "batch_summary", lambda value: value.update(status="STOPPED_PARENT_FAILURE"),
            "complete batch summary status differs")

    def test_control_upload_failure_is_refused(self):
        fixture = Fixture(self.root)
        outcome = json.loads(Path(fixture.control["outcome"]["path"]).read_text())
        outcome["returncode"] = 255
        spec = fixture.spec()
        spec["control_upload"]["outcome"] = write_json(
            self.root / "bad_control_outcome.json", outcome)
        with self.assertRaisesRegex(validator.Refused, "connection outcome"):
            self.run_spec(fixture, spec, "bad_control")

    def test_worker_stderr_nonempty_is_refused(self):
        fixture = Fixture(self.root)
        spec = fixture.spec()
        spec["receipts"][0]["worker_stderr"] = write_bytes(
            self.root / "bad_worker.stderr.bin", b"unexpected\n")
        with self.assertRaisesRegex(validator.Refused, "worker stderr"):
            self.run_spec(fixture, spec, "bad_stderr")

    def test_handshake_after_cutoff_is_refused(self):
        fixture = Fixture(self.root)
        spec = fixture.spec()
        bad = {"ssh_launch_utc": "2026-11-01T12:25:01+00:00",
               "go_decision_utc": "2026-11-01T12:25:02+00:00",
               "worker_returned_utc": "2026-11-01T12:26:00+00:00",
               "seconds_left_at_go_decision": 1.0}
        spec["receipts"][0]["handshake_timing"] = write_json(
            self.root / "bad_handshake_evidence.json", bad)
        with self.assertRaisesRegex(validator.Refused, "fixed cutoff"):
            self.run_spec(fixture, spec, "bad_handshake")

    def test_failed_server_gate_sample_is_refused(self):
        fixture = Fixture(self.root)
        spec = fixture.spec()
        worker_stdout = Path(spec["receipts"][0]["worker_stdout"]["path"])
        lines = worker_stdout.read_bytes().splitlines()
        result = json.loads(lines[1])
        result["server_gate_samples"][-1]["conservative_pass"] = False
        spec["receipts"][0]["worker_stdout"] = write_bytes(
            self.root / "bad_gate_worker.stdout.bin",
            lines[0] + b"\n" + canonical(result),
        )
        summary = json.loads(Path(spec["batch_summary"]["path"]).read_text())
        summary["events"][0]["server_gate_samples"] = result["server_gate_samples"]
        spec["batch_summary"] = write_json(
            self.root / "bad_gate_batch_summary.json", summary)
        with self.assertRaisesRegex(validator.Refused,
                                    "required server gate sample did not pass"):
            self.run_spec(fixture, spec, "bad_gate")

    def test_batch_clock_inputs_must_match_pinned_runtime_plan(self):
        fixture = Fixture(self.root)
        spec = fixture.spec()
        summary = json.loads(Path(spec["batch_summary"]["path"]).read_text())
        summary["clock_safety_margin_seconds"] = 301
        spec["batch_summary"] = write_json(
            self.root / "bad_clock_batch_summary.json", summary)
        with self.assertRaisesRegex(validator.Refused,
                                    "clock inputs differ from runtime plan"):
            self.run_spec(fixture, spec, "bad_clock")

    def test_records_plus_exclusions_mismatch_is_refused(self):
        fixture = Fixture(self.root)
        spec = fixture.spec()
        timeline = json.loads(
            Path(spec["timeline_payloads"][0]["path"]).read_text())
        timeline["recordings"][0]["timeline"]["last_frame_us"] = 16_000_000
        changed_timeline = write_json(
            self.root / "bad_grid_timeline_payload.json", timeline)
        spec["timeline_payloads"] = [changed_timeline]
        grid = json.loads(Path(spec["receipts"][0]["extractor_grid"]["path"]).read_text())
        grid["extractor_grid_count"] = 4
        grid["source_sha256"] = changed_timeline["sha256"]
        spec["receipts"][0]["extractor_grid"] = write_json(
            self.root / "bad_grid_evidence.json", grid)
        with self.assertRaisesRegex(validator.Refused, "records plus exclusions"):
            self.run_spec(fixture, spec, "bad_grid")

    def test_limit_ratio_mismatch_is_refused(self):
        fixture = Fixture(self.root)
        spec = fixture.spec()
        receipt = json.loads(Path(spec["receipts"][0]["receipt"]["path"]).read_text())
        receipt["resource"]["rchar_limit_ratio"] = 0.4
        changed = write_json(self.root / "bad_receipt.json", receipt)
        spec["receipts"][0]["receipt"] = changed
        # The ledger still pins the original receipt; the earlier binding must fail closed.
        with self.assertRaises(validator.Refused):
            self.run_spec(fixture, spec, "bad_ratio")

    def test_cli_failure_returns_two_and_writes_no_report(self):
        fixture = Fixture(self.root)
        spec_pin = write_json(self.root / "cli_spec.json", fixture.spec())
        output = (self.root / "cli_result.json").resolve()
        stderr = io.StringIO()
        with contextlib.redirect_stderr(stderr):
            code = validator.main([spec_pin["path"], "0" * 64, str(output)])
        self.assertEqual(code, 2)
        self.assertFalse(output.exists())
        self.assertIn("REFUSED:", stderr.getvalue())

    def test_first_d0_is_refused_before_import_and_exact_deferral_passes(self):
        base_result = {"status": "PREPARED_LOCAL_ONLY_NOT_EXECUTABLE"}
        scheduled = {"batches": [{"parents": [plan_v2.FIRST_D0_PENDING_IMPORT]}],
                     "deferred": []}
        with patch.object(plan_v2.v1, "validate_full_plan", return_value=base_result):
            with self.assertRaisesRegex(plan_v2.Refused, "forbidden from scheduling"):
                plan_v2.validate_full_plan(scheduled, "1" * 64)
        deferred = {
            "batches": [{"parents": [P1]}],
            "deferred": [{
                "parent_log": plan_v2.FIRST_D0_PENDING_IMPORT,
                "state": "NOT_STARTED",
                "reason": plan_v2.DEFER_REASON,
                "decision_reference": "explicit pre-import guard",
            }],
        }
        with patch.object(plan_v2.v1, "validate_full_plan", return_value=base_result):
            result = plan_v2.validate_full_plan(deferred, "1" * 64)
        self.assertEqual(result["legacy_first_d0_preimport_guard"],
                         "DEFERRED_NOT_SCHEDULABLE")


if __name__ == "__main__":
    unittest.main(verbosity=2)
