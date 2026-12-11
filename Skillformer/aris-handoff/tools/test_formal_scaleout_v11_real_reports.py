"""Driver v11 plan validation against the real accepted reports.

Uses only local copies already on this machine: parents.csv, the accepted stat
report and the four map reports read back with triple SHA.  No server connection,
DB, map, array or label is opened.  The ledger, policy and clock record are synthetic.
"""
from __future__ import annotations

import hashlib
import json
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

import formal_extraction_ledger_v2 as ledger_v2
import formal_scaleout_driver_v11 as target
import formal_scaleout_remote_worker_v11 as worker
from formal_frozen_parents_v1 import load_frozen_parents, role_parents


HANDOFF = Path(__file__).resolve().parents[1]
BATCH = HANDOFF / "runs" / "SF-OBS-BOUNDARY-20261026-v1" / "local_engineering_batch3"
PREP = BATCH / "POST_REVIEW_100_EVIDENCE_ACTIONS_REPAIR_20261031"
OLD = BATCH / "POST_REVIEW_099_EVIDENCE_ACTIONS_PREPARATION_20261031"
STAT = (BATCH / "POST_REVIEW_091_SCALEOUT_PREPARATION_20261031" /
        "FULL_STAT_EXECUTE_V2_ATTEMPT3" / "001_full_stat.stdout.bin")
PARENTS = HANDOFF / "runs" / "SF-OBS-BOUNDARY-20261026-v1" / "roles" / "role_allocation_run03" / "parents.csv"
PARENTS_SHA = "ff525b696b2e1cae5876a0576ba560f8c578712e47b5f44ac4bcf67b1424b4ca"
STAT_SHA = "b2de1b37e88bf7b2b3f3d4622d6c2e98a8a8f340114728c0d2cf0d17a46019d6"
NOW = datetime(2026, 10, 31, 8, 0, 0, tzinfo=timezone.utc)
CITIES = {
    "singapore": (1, "2021.09.10.07.07.06_veh-49", "f93a8f18edd9c048088251f876fa31ec50ae0e8e585fb4fa4a43188054599e30",
                  "MAP_RECHECK_REQUEST_V4_SINGAPORE_20261031.json"),
    "boston": (2, "2021.09.07.15.28.24_veh-40", "4ae0a60f425fe2fd3746292b9674e5800c5fb023479bcd0e1b7eba6f0f8be30e",
               "MAP_RECHECK_REQUEST_V4_BOSTON_20261031.json"),
    "pittsburgh": (3, "2021.09.03.17.40.20_veh-42", "e65d63eb4b50652f23cb91728e8941604adb9a4f295a05ebdc905f0bd8f2801d",
                   "MAP_RECHECK_REQUEST_V4_PITTSBURGH_20261031.json"),
    "las_vegas": (4, "2021.05.14.18.15.19_veh-35", "9cb106840284f3f2ad5a1236b6f66cb40a1d8931e841f94bfc13683034f876ff",
                  "MAP_RECHECK_REQUEST_V4_LAS_VEGAS_20261031.json"),
}


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def report_body(attempt):
    raw = (PREP / ("SCALEOUT_EVIDENCE_MAP_REPORTS_READBACK_ATTEMPT%d" % attempt) /
           "001_readback.stdout.bin").read_bytes()
    first = raw.find(b"\n")
    second = raw.find(b"\n", first + 1)
    return raw[second + 1:]


