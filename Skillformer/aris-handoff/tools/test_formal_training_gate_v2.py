"""R06 controls, asset gates and real entry on synthetic D0/V0 artifacts only."""
import io
import json
import tempfile
import time
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

import torch

import formal_data_boundary_v3 as data_boundary
import formal_training_boundary_v2 as boundary
import formal_training_run_v2 as runner
from formal_native_model_v2 import native_types
from test_training_fixtures_v2 import TrainingFixture


class TrainingGateTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.fixture = TrainingFixture(self.root)

    def scope(self):
        return boundary.formal_gate(*self.fixture.controls(), self.fixture.output)

    def test_codec_controls_pass_without_formal_S6_unlock(self):
        scope = self.scope()
        self.assertEqual(scope["request"]["training"]["kind"], "codec-1")
        self.assertEqual(scope["authorization_key"], "formal_training")

    def test_unapproved_expired_missing_or_changed_code_refuses_before_worker(self):
        for case in ("unapproved", "expired", "missing_training_code", "actual_training_code_mismatch",
                     "missing_R03_code", "existing_output"):
            with self.subTest(case=case), tempfile.TemporaryDirectory() as temporary:
                fixture = TrainingFixture(Path(temporary))
                if case == "unapproved":
                    fixture.auth["authorized"] = False
                elif case == "expired":
                    fixture.auth["expires_at"] = "2000-01-01T00:00:00+00:00"
                elif case == "missing_training_code":
                    del fixture.auth["training_tool_sha256"]
                elif case == "actual_training_code_mismatch":
                    fixture.request["training_code_sha256"]["formal_training_run_v2.py"] = "0" * 64
                elif case == "missing_R03_code":
                    del fixture.auth["tool_sha256"]
                else:
                    fixture.output.mkdir()
                with patch.object(runner, "bounded_call", side_effect=AssertionError("worker opened")) as opened:
                    with self.assertRaises(ValueError):
                        runner.run(*fixture.entries(), fixture.output)
                    opened.assert_not_called()

    def test_A_B_or_unlisted_training_parent_refuses_before_artifact_read(self):
        for parent in (self.fixture.names["A"], self.fixture.names["B"], "2021.01.02.00.00.00_veh-1"):
            self.fixture.request["data_artifacts"]["D0"]["inputs"]["parent_logs"] = [parent]
            with self.assertRaises(ValueError):
                self.scope()

    def test_engineering_permission_cannot_supply_formal_gate(self):
        data, hashes = self.fixture.controls()
        policy = json.loads(data["policy"])
        policy["local_pilot"] = policy.pop("formal_training")
        data["policy"] = data_boundary.canonical(policy)
        hashes["policy"] = data_boundary.digest(data["policy"])
        with self.assertRaisesRegex(ValueError, "not approved"):
            boundary.formal_gate(data, hashes, self.fixture.output)

    def test_control_hash_mismatch_creates_no_outputs(self):
        entries, extra = self.fixture.entries()
        extra["preregistration"] = (extra["preregistration"][0], "0" * 64)
        with self.assertRaises(ValueError):
            runner.run(entries, extra, self.fixture.output)
        self.assertFalse(self.fixture.output.exists())

    def test_formal_S6_requires_frozen_values_and_matching_U(self):
        f = self.fixture
        f.request["training"] = dict(kind="s6", q="ego_only", head="raw_waypoint", seed=1001,
                                     device="cpu", resume=False, shared_resource_timing=False,
                                     learning_rate=3e-4, updates=20)
        for key in boundary.S6_ITEMS:
            f.prereg["unresolved"].setdefault(key, {})
        with self.assertRaisesRegex(ValueError, "not frozen"):
            self.scope()
        for key in boundary.S6_ITEMS:
            f.prereg["unresolved"][key]["status"] = "FROZEN"
        f.prereg["unresolved"]["training_updates_optimizer_scheduler_precision"]["value"] = {"updates_U": 20}
        f.prereg["unresolved"]["search_grid_each_head_and_equal_budget"]["value"] = {
            "learning_rates": {"raw_waypoint": [1e-4, 3e-4, 1e-3],
                               "output_only_frozen_D": [1e-4, 3e-4, 1e-3], "joint_original": [3e-4]}}
        self.assertEqual(self.scope()["request"]["training"]["updates"], 20)
        f.request["training"]["updates"] = 40
        with self.assertRaisesRegex(ValueError, "U differs"):
            self.scope()

    def test_old_asset_SHA_rejects_before_provenance_or_deserializer(self):
        scope = self.scope()
        with patch.object(boundary, "read_verified", side_effect=AssertionError("opened old asset")) as opened:
            with self.assertRaisesRegex(ValueError, "historical"):
                boundary.load_codec_checkpoint(scope, None, {"sha256": "a" * 64})
            opened.assert_not_called()

    def test_public_deadline_terminates_child_with_no_output_or_retry(self):
        self.fixture.request["limits"]["seconds"] = 0.25
        started = time.monotonic()
        with self.assertRaises(ValueError):
            runner.run(*self.fixture.entries(), self.fixture.output)
        self.assertLess(time.monotonic() - started, 5)
        self.assertFalse(self.fixture.output.exists())

    def test_storage_limit_refuses_before_any_output_commit(self):
        self.fixture.request["limits"]["output_bytes"] = 1
        with self.assertRaisesRegex(ValueError, "output budget"):
            runner.run(*self.fixture.entries(), self.fixture.output)
        self.assertFalse(self.fixture.output.exists())

    def test_gpu_idle_threshold_and_compute_processes_both_required(self):
        for memory, processes, accepted in (("1023", "", True), ("1024", "", False),
                                            ("0", "8888", False), ("0\n0", "", False)):
            result = [SimpleNamespace(stdout=memory), SimpleNamespace(stdout=processes)]
            with self.subTest(memory=memory, processes=processes), patch.object(runner.subprocess, "run", side_effect=result) as called:
                if accepted:
                    self.assertEqual(runner.gpu_idle_check()["memory_used_MiB"], 1023)
                else:
                    with self.assertRaises(ValueError):
                        runner.gpu_idle_check()
                self.assertEqual(called.call_count, 2)

    def test_public_codec_entry_roundtrip_and_invalid_provenance_before_deserialize(self):
        scope = self.scope()
        result = runner.run(*self.fixture.entries(), self.fixture.output)
        self.assertEqual(result["status"], "COMPLETE")
        provenance_path = self.fixture.output / "provenance.json"
        report = json.loads(provenance_path.read_bytes())
        self.assertEqual(report["result"]["best_epoch"], 1)
        self.assertEqual(report["result"]["normalization_role"], "D0")
        self.assertEqual(set(report["record_ids"]), {"D0", "V0"})
        ns, _ = native_types(self.fixture.request["model_sources"], codec_only=True)
        entry = {"path": str(self.fixture.output / "checkpoint.pt"),
                 "sha256": result["checkpoint_sha256"], "provenance_path": str(provenance_path),
                 "provenance_sha256": result["provenance_sha256"],
                 "completion_path": str(self.fixture.output / "completion.json"),
                 "completion_sha256": result["completion_sha256"],
                 "producer_attempt_id": result["producer_attempt_id"],
                 "producer_request_sha256": result["producer_request_sha256"]}
        model = boundary.load_codec_checkpoint(scope, ns["TrajectoryVAE"](), entry)
        self.assertTrue(all(not parameter.requires_grad for parameter in model.parameters()))
        report["result"]["training_role"] = "B"
        provenance_path.write_bytes(data_boundary.canonical(report))
        entry["provenance_sha256"] = data_boundary.digest(provenance_path.read_bytes())
        completion_path = Path(entry["completion_path"])
        completion = json.loads(completion_path.read_bytes())
        completion["provenance_sha256"] = entry["provenance_sha256"]
        completion_path.write_bytes(data_boundary.canonical(completion))
        entry["completion_sha256"] = data_boundary.digest(completion_path.read_bytes())
        with patch.object(torch, "load", side_effect=AssertionError("deserialized forbidden provenance")) as loaded:
            with self.assertRaisesRegex(ValueError, "wrong training"):
                boundary.load_codec_checkpoint(scope, ns["TrajectoryVAE"](), entry)
            loaded.assert_not_called()


if __name__ == "__main__":
    unittest.main()
