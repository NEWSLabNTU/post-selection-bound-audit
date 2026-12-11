"""Synthetic real-entry tests for the K D2/D4 reader and D1 adapter."""
from __future__ import annotations

import hashlib
import json
import os
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
TOOLS = ROOT / "aris-handoff" / "tools"
PREP = HERE.parent / "POST_20261102_K_PREP_TOOLS_V1"
DB_TOOL = HERE / "formal_k_db_metadata_read_v2.py"
ADAPTER = HERE / "formal_d1_identity_exclusion_adapter_v1.py"
ASSEMBLER = HERE / "formal_anchor_inventory_assemble_v3.py"
ASSEMBLER_V1 = PREP / "formal_anchor_inventory_assemble_v1.py"
COMPARATOR = PREP / "formal_anchor_rule_compare_v2.py"
CERT_TOOL = PREP / "formal_anchor_timeline_certificate_v1.py"
PROXY_TOOL = HERE / "formal_lidar_proxy_build_v1.py"
PRODUCTION = {
    "formal_data_boundary_v3.py", "formal_data_extract_v3.py",
    "formal_data_load_v3.py", "formal_data_supervisor_v3.py",
    "formal_nuplan_processor_v3.py", "formal_nuplan_source_v3.py",
    "formal_nuplan_sql_v3.py", "formal_time_grid_v3.py",
}
PARENTS = {"D0": "2021.05.14.00.00.00_veh-1",
           "V0": "2021.05.14.00.00.01_veh-2"}

sys.path.insert(0, str(TOOLS))
import formal_data_boundary_v3 as boundary  # noqa: E402
import formal_data_store_v5 as store  # noqa: E402
import test_formal_a_lidar_filter_v3 as filter_fixtures  # noqa: E402


def canon(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=True, allow_nan=False,
                      separators=(",", ":")).encode()


def sha(data_or_path):
    if isinstance(data_or_path, Path):
        return hashlib.sha256(data_or_path.read_bytes()).hexdigest()
    return hashlib.sha256(data_or_path).hexdigest()


def put(path, value, *, lf=False):
    raw = (boundary.canonical(value) if lf else canon(value))
    path.write_bytes(raw)
    return {"path": str(path.resolve()), "sha256": sha(raw)}


def run_entry(tool, spec_path, *, expected=0):
    completed = subprocess.run(
        [sys.executable, str(tool), "--spec", str(spec_path.resolve()),
         "--spec-sha256", sha(spec_path)],
        cwd=str(ROOT), capture_output=True, timeout=30)
    if completed.returncode != expected:
        raise AssertionError(
            f"{tool.name} exit {completed.returncode}, expected {expected}; "
            f"stderr={completed.stderr.decode(errors='replace')}")
    return completed


def make_db(path, parent):
    con = sqlite3.connect(path)
    try:
        con.executescript("""
        CREATE TABLE log(logfile TEXT NOT NULL);
        CREATE TABLE ego_pose(token BLOB PRIMARY KEY, timestamp INTEGER NOT NULL);
        CREATE TABLE lidar_pc(token BLOB PRIMARY KEY, timestamp INTEGER NOT NULL,
                              ego_pose_token BLOB NOT NULL);
        """)
        con.execute("INSERT INTO log VALUES (?)", (parent,))
        for index, timestamp in enumerate(range(1_000_000, 8_000_001, 100_000)):
            token = index.to_bytes(8, "big")
            pose = (index + 1000).to_bytes(8, "big")
            con.execute("INSERT INTO ego_pose VALUES (?,?)", (pose, timestamp))
            con.execute("INSERT INTO lidar_pc VALUES (?,?,?)", (token, timestamp, pose))
        # D4 fault: a lidar_pc row whose foreign token has no ego_pose row.
        con.execute("INSERT INTO lidar_pc VALUES (?,?,?)",
                    (b"missing1", 8_100_000, b"no-pose1"))
        con.commit()
    finally:
        con.close()


def db_identity(role, parent, path):
    info = path.stat()
    return {"role": role, "parent_log": parent, "path": str(path.resolve()),
            "size_bytes": info.st_size, "mtime_ns": info.st_mtime_ns}


