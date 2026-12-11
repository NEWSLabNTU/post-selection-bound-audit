"""(v4: remote v13, artifacts v4.) Linux test of remote v13's optional failure evidence (real snapshot/collect/run tail; no SSH, no /proc scan).

readback() itself is replaced by a fixed FAILED/COMPLETE row so only v10's new tail is exercised:
independent per-file collection, caps, O_NOFOLLOW, and the drop order to fit the return cap.
/home/thsxw/skillformer_envs/sf_server_cu128/bin/python -I -B test_remote_failure_evidence_wsl_v1.py [REPORT.json]
"""
from __future__ import annotations

import io
import json
import os
import sys
import tempfile
import time
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / "POST_20261106_SHARED_GPU_V1"),
                str(HERE.parent / "POST_20261106_DETACHED_LAUNCH_V1")]
import a4_detached_remote_v13 as remote  # noqa: E402
import stabilization_artifacts_v4 as art  # noqa: E402

REPORT = {}
OUTPUT_BYTES = 46137344


class Stdout:
    def __init__(self):
        self.buffer = io.BytesIO()


def config(root, outcome_return):
    return {"action": "task-readback", "entry": "a4_test_readback", "plan_sha256": "a" * 64,
            "target": {"entry": "a4_test_task", "plan_sha256": "b" * 64, "remote_root": str(root), "marker": "m"},
            "transport_seconds": 60, "output_bytes": OUTPUT_BYTES, "return_bytes": outcome_return,
            "cutoff": (datetime.now(timezone.utc) + timedelta(hours=1)).isoformat()}


def run(root, return_bytes, outcome="FAILED"):
    row = {"outcome": outcome, "evidence": {"stdout.bin": remote.base.encode_artifact(b"")}}
    out = Stdout()
    os.environ["SF_A4_MONOTONIC_ORIGIN"] = repr(time.monotonic())
    with patch.object(remote, "readback", return_value=dict(row, evidence=dict(row["evidence"]))), \
            patch.object(remote.base, "own_root", side_effect=Path), patch.object(sys, "stdout", out):
        code = remote.run(config(root, return_bytes))
    value = json.loads(out.buffer.getvalue())
    return code, value, len(out.buffer.getvalue())


def make_root(folder, *, log=100_000, record=50_000, curve=5_000, provenance=None):
    root = Path(folder) / "a4_test_task"
    (root / "training" / "prefix").mkdir(parents=True)
    for name, size in ((art.LOG_PATH, log), (art.FAILURE_PATH, record), (art.CURVE_PATH, curve),
                       (art.PROVENANCE_PATH, provenance)):
        if size is not None:
            (root / name).write_bytes(b"x" * size)
    return root


