from __future__ import annotations

import contextlib
import hashlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path


HERE = Path(__file__).resolve().parent


def workspace_root():
    for parent in HERE.parents:
        if (parent / "aris-handoff").is_dir():
            return parent
    raise RuntimeError("workspace root not found")


ROOT = workspace_root()
TOOLS = ROOT / "aris-handoff" / "tools"
OLD_PACKAGE = (ROOT / "aris-handoff" / "runs" / "SF-OBS-BOUNDARY-20261026-v1"
               / "local_engineering_batch3"
               / "POST_20261101_FULL_BATCH_LEDGER_IMPORT_LOCAL_V1")
for item in (str(TOOLS), str(OLD_PACKAGE), str(HERE)):
    if item not in sys.path:
        sys.path.insert(0, item)

import formal_extraction_ledger_v2 as ledger_tool  # noqa: E402
import formal_full_batch_ledger_plan_v1 as plan_tool  # noqa: E402
import validate_full_batch_acceptance_v1 as validator  # noqa: E402


P1 = "2021.01.01.00.00.01_veh-01"
P2 = "2021.01.01.00.00.02_veh-02"
P3 = "2021.01.01.00.00.03_veh-03"
NOW = "2026-11-01T00:00:00+00:00"


def canonical(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=True, allow_nan=False,
                       separators=(",", ":")) + "\n").encode("utf-8")


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def write_json(path, value):
    path = Path(path).resolve()
    path.write_bytes(canonical(value))
    return {"path": str(path), "sha256": sha(path)}


def tool_pin(path):
    path = Path(path).resolve()
    return {"path": str(path), "sha256": sha(path)}


class Fixture:
    def __init__(self, root):
        self.root = Path(root)
        self.ledger_dir = self.root / "ledgers"
        self.ledger_dir.mkdir()
        plan = {
            "schema": "skillformer_extraction_ledger_plan_v2",
            "contract_id": validator.CONTRACT,
            "role": "D0",
            "freeze_sha256": "f" * 64,
            "parents_sha256": "e" * 64,
            "parents": [P1, P2, P3],
            "created_at_utc": NOW,
        }
        plan_pin = write_json(self.ledger_dir / "ledger_plan.json", plan)
        genesis = (self.ledger_dir / "ledger_revision_000000.json").resolve()
        ledger_tool.init(plan_pin["path"], plan_pin["sha256"], str(genesis))
        self.head = tool_pin(genesis)
        self.pre = dict(self.head)
        self.ledger_pin = tool_pin(TOOLS / "formal_extraction_ledger_v2.py")
        self.receipt_pin = tool_pin(TOOLS / "formal_parent_receipt_v3.py")
        self.plan_tool_pin = tool_pin(OLD_PACKAGE / "formal_full_batch_ledger_plan_v1.py")
        self.plan_spec = self._make_plan_spec()
        self.plan_spec_pin = write_json(self.root / "full_batch_plan.json", self.plan_spec)
        self.rows = []
        self._accept(P1, 1)
        self._accept(P2, 2)
        self.post = dict(self.head)

    def _make_plan_spec(self):
        return {
            "schema": "skillformer_full_batch_ledger_plan_spec_v1",
            "contract_id": validator.CONTRACT,
            "role": "D0",
            "ledger_tool": self.ledger_pin,
            "authoritative_ledger": self.pre,
            "batches": [{
                "batch_id": "full-001",
                "parents": [P1, P2],
                "estimated_physical_read_bytes": 100,
                "estimated_rchar_bytes": 200,
                "estimated_output_bytes": 300,
                "estimated_peak_rss_kib": 400,
                "estimated_wall_seconds": 500,
                "estimate_basis": "synthetic",
            }],
            "deferred": [{
                "parent_log": P3,
                "state": "NOT_STARTED",
                "reason": "later batch",
                "decision_reference": "synthetic",
            }],
            "invariants": plan_tool.INVARIANTS,
            "created_at_utc": NOW,
        }

    def _transition(self, change, suffix):
        change_pin = write_json(self.ledger_dir / ("transition_" + suffix + ".json"), change)
        old = json.loads(Path(self.head["path"]).read_text(encoding="utf-8"))
        output = (self.ledger_dir / ("ledger_revision_%06d_%s.json"
                                     % (old["revision"] + 1, suffix))).resolve()
        ledger_tool.transition(self.head["path"], self.head["sha256"],
                               change_pin["path"], change_pin["sha256"], str(output))
        self.head = tool_pin(output)

    def _accept(self, parent, number):
        attempt = "attempt-%d" % number
        request_sha = ("%x" % number) * 64
        policy_sha = ("%x" % (number + 8)) * 64
        running = {
            "schema": "skillformer_extraction_ledger_transition_v2",
            "contract_id": validator.CONTRACT,
            "role": "D0",
            "parent_log": parent,
            "from_state": "NOT_STARTED",
            "to_state": "RUNNING",
            "attempt_id": attempt,
            "occurred_at_utc": NOW,
            "request_sha256": request_sha,
            "policy_sha256": policy_sha,
            "record": None,
            "retry_approval": None,
        }
        self._transition(running, "%d_running" % number)
        receipt = {
            "schema": "skillformer_parent_engineering_receipt_v2",
            "status": "ENGINEERING_ACCEPTED",
            "role": "D0",
            "parent_log": parent,
            "attempt_id": attempt,
            "control_sha256": {"request": request_sha, "policy": policy_sha},
            "records": 1,
        }
        receipt_pin = write_json(self.root / ("receipt_%d.json" % number), receipt)
        terminal = dict(running)
        terminal.update({
            "from_state": "RUNNING",
            "to_state": "ENGINEERING_ACCEPTED",
            "record": receipt_pin,
        })
        self._transition(terminal, "%d_accepted" % number)
        self.rows.append({
            "parent_log": parent,
            "attempt_id": attempt,
            "request_sha256": request_sha,
            "policy_sha256": policy_sha,
            "receipt": receipt_pin,
        })

    def spec(self):
        return {
            "schema": "skillformer_full_batch_acceptance_spec_v1",
            "contract_id": validator.CONTRACT,
            "role": "D0",
            "batch_id": "full-001",
            "plan_tool": self.plan_tool_pin,
            "plan_spec": self.plan_spec_pin,
            "ledger_tool": self.ledger_pin,
            "receipt_tool": self.receipt_pin,
            "pre_ledger": self.pre,
            "post_ledger": self.post,
            "receipts": [dict(row) for row in self.rows],
            "created_at_utc": NOW,
        }


class FullBatchAcceptanceTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.fixture = Fixture(self.root)

    def tearDown(self):
        self.temp.cleanup()

    def run_spec(self, spec, name="spec"):
        spec_pin = write_json(self.root / (name + ".json"), spec)
        output = (self.root / (name + "_result.json")).resolve()
        result = validator.validate(spec_pin["path"], spec_pin["sha256"], str(output))
        return result, output

    def test_valid_two_parent_batch_passes_without_mutating_ledgers(self):
        before_pre = sha(self.fixture.pre["path"])
        before_post = sha(self.fixture.post["path"])
        result, output = self.run_spec(self.fixture.spec())
        self.assertEqual(result["status"],
                         "BATCH_ENGINEERING_ACCEPTANCE_VALIDATED_LOCAL_ONLY")
        self.assertEqual(result["parents"], [P1, P2])
        self.assertEqual(result["post_ledger_revision"] - result["pre_ledger_revision"], 4)
        self.assertFalse(result["numeric_arrays_opened"])
        self.assertFalse(result["loader_run"])
        self.assertFalse(result["authorizes_loader"])
        self.assertEqual(sha(self.fixture.pre["path"]), before_pre)
        self.assertEqual(sha(self.fixture.post["path"]), before_post)
        self.assertTrue(output.is_file())

    def test_wrong_request_binding_is_refused(self):
        spec = self.fixture.spec()
        spec["receipts"][0]["request_sha256"] = "d" * 64
        with self.assertRaisesRegex(validator.Refused, "RUNNING transition differs"):
            self.run_spec(spec, "wrong_request")

    def test_swapped_receipt_rows_are_refused(self):
        spec = self.fixture.spec()
        spec["receipts"] = list(reversed(spec["receipts"]))
        with self.assertRaisesRegex(validator.Refused, "receipt parents differ"):
            self.run_spec(spec, "swapped")

    def test_extra_non_batch_transitions_are_refused(self):
        planned_rows = [dict(row) for row in self.fixture.rows]
        self.fixture._accept(P3, 3)
        spec = self.fixture.spec()
        spec["post_ledger"] = dict(self.fixture.head)
        spec["receipts"] = planned_rows
        with self.assertRaisesRegex(validator.Refused,
                                    "exactly two transitions per parent"):
            self.run_spec(spec, "extra_parent")

    def test_plan_must_bind_exact_pre_ledger(self):
        spec = self.fixture.spec()
        spec["pre_ledger"] = self.fixture.post
        with self.assertRaisesRegex(validator.Refused,
                                    "plan does not bind the acceptance pre ledger"):
            self.run_spec(spec, "wrong_pre")

    def test_cli_failure_returns_nonzero_and_writes_no_output(self):
        spec_pin = write_json(self.root / "cli_spec.json", self.fixture.spec())
        output = (self.root / "cli_output.json").resolve()
        stderr = io.StringIO()
        with contextlib.redirect_stderr(stderr):
            code = validator.main([spec_pin["path"], "0" * 64, str(output)])
        self.assertEqual(code, 2)
        self.assertFalse(output.exists())
        self.assertIn("REFUSED:", stderr.getvalue())

    def test_existing_output_is_refused(self):
        spec_pin = write_json(self.root / "existing_spec.json", self.fixture.spec())
        output = (self.root / "existing_output.json").resolve()
        output.write_text("occupied", encoding="utf-8")
        stderr = io.StringIO()
        with contextlib.redirect_stderr(stderr):
            code = validator.main([spec_pin["path"], spec_pin["sha256"], str(output)])
        self.assertEqual(code, 2)
        self.assertEqual(output.read_text(encoding="utf-8"), "occupied")


if __name__ == "__main__":
    unittest.main(verbosity=2)
