"""Worker v10 with the real supervisor v7, wrappers and parent receipt v3.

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
import formal_scaleout_remote_worker_v10 as target
from test_formal_scaleout_remote_worker_v10 import PARENT, pin
from test_formal_scaleout_worker_v10_real_chain import RealChainFixture


TOOLS = Path(__file__).resolve().parent
RECEIPT_TOOL = TOOLS / "formal_parent_receipt_v3.py"
STUB = r"""
import hashlib, json, os, sys
sys.path.insert(0, {tools!r})
import numpy as np
import formal_parent_receipt_v3 as receipt_tool
from formal_data_store_v5 import INPUT_SPEC, TARGET_SPEC, manifest_bytes, write_group
from pathlib import Path

PARENT, CONTROLS, MODE, COUNT = {parent!r}, {controls!r}, {mode!r}, 3
output = Path(sys.argv[sys.argv.index("--output") + 1])
role_dir = output / "D0"
for name in ("inputs", "targets", "exclusions"):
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
target_files = write_group(role_dir / "targets" / PARENT, arrays(TARGET_SPEC, PARENT), "targets")
exclusion = receipt_tool.canonical({{"A_future_validity": "NOT_APPLICABLE", "exclusions": [], "parent_log": PARENT}})
(role_dir / "exclusions" / (PARENT + ".json")).write_bytes(exclusion)
code = {{"formal_data_extract_v5.py": "d" * 64}}
common = {{"freeze_sha256": CONTROLS["freeze"], "control_sha256": CONTROLS, "sampling_rule": "nearest_grid_v3",
          "code_sha256": code, "store": "per_parent_npy_v5", "numpy_version": np.__version__,
          "future_validity": "D0_V0_INPUT_AND_TARGET_VALIDITY_FILTERED",
          "processor_mapping": "19 neighbors plus ego; presence-aware selection before truncation",
          "map_scope": "at most 60 lane/lane_connector records; no separate route/crosswalk groups; config reference 75 is not implemented",
          "target_validity_source": "actual future pose gaps and finite 30x2 target values; no prediction errors",
          "actual_pose_nonoverlap": "D0/V0 checked; touching half-open boundaries permitted"}}
inputs = manifest_bytes("inputs", "D0", common, [{{"parent_log": PARENT, "records": COUNT, "files": input_files,
                                                  "exclusions_sha256": hashlib.sha256(exclusion).hexdigest()}}])
targets = manifest_bytes("targets", "D0", common, [{{"parent_log": PARENT, "records": COUNT, "files": target_files}}])
(role_dir / "inputs_manifest.json").write_bytes(inputs)
(role_dir / "targets_manifest.json").write_bytes(targets)
summary = {{"schema": "skillformer_formal_extract_summary_v5", "role": "D0", "parents": 1, "records": COUNT,
           "exclusions": 0, "input_sha256": CONTROLS, "code_sha256": code, "sampling_rule": common["sampling_rule"],
           "store": common["store"], "numpy_version": common["numpy_version"], "A_future_read": False,
           "B_access": False, "validation_scope": "extraction only; no training or final G1 authorization",
           "processor_mapping": common["processor_mapping"], "map_scope": common["map_scope"],
           "target_validity_source": common["target_validity_source"],
           "actual_pose_nonoverlap": common["actual_pose_nonoverlap"],
           "inputs_manifest_sha256": hashlib.sha256(inputs).hexdigest(),
           "targets_manifest_sha256": hashlib.sha256(targets).hexdigest()}}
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
    def __init__(self, root, mode="good"):
        super().__init__(root, "# replaced below\n")
        controls = self.request["control_sha256"]
        self.extract_tool.write_text(STUB.format(tools=str(TOOLS), parent=PARENT, controls=controls, mode=mode),
                                     encoding="utf-8")
        shutil.copy2(str(RECEIPT_TOOL), str(self.receipt_tool))
        parents_pin = {"path": "/server/parents.csv", "sha256": controls["parents"]}
        self.stat.write_bytes(receipt_tool.canonical({
            "schema": "skillformer_parent_shard_stat_report_v3", "contract_id": receipt_tool.CONTRACT,
            "parents_csv": parents_pin, "data_opened": False, "map_content_opened": False,
            "directory_listed": False,
            "parents": [{"parent_log": PARENT, "role": "D0", "archive": "train_boston", "city": "boston",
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

    def test_nonzero_extractor_never_reaches_the_receipt(self):
        self.refused("nonzero", "exit code differs")


if __name__ == "__main__":
    unittest.main(verbosity=2)
