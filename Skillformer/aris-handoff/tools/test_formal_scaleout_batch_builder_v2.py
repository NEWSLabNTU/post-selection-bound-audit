"""Batch builder against the real accepted reports, the real extractor gate and the worker.

Reads only local copies already on this machine: parents.csv, freeze, contract, the stat
report, the read-back map reports and the first D0 request and policy.  It opens no DB, map
or array and connects to nothing.  The clock record and policy for the driver are synthetic.
"""
from __future__ import annotations

import hashlib
import json
import os
import sys
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path, PurePosixPath
from unittest import mock

import formal_extraction_ledger_v2 as ledger_v2
import formal_scaleout_batch_builder_v2 as target
import formal_scaleout_driver_v11 as driver
import formal_scaleout_remote_worker_v11 as worker


HANDOFF = Path(__file__).resolve().parents[1]
RUN = HANDOFF / "runs" / "SF-OBS-BOUNDARY-20261026-v1"
BATCH = RUN / "local_engineering_batch3"
PREP = BATCH / "POST_REVIEW_100_EVIDENCE_ACTIONS_REPAIR_20261031"
OLD = BATCH / "POST_REVIEW_099_EVIDENCE_ACTIONS_PREPARATION_20261031"
FIRST = BATCH / "FIRST_D0_PREP_20261030" / "server_requests_20261030"
STAT = BATCH / "POST_REVIEW_091_SCALEOUT_PREPARATION_20261031" / "FULL_STAT_EXECUTE_V2_ATTEMPT3" / "001_full_stat.stdout.bin"
WORK = "/mnt/disk1/thsxw/skillformer_obs_boundary_v1"
NOW = datetime(2026, 11, 1, 8, 0, 0, tzinfo=timezone.utc)
CITIES = {"singapore": (1, "MAP_RECHECK_REQUEST_V4_SINGAPORE_20261031.json"),
          "boston": (2, "MAP_RECHECK_REQUEST_V4_BOSTON_20261031.json"),
          "pittsburgh": (3, "MAP_RECHECK_REQUEST_V4_PITTSBURGH_20261031.json"),
          "las_vegas": (4, "MAP_RECHECK_REQUEST_V4_LAS_VEGAS_20261031.json")}
# The fixed ten-item calibration order from the design.
CALIBRATION = [("D0", "2021.08.25.18.10.09_veh-28"), ("V0", "2021.06.14.13.29.49_veh-16"),
               ("V0", "2021.09.30.07.54.03_veh-50"), ("D0", "2021.09.30.20.55.20_veh-44"),
               ("D0", "2021.09.13.13.20.43_veh-45"), ("A", "2021.05.24.16.02.47_veh-35"),
               ("V0", "2021.06.12.11.48.53_veh-35"), ("A", "2021.05.24.17.57.11_veh-35"),
               ("D0", "2021.05.21.11.47.54_veh-27"), ("V0", "2021.06.30.20.54.27_veh-38")]


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def report_body(attempt):
    raw = (PREP / ("SCALEOUT_EVIDENCE_MAP_REPORTS_READBACK_ATTEMPT%d" % attempt) / "001_readback.stdout.bin").read_bytes()
    first = raw.find(b"\n")
    return raw[raw.find(b"\n", first + 1) + 1:]


def clock_record(path):
    midpoint = NOW - timedelta(minutes=5)
    server = int((midpoint - datetime(1970, 1, 1, tzinfo=timezone.utc)).total_seconds()) - 240
    path.write_bytes(driver.canonical({
        "schema": "skillformer_server_clock_offset_measurement_v1", "contract_id": driver.CONTRACT,
        "server_clock_offset_seconds": -240, "round_trip_seconds": 1.0, "measured_at_utc": midpoint.isoformat(),
        "server_output": "%d.000000000" % server,
        "local_before_utc": (midpoint - timedelta(seconds=0.5)).isoformat()}))
    return {"path": str(path), "sha256": sha(path)}


