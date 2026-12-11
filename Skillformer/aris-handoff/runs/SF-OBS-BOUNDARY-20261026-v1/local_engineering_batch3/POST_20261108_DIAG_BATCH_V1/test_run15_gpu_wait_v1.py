# -*- coding: utf-8 -*-
"""Tests of run v15 revision 2's post-load wait, GPU check lock and reservation (run on the server; v1).

- wait_for_post_load: INSUFFICIENT, INSUFFICIENT, PASS -> returns the PASS observation; two waits logged;
  post_load.json holds the PASS observation.
- wait_for_post_load: INSUFFICIENT until the wait bound -> GpuCapacityError; post_load.json holds the last observation.
- wait_for_post_load: UNKNOWN -> refused at once, nothing logged as a wait.
- gpu_check_lock: a second process gets the lock only after the first releases it; a waiter whose deadline passes
  raises; None means no lock.
- reservation on the real GPU (a 512 MiB stand-in for GPU_RESERVE_MIB, so the shared card is not squeezed): after
  `del`, the caching allocator still holds it (memory_reserved), and reset_peak_memory_stats leaves the allocated peak
  at the real use.
usage: python -I -B test_run15_gpu_wait_v1.py
"""
from __future__ import annotations

import json
import multiprocessing
import os
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / "POST_20261108_STABILIZED_DEPLOY_V1/DEPLOY_DRAFTS_V5/bundle"),
                str(HERE.parent / "POST_20261108_RAW_STAB_DIAG_V1"), str(HERE.parents[3] / "tools")]
import formal_training_run_v15 as run  # noqa: E402


def observation(decision, free=9000):
    return {"schema": run.GPU_OBSERVATION_SCHEMA, "phase": "post_load", "decision": decision, "free_mib": free,
            "cap_mib": 8192, "required_free_mib": 10240}


def scripted(decisions):
    sequence = list(decisions)

    def check(cap, phase):
        value = sequence.pop(0) if len(sequence) > 1 else sequence[0]
        obs = observation(value, 12000 if value == "PASS" else 9000)
        if value != "PASS":
            raise run.GpuCapacityError(obs)
        return obs
    return check


def hold_lock(path, ready, release):
    with run.gpu_check_lock(path, lambda: None):
        ready.set()
        release.wait(30)


class Wait(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def test_waits_then_passes(self):
        with patch.object(run, "gpu_capacity_check", scripted(["INSUFFICIENT", "INSUFFICIENT", "PASS"])), \
                patch.object(run, "POST_LOAD_POLL_SECONDS", 0.1):
            got = run.wait_for_post_load(8192, self.dir, time.monotonic() + 30, lambda: None)
        self.assertEqual(got["decision"], "PASS")
        self.assertEqual((self.dir / "post_load_waits.jsonl").read_bytes().count(b'"decision":"INSUFFICIENT"'), 2)
        self.assertEqual(json.loads((self.dir / "post_load.json").read_bytes())["decision"], "PASS")
        RESULTS["waits_then_passes"] = True

    def test_wait_bound_then_refuses(self):
        with patch.object(run, "gpu_capacity_check", scripted(["INSUFFICIENT"])), \
                patch.object(run, "POST_LOAD_POLL_SECONDS", 0.1), patch.object(run, "POST_LOAD_WAIT_SECONDS", 0.5):
            started = time.monotonic()
            with self.assertRaises(run.GpuCapacityError):
                run.wait_for_post_load(8192, self.dir, time.monotonic() + 30, lambda: None)
        self.assertLess(time.monotonic() - started, 5)
        self.assertEqual(json.loads((self.dir / "post_load.json").read_bytes())["decision"], "INSUFFICIENT")
        self.assertTrue((self.dir / "post_load_waits.jsonl").is_file())
        RESULTS["wait_bound_then_refuses"] = True

    def test_unknown_refuses_at_once(self):
        with patch.object(run, "gpu_capacity_check", scripted(["UNKNOWN"])), \
                patch.object(run, "POST_LOAD_POLL_SECONDS", 0.1):
            with self.assertRaises(run.GpuCapacityError):
                run.wait_for_post_load(8192, self.dir, time.monotonic() + 30, lambda: None)
        self.assertFalse((self.dir / "post_load_waits.jsonl").exists())
        self.assertEqual(json.loads((self.dir / "post_load.json").read_bytes())["decision"], "UNKNOWN")
        RESULTS["unknown_refuses_at_once"] = True

    def test_lock_serializes_and_respects_deadline(self):
        path = str(self.dir / "gpu_check.lock")
        ctx = multiprocessing.get_context("spawn")
        ready, release = ctx.Event(), ctx.Event()
        holder = ctx.Process(target=hold_lock, args=(path, ready, release))
        holder.start()
        self.assertTrue(ready.wait(30))
        deadline = time.monotonic() + 1.0

        def check():
            if time.monotonic() > deadline:
                raise ValueError("training time budget exceeded")
        with patch.object(run, "LOCK_POLL_SECONDS", 0.1):
            with self.assertRaises(ValueError):
                with run.gpu_check_lock(path, check):
                    self.fail("lock must not be granted while held")
            release.set()
            holder.join(30)
            entered = []
            with run.gpu_check_lock(path, lambda: None):
                entered.append(True)
        self.assertEqual(entered, [True])
        with run.gpu_check_lock(None, lambda: None):
            pass
        RESULTS["lock_serializes_and_respects_deadline"] = True

    @unittest.skipUnless(__import__("torch").cuda.is_available(), "CUDA not available")
    def test_reservation_held_by_caching_allocator(self):
        import torch
        torch.cuda.init()
        hold = torch.empty(512 << 20, dtype=torch.uint8, device="cuda:0")
        del hold
        torch.cuda.reset_peak_memory_stats(0)
        self.assertGreaterEqual(torch.cuda.memory_reserved(0), 512 << 20)
        self.assertEqual(torch.cuda.max_memory_allocated(0), torch.cuda.memory_allocated(0))
        x = torch.ones(1 << 20, device="cuda:0")
        self.assertGreaterEqual(torch.cuda.max_memory_allocated(0), 4 << 20)
        self.assertLessEqual(torch.cuda.max_memory_reserved(0), torch.cuda.memory_reserved(0))
        RESULTS["reservation_held"] = {"reserved_mib": torch.cuda.memory_reserved(0) >> 20,
                                       "peak_allocated_mib": torch.cuda.max_memory_allocated(0) >> 20}
        del x


RESULTS = {}

if __name__ == "__main__":
    program = unittest.main(exit=False, verbosity=2)
    print(json.dumps({"status": "PASS" if program.result.wasSuccessful() else "FAIL",
                      "tests_run": program.result.testsRun, "skipped": [str(t[0]) for t in program.result.skipped],
                      "results": RESULTS}, indent=1))
    sys.exit(0 if program.result.wasSuccessful() else 1)
