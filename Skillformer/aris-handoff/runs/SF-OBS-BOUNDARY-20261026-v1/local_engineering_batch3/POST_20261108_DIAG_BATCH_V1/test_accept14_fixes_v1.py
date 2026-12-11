# -*- coding: utf-8 -*-
"""Acceptance v14 regressions for review round 1 (B3, B4), run on the server (v1).

- B3: the deciding GPU observation of an admission is chosen by phase after a canonical-JSON round trip (sorted keys
  put post_load before startup): startup PASS + post_load INSUFFICIENT is a refusal; post_load without a passing
  startup is refused as malformed.
- B4: a COMPLETE run's diagnostics must cover every update with its 32-index batch, carry no recorder truncation, and
  have a step-0 row matching the result; returned files must equal the supervisor's records.
usage: python -I -B test_accept14_fixes_v1.py
"""
from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import a4_detached_accept_v14 as acc  # noqa: E402
from a4_action_wire_v3 import canonical, digest  # noqa: E402


def obs(phase, decision):
    return {"phase": phase, "decision": decision, "free_mib": 9000, "cap_mib": 8192}


def rows(n):
    return b"".join(canonical({"update": u, "loss": 1.0, "batch": list(range(32))}) for u in range(1, n + 1))


def diag(step0_ade=2.5, variant="Q", attention="qk_rms", validations=((1, 2.0),)):
    lines = [{"kind": "step0_V0", "update": 0, "V0_ADE": step0_ade, "variant": variant, "attention": attention,
              "d0_record_ids": {"count": 3, "sha256": "0" * 64}}]
    lines += [{"kind": "validation", "update": u, "V0_ADE": a} for u, a in validations]
    return b"".join(canonical(x) for x in lines)


RESULT = {"actual_updates": 5, "step0_V0_ADE": 2.5, "diagnostic_variant": "Q", "attention": "qk_rms",
          "validations": [{"update": 1, "V0_ADE": 2.0}]}
REQUEST = {"training": {"diagnostic_variant": "Q"}}


class B3(unittest.TestCase):
    def roundtrip(self, value):
        return json.loads(canonical(value))

    def test_post_load_refusal_after_round_trip(self):
        value = self.roundtrip({"startup": obs("startup", "PASS"), "post_load": obs("post_load", "INSUFFICIENT")})
        self.assertEqual(list(value), ["post_load", "startup"])  # the order that misled the old code
        self.assertEqual(acc.admission_decision(value), "INSUFFICIENT")

    def test_startup_only_and_malformed(self):
        self.assertEqual(acc.admission_decision({"startup": obs("startup", "UNKNOWN")}), "UNKNOWN")
        with self.assertRaises(ValueError):
            acc.admission_decision({"post_load": obs("post_load", "INSUFFICIENT")})
        with self.assertRaises(ValueError):
            acc.admission_decision({"startup": obs("startup", "INSUFFICIENT"),
                                    "post_load": obs("post_load", "PASS")})
        RESULTS["B3"] = True


class B4(unittest.TestCase):
    def files(self, steps, diagnostics, **extra):
        return {"training/diagnostics/steps.jsonl": steps, "training/diagnostics/diagnostics.jsonl": diagnostics,
                **extra}

    def check(self, files):
        return acc.diagnostics_check("qout1001", files, RESULT, None, complete=True, request=REQUEST)

    def test_complete_valid(self):
        step0, validations, steps = self.check(self.files(rows(5), diag()))
        self.assertEqual((step0["V0_ADE"], len(steps), validations), (2.5, 5, RESULT["validations"]))

    def test_complete_rejects_missing_or_inconsistent_records(self):
        bad = {"empty steps": self.files(b"", diag()), "short steps": self.files(rows(4), diag()),
               "step-0 ADE": self.files(rows(5), diag(step0_ade=2.6)),
               "step-0 variant": self.files(rows(5), diag(variant="L")),
               "truncated": self.files(rows(5), diag(), **{"training/diagnostics/TRUNCATED.json": b"{}"}),
               "batch size": self.files(rows(5).replace(b"31]", b"31,32]", 1), diag())}
        refused = {}
        for label, files in bad.items():
            with self.assertRaises(ValueError, msg=label):
                self.check(files)
            refused[label] = True
        RESULTS["B4_diagnostics"] = refused

    def test_returned_files_must_equal_supervisor_records(self):
        files = {"training/completion.json": b"{}", "child_a1_stdout.bin": b"x"}
        pins = {"files": {"training/completion.json": {"size_bytes": 2, "sha256": digest(b"{}")},
                          "training/checkpoint.pt": {"size_bytes": 9, "sha256": "1" * 64}},
                "gpu_evidence": {}, "child_logs": {"child_a1_stdout.bin": {"size_bytes": 1, "sha256": digest(b"x")}}}
        acc.check_returned("r", files, pins)
        with self.assertRaises(ValueError):
            acc.check_returned("r", dict(files, **{"child_a1_stdout.bin": b"y"}), pins)
        with self.assertRaises(ValueError):
            acc.check_returned("r", dict(files, **{acc.remote.PROVENANCE_SUMMARY: b"{}"}), pins)
        RESULTS["B4_returned_vs_pins"] = True


RESULTS = {}

if __name__ == "__main__":
    program = unittest.main(exit=False, verbosity=2)
    print(json.dumps({"status": "PASS" if program.result.wasSuccessful() else "FAIL",
                      "tests_run": program.result.testsRun, "results": RESULTS}, indent=1))
    sys.exit(0 if program.result.wasSuccessful() else 1)
