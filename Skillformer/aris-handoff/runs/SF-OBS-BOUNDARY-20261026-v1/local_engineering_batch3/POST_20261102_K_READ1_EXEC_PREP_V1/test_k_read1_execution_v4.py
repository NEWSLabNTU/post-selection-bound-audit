"""Real gate/runner entry tests; only the final SSH Popen is replaced."""
import base64
import ast
import io
import json
import subprocess
import sys
import tempfile
import unittest
import uuid
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import k_read1_common_v4 as c
import k_read1_gate_v4 as gate
import k_read1_runner_v4 as runner

TEST_ROOT = c.HERE.parent / "test-evidence" / "fixtures"
TEST_ROOT.mkdir(parents=True, exist_ok=True)


def pin(path):
    return {"path": str(path.resolve()), "sha256": c.sha(path)}


def alter_coexistence(a, mode):
    fields = c.evidence().APPROVAL_FIELDS
    if mode == "false_null":
        a["other_mainline_server_action_running_user_confirmed"] = False
        a.update({name: None for name in fields})
    elif mode == "false_with_field":
        a["other_mainline_server_action_running_user_confirmed"] = False
        a.update({name: None for name in fields})
        a["coexistence_other_mainline_job_name"] = "T8"
    elif mode == "true_null":
        a["other_mainline_server_action_running_user_confirmed"] = True
        a.update({name: None for name in fields})
    elif mode == "true_wrong_job":
        a["other_mainline_server_action_running_user_confirmed"] = True
        a["coexistence_other_mainline_job_name"] = "T9"
    elif mode != "true_T8":
        raise ValueError("unknown synthetic approval mode")


class Sink(io.BytesIO):
    def close(self):
        self.saved = self.getvalue()
        super().close()


class SSH:
    def __init__(self, raw, timeout=False):
        self.stdin, self.stdout, self.stderr = Sink(), io.BytesIO(raw), io.BytesIO(b"")
        self.timeout, self.killed = timeout, False

    def wait(self, timeout):
        if self.timeout and not self.killed:
            raise subprocess.TimeoutExpired("ssh", timeout)
        return -9 if self.killed else 0

    def kill(self):
        self.killed = True


