"""Local-only tests for ordered bundles, bundle audit and A acceptance."""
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
HANDOFF = HERE.parents[3]
TOOLS = HANDOFF / "tools"
BATCHES = HERE.parent / "SCALEOUT_BATCHES_20261031"
D0B04_PREP = HERE.parent / "POST_20261102_D0B04_RUNTIME_PREP_V1"
D0B04_SPEC = D0B04_PREP / "D0B04_RUNTIME_BATCH_SPEC_V1.json"
BATCH_SOURCES = BATCHES / "batch_sources_v3.json"
BUNDLE_SPEC = HERE / "D0B04_BUNDLE_VALIDATION_SPEC_V1.json"
A_SPEC = HERE / "CALIB08_A_ACCEPTANCE_SPEC_V1.json"


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def canonical(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=True,
                       separators=(",", ":")) + "\n").encode("ascii")


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


builder = load("builder_v5_under_test", TOOLS / "formal_scaleout_batch_builder_v5.py")
preparer = load("preparer_v4_under_test", TOOLS / "prepare_scaleout_batch_v4.py")
runner = load("runner_v4_under_test", TOOLS / "scaleout_batch_runner_v4.py")
bundle_validator = load("bundle_validator_under_test", TOOLS / "validate_scaleout_bundle_v1.py")
a_validator = load("a_validator_under_test", TOOLS / "validate_a_batch_acceptance_v1.py")


class OrderedBuilderAndRunnerTests(unittest.TestCase):
    def test_real_d0b04_inputs_are_sorted_without_mutating_caller(self):
        sources = json.loads(BATCH_SOURCES.read_bytes())
        batch = json.loads(D0B04_SPEC.read_bytes())
        reversed_parents = list(reversed(batch["parents"]))
        batch["parents"] = reversed_parents
        batch["batch_id"] = "d0b04sorttest"
        with tempfile.TemporaryDirectory(dir=HERE) as tmp:
            result = preparer.prepare(
                batch, sources, root=Path(tmp),
                created_at="2026-11-02T09:17:00+08:00")
            plan = json.loads(Path(result["plan"]["path"]).read_bytes())
        self.assertEqual(batch["parents"], reversed_parents)
        self.assertEqual([row["parent_log"] for row in plan["jobs"]],
                         sorted(reversed_parents))

    def test_runner_v4_only_raises_upload_transport_ceiling(self):
        self.assertEqual(runner.MAX_CONTROL_UPLOAD_SCRIPT_BYTES, 1 << 20)
        self.assertEqual(runner._v3._v1.MAX_SCRIPT_BYTES, 1 << 20)


class BundleVerifierTests(unittest.TestCase):
    def test_real_d0b04_bundle_passes(self):
        with tempfile.TemporaryDirectory(dir=HERE) as tmp:
            out = Path(tmp) / "result.json"
            value = bundle_validator.validate(str(BUNDLE_SPEC.resolve()), sha(BUNDLE_SPEC),
                                                str(out.resolve()))
        self.assertEqual(value["parent_count"], 12)
        self.assertEqual(value["status"], "BUNDLE_VALIDATED_LOCAL_ONLY_NOT_AUTHORIZED")
        self.assertTrue(all(row["ledger_state"] == "NOT_STARTED"
                            for row in value["worker_checks"]))

    def copied_spec(self, root):
        original = json.loads(BUNDLE_SPEC.read_bytes())
        source_bundle = Path(original["bundle_root"])
        bundle = root / "bundle"
        shutil.copytree(source_bundle, bundle)
        original["bundle_root"] = str(bundle.resolve())
        original["plan"] = {"path": str((bundle / "plan.json").resolve()),
                            "sha256": sha(bundle / "plan.json")}
        original["record_root"] = str((root / "records").resolve())
        (root / "records").mkdir()
        spec = root / "spec.json"
        spec.write_bytes(canonical(original))
        return spec, bundle

    def test_nonempty_cuda_token_is_rejected(self):
        with tempfile.TemporaryDirectory(dir=HERE) as tmp:
            root = Path(tmp)
            spec, bundle = self.copied_spec(root)
            plan = json.loads((bundle / "plan.json").read_bytes())
            first = plan["jobs"][0]
            request_path = bundle / first["parent_log"] / "worker_request.json"
            request = json.loads(request_path.read_bytes())
            request["extraction_argv"] = [
                "CUDA_VISIBLE_DEVICES=0" if token == "CUDA_VISIBLE_DEVICES=" else token
                for token in request["extraction_argv"]
            ]
            request_path.write_bytes(canonical(request))
            first["worker_request"]["sha256"] = sha(request_path)
            (bundle / "plan.json").write_bytes(canonical(plan))
            spec_value = json.loads(spec.read_bytes())
            spec_value["plan"]["sha256"] = sha(bundle / "plan.json")
            spec.write_bytes(canonical(spec_value))
            with self.assertRaises(bundle_validator.Refused):
                bundle_validator.validate(str(spec.resolve()), sha(spec),
                                            str((root / "out.json").resolve()))

    def test_local_path_ceiling_is_enforced(self):
        with tempfile.TemporaryDirectory(dir=HERE) as tmp:
            root = Path(tmp)
            spec, _ = self.copied_spec(root)
            value = json.loads(spec.read_bytes())
            value["max_local_evidence_path_length"] = 80
            spec.write_bytes(canonical(value))
            with self.assertRaises(bundle_validator.Refused):
                bundle_validator.validate(str(spec.resolve()), sha(spec),
                                            str((root / "out.json").resolve()))


