#!/usr/bin/env python3
"""Deterministic stdlib-only test/result runner; synthetic inputs only."""
import hashlib
import io
import json
from pathlib import Path
import re
import sys
import unittest

import estimands


ROOT = Path(__file__).resolve().parent


def write_json(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, sort_keys=True, indent=2) + "\n", encoding="utf-8")


def main():
    config = json.loads((ROOT / "RUN_CONFIG.json").read_text())
    fixture = json.loads((ROOT / config["input_fixture"]).read_text())
    log = io.StringIO()
    suite = unittest.defaultTestLoader.discover(str(ROOT / "tests"))
    result = unittest.TextTestRunner(stream=log, verbosity=2).run(suite)
    stable_log = re.sub(r"Ran (\d+) tests? in [0-9.]+s", r"Ran \1 tests (wall-clock timing omitted for reproducibility)", log.getvalue())
    (ROOT / "TEST_RESULTS.txt").write_text(stable_log, encoding="utf-8")
    sys.stdout.write(stable_log)
    if not result.wasSuccessful():
        return 1
    inputs = ["RUN_CONFIG.json", "INPUT_SPEC.md", "fixtures/handcomputed.json", "fixtures/HAND_CALCULATIONS.md"]
    manifest = {
        "scope": "synthetic-only local assets; no external data or credentials",
        "files": [{"path": name, "bytes": (ROOT / name).stat().st_size,
                   "sha256": hashlib.sha256((ROOT / name).read_bytes()).hexdigest()}
                  for name in sorted(inputs)],
    }
    write_json(ROOT / "INPUT_MANIFEST.json", manifest)
    evaluated = {
        policy: {"windows": [estimands.analyze_window(w, policy) for w in fixture["windows"]],
                 "aggregate": estimands.aggregate(fixture["windows"], fixture["weights"], policy)}
        for policy in config["policies"]
    }
    record = {
        "artifact_version": config["artifact_version"],
        "evidence_scope": "synthetic algebra and implementation semantics only; not production or statistical registration",
        "input_manifest_sha256": hashlib.sha256((ROOT / "INPUT_MANIFEST.json").read_bytes()).hexdigest(),
        "source_sha256": {name: hashlib.sha256((ROOT / name).read_bytes()).hexdigest()
                          for name in ("estimands.py", "tests/test_estimands.py", "run_reference.py", "package_reference.py")},
        "test_results_sha256": hashlib.sha256((ROOT / "TEST_RESULTS.txt").read_bytes()).hexdigest(),
        "arithmetic": "exact rational equality; no tolerance or scientific equivalence boundary",
        "unit": fixture["windows"][0]["unit"],
        "tests": {"passed": result.wasSuccessful(), "test_count": result.testsRun,
                  "failures": len(result.failures), "errors": len(result.errors),
                  "skipped": len(result.skipped), "fixed_seed": config["fixed_seed"],
                  "property_ledgers": config["property_ledgers"],
                  "aggregate_batches": config["property_ledgers"] // config["aggregate_batch_size"]},
        "policy_results": estimands.jsonable(evaluated),
        "restrictions": ["synthetic only", "no model calls", "no PC/server connection",
                         "no confirmatory-family/effect-boundary/policy selection",
                         "no power or coverage simulation", "no production weighting inference"],
    }
    write_json(ROOT / "RESULT.json", record)
    print("Wrote deterministic RESULT.json, INPUT_MANIFEST.json, TEST_RESULTS.txt.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
