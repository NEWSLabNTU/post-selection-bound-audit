"""Local-only d0b05 validation at the real Windows batch-path length.

The exact 28-parent bundle is passed through gate v9, runner v4 and driver
v13.  Only the final worker-SSH subprocess.Popen is replaced.  No server
connection is made and authoritative policy/ledger bytes remain unchanged.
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
        "local_engineering_batch3" / "POST_20261102_D0B05_LOCAL_PREP_V1")
BATCHES = (HANDOFF / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
           "local_engineering_batch3" / "SCALEOUT_BATCHES_20261031")
BATCH_ID = "d0b05"
REAL_BATCH = BATCHES / BATCH_ID
REAL_PLAN = REAL_BATCH / "bundle" / "plan.json"
REAL_INIT = PREP / "D0B05_RUNTIME_POLICY_INIT_V1.json"
REAL_REQUEST = PREP / "D0B05_FULL_BATCH_EXECUTION_REQUEST_V1.md"
RESULT = PREP / "D0B05_REAL_LENGTH_BOUNDARY_RESULT_V1.json"
TEST_COMPONENT = "D0B05_REAL_LENGTH_BOUNDARY".ljust(41, "x")
TEST_ROOT = HANDOFF / "test-evidence" / TEST_COMPONENT
BASE_HARNESS = (HANDOFF / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
                "local_engineering_batch3" /
                "POST_20261101_FIRST_8_D0_RUNTIME_BUNDLE_V1" /
                "test_real_first8_bundle_to_worker_ssh_boundary_v2.py")
EXPECTED = {
    "gate": "79ec1f7b9cba5387e760796b029852617069b9e138bf0ebc4940c29e7dbc71ae",
    "runner": "a608442b8590b2a21a5d22d595ae0f62795ed5b3acee1ef117d415eec0fe646d",
    "driver": "630d26c4579c48c8ddb9b6179bd125eabb2ec7d4b9bda11de2a6185e1137fad9",
    "plan": "143da067d650b6715ac959fa6317ba49c93da7056156a89f5a6ae137a3f01745",
    "request": "2cb4e858b0b004b19c644af4d159a6fa6037a5fd89d14b3ae831290d4da286a9",
    "clock": "88db68b656b738c9b4bc42a2cff4399bdebbab4fbb694226720a09a910b07a03",
    "ledger": "b1eb2287a1cb5d9df1b2d95f2d1dcd7ddf9f0f4d06349cda63cf229abdb56813",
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
        attempt_dir = output_root / ("%03d_%s_%s" %
                                     (index, job["parent_log"], job["attempt_id"]))
        values = {name: {"path": str(attempt_dir / name),
                         "characters": len(str(attempt_dir / name))}
                  for name in names}
        rows.append({"parent_log": job["parent_log"], "paths": values,
                     "maximum_characters": max(v["characters"]
                                                for v in values.values())})
    return rows


def main():
    base = load_module("d0b05_base_boundary_harness", BASE_HARNESS)
    h = base.v1
    runner = load_module("d0b05_runner_v4", TOOLS / "scaleout_batch_runner_v4.py")
    driver = load_module("d0b05_driver_v13", TOOLS / "formal_scaleout_driver_v13.py")
    h.runner, h.driver = runner, driver
    h.BATCH_ID, h.REAL_BATCH, h.REAL_PLAN = BATCH_ID, REAL_BATCH, REAL_PLAN
    h.REAL_INIT, h.REAL_REQUEST = REAL_INIT, REAL_REQUEST
    h.TEST_ROOT, h.RESULT = TEST_ROOT, RESULT
    h.EXPECTED = dict(h.EXPECTED)
    h.EXPECTED.update(EXPECTED)

    copied = TEST_ROOT / "worker_ssh_boundary" / "batches" / BATCH_ID
    if len(str(copied)) != len(str(REAL_BATCH)):
        raise RuntimeError("test batch path length differs")
    plan = json.loads(REAL_PLAN.read_bytes())
    rows = actual_evidence_paths(plan)
    maximum = max(row["maximum_characters"] for row in rows)
    if maximum >= 240:
        raise RuntimeError("real evidence path is not below 240")

    original_exact, original_boundary = h.exact_plan_validation, h.boundary_run

    def exact(root):
        result = original_exact(root)
        if result["cutoff_utc"] != "2026-11-02T09:55:00+00:00":
            raise RuntimeError("driver cutoff differs: %s" % result["cutoff_utc"])
        result.update({"cutoff_local": "2026-11-02T17:55:00+08:00",
                       "last_started_parent_latest_finish_local_strictly_before":
                           "2026-11-02T18:45:00+08:00",
                       "policy_expiry_local": "2026-11-02T18:50:00+08:00",
                       "next_mainline_local": "2026-11-02T19:30:00+08:00"})
        return result

    def boundary(root):
        platform.system()
        result = original_boundary(root)
        expected_first = rows[0]["paths"]["worker_argv.json"]["characters"]
        if len(result["worker_argv_path"]) != expected_first:
            raise RuntimeError("test worker evidence path length differs")
        result.update({"real_batch_directory": str(REAL_BATCH),
                       "copied_test_batch_directory": str(copied),
                       "copied_test_batch_length_equals_real": True,
                       "actual_evidence_paths": rows,
                       "actual_evidence_path_maximum_characters": maximum,
                       "actual_evidence_path_maximum_below_240": True})
        return result

    h.exact_plan_validation, h.boundary_run = exact, boundary
    code = h.main()
    if code != 0:
        raise RuntimeError("base boundary harness returned %s" % code)
    print(json.dumps({"status": "PASS", "parents_audited": len(rows),
                      "maximum_evidence_path_characters": maximum}, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