class RealReportValidationTests(unittest.TestCase):
    def build(self, root):
        work = Path(root).resolve() / "work"
        (work / "controls").mkdir(parents=True)
        (work / "evidence").mkdir()
        parents = work / "controls" / "parents.csv"
        parents.write_bytes(PARENTS.read_bytes())
        parents_pin = {"path": str(parents), "sha256": sha(parents)}
        self.assertEqual(parents_pin["sha256"], PARENTS_SHA)
        self.assertEqual(sha(STAT), STAT_SHA)
        map_pins = {}
        for city, (attempt, _, report_sha, _) in CITIES.items():
            path = work / "evidence" / (city + "_map_report.json")
            path.write_bytes(report_body(attempt))
            self.assertEqual(sha(path), report_sha)
            map_pins[city] = {"path": str(path), "sha256": report_sha}
        frozen = load_frozen_parents(parents_pin, str(work), target.require)
        ledger_dir = work / "ledgers"
        ledger_dir.mkdir()
        plan_file = ledger_dir / "ledger_plan.json"
        plan_file.write_bytes(target.canonical({
            "schema": "skillformer_extraction_ledger_plan_v2", "contract_id": target.CONTRACT,
            "role": "D0", "freeze_sha256": "e" * 64, "parents_sha256": PARENTS_SHA,
            "parents": role_parents(frozen, "D0"), "created_at_utc": NOW.isoformat()}))
        ledger = ledger_dir / "ledger_revision_000000.json"
        ledger_v2.init(str(plan_file), sha(plan_file), str(ledger))
        clock = work / "evidence" / "clock.json"
        clock.write_bytes(target.canonical({
            "schema": "skillformer_server_clock_offset_measurement_v1",
            "contract_id": target.CONTRACT, "server_clock_offset_seconds": -240,
            "round_trip_seconds": 1.0,
            "measured_at_utc": (NOW - timedelta(minutes=5)).isoformat(),
            "server_output": "%d.000000000" % (int((NOW - timedelta(minutes=5) - datetime(
                1970, 1, 1, tzinfo=timezone.utc)).total_seconds()) - 240),
            "local_before_utc": (NOW - timedelta(minutes=5, seconds=0.5)).isoformat()}))
        jobs = [{"parent_log": row[1], "attempt_id": "synthetic-" + city,
                 "request_sha256": "a" * 64, "policy_sha256": "c" * 64,
                 "worker_request": {"path": target.transport.WORK + "/runs/%s.json" % city,
                                    "sha256": "7" * 64}} for city, row in CITIES.items()]
        plan = {"schema": "skillformer_scaleout_batch_plan_v6", "contract_id": target.CONTRACT,
                "role": "D0", "work_root": str(work), "parents_csv": parents_pin,
                "freeze_sha256": "e" * 64, "stat_report": {"path": str(STAT), "sha256": STAT_SHA},
                "map_reports": map_pins, "role_ledger": {"path": str(ledger), "sha256": sha(ledger)},
                "jobs": jobs, "gates": target.GATE_VALUES,
                "true_start_deadline_utc": (NOW + timedelta(hours=8)).isoformat(),
                "true_next_mainline_action_utc": (NOW + timedelta(hours=2)).isoformat(),
                "mainline_time_clock_basis": "server", "server_clock_offset_seconds": -240,
                "clock_safety_margin_seconds": 300,
                "clock_offset_measurement": {"path": str(clock), "sha256": sha(clock)},
                "remote_worker": {"python": target.transport.WORK + "/env/sf_server_cu128/bin/python",
                                  "path": target.transport.WORK + "/tools/worker.py", "sha256": "6" * 64},
                "disk_reserve_bytes": 8 * target.GIB, "created_at_utc": NOW.isoformat()}
        plan_file = work / "controls" / "plan.json"
        plan_file.write_bytes(target.canonical(plan))
        entry = {"batch_driver_execution_authorized": True, "formal_extraction_authorized": True,
                 "real_data_read_authorized": True, "server_write_authorized": True,
                 "execution_forbidden": False, "approved_plan_sha256": sha(plan_file),
                 "approved_driver_sha256": sha(target.__file__),
                 "approved_ledger_v2_sha256": sha(ledger_v2.__file__), "approved_role": "D0",
                 "B_access_authorized": False, "mini_read_authorized": False,
                 "installation_authorized": False, "gpu_authorized": False,
                 "loader_execution_authorized": False, "model_execution_authorized": False,
                 "scientific_analysis_authorized": False, "automatic_retry_authorized": False,
                 "automatic_cleanup_authorized": False}
        policy = work / "controls" / "synthetic_policy.json"
        policy.write_bytes(json.dumps({"batch": entry}).encode())
        return plan, sha(plan_file), policy

    def test_real_reports_validate_and_derive_the_map_recheck_sizes(self):
        with tempfile.TemporaryDirectory() as root:
            plan, plan_sha, policy = self.build(root)
            result = target.validate_plan(plan, plan_sha, str(policy), sha(policy), "batch", NOW)
        self.assertEqual(len(result["limits"]), 4)
        for city, (_, parent, report_sha, request_name) in CITIES.items():
            request = json.loads((OLD / request_name).read_bytes())
            limits = result["limits"][parent]
            shard_bytes = sum(row["size_bytes"] for row in request["db_files"])
            self.assertEqual(limits["shard_bytes"], shard_bytes, city)
            self.assertEqual(limits["map_bytes"], request["map_file"]["size_bytes"], city)
            self.assertEqual(result["map_shas"][parent], report_sha, city)
        self.assertEqual(
            result["cutoff"], NOW + timedelta(hours=2, seconds=240 - 2880 - 300))

    def test_real_first_d0_request_matches_the_real_stat_and_map_reports(self):
        # The accepted first D0 extraction request, checked by the worker's own comparison.
        request = json.loads((BATCH / "FIRST_D0_PREP_20261030" / "server_requests_20261030" /
                              "FIRST_D0_EXTRACTION_REQUEST_V1_20261031.json").read_bytes())
        parent = "2021.05.14.00.01.18_veh-30"
        stat = json.loads(STAT.read_bytes())
        map_report = json.loads(report_body(4))
        frozen = load_frozen_parents({"path": str(PARENTS), "sha256": PARENTS_SHA},
                                     str(HANDOFF), target.require)
        row = next(item for item in stat["parents"] if item["parent_log"] == parent)
        limits = target.derive_limits("D0", frozen[parent]["grid_points"], row["total_size_bytes"],
                                      map_report["map"]["size_bytes"])
        # The first D0 request capped records at the exact grid count, 248.  The batch rule adds
        # the fixed margin, so a batch request must carry 261; the equality is about the batch.
        self.assertEqual(request["max_records"], frozen[parent]["grid_points"])
        self.assertEqual(limits["max_records"], 261)
        with self.assertRaisesRegex(worker.Refused, "record limit"):
            worker.validate_scope_against_reports(request, stat, map_report, "D0", parent, limits)
        limits = dict(limits, max_records=request["max_records"])
        self.assertEqual((limits["shard_bytes"], limits["map_bytes"]), (765145088, 523767808))
        worker.validate_scope_against_reports(request, stat, map_report, "D0", parent, limits)
        other = dict(request, db_files=[dict(request["db_files"][0], path="/other/same_size.db")]
                     + request["db_files"][1:])
        with self.assertRaisesRegex(worker.Refused, "DB files differ"):
            worker.validate_scope_against_reports(other, stat, map_report, "D0", parent, limits)

    def test_v3_path_comparison_would_have_refused_the_real_reports(self):
        with tempfile.TemporaryDirectory() as root:
            plan, _, _ = self.build(root)
            stat = json.loads(STAT.read_bytes())
            self.assertNotEqual(stat["parents_csv"], plan["parents_csv"])
            self.assertEqual(stat["parents_csv"]["sha256"], plan["parents_csv"]["sha256"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