class AAcceptanceTests(unittest.TestCase):
    def test_real_calib08_a_evidence_passes(self):
        with tempfile.TemporaryDirectory(dir=HERE) as tmp:
            out = Path(tmp) / "a.json"
            value = a_validator.validate(str(A_SPEC.resolve()), sha(A_SPEC),
                                           str(out.resolve()))
        self.assertEqual(value["status"], "A_INPUT_ONLY_BATCH_ENGINEERING_ACCEPTED_LOCAL_ONLY")
        self.assertEqual(len(value["parents"]), 1)
        self.assertEqual(value["parents"][0]["records"]
                         + value["parents"][0]["exclusions"],
                         value["parents"][0]["extractor_grid"])

    def mutated_receipt_spec(self, root, mutate):
        spec = json.loads(A_SPEC.read_bytes())
        receipt_pin = spec["receipts"][0]["receipt"]
        receipt = json.loads(Path(receipt_pin["path"]).read_bytes())
        mutate(receipt)
        receipt_path = root / "receipt.json"
        receipt_path.write_bytes(canonical(receipt))
        spec["receipts"][0]["receipt"] = {
            "path": str(receipt_path.resolve()), "sha256": sha(receipt_path)}
        spec_path = root / "spec.json"
        spec_path.write_bytes(canonical(spec))
        return spec_path

    def assert_mutation_refused(self, mutate):
        with tempfile.TemporaryDirectory(dir=HERE) as tmp:
            root = Path(tmp)
            spec = self.mutated_receipt_spec(root, mutate)
            with self.assertRaises((a_validator.Refused, ValueError)):
                a_validator.validate(str(spec.resolve()), sha(spec),
                                     str((root / "out.json").resolve()))

    def test_grid_mismatch_is_rejected(self):
        self.assert_mutation_refused(lambda receipt:
                                     receipt.__setitem__("records", receipt["records"] + 1))

    def test_targets_manifest_is_rejected(self):
        def mutate(receipt):
            receipt["manifests"]["targets"] = copy.deepcopy(receipt["manifests"]["inputs"])
        self.assert_mutation_refused(mutate)

    def test_future_validity_mismatch_is_rejected(self):
        self.assert_mutation_refused(
            lambda receipt: receipt["provenance"].__setitem__(
                "target_validity_source", "D0_V0_INPUT_AND_TARGET_VALIDITY_FILTERED"))

    def test_unpinned_extractor_is_rejected(self):
        self.assert_mutation_refused(
            lambda receipt: receipt["code_sha256"].__setitem__(
                "formal_data_extract_v5.py", "0" * 64))


if __name__ == "__main__":
    unittest.main(verbosity=2)