class Bundle:
    def __init__(self, root):
        self.work = Path(root).resolve() / "local"
        (self.work / "evidence").mkdir(parents=True)
        parents = self.work / "evidence" / "parents.csv"
        parents.write_bytes((RUN / "roles" / "role_allocation_run03" / "parents.csv").read_bytes())
        map_reports, remote_maps, recheck = {}, {}, {}
        for city, (attempt, request) in CITIES.items():
            path = self.work / "evidence" / (city + "_map_report.json")
            path.write_bytes(report_body(attempt))
            map_reports[city] = {"path": str(path), "sha256": sha(path)}
            remote_maps[city] = {"path": "%s/runs/map_recheck_v4_%s_attempt%d/report.json" % (WORK, city, attempt),
                                 "sha256": sha(path)}
            recheck[city] = sha(OLD / request)
        freeze_path = RUN / "roles" / "ROLE_FREEZE_RECORD_RUN03_20261028_224554.json"
        contract_path = HANDOFF / "idea-stage" / "docs" / "research_contract.md"
        self.freeze_path, self.contract_path, self.parents_path = freeze_path, contract_path, parents
        self.sources = {
            "schema": "skillformer_scaleout_batch_sources_v1", "local_work_root": str(self.work),
            "parents_csv": {"path": str(parents), "sha256": sha(parents)},
            "freeze": {"path": str(freeze_path), "sha256": sha(freeze_path)},
            "contract": {"path": str(contract_path), "sha256": sha(contract_path)},
            "stat_report": {"path": str(STAT), "sha256": sha(STAT)}, "map_reports": map_reports,
            "template_request": {"path": str(FIRST / "FIRST_D0_EXTRACTION_REQUEST_V1_20261031.json"),
                                 "sha256": sha(FIRST / "FIRST_D0_EXTRACTION_REQUEST_V1_20261031.json")},
            "template_policy": {"path": str(FIRST / "FIRST_D0_EXTRACTION_CONTROL_POLICY_V1_20261031.json"),
                                "sha256": sha(FIRST / "FIRST_D0_EXTRACTION_CONTROL_POLICY_V1_20261031.json")},
            "remote_tools": {
                "python": WORK + "/env/sf_server_cu128/bin/python",
                "worker": {"path": WORK + "/tools/scaleout_v2/formal_scaleout_remote_worker_v11.py", "sha256": "1" * 64},
                "supervisor": {"path": WORK + "/tools/scaleout_v2/proc_io_supervisor_v9.py", "sha256": "2" * 64},
                "receipt": {"path": WORK + "/tools/scaleout_v2/formal_parent_receipt_v3.py", "sha256": "3" * 64},
                "extractor": {"path": WORK + "/code/aris-handoff/tools/formal_data_extract_v5.py", "sha256": "4" * 64}},
            "remote_controls": {
                "freeze": {"path": WORK + "/code/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/roles/ROLE_FREEZE_RECORD_RUN03_20261028_224554.json", "sha256": sha(freeze_path)},
                "parents": {"path": WORK + "/code/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/roles/role_allocation_run03/parents.csv", "sha256": sha(parents)},
                "contract": {"path": WORK + "/code/aris-handoff/idea-stage/docs/research_contract.md", "sha256": sha(contract_path)}},
            "remote_stat_report": {"path": WORK + "/evidence/full_stat_v3_attempt3_upload_attempt1/stat_report.json", "sha256": sha(STAT)},
            "remote_map_reports": remote_maps, "map_recheck_request_sha256": recheck}
        self.clock = clock_record(self.work / "evidence" / "clock.json")

    def ledger(self, role):
        return target.new_role_ledger(self.sources, role, self.work / ("ledger_" + role), NOW.isoformat())

    def batch(self, role, parents, ledger, **changes):
        value = {"schema": "skillformer_scaleout_batch_spec_v1", "batch_id": "calib01", "role": role,
                 "parents": parents, "role_ledger": ledger, "clock_offset_measurement": self.clock,
                 "true_start_deadline_utc": (NOW + timedelta(hours=8)).isoformat(),
                 "true_next_mainline_action_utc": (NOW + timedelta(hours=12)).isoformat(),
                 "mainline_time_clock_basis": "local", "server_clock_offset_seconds": -240,
                 "policy_expires_at": "2026-12-31T23:00:00+08:00", "created_at_utc": NOW.isoformat()}
        value.update(changes)
        return value

    def build(self, role, parents, **changes):
        ledger = self.ledger(role)
        output = self.work / "bundle"
        return target.build(self.sources, self.batch(role, parents, ledger, **changes), output), output


