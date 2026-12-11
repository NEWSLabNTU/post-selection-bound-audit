"""R53 regression: real child blocking/failure cannot produce K completion."""
import json
import tempfile
import time
import unittest
from pathlib import Path
from unittest.mock import patch

import formal_k_run_v2 as runner
from formal_data_boundary_v3 import canonical
from formal_k_boundary_v2 import k_gate
from test_k_fixtures_v2 import KFixture


def mark(scope, name):
    path = Path(scope["output"]).parent / name
    with path.open("ab") as stream:
        stream.write(b"x")


def blocked_serialization_worker(scope, deadline):
    real = runner.canonical
    def blocking(value):
        if value.get("schema") == "skillformer_K_selection_v2":
            mark(scope, "serialization_entered")
            time.sleep(30)
        return real(value)
    with patch.object(runner, "canonical", side_effect=blocking):
        return runner.selection_worker(scope, deadline)


def blocked_write_worker(scope, deadline):
    real = Path.write_bytes
    def blocking(path, value):
        if path.name == "selection.json":
            mark(scope, "write_entered")
            real(path, b"partial")
            time.sleep(30)
        return real(path, value)
    with patch.object(Path, "write_bytes", blocking):
        return runner.selection_worker(scope, deadline)


def failed_after_write_worker(scope, deadline):
    mark(scope, "worker_attempts")
    runner.selection_worker(scope, deadline)
    raise ValueError("injected child failure after candidate write")


def counted_worker(scope, deadline):
    mark(scope, "worker_attempts")
    return runner.selection_worker(scope, deadline)


class KCompletionTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.fixture = KFixture(self.root)

    def test_real_public_child_serialization_timeout_has_no_completion(self):
        self.fixture.request["limits"]["seconds"] = 6
        started = time.monotonic()
        with patch.object(runner, "selection_worker", blocked_serialization_worker):
            with self.assertRaisesRegex(ValueError, "time budget"):
                runner.run(*self.fixture.entries(), self.fixture.output)
        self.assertLess(time.monotonic() - started, 12)
        self.assertEqual((self.root / "serialization_entered").read_bytes(), b"x")
        self.assertFalse(self.fixture.output.exists())

    def test_real_public_child_write_timeout_leaves_only_unaccepted_partial(self):
        self.fixture.request["limits"]["seconds"] = 6
        started = time.monotonic()
        with patch.object(runner, "selection_worker", blocked_write_worker):
            with self.assertRaisesRegex(ValueError, "time budget"):
                runner.run(*self.fixture.entries(), self.fixture.output)
        self.assertLess(time.monotonic() - started, 12)
        self.assertEqual((self.root / "write_entered").read_bytes(), b"x")
        self.assertEqual((self.fixture.output / "selection.json").read_bytes(), b"partial")
        self.assertFalse((self.fixture.output / "completion.json").exists())

    def test_real_public_child_late_failure_preserves_candidate_without_receipt(self):
        with patch.object(runner, "selection_worker", failed_after_write_worker):
            with self.assertRaisesRegex(ValueError, "injected child failure"):
                runner.run(*self.fixture.entries(), self.fixture.output)
        self.assertEqual((self.root / "worker_attempts").read_bytes(), b"x")
        candidate = json.loads((self.fixture.output / "selection.json").read_bytes())
        self.assertEqual(candidate["completion_condition"], "PENDING_PARENT_RECEIPT_AND_CHILD_EXIT0")
        self.assertFalse((self.fixture.output / "completion.json").exists())

    def test_real_public_child_output_excess_refuses_before_directory(self):
        self.fixture.request["limits"]["output_bytes"] = 1
        with patch.object(runner, "selection_worker", counted_worker):
            with self.assertRaisesRegex(ValueError, "output budget"):
                runner.run(*self.fixture.entries(), self.fixture.output)
        self.assertEqual((self.root / "worker_attempts").read_bytes(), b"x")
        self.assertFalse(self.fixture.output.exists())

    def test_worker_summary_bounded_and_receipt_budget_is_included(self):
        scope = k_gate(*self.fixture.controls(), self.fixture.output)
        candidate = runner.selection_worker(scope, time.monotonic() + 30)
        self.assertEqual(set(candidate), {"status", "selection_sha256", "artifact_bytes", "selection_status"})
        self.assertLess(len(canonical(candidate)), 512)
        scope["request"]["limits"]["output_bytes"] = candidate["artifact_bytes"]
        with self.assertRaisesRegex(ValueError, "completion exceeds"):
            runner.accept_candidate(scope, candidate, time.monotonic() + 30)
        self.assertFalse((self.fixture.output / "completion.json").exists())


if __name__ == "__main__":
    unittest.main()
