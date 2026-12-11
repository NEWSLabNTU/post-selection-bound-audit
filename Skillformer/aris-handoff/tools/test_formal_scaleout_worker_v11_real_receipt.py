"""Worker v11 with the real supervisor v9, wrappers and parent receipt v3.

Linux only.  Only the extractor is a stand-in: it writes real store and manifest files
from synthetic arrays and prints a real summary, so the real receipt tool has real
material to accept or refuse.  No server, DB, map or real array is touched.
"""
from __future__ import annotations

import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

import formal_parent_receipt_v3 as receipt_tool
import formal_scaleout_remote_worker_v11 as target
from test_formal_scaleout_remote_worker_v11 import PARENT, pin
from test_formal_scaleout_worker_v11_real_chain import RealChainFixture


TOOLS = Path(__file__).resolve().parent
RECEIPT_TOOL = TOOLS / "formal_parent_receipt_v3.py"
STUB = r"""
import hashlib, json, os, sys
sys.path.insert(0, {tools!r})
import numpy as np
import formal_parent_receipt_v3 as receipt_tool
from formal_data_store_v5 import INPUT_SPEC, TARGET_SPEC, manifest_bytes, write_group
from pathlib import Path

PARENT, CONTROLS, MODE, COUNT, ROLE = {parent!r}, {controls!r}, {mode!r}, 3, {role!r}
output = Path(sys.argv[sys.argv.index("--output") + 1])
role_dir = output / ROLE
for name in ("inputs", "exclusions") + (("targets",) if ROLE != "A" else ()):
    (role_dir / name).mkdir(parents=True)


def arrays(spec, prefix):
    values = {{}}
    for name, (dtype, shape) in spec.items():
        if name == "record_id":
            values[name] = np.array([("%s-%d" % (prefix, i)).encode("ascii") for i in range(COUNT)], dtype=dtype)
        else:
            values[name] = np.zeros((COUNT,) + shape, dtype=dtype)
    return values


input_files = write_group(role_dir / "inputs" / PARENT, arrays(INPUT_SPEC, PARENT), "inputs")
target_files = write_group(role_dir / "targets" / PARENT, arrays(TARGET_SPEC, PARENT), "targets") if ROLE != "A" else None
exclusion = receipt_tool.canonical({{"A_future_validity": "UNCHECKED" if ROLE == "A" else "NOT_APPLICABLE", "exclusions": [], "parent_log": PARENT}})
(role_dir / "exclusions" / (PARENT + ".json")).write_bytes(exclusion)
code = {{"formal_data_extract_v5.py": "d" * 64}}
common = {{"freeze_sha256": CONTROLS["freeze"], "control_sha256": CONTROLS, "sampling_rule": "nearest_grid_v3",
          "code_sha256": code, "store": "per_parent_npy_v5", "numpy_version": np.__version__,
          "future_validity": "UNCHECKED_A_INPUT_ONLY" if ROLE == "A" else "D0_V0_INPUT_AND_TARGET_VALIDITY_FILTERED",
          "processor_mapping": "19 neighbors plus ego; presence-aware selection before truncation",
          "map_scope": "at most 60 lane/lane_connector records; no separate route/crosswalk groups; config reference 75 is not implemented",
          "target_validity_source": "UNCHECKED_A_INPUT_ONLY" if ROLE == "A" else "actual future pose gaps and finite 30x2 target values; no prediction errors",
          "actual_pose_nonoverlap": "UNCHECKED_FUTURE; only registered anchor spacing and history checked" if ROLE == "A" else "D0/V0 checked; touching half-open boundaries permitted"}}
MANIFEST_PARENT = "2021.01.01.00.00.00_veh-1" if MODE == "wrong_parent" else PARENT
inputs = manifest_bytes("inputs", ROLE, common, [{{"parent_log": MANIFEST_PARENT, "records": COUNT, "files": input_files,
                                                  "exclusions_sha256": hashlib.sha256(exclusion).hexdigest()}}])
targets = manifest_bytes("targets", ROLE, common, [{{"parent_log": MANIFEST_PARENT, "records": COUNT, "files": target_files}}]) if ROLE != "A" else None
if MODE == "parent_field_only":
    edited = json.loads(inputs)
    edited["parents"][0]["parent_log"] = "2021.01.01.00.00.00_veh-1"
    inputs = receipt_tool.canonical(edited)
(role_dir / "inputs_manifest.json").write_bytes(inputs)
if ROLE != "A":
    (role_dir / "targets_manifest.json").write_bytes(targets)
summary = {{"schema": "skillformer_formal_extract_summary_v5", "role": ROLE, "parents": 1, "records": COUNT,
           "exclusions": 0, "input_sha256": CONTROLS, "code_sha256": code, "sampling_rule": common["sampling_rule"],
           "store": common["store"], "numpy_version": common["numpy_version"], "A_future_read": False,
           "B_access": False, "validation_scope": "extraction only; no training or final G1 authorization",
           "processor_mapping": common["processor_mapping"], "map_scope": common["map_scope"],
           "target_validity_source": common["target_validity_source"],
           "actual_pose_nonoverlap": common["actual_pose_nonoverlap"],
           "inputs_manifest_sha256": hashlib.sha256(inputs).hexdigest()}}
if ROLE != "A":
    summary["targets_manifest_sha256"] = hashlib.sha256(targets).hexdigest()
data = receipt_tool.canonical(summary)
(role_dir / "summary.json").write_bytes(data)
if MODE == "stdout_differs":
    data = receipt_tool.canonical(dict(summary, records=COUNT + 1))
if MODE == "bad_manifest":
    (role_dir / "targets_manifest.json").write_bytes(targets + b" ")
sys.stdout.buffer.write(data)
sys.stdout.buffer.flush()
if MODE == "nonzero":
    sys.exit(7)
"""


