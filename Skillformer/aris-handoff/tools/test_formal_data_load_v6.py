"""Synthetic completion-gate tests for formal_data_load_v6; no real data is read."""
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import formal_data_boundary_v3 as boundary3
import formal_data_boundary_v5 as boundary5
import formal_data_extract_v5 as extract5
import formal_data_load_v6 as load6
from test_formal_scaleup_v5 import NAMES, World, manifest_artifacts, v4_worker


TOOLS = Path(__file__).resolve().parent


def loading_controls(world, tag, artifacts, loader_sha=None):
    """Build a synthetic loading authorization for immutable v5 extraction artifacts."""
    code_sha = {name: boundary3.digest((TOOLS / name).read_bytes()) for name in boundary5.CODE_FILES}
    request = {"contract_id": boundary3.CONTRACT, "allocation_id": "run03", "code_sha256": code_sha,
               "data_artifacts": artifacts}
    auth = {"authorized": True, "expires_at": "2050-01-01T00:00:00+00:00", "roles": sorted(artifacts),
            "tool_sha256": code_sha,
            "loader_sha256": loader_sha or boundary3.digest((TOOLS / "formal_data_load_v6.py").read_bytes())}
    return boundary3.load_controls(world.controls(tag, request, {"formal_data_extraction": auth}))


class CompletionGateTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.world = World(self.root)

    def extract(self, tag):
        output = self.root / tag
        with patch.object(extract5, "_parent_worker", v4_worker):
            extract5.run(self.world.extraction(tag, "D0", 4), output)
        role = output / "D0"
        self.assertTrue((role / "inputs_manifest.json").is_file())
        self.assertTrue((role / "targets_manifest.json").is_file())
        return output, role

    def controls(self, tag, output, loader_sha=None):
        artifacts = {"D0": manifest_artifacts(output, "D0")}
        return loading_controls(self.world, tag, artifacts, loader_sha=loader_sha)

    def test_published_manifests_without_summary_are_rejected_before_numeric_open(self):
        output, role = self.extract("missing_summary")
        (role / "summary.json").unlink()
        data, hashes = self.controls("load_missing", output)
        with patch.object(load6, "load_group", side_effect=AssertionError("numeric file opened")) as opener:
            with self.assertRaisesRegex(boundary5.BoundaryError, "summary is missing"):
                load6.InputSequence(data, hashes, role="D0", authorization_key="formal_data_extraction")
        opener.assert_not_called()

    def test_summary_that_does_not_bind_manifest_is_rejected_before_numeric_open(self):
        output, role = self.extract("mismatched_summary")
        path = role / "summary.json"
        summary = json.loads(path.read_bytes())
        summary["inputs_manifest_sha256"] = "0" * 64
        path.write_bytes(boundary3.canonical(summary))
        data, hashes = self.controls("load_mismatch", output)
        with patch.object(load6, "load_group", side_effect=AssertionError("numeric file opened")) as opener:
            with self.assertRaisesRegex(boundary5.BoundaryError, "does not bind"):
                load6.InputSequence(data, hashes, role="D0", authorization_key="formal_data_extraction")
        opener.assert_not_called()

    def test_successful_directory_still_loads_inputs_and_targets(self):
        output, _ = self.extract("complete")
        data, hashes = self.controls("load_complete", output)
        sequence = load6.InputSequence(data, hashes, role="D0", authorization_key="formal_data_extraction")
        self.addCleanup(sequence.close)
        targets = load6.load_targets(data, hashes, role="D0", authorization_key="formal_data_extraction",
                                     inputs=sequence)
        self.assertGreater(len(sequence), 0)
        self.assertEqual(sequence.parents, NAMES["D0"])
        self.assertEqual(targets.shape, (len(sequence), 30, 2))

    def test_loader_self_sha_mismatch_is_rejected_before_artifact_open(self):
        output, _ = self.extract("loader_pin")
        data, hashes = self.controls("load_bad_pin", output, loader_sha="0" * 64)
        with patch.object(load6, "read_verified", wraps=load6.read_verified) as reader:
            with self.assertRaisesRegex(boundary5.BoundaryError, "SHA-256 mismatch"):
                load6.InputSequence(data, hashes, role="D0", authorization_key="formal_data_extraction")
        self.assertEqual(reader.call_count, 1)


if __name__ == "__main__":
    unittest.main()