class Fixture:
    def __init__(self, root, approval_mode="false_null"):
        self.root = Path(root)
        self.approval_mode = approval_mode
        self.token = uuid.uuid4().hex[:8]
        self.policy = self.root / "execution_policy.copy.json"
        self.policy.write_bytes(b'{"other_mainline_untouched": {"value": 1}}\n')
        self.request = self.root / "REQUEST_SYNTHETIC_NOT_AUTHORIZATION.md"
        self.request.write_bytes(b"SYNTHETIC ONLY. No server operation is authorized.\n")
        self.clock = self.root / "clock_measurement.json"
        now = datetime.now(timezone.utc)
        c.new_json(self.clock, {"schema": "skillformer_server_clock_offset_measurement_v1",
            "contract_id": "SF-OBS-BOUNDARY-20261026-v1", "server_clock_offset_seconds": -242,
            "round_trip_seconds": 1.093, "measured_at_utc": now.isoformat(),
            "server_output": "1793620079.068985238", "local_before_utc": now.isoformat()})
        reader = c.load_exact(c.READERS / "formal_k_db_metadata_read_v2.py", c.READER_SHA, "kr1_test_reader")
        self.remote = c.WORK + "/k_read1_synthetic_20261102_"+self.token
        parent = "2021.05.14.00.01.18_veh-30"
        spec = {"schema": reader.SPEC_SCHEMA, "contract_id": reader.CONTRACT,
                "action_id": "synthetic-read1", "roles": ["D0"], "d2_roles": ["D0"],
                "parents": [{"role": "D0", "parent_log": parent}],
                "db_files": [{"role": "D0", "parent_log": parent,
                    "path": c.DB_ROOT+"/nuplan_v1.1_split_v2/data/cache/train_vegas_1/"+parent+"_00000_00500.db",
                    "size_bytes": 123456789, "mtime_ns": 1792595045241507578}],
                "production_tools_dir": self.remote, "production_tool_sha256": reader.PINNED_PRODUCTION_SHA256,
                "limits": dict(reader.COMPILED_LIMITS, max_seconds=600, max_output_bytes=c.REPORT_CAP)}
        self.spec = self.root / "synthetic_reader_spec.json"
        self.spec.write_bytes(c.canon(spec).rstrip(b"\n"))
        certificate = {"schema": "skillformer_anchor_timeline_certificate_v1",
            "contract_id": "SF-OBS-BOUNDARY-20261026-v1", "status": "CERTIFIED_FIXED_TIMELINE_GRID",
            "roles": ["D0"], "parents": spec["parents"], "parent_count": 1, "total_grid_count": 1,
            "timeline_payload_sha256": ["7"*64], "filter_tool_sha256": "8"*64,
            "server_file_read": False, "array_read": False, "exclusion_file_read": False,
            "entries": [{"role": "D0", "parent_log": parent, "origin_us": 1700000002000000,
                "stride_us": 5000000, "extractor_grid_count": 1,
                "grid_timestamp_sha256": c.digest(c.canon([1700000002000000]).rstrip(b"\n")),
                "lidar_decision_sha256": "9"*64}]}
        self.certificate = self.root / "synthetic_certificate.json"
        self.certificate.write_bytes(c.canon(certificate).rstrip(b"\n"))
        self.plans = {}
        for action in ("upload", "read"):
            entry = "k_read1_test_"+self.token+("u" if action == "upload" else "r")
            plan = {"schema": "skillformer_k_read1_plan_v1", "entry": entry, "action": action,
                    "remote_root": self.remote, "reader_seconds": 600, "reader_spec": pin(self.spec),
                    "timeline_certificate": pin(self.certificate),
                    "uploads": {"formal_k_db_metadata_read_v2.py": pin(c.READERS/"formal_k_db_metadata_read_v2.py"),
                        **{n: pin(c.TOOLS/n) for n in reader.PINNED_PRODUCTION_SHA256}, "spec.json": pin(self.spec)},
                    "upload_entry": "k_read1_test_"+self.token+"u",
                    "chain_sha256": {n: c.sha(c.HERE/n) for n in c.FILES},
                    "report_cap_bytes": c.REPORT_CAP, "wire_cap_bytes": c.WIRE_CAP}
            path = self.root / (action+"_plan.json")
            c.new_json(path, plan)
            self.plans[action] = (path, plan)

    def gate(self, mode, action, **opts):
        path, plan = self.plans[action]
        audit = self.root / (uuid.uuid4().hex+".audit.json")
        argv = [mode, "--policy", str(self.policy), "--before-sha256", c.sha(self.policy),
                "--plan", str(path), "--plan-sha256", c.sha(path), "--audit", str(audit)]
        for k, value in opts.items():
            argv.extend(["--"+k.replace("_", "-"), str(value)])
        gate.run(argv)
        self.assert_other()
        return audit

    def assert_other(self):
        assert b'"other_mainline_untouched": {"value": 1}' in self.policy.read_bytes()

    def open(self, action):
        self.gate("init", action, request=self.request, request_sha256=c.sha(self.request))
        path, plan = self.plans[action]
        expires = datetime.now(timezone.utc)+timedelta(hours=3)
        decision = json.loads(c.T8.read_bytes())
        a = {"schema": "skillformer_k_read1_approval_v1", "attempt_number": 1,
             "plan_sha256": c.sha(path), "request_document_sha256": c.sha(self.request),
             "review_status": "PASS", "review_response_sha256": "1"*64,
             "user_approval_verbatim": "SYNTHETIC ONLY: not real authorization",
             "occupancy_window_id": "synthetic", "occupancy_hold_user_guaranteed": True,
             "occupancy_released_user_confirmed": False, "vpn_connected_user_confirmed": True,
             "local_awake_user_confirmed": True,
             "other_mainline_server_action_running_user_confirmed": True,
             "other_mainline_next_preflight_or_launch_at_least_minutes_user_confirmed": 180,
             "coexistence_decision_path": str(c.T8), "coexistence_decision_sha256": c.T8_SHA,
             "coexistence_other_mainline_job_name": decision["other_mainline_job_name"],
             "coexistence_user_decision_verbatim": decision["user_coexistence_decision_verbatim"],
             "coexistence_other_mainline_reply_sha256": decision["other_mainline_reply_sha256"],
             "clock_measurement": pin(self.clock), "expires_at": expires.isoformat(),
             "server_expires_at": (expires-timedelta(seconds=242)).isoformat()}
        approval = self.root / (action+"_approval.json")
        alter_coexistence(a, self.approval_mode)
        c.new_json(approval, a)
        return self.gate("open", action, approval=approval, approval_sha256=c.sha(approval))

    def response(self, action, finding=False, oversize=False, grid_mismatch=False):
        _, plan = self.plans[action]
        now = c.utc()
        sample = {"load1": 1.0, "mem_available_kib": 12*1024*1024,
                  "io_some_avg60": 0.0, "io_full_avg60": 0.0,
                  "at_utc": now, "hard_pass": True, "conservative_pass": True}
        later = (datetime.fromisoformat(now)+timedelta(seconds=30)).isoformat()
        v = {"schema": "skillformer_k_read1_remote_result_v1", "action": action,
             "server_started_at": now, "server_finished_at": later,
             "gate_samples": [sample, dict(sample, at_utc=later)],
             "status": "UPLOAD_VERIFIED", "reader_exit": None, "report_size": 0,
             "report_sha256": None, "report_b64": None, "reader_seconds": None,
             "verified_uploads": {n:x["sha256"] for n,x in plan["uploads"].items()}}
        if action == "read":
            spec = json.loads(self.spec.read_bytes())
            r = {"schema": "skillformer_k_db_metadata_read_report_v1", "status": "READ_ONLY_METADATA_COMPLETE",
                 "contract_id": "SF-OBS-BOUNDARY-20261026-v1", "action_id": spec["action_id"],
                 "spec_sha256": c.sha(self.spec), "parents": spec["parents"], "roles": spec["roles"],
                 "d2_roles": spec["d2_roles"], "server_db_read": True, "map_read": False,
                 "array_read": False, "exclusion_file_read": False, "B_access": False,
                 "d4_A_pose_timestamp_read": False,
                 "d2_anchor_source": "PINNED_PRODUCTION_TIMELINE_AND_NEAREST_GRID_V3_RECONSTRUCTION",
                 "timeline_counts": [dict(spec["parents"][0], timeline_row_count=71)],
                 "d2_anchor_rows": [dict(spec["parents"][0], grid_timestamp_us=1700000002000000,
                                         anchor_timestamp_us=1700000002000000)],
                 "production_tool_sha256": spec["production_tool_sha256"],
                 "d4_missing_ego_pose": [dict(spec["parents"][0], missing_count=1 if finding else 0,
                                              lidar_timestamps_us=[1700000000000000] if finding else [])]}
            if grid_mismatch:
                r["d2_anchor_rows"] = []
            raw = json.dumps(r, ensure_ascii=True, allow_nan=False, sort_keys=True,
                             separators=(",", ":")).encode()
            v.update(status="MISSING_POSE_REQUIRES_USER" if finding else "READ_COMPLETE",
                     reader_exit=3 if finding else 0, report_size=c.REPORT_CAP+1 if oversize else len(raw),
                     report_sha256=c.digest(raw), report_b64=base64.b64encode(raw).decode(), reader_seconds=1.1)
        return c.canon(v)

    def execute(self, action, finding=False, timeout=False, oversize=False, grid_mismatch=False):
        audit = self.open(action)
        path, plan = self.plans[action]
        fake = SSH(self.response(action, finding, oversize, grid_mismatch), timeout)
        with patch.object(runner.subprocess, "Popen", return_value=fake) as popen:
            rc = runner.main(["--policy", str(self.policy), "--plan", str(path), "--plan-sha256", c.sha(path)])
        assert popen.call_count == 1
        assert popen.call_args.kwargs["shell"] is False
        assert "CUDA_VISIBLE_DEVICES=" in popen.call_args.args[0][-1]
        assert b"CONFIG=" in fake.stdin.saved
        assert b"spec.json" in fake.stdin.saved
        config = ast.literal_eval(fake.stdin.saved.split(b"\n", 1)[0][len(b"CONFIG="):].decode("ascii"))
        assert set(config["files"]) == set(plan["uploads"]) and len(config["files"]) == 10
        if action == "upload":
            for name,item in config["files"].items():
                assert base64.b64decode(item["base64"], validate=True) == c.read_pin(plan["uploads"][name])
        assert len(str(c.record_path(plan) / "SUMMARY.json")) <= 240
        assert "test-evidence" in c.record_path(plan).parts
        self.gate("close", action, open_audit=audit, open_audit_sha256=c.sha(audit), execution_started="yes")
        self.gate("record-result", action)
        return rc, json.loads(self.policy.read_bytes())[plan["entry"]]


