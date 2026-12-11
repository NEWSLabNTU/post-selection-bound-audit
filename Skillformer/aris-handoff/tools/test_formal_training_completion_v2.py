"""R06 final-round completion chain regressions; synthetic temporary files only."""
import copy
import json
import tempfile
import time
import unittest
from pathlib import Path
from unittest.mock import patch

import torch

import formal_data_boundary_v3 as data_boundary
import formal_training_boundary_v2 as boundary
import formal_training_run_v2 as runner
from test_training_fixtures_v2 import TrainingFixture


def asset_entry(scope):
    output = Path(scope["output"])
    completion = output / "completion.json"
    return {"path": str(output / "checkpoint.pt"),
            "sha256": data_boundary.digest((output / "checkpoint.pt").read_bytes()),
            "provenance_path": str(output / "provenance.json"),
            "provenance_sha256": data_boundary.digest((output / "provenance.json").read_bytes()),
            "completion_path": str(completion),
            "completion_sha256": data_boundary.digest(completion.read_bytes()) if completion.exists() else "0" * 64,
            "producer_attempt_id": scope["request"]["attempt_id"],
            "producer_request_sha256": scope["hashes"]["request"]}


class CompletionTests(unittest.TestCase):
    def test_late_child_check_and_parent_supervision_failure_never_make_receipt(self):
        for failure in ("after_child_provenance", "parent_supervision"):
            with self.subTest(failure=failure), tempfile.TemporaryDirectory() as temporary:
                fixture = TrainingFixture(Path(temporary))
                scope = boundary.formal_gate(*fixture.controls(), fixture.output)
                original_check = runner.check_budget

                def check(deadline, expiry):
                    original_check(deadline, expiry)
                    if failure == "after_child_provenance" and (fixture.output / "provenance.json").exists():
                        raise ValueError("injected late child check failure")

                def failed_supervision(worker, arguments, deadline):
                    worker(*arguments)
                    raise ValueError("injected parent supervision failure")

                with patch.object(runner, "check_budget", side_effect=check), \
                        patch.object(runner, "bounded_call", side_effect=failed_supervision):
                    with self.assertRaisesRegex(ValueError, "injected"):
                        runner.run(*fixture.entries(), fixture.output)
                self.assertTrue((fixture.output / "checkpoint.pt").exists())
                report = json.loads((fixture.output / "provenance.json").read_bytes())
                self.assertEqual(report["status"], "PENDING_PARENT_ACCEPTANCE")
                self.assertFalse((fixture.output / "completion.json").exists())
                with patch.object(torch, "load", side_effect=AssertionError("deserialization reached")) as loaded:
                    with self.assertRaises((ValueError, OSError, KeyError)):
                        boundary.load_codec_checkpoint(scope, None, asset_entry(scope))
                    loaded.assert_not_called()

    def test_missing_failed_or_wrong_bound_receipts_refuse_before_deserialization(self):
        with tempfile.TemporaryDirectory() as temporary:
            fixture = TrainingFixture(Path(temporary))
            scope = boundary.formal_gate(*fixture.controls(), fixture.output)
            runner.run(*fixture.entries(), fixture.output)
            entry = asset_entry(scope)
            path = Path(entry["completion_path"])
            original = json.loads(path.read_bytes())
            cases = {"status": "FAILED", "parent_supervision": "FAILED", "child_exit_code": 1,
                     "attempt_id": "different-attempt", "request_sha256": "1" * 64,
                     "checkpoint_sha256": "2" * 64, "provenance_sha256": "3" * 64}
            for key, value in cases.items():
                changed = dict(original); changed[key] = value
                path.write_bytes(data_boundary.canonical(changed))
                bad = dict(entry, completion_sha256=data_boundary.digest(path.read_bytes()))
                with self.subTest(field=key), patch.object(torch, "load", side_effect=AssertionError("deserialization reached")) as loaded:
                    with self.assertRaises(ValueError):
                        boundary.load_codec_checkpoint(scope, None, bad)
                    loaded.assert_not_called()
            path.write_bytes(data_boundary.canonical(original))
            for key, value in (("completion_sha256", "0" * 64),
                               ("producer_attempt_id", "other-approved-attempt"),
                               ("producer_request_sha256", "4" * 64),
                               ("completion_path", str(fixture.output / ".completion.pending"))):
                bad = dict(entry); bad[key] = value
                with self.subTest(entry=key), patch.object(torch, "load", side_effect=AssertionError("deserialization reached")) as loaded:
                    with self.assertRaises((ValueError, OSError)):
                        boundary.load_codec_checkpoint(scope, None, bad)
                    loaded.assert_not_called()
            path.unlink()
            with patch.object(torch, "load", side_effect=AssertionError("deserialization reached")) as loaded:
                with self.assertRaises(OSError):
                    boundary.load_codec_checkpoint(scope, None, entry)
                loaded.assert_not_called()

    def test_attempt_ID_is_required_before_worker(self):
        with tempfile.TemporaryDirectory() as temporary:
            fixture = TrainingFixture(Path(temporary))
            del fixture.request["attempt_id"]
            with patch.object(runner, "bounded_call", side_effect=AssertionError("worker reached")) as worker:
                with self.assertRaisesRegex(ValueError, "attempt ID"):
                    runner.run(*fixture.entries(), fixture.output)
                worker.assert_not_called()

    def test_expired_or_oversized_receipt_cannot_be_committed(self):
        for failure in ("expired", "storage"):
            with self.subTest(failure=failure), tempfile.TemporaryDirectory() as temporary:
                fixture = TrainingFixture(Path(temporary))
                scope = boundary.formal_gate(*fixture.controls(), fixture.output)
                fixture.output.mkdir()
                candidate = {"status": "CANDIDATE_WRITTEN", "checkpoint_sha256": "1" * 64,
                             "provenance_sha256": "2" * 64, "artifact_bytes": 100, "kind": "codec-1"}
                deadline = time.monotonic() + 60
                if failure == "expired":
                    deadline = time.monotonic() - 1
                else:
                    scope["request"]["limits"]["output_bytes"] = 100
                with self.assertRaises(ValueError):
                    runner.accept_candidate(scope, candidate, deadline)
                self.assertFalse((fixture.output / "completion.json").exists())


if __name__ == "__main__":
    unittest.main()
