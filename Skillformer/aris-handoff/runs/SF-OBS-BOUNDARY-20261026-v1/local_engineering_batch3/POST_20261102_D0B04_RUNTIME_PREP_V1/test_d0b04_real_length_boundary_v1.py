"""Local-only d0b04 validation at the real Windows batch-path length.

The exact 12-parent bundle is passed through gate v9, runner v3 and driver
v13.  The boundary case replaces only the final worker-SSH
``subprocess.Popen`` call.  No server connection is made and the authoritative
policy and ledger remain byte-identical.  The copied boundary batch directory
is deliberately the same string length as the real BATCHES_ROOT/d0b04 path.
"""
from __future__ import annotations

import importlib.util
import json
import platform
from pathlib import Path


ROOT = Path(r"D:\Codex\Skillformer")
HANDOFF = ROOT / "aris-handoff"
TOOLS = HANDOFF / "tools"
PREP = (HANDOFF / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
        "local_engineering_batch3" / "POST_20261102_D0B04_RUNTIME_PREP_V1")
BATCHES = (HANDOFF / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
           "local_engineering_batch3" / "SCALEOUT_BATCHES_20261031")
BATCH_ID = "d0b04"
REAL_BATCH = BATCHES / BATCH_ID
REAL_PLAN = REAL_BATCH / "bundle" / "plan.json"
REAL_INIT = PREP / "D0B04_RUNTIME_POLICY_INIT_V1.json"
REAL_REQUEST = PREP / "D0B04_FULL_BATCH_EXECUTION_REQUEST_V1.md"
RESULT = PREP / "D0B04_REAL_LENGTH_BOUNDARY_RESULT_V1.json"

# The base ends one separator before this 41-character component.  Adding
# ``\worker_ssh_boundary\batches\d0b04`` makes the copied batch directory
# exactly as long as the real BATCHES_ROOT/d0b04 directory.
TEST_COMPONENT = "D0B04_REAL_LENGTH_BOUNDARY".ljust(41, "x")
TEST_ROOT = HANDOFF / "test-evidence" / TEST_COMPONENT

BASE_HARNESS = (HANDOFF / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
                "local_engineering_batch3" /
                "POST_20261101_FIRST_8_D0_RUNTIME_BUNDLE_V1" /
                "test_real_first8_bundle_to_worker_ssh_boundary_v2.py")

EXPECTED = {
    "gate": "79ec1f7b9cba5387e760796b029852617069b9e138bf0ebc4940c29e7dbc71ae",
    "runner": "b8d0f995d1d8bddf6b35889271a5e5cc1d53471887aa8bdfacbbcf581aa8f68c",
    "driver": "630d26c4579c48c8ddb9b6179bd125eabb2ec7d4b9bda11de2a6185e1137fad9",
    "plan": "65fc3471858b77a89adf15f2666a72c8b29e2569b193d7f422d150107b65edd7",
    "request": "0f10594b790a3f2ead483ca61b3257b4734a3c7e10ec9b005a8a318aed5d49b0",
    "clock": "88db68b656b738c9b4bc42a2cff4399bdebbab4fbb694226720a09a910b07a03",
    "ledger": "0b90bf0d75e43b1a597aaa6cb5e396280b9d214928f71e06da8a19b86420aed2",
}