class BuilderTests(unittest.TestCase):
    def test_all_ten_calibration_parents_build_and_pass_the_worker_scope_check(self):
        with tempfile.TemporaryDirectory() as root:
            bundle = Bundle(root)
            ledgers = {role: bundle.ledger(role) for role in target.ROLES}
            for index, (role, parent) in enumerate(CALIBRATION):
                batch = bundle.batch(role, [parent], ledgers[role], batch_id="calib%02d" % index)
                result = target.build(bundle.sources, batch, bundle.work / ("bundle%02d" % index))
                self.assertEqual(result["jobs"], 1)
                local = bundle.work / ("bundle%02d" % index) / parent
                request = json.loads((local / "extraction_request.json").read_bytes())
                self.assertEqual(request["parent_logs"], [parent])
                self.assertEqual(request["role"], role)
                self.assertIs(request["targets"], role != "A")

    def test_real_extractor_gate_accepts_every_generated_request(self):
        if not sys.platform.startswith("linux"):
            self.skipTest("the extractor gate checks POSIX DB paths")
        try:
            import formal_data_boundary_v5 as boundary
        except ImportError as exc:
            self.skipTest("extractor modules need numpy and project dependencies: %s" % exc)
        with tempfile.TemporaryDirectory() as root:
            bundle = Bundle(root)
            ledgers = {role: bundle.ledger(role) for role in target.ROLES}
            for index, (role, parent) in enumerate(CALIBRATION):
                batch = bundle.batch(role, [parent], ledgers[role], batch_id="calib%02d" % index)
                output = bundle.work / ("bundle%02d" % index)
                target.build(bundle.sources, batch, output)
                local = output / parent
                entries = {"policy": local / "control_policy.json", "request": local / "extraction_request.json",
                           "freeze": bundle.freeze_path, "parents": bundle.parents_path,
                           "contract": bundle.contract_path}
                scope = boundary.load_scope({name: (path, sha(path)) for name, path in entries.items()})
                self.assertEqual(scope.role, role)
                self.assertEqual(scope.parents, (parent,))

    def test_driver_accepts_a_generated_plan_of_every_role(self):
        for role in target.ROLES:
            parents = [parent for name, parent in CALIBRATION if name == role][:2]
            with self.subTest(role=role):
                self.driver_accepts(role, parents)

    def driver_accepts(self, role, parents):
        with tempfile.TemporaryDirectory() as root:
            bundle = Bundle(root)
            result, _ = bundle.build(role, parents)
            plan = json.loads(Path(result["plan"]["path"]).read_bytes())
            policy = bundle.work / "policy.json"
            policy.write_bytes(json.dumps({"batch": {
                "batch_driver_execution_authorized": True, "formal_extraction_authorized": True,
                "real_data_read_authorized": True, "server_write_authorized": True, "execution_forbidden": False,
                "approved_plan_sha256": result["plan"]["sha256"], "approved_driver_sha256": sha(driver.__file__),
                "approved_ledger_v2_sha256": sha(ledger_v2.__file__), "approved_role": role,
                "B_access_authorized": False, "mini_read_authorized": False, "installation_authorized": False,
                "gpu_authorized": False, "loader_execution_authorized": False, "model_execution_authorized": False,
                "scientific_analysis_authorized": False, "automatic_retry_authorized": False,
                "automatic_cleanup_authorized": False}}).encode())
            validated = driver.validate_plan(plan, result["plan"]["sha256"], str(policy), sha(policy), "batch", NOW)
            self.assertEqual(sorted(validated["limits"]), sorted(parents))
            argv = driver.build_worker_argv(plan, plan["jobs"][0], validated["limits"][plan["jobs"][0]["parent_log"]],
                                            validated["cutoff"], plan["stat_report"]["sha256"],
                                            validated["map_shas"][plan["jobs"][0]["parent_log"]], validated["clock_binding"])
            self.assertEqual(argv[0], driver.WINDOWS_SSH)

    def server_copy(self, root, bundle):
        """The sources as the worker sees them: synthetic tools and real reports."""
        server = Path(root).resolve() / "server"
        server.mkdir()
        (server / "runs").mkdir()
        tools = server / "tools"
        tools.mkdir()
        remote_tools = {"python": str(server / "env/sf_server_cu128/bin/python")}
        for name in ("worker", "supervisor", "receipt"):
            path = tools / (name + ".py")
            path.write_text("# synthetic\n", encoding="utf-8")
            remote_tools[name] = {"path": str(path), "sha256": sha(path)}
        extractor = tools / "formal_data_extract_v5.py"
        extractor.write_text("# synthetic\n", encoding="utf-8")
        remote_tools["extractor"] = {"path": str(extractor), "sha256": sha(extractor)}
        sources = dict(bundle.sources, remote_tools=remote_tools)
        controls = {}
        for name, source in (("freeze", bundle.freeze_path), ("parents", bundle.parents_path), ("contract", bundle.contract_path)):
            path = server / (name + ".in")
            path.write_bytes(source.read_bytes())
            controls[name] = {"path": str(path), "sha256": sha(path)}
        sources["remote_controls"] = controls
        stat = server / "stat.json"
        stat.write_bytes(STAT.read_bytes())
        sources["remote_stat_report"] = {"path": str(stat), "sha256": sha(stat)}
        remote_maps = {}
        for city, pin in bundle.sources["map_reports"].items():
            path = server / (city + ".json")
            path.write_bytes(Path(pin["path"]).read_bytes())
            remote_maps[city] = {"path": str(path), "sha256": sha(path)}
        sources["remote_map_reports"] = remote_maps
        return server, sources

    def build_in_place(self, bundle, sources, server, parents):
        batch = bundle.batch("D0", parents, bundle.ledger("D0"))
        result = target.build(sources, batch, bundle.work / "bundle", work=str(server))
        for row in json.loads(Path(result["upload_list"]["path"]).read_bytes())["files"]:
            remote = Path(row["remote"])
            remote.parent.mkdir(parents=True, exist_ok=True)
            remote.write_bytes(Path(row["local"]).read_bytes())
        return batch, json.loads(Path(result["plan"]["path"]).read_bytes())

    def test_worker_accepts_a_generated_request_with_its_files_in_place(self):
        if not sys.platform.startswith("linux"):
            self.skipTest("the worker's path checks are POSIX")
        with tempfile.TemporaryDirectory() as root:
            bundle = Bundle(root)
            server, sources = self.server_copy(root, bundle)
            _, plan = self.build_in_place(bundle, sources, server, [CALIBRATION[0][1]])
            job = plan["jobs"][0]
            value = json.loads(Path(job["worker_request"]["path"]).read_bytes())
            limits = value["expected_limits"]
            cutoff = worker.compute_start_cutoff(NOW + timedelta(hours=8), NOW + timedelta(hours=12), "local", -240)
            binding = worker.clock_binding_sha256(NOW + timedelta(hours=8), NOW + timedelta(hours=12), "local", -240, 300)
            with mock.patch.object(worker, "WORK_ROOT", str(server)):
                work, attempt, role_dir, computed = worker.validate_request(
                    value, limits, cutoff.isoformat(), plan["stat_report"]["sha256"],
                    plan["map_reports"]["boston"]["sha256"], binding)
            self.assertEqual(computed, cutoff)
            self.assertEqual(role_dir.name, "D0")

    def enter_worker_run(self, server, job, pattern):
        """The real worker.run up to the extraction, which is a stand-in that exits 7."""
        value = json.loads(Path(job["worker_request"]["path"]).read_bytes())
        cutoff = worker.compute_start_cutoff(NOW + timedelta(hours=8), NOW + timedelta(hours=12), "local", -240)
        binding = worker.clock_binding_sha256(NOW + timedelta(hours=8), NOW + timedelta(hours=12), "local", -240, 300)
        def process(argv, stdout, stderr, timeout, before_start=None):
            before_start()
            Path(stdout).write_bytes(b"")
            Path(stderr).write_bytes(b"")
            return 7, False, None
        pressure = lambda: {"load1": 1.0, "mem_available_kib": 16 * 1024 * 1024,
                            "io_some_avg60": 0.5, "io_full_avg60": 0.25}
        with mock.patch.object(worker, "WORK_ROOT", str(server)):
            with self.assertRaisesRegex(worker.Refused, pattern):
                worker.run(job["worker_request"]["path"], job["worker_request"]["sha256"], value["expected_limits"],
                           expected_start_cutoff=cutoff.isoformat(), expected_stat_sha=value["stat_report"]["sha256"],
                           expected_map_sha=value["map_report"]["sha256"], expected_clock_binding=binding,
                           now_fn=lambda: NOW, sleep_fn=lambda _seconds: None, pressure_fn=pressure,
                           disk_free_fn=lambda _path: 1 << 60, process_fn=process, mono_fn=lambda: 0.0,
                           handshake_fn=lambda: None)
        return Path(value["attempt_root"])

    def test_first_worker_of_a_new_batch_creates_its_directory_and_the_second_reuses_it(self):
        if not sys.platform.startswith("linux"):
            self.skipTest("the worker's path checks are POSIX")
        with tempfile.TemporaryDirectory() as root:
            bundle = Bundle(root)
            server, sources = self.server_copy(root, bundle)
            batch, plan = self.build_in_place(bundle, sources, server, [CALIBRATION[0][1], CALIBRATION[3][1]])
            batch_dir = server / "runs" / batch["batch_id"]
            self.assertFalse(batch_dir.exists())
            first = self.enter_worker_run(server, plan["jobs"][0], "exit code differs")
            self.assertEqual(first.parent, batch_dir)
            self.assertEqual(batch_dir.stat().st_mode & 0o777, 0o700)
            self.assertTrue((first / "gate_samples.json").is_file())
            second = self.enter_worker_run(server, plan["jobs"][1], "exit code differs")
            self.assertEqual(second.parent, batch_dir)
            self.assertTrue((second / "gate_samples.json").is_file())

    def test_linked_batch_directory_is_refused_before_any_attempt_exists(self):
        if not sys.platform.startswith("linux"):
            self.skipTest("the worker's path checks are POSIX")
        with tempfile.TemporaryDirectory() as root:
            bundle = Bundle(root)
            server, sources = self.server_copy(root, bundle)
            batch, plan = self.build_in_place(bundle, sources, server, [CALIBRATION[0][1]])
            other = server / "runs" / "elsewhere"
            other.mkdir()
            (server / "runs" / batch["batch_id"]).symlink_to(other)
            self.enter_worker_run(server, plan["jobs"][0], "attempt parent is not a plain directory")
            self.assertEqual(list(other.iterdir()), [])

    def refused(self, message, **changes):
        with tempfile.TemporaryDirectory() as root:
            bundle = Bundle(root)
            with self.assertRaisesRegex(target.Refused, message):
                bundle.build(changes.pop("role", "D0"), changes.pop("parents", [CALIBRATION[0][1]]), **changes)
            self.assertFalse((bundle.work / "bundle").exists())

    def test_b_is_never_buildable(self):
        self.refused("B is never buildable", role="B")

    def test_batch_role_b_is_refused_even_with_a_valid_ledger(self):
        with tempfile.TemporaryDirectory() as root:
            bundle = Bundle(root)
            batch = bundle.batch("B", [CALIBRATION[0][1]], bundle.ledger("D0"))
            with self.assertRaisesRegex(target.Refused, "B is never buildable"):
                target.build(bundle.sources, batch, bundle.work / "bundle")
            self.assertFalse((bundle.work / "bundle").exists())

    def test_parent_of_another_role_is_refused(self):
        self.refused("outside the selected frozen role", parents=[CALIBRATION[1][1]])

    def test_unsafe_batch_id_is_refused(self):
        self.refused("batch id", batch_id="a;b")

    def test_parent_already_started_is_refused(self):
        with tempfile.TemporaryDirectory() as root:
            bundle = Bundle(root)
            ledger = bundle.ledger("D0")
            parent = CALIBRATION[0][1]
            ledger_dir = Path(ledger["path"]).parent
            change = {"schema": "skillformer_extraction_ledger_transition_v2", "contract_id": driver.CONTRACT,
                      "role": "D0", "parent_log": parent, "from_state": "NOT_STARTED", "to_state": "RUNNING",
                      "attempt_id": "x", "occurred_at_utc": NOW.isoformat(), "request_sha256": "a" * 64,
                      "policy_sha256": "c" * 64, "record": None, "retry_approval": None}
            current, current_sha = driver.apply_transition(ledger["path"], ledger["sha256"], change, ledger_dir)
            batch = bundle.batch("D0", [parent], {"path": str(current), "sha256": current_sha})
            with self.assertRaisesRegex(target.Refused, "not NOT_STARTED"):
                target.build(bundle.sources, batch, bundle.work / "bundle")

    def test_server_and_local_report_must_be_the_same_bytes(self):
        with tempfile.TemporaryDirectory() as root:
            bundle = Bundle(root)
            bundle.sources["remote_stat_report"]["sha256"] = "0" * 64
            with self.assertRaisesRegex(target.Refused, "stat report SHA differ"):
                bundle.build("D0", [CALIBRATION[0][1]])

    def test_unsafe_remote_tool_path_is_refused(self):
        with tempfile.TemporaryDirectory() as root:
            bundle = Bundle(root)
            bundle.sources["remote_tools"]["worker"]["path"] = WORK + "/tools/x;y.py"
            with self.assertRaisesRegex(target.Refused, "safe path"):
                bundle.build("D0", [CALIBRATION[0][1]])

    def test_output_directory_must_be_new(self):
        with tempfile.TemporaryDirectory() as root:
            bundle = Bundle(root)
            (bundle.work / "bundle").mkdir()
            with self.assertRaisesRegex(target.Refused, "must be new"):
                bundle.build("D0", [CALIBRATION[0][1]])

    def test_batch_limits_use_the_batch_rule_not_the_first_d0_value(self):
        with tempfile.TemporaryDirectory() as root:
            bundle = Bundle(root)
            parent = CALIBRATION[0][1]
            result, output = bundle.build("D0", [parent])
            request = json.loads((output / parent / "extraction_request.json").read_bytes())
            grid = 34
            self.assertEqual(request["max_records"], grid + max(8, (5 * grid + 99) // 100))
            policy = json.loads((output / parent / "control_policy.json").read_bytes())
            self.assertEqual(policy["candidate_status"], target.CANDIDATE_STATUS)
            self.assertEqual(policy["formal_data_extraction"]["request_sha256"],
                             sha(output / parent / "extraction_request.json"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