def compiled_limits(kind):
    if kind == "db":
        return {"max_seconds": 30, "max_db_files": 10, "max_parents": 10,
                "max_db_file_bytes": 2 << 20, "max_total_db_bytes": 10 << 20,
                "max_timeline_rows": 1000, "max_missing_rows": 100,
                "max_output_bytes": 1 << 20}
    if kind == "adapter":
        return {"max_seconds": 30, "max_parents": 10, "max_rows": 1000,
                "max_json_bytes": 2 << 20, "max_array_bytes": 2 << 20,
                "max_output_bytes": 2 << 20}
    return {"max_seconds": 30, "max_input_bytes": 2 << 20,
            "max_parents": 10, "max_rows": 1000,
            "max_output_bytes": 2 << 20}


class Fixture:
    def __init__(self, root):
        self.root = Path(root)
        self.parents = [{"role": role, "parent_log": PARENTS[role]}
                        for role in sorted(PARENTS)]
        self.dbs = []
        for role in sorted(PARENTS):
            path = self.root / f"{role}.db"
            make_db(path, PARENTS[role])
            self.dbs.append(db_identity(role, PARENTS[role], path))
        spec = {
            "schema": "skillformer_k_db_metadata_read_action_v2",
            "contract_id": "SF-OBS-BOUNDARY-20261026-v1",
            "action_id": "synthetic-d2-d4", "roles": ["D0", "V0"],
            "d2_roles": ["D0", "V0"], "parents": self.parents,
            "db_files": self.dbs, "production_tools_dir": str(TOOLS.resolve()),
            "production_tool_sha256": {name: sha(TOOLS / name)
                                        for name in sorted(PRODUCTION)},
            "limits": compiled_limits("db"),
        }
        self.db_spec = self.root / "db_spec.json"
        put(self.db_spec, spec)
        result = run_entry(DB_TOOL, self.db_spec, expected=3)
        self.d2_path = self.root / "d2_report.json"
        self.d2_path.write_bytes(result.stdout)
        self.d2 = json.loads(result.stdout)
        self.receipts = []
        for role in sorted(PARENTS):
            self.receipts.append(self.make_store(role, PARENTS[role]))
        adapter_spec = {
            "schema": "skillformer_d1_identity_exclusion_adapter_action_v1",
            "contract_id": "SF-OBS-BOUNDARY-20261026-v1",
            "action_id": "synthetic-d1", "roles": ["D0", "V0"],
            "parents": self.parents,
            "d2_report": {"path": str(self.d2_path.resolve()),
                          "sha256": sha(self.d2_path)},
            "accepted_parent_receipts": self.receipts,
            "limits": compiled_limits("adapter"),
        }
        self.adapter_spec = self.root / "adapter_spec.json"
        put(self.adapter_spec, adapter_spec)

    def make_store(self, role, parent):
        role_dir = self.root / ("store_" + role) / role
        (role_dir / "inputs").mkdir(parents=True)
        (role_dir / "exclusions").mkdir()
        arrays = store.empty(store.INPUT_SPEC, 1)
        anchor = 3_000_000
        identity = {"parent_log": parent, "anchor_timestamp_us": anchor}
        arrays["record_id"][0] = sha(boundary.canonical(identity))
        arrays["anchor_timestamp_us"][0] = anchor
        arrays["anchor_pose_timestamp_us"][0] = anchor
        arrays["agent_count"][0] = 1
        files = store.write_group(role_dir / "inputs" / parent, arrays, "inputs")
        exclusions = {"parent_log": parent, "exclusions": [{
            "parent_log": parent, "grid_timestamp_us": 8_000_000,
            "reason": "missing_future_grid"}], "A_future_validity": "NOT_APPLICABLE"}
        exclusion_raw = boundary.canonical(exclusions)
        exclusion_path = role_dir / "exclusions" / (parent + ".json")
        exclusion_path.write_bytes(exclusion_raw)
        common = {
            "freeze_sha256": "1" * 64,
            "control_sha256": {"freeze": "1" * 64, "parents": "2" * 64,
                               "contract": "3" * 64, "policy": "4" * 64,
                               "request": "5" * 64},
            "sampling_rule": "nearest_grid_v3",
            "code_sha256": {"formal_data_extract_v5.py": "6" * 64},
            "store": "per_parent_npy_v5", "future_validity": "D0_V0_INPUT_AND_TARGET_VALIDITY_FILTERED",
            "numpy_version": np.__version__, "processor_mapping": "synthetic-real-writer",
            "map_scope": "synthetic-real-writer", "target_validity_source": "synthetic-real-writer",
            "actual_pose_nonoverlap": "synthetic-real-writer",
        }
        manifest_raw = store.manifest_bytes("inputs", role, common, [{
            "parent_log": parent, "records": 1, "files": files,
            "exclusions_sha256": sha(exclusion_raw)}])
        manifest_path = role_dir / "inputs_manifest.json"
        manifest_path.write_bytes(manifest_raw)
        artifacts = []
        for name in sorted(files):
            path = role_dir / "inputs" / parent / (name + ".npy")
            info = path.stat()
            artifacts.append({"path": str(path), "size_bytes": info.st_size,
                              "content_sha256_from_manifest": files[name]})
        ex_info = exclusion_path.stat()
        receipt = {
            "schema": "skillformer_parent_engineering_receipt_v2",
            "contract_id": "SF-OBS-BOUNDARY-20261026-v1",
            "status": "ENGINEERING_ACCEPTED", "role": role,
            "parent_log": parent, "numeric_arrays_read_by_receipt": False,
            "role_output_dir": str(role_dir), "records": 1, "exclusion_count": 1,
            "manifests": {"inputs": {"path": str(manifest_path),
                                       "sha256": sha(manifest_raw)}},
            "exclusions": {"path": str(exclusion_path), "sha256": sha(exclusion_raw),
                           "count": 1, "size_bytes": ex_info.st_size},
            "numeric_artifacts": artifacts,
        }
        receipt_path = self.root / ("receipt_" + role + ".json")
        receipt_raw = boundary.canonical(receipt)
        receipt_path.write_bytes(receipt_raw)
        return {"role": role, "parent_log": parent, "path": str(receipt_path.resolve()),
                "sha256": sha(receipt_raw)}

    def certificate(self):
        recordings = []
        for role in sorted(PARENTS):
            parent = PARENTS[role]
            shards = [filter_fixtures.shard(parent, parent.rsplit("_", 1)[1])]
            recordings.append({"recording_id": parent, "city": filter_fixtures.CITY,
                               "shards": shards,
                               "metadata_check": filter_fixtures.reference_metadata(
                                   parent, filter_fixtures.CITY, shards),
                               "timeline": filter_fixtures.timeline(
                                   segments=[[1_000_000, 8_100_000]])})
        timeline_path = self.root / "synthetic_timeline.json"
        timeline_pin = put(timeline_path, {
            "schema": "skillformer_timeline_probe_v1",
            "contract_id": "SF-OBS-BOUNDARY-20261026-v1",
            "recordings": recordings}, lf=True)
        import formal_a_lidar_filter_v4 as filter_v4
        payload = json.loads(timeline_path.read_bytes())
        payload["schema"] = filter_v4.TIMELINE_SCHEMA
        timeline_pin = put(timeline_path, payload, lf=True)
        action = {"schema": "skillformer_anchor_timeline_certificate_action_v1",
                  "contract_id": "SF-OBS-BOUNDARY-20261026-v1",
                  "action_id": "synthetic-certificate", "roles": ["D0", "V0"],
                  "parents": self.parents, "timeline_payloads": [timeline_pin],
                  "filter_tool": {"path": str(TOOLS / "formal_a_lidar_filter_v4.py"),
                                  "sha256": sha(TOOLS / "formal_a_lidar_filter_v4.py")},
                  "limits": {"max_seconds": 30, "max_timeline_files": 4,
                             "max_timeline_file_bytes": 2 << 20,
                             "max_timeline_records": 10, "max_segments_per_parent": 10,
                             "max_parents": 10, "max_grid_rows": 1000,
                             "max_output_bytes": 2 << 20}}
        self.cert_action = self.root / "certificate_action.json"
        put(self.cert_action, action)
        path = self.root / "certificate.json"
        path.write_bytes(run_entry(CERT_TOOL, self.cert_action).stdout)
        return path

    def proxy_spec(self, certificate):
        value = {"schema": "skillformer_lidar_proxy_build_action_v1",
                 "contract_id": "SF-OBS-BOUNDARY-20261026-v1",
                 "action_id": "synthetic-proxy", "roles": ["D0", "V0"],
                 "d2_report": {"path": str(self.d2_path), "sha256": sha(self.d2_path)},
                 "timeline_certificate": {"path": str(certificate), "sha256": sha(certificate)},
                 "certificate_action": {"path": str(self.cert_action), "sha256": sha(self.cert_action)},
                 "certificate_tool": {"path": str(CERT_TOOL), "sha256": sha(CERT_TOOL)},
                 "assembler_v1": {"path": str(ASSEMBLER_V1), "sha256": sha(ASSEMBLER_V1)},
                 "limits": compiled_limits("assembler")}
        path = self.root / "proxy_spec.json"
        put(path, value)
        return path

    def assemble(self, source_path, rule, certificate):
        spec = {"schema": "skillformer_anchor_inventory_assemble_action_v3",
                "contract_id": "SF-OBS-BOUNDARY-20261026-v1",
                "action_id": "synthetic-assemble-" + rule.lower(), "rule": rule,
                "roles": ["D0", "V0"],
                "normalized_source": {"path": str(source_path.resolve()),
                                      "sha256": sha(source_path)},
                "timeline_certificate": {"path": str(certificate.resolve()),
                                         "sha256": sha(certificate)},
                "assembler_v1": {"path": str(ASSEMBLER_V1.resolve()),
                                 "sha256": sha(ASSEMBLER_V1)},
                "limits": compiled_limits("assembler")}
        path = self.root / ("assemble_" + rule.lower() + ".json")
        put(path, spec)
        return run_entry(ASSEMBLER, path)