class RealReceiptFixture(RealChainFixture):
    def __init__(self, root, mode="good", role="D0"):
        super().__init__(root, "# replaced below\n")
        self.role_dir = self.attempt / "formal_output" / role
        self.request["role"] = role
        self.request["role_output_dir"] = str(self.role_dir.resolve())
        self.rewrite_scope(role=role)
        controls = self.request["control_sha256"]
        self.extract_tool.write_text(STUB.format(tools=str(TOOLS), parent=PARENT, controls=controls, mode=mode, role=role),
                                     encoding="utf-8")
        shutil.copy2(str(RECEIPT_TOOL), str(self.receipt_tool))
        parents_pin = {"path": "/server/parents.csv", "sha256": controls["parents"]}
        self.stat.write_bytes(receipt_tool.canonical({
            "schema": "skillformer_parent_shard_stat_report_v3", "contract_id": receipt_tool.CONTRACT,
            "parents_csv": parents_pin, "data_opened": False, "map_content_opened": False,
            "directory_listed": False,
            "parents": [{"parent_log": PARENT, "role": role, "archive": "train_boston", "city": "boston",
                         "shard_count": 1, "total_size_bytes": 1000, "db_files": [self.db_row]}],
            "map_files": [self.map_row]}))
        self.map.write_bytes((json.dumps({
            "schema": "skillformer_server_parent_map_report_v4", "contract_id": receipt_tool.CONTRACT,
            "role": "D0", "city": "boston", "parents_csv": parents_pin, "aligned_by_precommitted_rule": True,
            "map": self.map_row}, sort_keys=True, indent=2) + "\n").encode("utf-8"))
        self.request["stat_report"] = pin(self.stat)
        self.request["map_report"] = pin(self.map)
        self.request["parent_receipt_tool"] = pin(self.receipt_tool)
        self.request["extraction_tool"] = pin(self.extract_tool)
        self.request["extraction_argv"] = target.expected_extraction_argv(
            self.request, self.limits, self.work.resolve(), self.attempt.resolve(), self.role_dir.resolve(),
            self.request["evidence"])
        self.rewrite()