class FailureEvidence(unittest.TestCase):
    def test_all_three_collected_under_caps(self):
        with tempfile.TemporaryDirectory() as folder:
            code, value, size = run(make_root(folder), 64 << 20)
            self.assertEqual(code, 0)
            self.assertEqual(set(value["evidence"]) - {"stdout.bin"},
                             {art.LOG_PATH, art.CURVE_PATH, art.FAILURE_PATH})
            REPORT["all_three"] = {"return_bytes": size}

    def test_drop_order_log_then_record_then_curve(self):
        with tempfile.TemporaryDirectory() as folder:
            root = make_root(folder)
            _, full, full_size = run(root, 64 << 20)

            def without(*names):  # exact size after removing entries; 20-byte margins absorb timestamps
                value = json.loads(json.dumps(full))
                for name in names:
                    del value["evidence"][name]
                return len(remote.canonical(value))

            margin = 20
            _, value, _ = run(root, full_size - margin)
            self.assertEqual(set(value["evidence"]) - {"stdout.bin"}, {art.CURVE_PATH, art.FAILURE_PATH})
            _, value, _ = run(root, without(art.LOG_PATH) - margin)
            self.assertEqual(set(value["evidence"]) - {"stdout.bin"}, {art.CURVE_PATH})
            _, value, _ = run(root, without(art.LOG_PATH, art.FAILURE_PATH) - margin)
            self.assertEqual(set(value["evidence"]) - {"stdout.bin"}, set())
            with self.assertRaisesRegex(ValueError, "detached return exceeds cap"):
                run(root, without(art.LOG_PATH, art.FAILURE_PATH, art.CURVE_PATH) - margin)
            REPORT["drop_order"] = ["log", "failure_record", "curve", "then refuse"]

    def test_provenance_collected_and_dropped_after_log(self):
        with tempfile.TemporaryDirectory() as folder:
            root = make_root(folder, provenance=80_000)
            _, full, full_size = run(root, 64 << 20)
            self.assertEqual(set(full["evidence"]) - {"stdout.bin"},
                             {art.LOG_PATH, art.CURVE_PATH, art.FAILURE_PATH, art.PROVENANCE_PATH})

            def without(*names):
                value = json.loads(json.dumps(full))
                for name in names:
                    del value["evidence"][name]
                return len(remote.canonical(value))

            _, value, _ = run(root, without(art.LOG_PATH) - 20)
            self.assertEqual(set(value["evidence"]) - {"stdout.bin"}, {art.CURVE_PATH, art.FAILURE_PATH})
            _, value, _ = run(root, full_size - 20)
            self.assertEqual(set(value["evidence"]) - {"stdout.bin"},
                             {art.CURVE_PATH, art.FAILURE_PATH, art.PROVENANCE_PATH})
            REPORT["provenance_drop_order"] = ["log", "provenance", "failure_record", "curve"]

    def test_symlinked_curve_not_followed_others_kept(self):
        with tempfile.TemporaryDirectory() as folder:
            root = make_root(folder, curve=None)
            secret = Path(folder) / "outside.json"
            secret.write_bytes(b"outside the task root")
            os.symlink(secret, root / art.CURVE_PATH)
            _, value, _ = run(root, 64 << 20)
            self.assertEqual(set(value["evidence"]) - {"stdout.bin"}, {art.LOG_PATH, art.FAILURE_PATH})
            REPORT["symlink_curve_skipped"] = True

    def test_symlinked_prefix_directory_not_followed(self):
        with tempfile.TemporaryDirectory() as folder:
            root = make_root(folder, curve=None, record=None)
            os.rmdir(root / "training" / "prefix")
            elsewhere = Path(folder) / "elsewhere"
            elsewhere.mkdir()
            (elsewhere / "prefix_curve.json").write_bytes(b"{}")
            os.symlink(elsewhere, root / "training" / "prefix")
            _, value, _ = run(root, 64 << 20)
            self.assertEqual(set(value["evidence"]) - {"stdout.bin"}, {art.LOG_PATH})
            REPORT["symlink_prefix_dir_skipped"] = True

    def test_over_cap_record_skipped_others_kept(self):
        with tempfile.TemporaryDirectory() as folder:
            root = make_root(folder)
            with open(root / art.FAILURE_PATH, "r+b") as stream:
                stream.truncate(art.FAILURE_RECORD_CAP + 1)
            _, value, _ = run(root, 64 << 20)
            self.assertEqual(set(value["evidence"]) - {"stdout.bin"}, {art.LOG_PATH, art.CURVE_PATH})
            REPORT["over_cap_record_skipped"] = True

    def test_complete_outcome_collects_nothing_extra(self):
        with tempfile.TemporaryDirectory() as folder:
            _, value, _ = run(make_root(folder), 64 << 20, outcome="COMPLETE")
            self.assertEqual(set(value["evidence"]), {"stdout.bin"})
            REPORT["complete_no_failure_evidence"] = True

    def test_launch_refuses_other_stage_before_any_write(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder) / "a4_never"
            cfg = {"stage": "codec-1", "target": {"remote_root": str(root), "entry": "a4_never"}}
            with self.assertRaisesRegex(ValueError, "limited to the A4 raw/output_only reruns"):
                remote.launch(cfg, time.monotonic(), time.monotonic() + 5)
            self.assertFalse(root.exists())
            REPORT["launch_stage_refused"] = True


if __name__ == "__main__":
    assert sys.executable == "/home/thsxw/skillformer_envs/sf_server_cu128/bin/python", sys.executable
    out = sys.argv.pop(1) if len(sys.argv) > 1 else None
    program = unittest.main(exit=False, verbosity=2)
    REPORT.update(status="PASS" if program.result.wasSuccessful() else "FAIL", python=sys.version.split()[0])
    text = json.dumps(REPORT, indent=1, sort_keys=True)
    print(text)
    if out:
        with open(out, "x", encoding="utf-8") as stream:
            stream.write(text + "\n")
    sys.exit(0 if program.result.wasSuccessful() else 1)