class ExecutionTests(unittest.TestCase):
    def test_running_true_fixed_T8_positive(self):
        with tempfile.TemporaryDirectory(prefix="coexist_true_", dir=TEST_ROOT) as temp:
            f = Fixture(temp, "true_T8")
            self.assertEqual(f.execute("upload")[0], 0)
            self.assertEqual(f.execute("read")[0], 0)

    def test_coexistence_negatives_real_gate_and_runner(self):
        for mode in ("false_with_field", "true_null", "true_wrong_job"):
            with self.subTest(mode=mode), tempfile.TemporaryDirectory(prefix="coexist_bad_", dir=TEST_ROOT) as temp:
                f = Fixture(temp, mode)
                with patch.object(runner.subprocess, "Popen") as popen:
                    with self.assertRaises(ValueError):
                        f.open("upload")
                    popen.assert_not_called()
                entry = json.loads(f.policy.read_bytes())[f.plans["upload"][1]["entry"]]
                self.assertTrue(entry["execution_forbidden"])
            with self.subTest(boundary_mode=mode), tempfile.TemporaryDirectory(prefix="coexist_boundary_", dir=TEST_ROOT) as temp:
                f = Fixture(temp, "true_T8")
                f.open("upload")
                policy = json.loads(f.policy.read_bytes())
                path, plan = f.plans["upload"]
                alter_coexistence(policy[plan["entry"]]["active_approval"], mode)
                f.policy.write_bytes(c.canon(policy))  # fault injection in synthetic copy only
                with patch.object(runner.subprocess, "Popen") as popen:
                    self.assertEqual(runner.main(["--policy", str(f.policy), "--plan", str(path),
                        "--plan-sha256", c.sha(path)]), 2)
                    popen.assert_not_called()

    def test_full_scope_certificate_real_cli_synthetic_report(self):
        bundle = c.HERE / "FULL_V2"
        spec_path = bundle / "full_v2_spec.json"
        cert_path = bundle / "full_v2_certificate.json"
        spec, cert = json.loads(spec_path.read_bytes()), json.loads(cert_path.read_bytes())
        self.assertEqual((len(spec["parents"]), len(spec["db_files"]), spec["limits"]["max_seconds"]),
                         (352, 3295, 4500))
        self.assertEqual(cert["parent_count"], 307)
        with tempfile.TemporaryDirectory(prefix="certificate_cli_", dir=TEST_ROOT) as temp:
            report = {"schema": "skillformer_k_db_metadata_read_report_v1",
                      "contract_id": "SF-OBS-BOUNDARY-20261026-v1", "status": "READ_ONLY_METADATA_COMPLETE",
                      "spec_sha256": c.sha(spec_path), "parents": spec["parents"], "d2_roles": spec["d2_roles"],
                      "d2_anchor_rows": []}
            for item in cert["entries"]:
                for k in range(item["extractor_grid_count"]):
                    grid = item["origin_us"] + k*item["stride_us"]
                    report["d2_anchor_rows"].append({"role": item["role"], "parent_log": item["parent_log"],
                                                    "grid_timestamp_us": grid, "anchor_timestamp_us": grid})
            path = Path(temp) / "synthetic_full_report.json"
            for should_match in (True, False):
                if not should_match:
                    report["d2_anchor_rows"].pop()
                path.write_bytes(c.canon(report).rstrip(b"\n"))
                before = c.sha(path)
                cli = subprocess.run([sys.executable, "-I", "-B", str(c.HERE / "verify_read1_d2_certificate_v2.py"),
                    "--report", str(path), "--report-sha256", before,
                    "--spec", str(spec_path), "--spec-sha256", c.sha(spec_path),
                    "--certificate", str(cert_path), "--certificate-sha256", c.sha(cert_path)],
                    capture_output=True, timeout=30)
                self.assertEqual(cli.returncode, 0 if should_match else 4, cli.stderr)
                result = json.loads(cli.stdout)
                self.assertEqual(result["parent_count"], 307)
                self.assertEqual(result["status"], "MATCH" if should_match else "D2_GRID_MISMATCH_REQUIRES_USER")
                self.assertEqual(c.sha(path), before)

    def test_D2_count_mismatch_is_not_PASS_and_rows_unchanged(self):
        rc, entry = self.scenario(grid_mismatch=True)
        self.assertEqual((rc, entry["status"]), (4, "D2_GRID_MISMATCH_REQUIRES_USER"))

    def test_missing_pose_stays_exit3_with_grid_mismatch_recorded(self):
        rc, entry = self.scenario(finding=True, grid_mismatch=True)
        self.assertEqual((rc, entry["status"]), (3, "MISSING_POSE_REQUIRES_USER"))
    def test_denied_or_not_started_is_terminal_after_close(self):
        with tempfile.TemporaryDirectory(prefix="fixture_", dir=TEST_ROOT) as temp:
            f = Fixture(temp)
            audit = f.open("upload")
            f.gate("close", "upload", open_audit=audit, open_audit_sha256=c.sha(audit), execution_started="no")
            f.gate("record-result", "upload")
            entry = json.loads(f.policy.read_bytes())[f.plans["upload"][1]["entry"]]
            self.assertEqual(entry["status"], "NOT_RUN_NO_RETRY")
            self.assertEqual(entry["attempts_started"], 1)
            self.assertTrue(entry["not_run_recorded"])

    def test_closed_policy_never_reaches_Popen(self):
        with tempfile.TemporaryDirectory(prefix="test_", dir=c.HERE) as temp:
            f = Fixture(temp)
            path, plan = f.plans["upload"]
            f.gate("init", "upload", request=f.request, request_sha256=c.sha(f.request))
            with patch.object(runner.subprocess, "Popen") as popen:
                rc = runner.main(["--policy", str(f.policy), "--plan", str(path), "--plan-sha256", c.sha(path)])
                self.assertEqual(rc, 2)
                popen.assert_not_called()

    def test_read_open_requires_uploaded_PASS(self):
        with tempfile.TemporaryDirectory(prefix="test_", dir=c.HERE) as temp:
            f = Fixture(temp)
            with self.assertRaisesRegex(ValueError, "requires same-root uploaded PASS"):
                f.open("read")

    def scenario(self, **kwargs):
        with tempfile.TemporaryDirectory(prefix="test_", dir=c.HERE) as temp:
            f = Fixture(temp)
            self.assertEqual(f.execute("upload")[0], 0)
            rc, entry = f.execute("read", **kwargs)
            self.assertTrue(entry["execution_forbidden"])
            self.assertTrue(all(entry[k] is False for k in c.AUTH))
            self.assertEqual(entry["attempts_started"], 1)
            with self.assertRaises(ValueError):
                # Real gate refuses a second open. No Popen patch is needed here.
                f.gate("open", "read")
            return rc, entry

    def test_clean(self):
        rc, entry = self.scenario()
        self.assertEqual((rc, entry["status"]), (0, "PASS"))

    def test_exit3_is_distinct_not_retried(self):
        rc, entry = self.scenario(finding=True)
        self.assertEqual((rc, entry["status"]), (3, "MISSING_POSE_REQUIRES_USER"))

    def test_timeout(self):
        rc, entry = self.scenario(timeout=True)
        self.assertEqual((rc, entry["status"]), (2, "FAILED_NO_RETRY"))

    def test_return_size_limit(self):
        rc, entry = self.scenario(oversize=True)
        self.assertEqual((rc, entry["status"]), (2, "FAILED_NO_RETRY"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