@unittest.skipUnless(sys.platform.startswith("linux"), "real wrappers need Linux")
class RealReceiptTests(unittest.TestCase):
    def test_real_receipt_accepts_a_consistent_attempt(self):
        with tempfile.TemporaryDirectory() as root:
            fixture = RealReceiptFixture(root)
            result = fixture.run_real()
            self.assertEqual(result["status"], "ENGINEERING_ACCEPTED")
            receipt = json.loads((fixture.attempt / "parent_receipt.json").read_bytes())
            self.assertEqual(receipt["schema"], "skillformer_parent_engineering_receipt_v2")
            self.assertEqual(receipt["parent_log"], PARENT)
            self.assertEqual(receipt["records"], 3)
            self.assertEqual(receipt["control_sha256"], fixture.request["control_sha256"])
            self.assertEqual(receipt["stat_report"]["sha256"], fixture.request["stat_report"]["sha256"])
            self.assertEqual(receipt["limits"]["output_bytes"], fixture.limits["output_cap_bytes"])
            self.assertEqual(receipt["numeric_arrays_read_by_receipt"], False)

    def test_real_receipt_accepts_v0_with_targets_and_a_as_input_only(self):
        for role, kinds in (("V0", {"inputs", "targets"}), ("A", {"inputs"})):
            with self.subTest(role=role), tempfile.TemporaryDirectory() as root:
                fixture = RealReceiptFixture(root, role=role)
                result = fixture.run_real()
                self.assertEqual(result["status"], "ENGINEERING_ACCEPTED")
                self.assertEqual(result["role"], role)
                receipt = json.loads((fixture.attempt / "parent_receipt.json").read_bytes())
                self.assertEqual(set(receipt["manifests"]), kinds)
                self.assertEqual(receipt["role_output_dir"], str(fixture.role_dir.resolve()))
                self.assertEqual(receipt["records"], 3)

    def test_a_output_with_targets_is_refused_by_the_real_receipt(self):
        summary = {key: None for key in receipt_tool.SUMMARY_COMMON_KEYS}
        summary["targets_manifest_sha256"] = "0" * 64
        with tempfile.TemporaryDirectory() as root:
            role_dir = Path(root) / "A"
            role_dir.mkdir()
            raw = receipt_tool.canonical(summary)
            (role_dir / "summary.json").write_bytes(raw)
            spec = {"role": "A", "parent_log": PARENT, "control_sha256": {}}
            with self.assertRaisesRegex(receipt_tool.Refused, "summary fields"):
                receipt_tool.validate_summary_and_manifests(spec, role_dir.resolve(), raw)

    def supervisor_value(self, limits):
        return {"schema": "skillformer_proc_io_supervisor_receipt_v5", "status": "completed", "leader_exit_code": 0,
                "group_clear": True, "final_measurement_complete": True, "final_measurement_error": False,
                "errors": [], "monitor_error": None, "early_stop_trigger": None, "final_limit_trigger": None,
                "retry_performed": False, "partial_output_deleted": False, "shard_bytes": limits["shard_bytes"],
                "map_bytes": limits["map_bytes"],
                "limits": {key: limits[key] for key in ("output_bytes", "rchar", "read_bytes")},
                "final_cumulative": {"rchar": 10, "read_bytes": 10, "wchar": 0, "write_bytes": 0},
                "final_output_bytes": 10, "leader_pid": 5, "final_records": [{"pid": 5, "exit_code": 0}]}

    def test_final_resource_totals_above_a_limit_are_refused(self):
        limits = {"shard_bytes": 1, "map_bytes": 1, "read_bytes": 100, "rchar": 100, "output_bytes": 100}
        receipt_tool.validate_supervisor(self.supervisor_value(limits), limits)
        for key, change in (("rchar", {"final_cumulative": {"rchar": 101, "read_bytes": 10, "wchar": 0, "write_bytes": 0}}),
                            ("read_bytes", {"final_cumulative": {"rchar": 10, "read_bytes": 101, "wchar": 0, "write_bytes": 0}}),
                            ("output", {"final_output_bytes": 101})):
            with self.subTest(key=key), self.assertRaisesRegex(receipt_tool.Refused, "final resource limit"):
                receipt_tool.validate_supervisor(dict(self.supervisor_value(limits), **change), limits)

    def test_a_failed_child_process_is_refused_even_if_the_leader_passed(self):
        limits = {"shard_bytes": 1, "map_bytes": 1, "read_bytes": 100, "rchar": 100, "output_bytes": 100}
        value = dict(self.supervisor_value(limits), final_records=[{"pid": 5, "exit_code": 0}, {"pid": 6, "exit_code": 1}])
        with self.assertRaisesRegex(receipt_tool.Refused, "final process record failed"):
            receipt_tool.validate_supervisor(value, limits)

    def refused(self, mode, pattern):
        with tempfile.TemporaryDirectory() as root:
            fixture = RealReceiptFixture(root, mode)
            with self.assertRaisesRegex((target.Refused, ValueError), pattern):
                fixture.run_real()
            self.assertFalse((fixture.attempt / "parent_receipt.json").exists())

    def test_real_receipt_refuses_stdout_that_differs_from_the_summary(self):
        self.refused("stdout_differs", "stdout|summary")

    def test_real_receipt_refuses_a_changed_manifest(self):
        self.refused("bad_manifest", "manifest")

    def test_real_receipt_refuses_a_manifest_of_another_parent(self):
        self.refused("wrong_parent", "parent|manifest")

    def test_real_receipt_refuses_another_parent_in_the_right_directory(self):
        self.refused("parent_field_only", "parent entry differs")

    def test_nonzero_extractor_never_reaches_the_receipt(self):
        self.refused("nonzero", "exit code differs")


if __name__ == "__main__":
    unittest.main(verbosity=2)
