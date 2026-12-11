"""K boundary and full input-only synthetic entry, including future-reader bombs."""
import json
import tempfile
import time
import unittest
from pathlib import Path
from unittest.mock import patch

import numpy as np

import formal_k_run_v2 as runner
import formal_k_select_v2 as selector
from formal_data_boundary_v3 import canonical, digest
from formal_k_boundary_v2 import K_ITEM, k_gate
from test_k_fixtures_v2 import KFixture


def future_bomb_worker(scope, deadline):
    import formal_data_load_v3 as loader
    with patch.object(loader, "load_targets", side_effect=AssertionError("future/target reader called")) as bomb:
        result = runner.selection_worker(scope, deadline)
        bomb.assert_not_called()
        return result


class KEntryTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.fixture = KFixture(Path(self.temp.name))

    def scope(self):
        return k_gate(*self.fixture.controls(), self.fixture.output)

    def reject(self, fixture):
        with patch.object(runner, "bounded_call", side_effect=AssertionError("worker started")) as called:
            with self.assertRaises((ValueError, KeyError)):
                runner.run(*fixture.entries(), fixture.output)
            called.assert_not_called()

    def test_exact_authorized_input_scope_passes_without_freezing_K(self):
        scope = self.scope()
        self.assertEqual(set(scope["request"]["data_artifacts"]), {"D0", "A"})
        self.assertNotEqual(self.fixture.prereg["unresolved"][K_ITEM]["status"], "FROZEN")

    def test_other_permissions_missing_tool_SHA_or_expiry_refuse_before_read(self):
        for case in ("unapproved", "purpose", "missing_K", "changed_K", "missing_R03", "expiry"):
            with self.subTest(case=case), tempfile.TemporaryDirectory() as temporary:
                f = KFixture(Path(temporary))
                if case == "unapproved": f.auth["authorized"] = False
                elif case == "purpose": f.auth["purpose"] = "engineering"
                elif case == "missing_K": del f.auth["K_tool_sha256"]
                elif case == "changed_K": f.request["K_code_sha256"]["formal_k_run_v2.py"] = "0" * 64
                elif case == "missing_R03": del f.auth["tool_sha256"]
                else: f.auth["expires_at"] = "2000-01-01T00:00:00+00:00"
                self.reject(f)
        data, hashes = self.fixture.controls()
        policy = json.loads(data["policy"]); policy["calibration_pilot"] = policy.pop("input_only_K")
        data["policy"] = canonical(policy); hashes["policy"] = digest(data["policy"])
        with self.assertRaises(ValueError): k_gate(data, hashes, self.fixture.output)

    def test_targets_B_V0_and_unlisted_parents_refuse_before_worker(self):
        for case in ("targets", "B", "V0", "outside"):
            with self.subTest(case=case), tempfile.TemporaryDirectory() as temporary:
                f = KFixture(Path(temporary))
                if case == "targets": f.request["data_artifacts"]["D0"]["targets"] = {"path": "never-open"}
                else: f.request["data_artifacts"]["A"]["inputs"]["parent_logs"] = [f.names.get(case, "outside")]
                self.reject(f)

    def test_decision_source_and_registered_candidate_changes_refuse(self):
        for case in ("decision", "source", "source_bytes", "candidates", "n_min"):
            with self.subTest(case=case), tempfile.TemporaryDirectory() as temporary:
                f = KFixture(Path(temporary))
                if case == "decision": f.decision += b" "
                elif case == "source": f.request["feature_source"]["sha256"] = "0" * 64
                elif case == "source_bytes":
                    wrong = Path(temporary) / "wrong_source.py"; wrong.write_bytes(b"raise AssertionError('executed')")
                    f.request["feature_source"]["path"] = str(wrong)
                else:
                    rule = f.prereg["unresolved"][K_ITEM]["decision"]
                    if case == "candidates": rule["candidates"]["K_E"] = [2]
                    else: rule["n_min"] = 1
                self.reject(f)

    def test_numeric_hash_mismatch_and_future_channel_fail_with_no_output(self):
        item = self.fixture.request["data_artifacts"]["A"]["inputs"]
        item["sha256"] = "0" * 64
        with self.assertRaises(ValueError): future_bomb_worker(self.scope(), time.monotonic() + 20)
        bundle = json.loads(Path(item["path"]).read_bytes())
        bundle["records"][0]["Y"] = [1]
        Path(item["path"]).write_bytes(canonical(bundle)); item["sha256"] = digest(Path(item["path"]).read_bytes())
        with self.assertRaisesRegex(ValueError, "forbidden extra"):
            future_bomb_worker(self.scope(), time.monotonic() + 20)
        self.assertFalse(self.fixture.output.exists())

    def test_worker_timeout_or_failure_never_commits_or_retries(self):
        with patch.object(runner, "bounded_call", side_effect=ValueError("synthetic timeout")) as called:
            with patch.object(runner, "accept_candidate", side_effect=AssertionError("failed commit")) as committed:
                with self.assertRaisesRegex(ValueError, "synthetic timeout"):
                    runner.run(*self.fixture.entries(), self.fixture.output)
                called.assert_called_once(); committed.assert_not_called()
        self.assertFalse(self.fixture.output.exists())

    def test_commit_budget_deadline_and_existing_output_refuse(self):
        scope = self.scope(); result = {"status": "SELECTED_PENDING_USER_FREEZE"}
        scope["request"]["limits"]["output_bytes"] = 1
        with self.assertRaisesRegex(ValueError, "output budget"):
            runner.write_candidate(scope, result, time.monotonic() + 20)
        self.assertFalse(self.fixture.output.exists())
        scope["request"]["limits"]["output_bytes"] = 100000
        with self.assertRaisesRegex(ValueError, "time budget"):
            runner.write_candidate(scope, result, time.monotonic() - 1)
        self.assertFalse(self.fixture.output.exists())
        self.fixture.output.mkdir(); self.reject(self.fixture)

    def test_blocked_selection_records_failure_and_no_freeze(self):
        scope = self.scope()
        candidate = runner.write_candidate(scope, {"status": "BLOCKED_MINIMUM_CANDIDATE_INVALID",
            "levels": {"E": {"reason": "INSUFFICIENT_ROWS_OR_DISTINCT_ROWS"}}}, time.monotonic() + 20)
        result = runner.accept_candidate(scope, candidate, time.monotonic() + 20)
        self.assertEqual(result["exit_code"], 2)
        receipt = json.loads((self.fixture.output / "completion.json").read_bytes())
        self.assertEqual(receipt["status"], "BLOCKED_SELECTION")
        self.assertFalse(receipt["actual_K_frozen"])

    def test_D0_only_normalizers_and_determinism_with_changed_A(self):
        from formal_data_load_v3 import load_inputs
        scope = self.scope()
        d0, a = [load_inputs(scope["data"], scope["hashes"], role=r, authorization_key="input_only_K") for r in ("D0", "A")]
        source = scope["request"]["feature_source"]
        one = selector.select_k(d0, a, source, lambda: None)
        self.assertEqual(canonical(one), canonical(selector.select_k(d0, a, source, lambda: None)))
        for row in a: row["agents"][0, :, 0] += 10000
        two = selector.select_k(d0, a, source, lambda: None)
        self.assertEqual(one["normalizers"], two["normalizers"])

    def test_public_entry_future_bomb_nested_assignments_and_receipt(self):
        before = canonical(self.fixture.prereg)
        with patch.object(runner, "selection_worker", future_bomb_worker):
            result = runner.run(*self.fixture.entries(), self.fixture.output)
        self.assertEqual(result["status"], "COMPLETED_SELECTION")
        report = json.loads((self.fixture.output / "selection.json").read_bytes())
        selected = report["result"]
        self.assertEqual(selected["values"], {"K_E": 4, "K_M": 2, "K_N": 2, "n_min": 30})
        self.assertFalse(selected["actual_K_frozen"])
        self.assertEqual(canonical(self.fixture.prereg), before)
        for role, assignments in selected["assignments"].items():
            for record, full in assignments["N"].items():
                self.assertTrue(full.startswith(assignments["M"][record] + "/"))
                self.assertTrue(assignments["M"][record].startswith(assignments["E"][record] + "/"))
        self.assertEqual(report["data_sha256"].keys(), {"D0", "A"})


if __name__ == "__main__":
    unittest.main()
