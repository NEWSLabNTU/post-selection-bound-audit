"""N13 apply CLI tests using the historical evidence and a disposable policy copy."""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import a4_raw_replay_cleanup_apply_v1 as tool


class ApplyTest(unittest.TestCase):
    def test_copy_round_trip_and_authorization_rejections(self):
        live = tool.c.LIVE_POLICY
        initial = live.read_bytes()
        sha = tool.digest(initial)
        with tempfile.TemporaryDirectory(dir=HERE / "test-evidence") as folder:
            root = Path(folder)
            policy, approval, record, review = (root / name for name in (
                "copy.json", "approval.json", "result", "synthetic_review.md"))
            policy.write_bytes(initial)
            review.write_bytes(b"Verdict: PASS\nSYNTHETIC TEST ONLY\n")
            pin = tool.preview.attempt2.pin(review, tool.c.sha(review))
            verbatim = tool.approved_verbatim(sha, pin["sha256"])
            auth = {"schema": tool.SCHEMA, "decision": "AUTHORIZED", "test_only": True,
                    "target": tool.preview.TARGET, "policy_sha256": sha, "cleanup_review": tool.CLEANUP_REVIEW,
                    "delivery_review": pin, "user_approval_verbatim": verbatim}

            def invoke(*, obj=auth, expected=sha, selected=policy, mode="test-copy", dest=record):
                approval.write_bytes(tool.canonical(obj))
                return subprocess.run([sys.executable, "-I", "-B", str(Path(tool.__file__)), mode,
                                       "--policy", str(selected), "--before-sha256", expected,
                                       "--approval", str(approval), "--approval-sha256", tool.c.sha(approval),
                                       "--record-dir", str(dest)], capture_output=True, timeout=25)

            refused = invoke(obj=dict(auth, user_approval_verbatim="not authorized"))
            self.assertEqual(refused.returncode, 2)
            self.assertIn(b"exact separate user approval", refused.stderr)
            refused = invoke(expected="0" * 64)
            self.assertEqual(refused.returncode, 2)
            self.assertIn(b"approval identity differs", refused.stderr)
            refused = invoke(selected=live)
            self.assertEqual(refused.returncode, 2)
            self.assertIn(b"requires a policy copy", refused.stderr)
            refused = invoke(mode="apply", selected=live, dest=tool.LIVE_RECORDS)
            self.assertEqual(refused.returncode, 2)
            self.assertIn(b"approval identity differs", refused.stderr)
            block = root / "blocked_review.md"
            block.write_bytes(b"Verdict: BLOCK\nSYNTHETIC TEST ONLY\n")
            block_pin = tool.preview.attempt2.pin(block, tool.c.sha(block))
            refused = invoke(obj=dict(auth, delivery_review=block_pin,
                                      user_approval_verbatim=tool.approved_verbatim(sha, block_pin["sha256"])))
            self.assertEqual(refused.returncode, 2)
            self.assertIn(b"explicit PASS", refused.stderr)
            self.assertFalse(record.exists())
            self.assertEqual(policy.read_bytes(), initial)
            lock = policy.with_name(policy.name + ".raw-replay-cleanup-apply.lock")
            lock.write_bytes(b"another writer")
            self.assertEqual(invoke().returncode, 2)
            self.assertEqual(lock.read_bytes(), b"another writer")
            lock.unlink()
            policy.write_bytes(initial + b" ")
            refused = invoke()
            self.assertEqual(refused.returncode, 2)
            self.assertIn(b"current policy SHA differs", refused.stderr)
            self.assertFalse(record.exists())
            policy.write_bytes(initial)

            result = invoke()
            self.assertEqual(result.returncode, 0, result.stderr)
            receipt = json.loads(result.stdout)
            self.assertEqual(receipt, json.loads((record / "AUDIT_COMMITTED.json").read_bytes()))
            self.assertEqual(receipt["status"], "APPLIED_TEST_COPY")
            self.assertEqual((record / "POLICY_BEFORE.json").read_bytes(), initial)
            self.assertEqual(receipt["policy_after_sha256"], tool.c.sha(policy))
            self.assertEqual(receipt["prepared_audit_sha256"], tool.c.sha(record / "AUDIT_PREPARED.json"))
            self.assertFalse(receipt["hold_released"])
            self.assertTrue(receipt["full_lock"] and receipt["bytes_outside_target_row_equal"])
            values = json.loads(policy.read_bytes())
            row = values[tool.preview.TARGET]
            old = json.loads(initial)
            old[tool.preview.TARGET].update(remote_occupancy="RELEASED",
                                            **{tool.preview.FIELD: row[tool.preview.FIELD]})
            self.assertEqual(values, old)
            self.assertEqual(row[tool.preview.FIELD]["outcome_preserved"], "UNRESOLVED")
            self.assertEqual(invoke().returncode, 2)
            self.assertEqual(live.read_bytes(), initial)
            print(json.dumps(receipt, sort_keys=True))


if __name__ == "__main__":
    unittest.main(verbosity=2)