class KReadToolsTests(unittest.TestCase):
    def test_B1_full_scope_limits_reach_first_lstat_on_real_entry(self):
        # Same frozen scope dimensions, invented identities/paths: no real
        # parents CSV, stat report or server data needs to be opened.
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            parents, shards = [], []
            for role, parent_count, shard_count in (("A", 45, 422),
                                                     ("D0", 174, 1427),
                                                     ("V0", 133, 1446)):
                names = [f"2021.05.14.00.00.00_veh-{len(parents) + i + 1}"
                         for i in range(parent_count)]
                parents.extend({"role": role, "parent_log": name} for name in names)
                for i in range(shard_count):
                    shards.append({"role": role, "parent_log": names[i % parent_count],
                                   "path": str(root / "absent_scope" / role / f"shard_{i}.db"),
                                   "size_bytes": 1000, "mtime_ns": 1000})
            self.assertEqual((len(parents), len(shards)), (352, 3295))
            parents.sort(key=lambda row: (row["role"], row["parent_log"]))
            spec = {"schema": "skillformer_k_db_metadata_read_action_v2",
                    "contract_id": "SF-OBS-BOUNDARY-20261026-v1",
                    "action_id": "full-scope-capacity-only", "roles": ["A", "D0", "V0"],
                    "d2_roles": ["D0", "V0"], "parents": parents,
                    "db_files": shards, "production_tools_dir": str(TOOLS),
                    "production_tool_sha256": {name: sha(TOOLS / name) for name in PRODUCTION},
                    "limits": dict(compiled_limits("db"), max_seconds=21600,
                                   max_db_files=4096, max_parents=512,
                                   max_timeline_rows=20_000_000)}
            path = root / "full_scope_spec.json"
            put(path, spec)
            failure = run_entry(DB_TOOL, path, expected=2)
            self.assertIn(b"absent_scope", failure.stderr)
            self.assertIn(b"shard_0.db", failure.stderr)
            self.assertNotIn(b"limit", failure.stderr)
            self.assertNotIn(b"scope differs", failure.stderr)

    def test_B2_proxy_rejects_D2_certificate_grid_mismatch_real_entry(self):
        with tempfile.TemporaryDirectory() as temp:
            fx = Fixture(temp)
            cert = fx.certificate()
            proxy_spec = fx.proxy_spec(cert)
            report = json.loads(fx.d2_path.read_bytes())
            report["d2_anchor_rows"][0]["grid_timestamp_us"] += 1
            put(fx.d2_path, report)
            spec = json.loads(proxy_spec.read_bytes())
            spec["d2_report"]["sha256"] = sha(fx.d2_path)
            put(proxy_spec, spec)
            failure = run_entry(PROXY_TOOL, proxy_spec, expected=2)
            self.assertIn(b"D2 and certificate grids differ", failure.stderr)

    def test_A_is_d4_only_and_reports_missing_lidar_without_pose_timestamp(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            parent = "2021.05.14.00.00.02_veh-3"
            db = root / "A.db"
            make_db(db, parent)
            spec = {
                "schema": "skillformer_k_db_metadata_read_action_v2",
                "contract_id": "SF-OBS-BOUNDARY-20261026-v1",
                "action_id": "synthetic-A-d4-only", "roles": ["A"],
                "d2_roles": [], "parents": [{"role": "A", "parent_log": parent}],
                "db_files": [db_identity("A", parent, db)],
                "production_tools_dir": str(TOOLS.resolve()),
                "production_tool_sha256": {name: sha(TOOLS / name)
                                            for name in sorted(PRODUCTION)},
                "limits": compiled_limits("db"),
            }
            path = root / "A_spec.json"
            put(path, spec)
            result = run_entry(DB_TOOL, path, expected=3)
            report = json.loads(result.stdout)
            self.assertEqual(report["d2_anchor_rows"], [])
            self.assertEqual(report["timeline_counts"], [])
            self.assertEqual(report["d4_missing_ego_pose"], [{
                "role": "A", "parent_log": parent, "missing_count": 1,
                "lidar_timestamps_us": [8_100_000]}])
            self.assertFalse(report["d4_A_pose_timestamp_read"])

    def test_B2_proxy_provenance_rejected_for_full_time_rule(self):
        with tempfile.TemporaryDirectory() as temp:
            fx = Fixture(temp)
            cert = fx.certificate()
            source = json.loads(run_entry(PROXY_TOOL, fx.proxy_spec(cert)).stdout)
            source["rule"] = "FULL_TIME_RULE"
            path = fx.root / "forged_full_source.json"
            put(path, source)
            spec = {"schema": "skillformer_anchor_inventory_assemble_action_v3",
                    "contract_id": "SF-OBS-BOUNDARY-20261026-v1",
                    "action_id": "negative-proxy-to-full", "rule": "FULL_TIME_RULE",
                    "roles": ["D0", "V0"],
                    "normalized_source": {"path": str(path), "sha256": sha(path)},
                    "timeline_certificate": {"path": str(cert), "sha256": sha(cert)},
                    "assembler_v1": {"path": str(ASSEMBLER_V1), "sha256": sha(ASSEMBLER_V1)},
                    "limits": compiled_limits("assembler")}
            spec_path = fx.root / "forged_full_assemble.json"
            put(spec_path, spec)
            failure = run_entry(ASSEMBLER, spec_path, expected=2)
            self.assertIn(b"D2 proxy provenance/rule differs", failure.stderr)

    def test_real_entries_positive_and_comparator_difference(self):
        with tempfile.TemporaryDirectory() as temp:
            fx = Fixture(temp)
            self.assertEqual(
                [(row["role"], row["missing_count"], row["lidar_timestamps_us"])
                 for row in fx.d2["d4_missing_ego_pose"]],
                [("D0", 1, [8_100_000]), ("V0", 1, [8_100_000])])
            self.assertEqual(len(fx.d2["d2_anchor_rows"]), 4)
            adapted = run_entry(ADAPTER, fx.adapter_spec)
            full_source = fx.root / "full_normalized.json"
            full_source.write_bytes(adapted.stdout)
            full = fx.assemble(full_source, "FULL_TIME_RULE", fx.certificate())
            full_path = fx.root / "full_inventory.json"
            full_path.write_bytes(full.stdout)
            certificate = fx.certificate()
            proxy_source_path = fx.root / "proxy_normalized.json"
            built = run_entry(PROXY_TOOL, fx.proxy_spec(certificate))
            proxy_source_path.write_bytes(built.stdout)
            source = json.loads(built.stdout)
            self.assertTrue(source["server_file_read"])
            self.assertFalse(source["array_read"])
            self.assertFalse(source["exclusion_file_read"])
            self.assertEqual([row["anchor_timestamp_us"] for row in source["rows"]],
                             [row["anchor_timestamp_us"] for row in fx.d2["d2_anchor_rows"]])
            proxy = fx.assemble(proxy_source_path, "LIDAR_PROXY", certificate)
            proxy_path = fx.root / "proxy_inventory.json"
            proxy_path.write_bytes(proxy.stdout)
            compare_spec = {"schema": "skillformer_anchor_rule_comparison_action_v2",
                            "contract_id": "SF-OBS-BOUNDARY-20261026-v1",
                            "action_id": "synthetic-compare", "roles": ["D0", "V0"],
                            "proxy_inventory": {"path": str(proxy_path.resolve()), "sha256": sha(proxy_path)},
                            "full_inventory": {"path": str(full_path.resolve()), "sha256": sha(full_path)},
                            "limits": {"max_seconds": 30, "max_input_bytes": 2 << 20,
                                       "max_rows": 1000, "max_output_bytes": 2 << 20}}
            compare_path = fx.root / "compare.json"
            put(compare_path, compare_spec)
            compared = run_entry(COMPARATOR, compare_path)
            report = json.loads(compared.stdout)
            self.assertEqual(report["difference_count"], 2)
            self.assertTrue(all(row["changes"] == ["REASON_DIFFERENT"]
                                for row in report["differences"]))
            self.assertTrue(all(row["lidar_proxy_rows"] == 2 and row["full_time_rule_rows"] == 2
                                for row in report["parent_row_counts"]))

    def test_db_identity_fault_fails_real_entry(self):
        with tempfile.TemporaryDirectory() as temp:
            fx = Fixture(temp)
            spec = json.loads(fx.db_spec.read_bytes())
            spec["db_files"][0]["mtime_ns"] += 1
            bad = fx.root / "bad_db_spec.json"
            put(bad, spec)
            failure = run_entry(DB_TOOL, bad, expected=2)
            self.assertIn(b"DB size/mtime identity differs", failure.stderr)

    def test_adapter_receipt_hash_fault_fails_real_entry(self):
        with tempfile.TemporaryDirectory() as temp:
            fx = Fixture(temp)
            spec = json.loads(fx.adapter_spec.read_bytes())
            spec["accepted_parent_receipts"][0]["sha256"] = "0" * 64
            bad = fx.root / "bad_adapter_spec.json"
            put(bad, spec)
            failure = run_entry(ADAPTER, bad, expected=2)
            self.assertIn(b"SHA-256 mismatch", failure.stderr)

    def test_adapter_rejects_incomplete_grid_coverage_on_real_entry(self):
        with tempfile.TemporaryDirectory() as temp:
            fx = Fixture(temp)
            report = json.loads(fx.d2_path.read_bytes())
            report["d2_anchor_rows"].append({
                "role": "D0", "parent_log": PARENTS["D0"],
                "grid_timestamp_us": 13_000_000,
                "anchor_timestamp_us": None,
            })
            altered = fx.root / "d2_with_uncovered_grid.json"
            put(altered, report)
            spec = json.loads(fx.adapter_spec.read_bytes())
            spec["d2_report"] = {"path": str(altered.resolve()),
                                 "sha256": sha(altered)}
            bad = fx.root / "coverage_adapter_spec.json"
            put(bad, spec)
            failure = run_entry(ADAPTER, bad, expected=2)
            self.assertIn(b"do not exactly cover the D2 grid", failure.stderr)

    def test_assembler_rejects_adapter_provenance_for_proxy(self):
        with tempfile.TemporaryDirectory() as temp:
            fx = Fixture(temp)
            adapted = run_entry(ADAPTER, fx.adapter_spec)
            source = json.loads(adapted.stdout)
            source["rule"] = "LIDAR_PROXY"
            path = fx.root / "forged_proxy_source.json"
            put(path, source)
            cert = fx.certificate()
            spec = {"schema": "skillformer_anchor_inventory_assemble_action_v3",
                    "contract_id": "SF-OBS-BOUNDARY-20261026-v1",
                    "action_id": "negative-provenance", "rule": "LIDAR_PROXY",
                    "roles": ["D0", "V0"],
                    "normalized_source": {"path": str(path.resolve()), "sha256": sha(path)},
                    "timeline_certificate": {"path": str(cert.resolve()), "sha256": sha(cert)},
                    "assembler_v1": {"path": str(ASSEMBLER_V1.resolve()),
                                     "sha256": sha(ASSEMBLER_V1)},
                    "limits": compiled_limits("assembler")}
            spec_path = fx.root / "negative_assemble.json"
            put(spec_path, spec)
            failure = run_entry(ASSEMBLER, spec_path, expected=2)
            self.assertIn(b"D1 adapter provenance/rule differs", failure.stderr)


if __name__ == "__main__":
    unittest.main(verbosity=2)