def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError("cannot load module: %s" % path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def actual_evidence_paths(plan):
    rows = []
    output_root = REAL_BATCH / "BATCH_EXTRACT_ATTEMPT1"
    names = ("worker_argv.json", "worker.stdout.bin",
             "handshake_timing.json", "parent_receipt.json")
    for index, job in enumerate(plan["jobs"], 1):
        parent = job["parent_log"]
        attempt_dir = output_root / ("%03d_%s_%s" %
                                     (index, parent, job["attempt_id"]))
        values = {name: {"path": str(attempt_dir / name),
                         "characters": len(str(attempt_dir / name))}
                  for name in names}
        rows.append({"parent_log": parent, "paths": values,
                     "maximum_characters": max(v["characters"]
                                                for v in values.values())})
    return rows


def main():
    if len(TEST_COMPONENT) != 41:
        raise RuntimeError("fixed test component length differs")
    base = load_module("d0b04_base_boundary_harness", BASE_HARNESS)
    h = base.v1
    runner = load_module("d0b04_runner_v3", TOOLS / "scaleout_batch_runner_v3.py")
    driver = load_module("d0b04_driver_v13", TOOLS / "formal_scaleout_driver_v13.py")

    h.runner = runner
    h.driver = driver
    h.BATCH_ID = BATCH_ID
    h.REAL_BATCH = REAL_BATCH
    h.REAL_PLAN = REAL_PLAN
    h.REAL_INIT = REAL_INIT
    h.REAL_REQUEST = REAL_REQUEST
    h.TEST_ROOT = TEST_ROOT
    h.RESULT = RESULT
    h.EXPECTED = dict(h.EXPECTED)
    h.EXPECTED.update(EXPECTED)

    real_batch_chars = len(str(REAL_BATCH))
    copied_boundary_batch = (TEST_ROOT / "worker_ssh_boundary" /
                             "batches" / BATCH_ID)
    copied_batch_chars = len(str(copied_boundary_batch))
    if copied_batch_chars != real_batch_chars:
        raise RuntimeError("test batch path length differs: %s != %s" %
                           (copied_batch_chars, real_batch_chars))

    plan = json.loads(REAL_PLAN.read_bytes())
    path_rows = actual_evidence_paths(plan)
    maximum = max(row["maximum_characters"] for row in path_rows)
    if maximum >= 240:
        raise RuntimeError("real evidence path is not below 240: %s" % maximum)

    original_exact = h.exact_plan_validation
    original_boundary = h.boundary_run

    def exact(root):
        result = original_exact(root)
        if result["cutoff_utc"] != "2026-11-02T04:07:00+00:00":
            raise RuntimeError("driver cutoff differs: %s" % result["cutoff_utc"])
        result["cutoff_local"] = "2026-11-02T12:07:00+08:00"
        result["last_started_parent_latest_finish_local_strictly_before"] = (
            "2026-11-02T12:57:00+08:00")
        result["next_mainline_local"] = "2026-11-02T13:00:00+08:00"
        result["three_minute_margin_verified"] = True
        return result

    def boundary(root):
        # Cache the Windows probe before Popen is replaced; after this point the
        # first Popen reached by real run_batch is the worker SSH boundary.
        platform.system()
        result = original_boundary(root)
        worker_argv_path = Path(result["worker_argv_path"])
        expected_first = path_rows[0]["paths"]["worker_argv.json"]["characters"]
        if len(str(worker_argv_path)) != expected_first:
            raise RuntimeError("test worker evidence path length differs")
        result["real_batch_directory"] = str(REAL_BATCH)
        result["real_batch_directory_characters"] = real_batch_chars
        result["copied_test_batch_directory"] = str(copied_boundary_batch)
        result["copied_test_batch_directory_characters"] = copied_batch_chars
        result["copied_test_batch_length_equals_real"] = True
        result["actual_evidence_paths"] = path_rows
        result["actual_evidence_path_maximum_characters"] = maximum
        result["actual_evidence_path_maximum_below_240"] = True
        return result

    h.exact_plan_validation = exact
    h.boundary_run = boundary
    code = h.main()
    if code != 0:
        raise RuntimeError("base boundary harness returned %s" % code)
    result = json.loads(RESULT.read_bytes())
    print(json.dumps({
        "status": result["status"],
        "cutoff_local": result["exact_plan_validation"]["cutoff_local"],
        "parents_audited": len(result["exact_plan_validation"]["cuda_chain_rows"]),
        "real_batch_directory_characters": real_batch_chars,
        "test_batch_directory_characters": copied_batch_chars,
        "maximum_evidence_path_characters": maximum,
    }, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
