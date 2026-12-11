"""Local-only regression tests for the full-chain input-only A validator.

Only saved JSON/text engineering evidence is read.  Numeric arrays are never
opened, and no server process is started.
"""
from __future__ import annotations

import copy
import hashlib
import importlib.util
import json
import shutil
import tempfile
import unittest
from pathlib import Path


HERE = Path(__file__).resolve().parent
TOOLS = HERE.parents[3] / "tools"
BASE_SPEC = HERE / "CALIB08_A_ACCEPTANCE_SPEC_V2.json"


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


validator = load("fix_v2_a_acceptance", TOOLS / "validate_a_batch_acceptance_v2.py")


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def canonical(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=True,
                       separators=(",", ":")) + "\n").encode("ascii")


class AAcceptanceTests(unittest.TestCase):
    def setUp(self):
        self.temp = Path(tempfile.mkdtemp(prefix="test_a_acceptance_", dir=HERE))
        self.spec = json.loads(BASE_SPEC.read_bytes())

    def tearDown(self):
        shutil.rmtree(self.temp)

    def write_spec(self):
        path = self.temp / "spec.json"
        path.write_bytes(canonical(self.spec))
        return path

    def validate(self):
        spec = self.write_spec()
        output = self.temp / "result.json"
        return validator.validate(str(spec), digest(spec), str(output))

    def assert_refused(self):
        with self.assertRaises((validator.Refused, validator.v1.Refused)):
            self.validate()

    def test_calib08_real_saved_evidence_full_chain_passes(self):
        result = self.validate()
        self.assertEqual(result["status"],
                         "A_INPUT_ONLY_FULL_CHAIN_ENGINEERING_ACCEPTED_LOCAL_ONLY")
        self.assertEqual(result["accepted_parents"],
                         ["2021.05.24.16.02.47_veh-35"])
        self.assertFalse(result["numeric_arrays_opened"])
        self.assertTrue(result["future_timestamp_metadata_disclosure"]
                        ["read_by_timeline_and_anchor_construction"])

    def test_fake_receipt_tool_sha_rejected(self):
        source = Path(self.spec["receipt_tool"]["path"])
        fake = self.temp / "fake_receipt_tool.py"
        fake.write_bytes(source.read_bytes() + b"\n# synthetic mutation\n")
        self.spec["receipt_tool"] = {"path": str(fake), "sha256": digest(fake)}
        self.assert_refused()

    def test_unapproved_timeline_sha_rejected(self):
        source = Path(self.spec["timeline_payloads"][0]["path"])
        fake = self.temp / "unapproved_timeline.json"
        fake.write_bytes(source.read_bytes() + b" ")
        self.spec["timeline_payloads"][0] = {
            "path": str(fake), "sha256": digest(fake)}
        self.assert_refused()

    def test_missing_ledger_transitions_rejected(self):
        self.spec["post_ledger"] = copy.deepcopy(self.spec["pre_ledger"])
        self.assert_refused()

    def test_worker_result_receipt_sha_mismatch_rejected(self):
        row = self.spec["receipts"][0]
        source = Path(row["worker_stdout"]["path"])
        lines = source.read_text(encoding="ascii").splitlines()
        self.assertEqual(len(lines), 2)
        result = json.loads(lines[1])
        result["receipt_sha256"] = "0" * 64
        fake = self.temp / "worker.stdout.bin"
        fake.write_bytes((lines[0] + "\n").encode("ascii") + canonical(result))
        row["worker_stdout"] = {"path": str(fake), "sha256": digest(fake)}
        self.assert_refused()


if __name__ == "__main__":
    unittest.main(verbosity=2)
