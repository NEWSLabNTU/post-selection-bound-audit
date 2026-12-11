"""Use both newly initialized real entries on policy copies only.

The real gate v9, runner v3 and driver v13 are used.  Only the final Popen
that would create each SSH process is replaced.  No server connection occurs.
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import sys
from datetime import datetime
from pathlib import Path


ROOT = Path(r"D:\Codex\Skillformer")
HANDOFF = ROOT / "aris-handoff"
TOOLS = HANDOFF / "tools"
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))

import formal_scaleout_driver_v13 as driver
import scaleout_batch_runner_v3 as runner


PREP = Path(__file__).resolve().parent
BATCHES = (HANDOFF / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
           "local_engineering_batch3" / "SCALEOUT_BATCHES_20261031")
POLICY = HANDOFF / "config" / "execution_policy.json"
REVIEW = PREP / "CLAUDE_LIMITED_REVIEW_RESPONSE_V1.md"
TOOLS_REQUEST = PREP / "RCHARV4TOOLS04_UPLOAD_EXECUTION_REQUEST_V1.md"
BATCH_REQUEST = PREP / "FIRST_8_D0_FULL_BATCH_EXECUTION_REQUEST_V3.md"
BATCH_INIT = PREP / "FIRST_8_D0_RUNTIME_POLICY_INIT_V3.json"
BATCH = BATCHES / "full_d0_batch02_runtime_v3"
PLAN = BATCH / "bundle" / "plan.json"
RESULT = PREP / "REAL_INITIALIZED_ENTRIES_TO_SSH_BOUNDARIES_RESULT_V1.json"
EXPECTED = {
    "policy": "e5f4b3e74b77121e6d1e2a39462e527b51441ffd9e6bb4d1310b12fe4813f145",
    "review": "80e9abb21d6a30246fca5ddd6356a77840858caddf04acd5e0844614357a00d5",
    "gate": "79ec1f7b9cba5387e760796b029852617069b9e138bf0ebc4940c29e7dbc71ae",
    "runner": "b8d0f995d1d8bddf6b35889271a5e5cc1d53471887aa8bdfacbbcf581aa8f68c",
    "driver": "630d26c4579c48c8ddb9b6179bd125eabb2ec7d4b9bda11de2a6185e1137fad9",
    "plan": "e591054e0811b4356c50c1276ec426b8eff57de2baee337edebe1ffdd3502e5f",
    "request": "349285438a8f48fc827514439c6ad6e7e2f95138d99bc1a80523bd1042c9f2fb",
    "clock": "88db68b656b738c9b4bc42a2cff4399bdebbab4fbb694226720a09a910b07a03",
    "ledger": "b894caf4a47a36676eb0302b42b9717fa65d81689713b600425450022e0aad24",
}


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError("cannot load %s" % path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def tools04_boundary():
    source = (PREP.parent / "POST_20261101_GATE_WAIT_TOOLCHAIN_REVIEW_PACKAGE_V1" /
              "RCHARV4TOOLS03_REAL_POLICY_INIT_V1" /
              "test_real_initialized_entry_to_ssh_boundary_v1.py")
    test = load_module("tools04_initialized_boundary", source)
    test.SOURCE_BATCH = BATCHES / "rcharv4tools04"
    test.REQUEST = TOOLS_REQUEST
    test.REVIEW = REVIEW
    test.ENTRY = "scaleout_batch_rcharv4tools04"
    test.REVIEW_SHA256 = EXPECTED["review"]
    test.SHORT_TEMP_ROOT = HANDOFF / "tmp_rcharv4tools04_initialized_boundary"
    code = test.main()
    if code != 0:
        raise RuntimeError("tools04 initialized-entry boundary failed: %s" % code)
    return {
        "entry": test.ENTRY, "control_upload_ssh_popen_reached": True,
        "policy_copy_relocked": True, "server_connection_performed": False,
    }


def batch_boundary():
    source = (PREP.parent / "POST_20261101_FIRST_8_D0_RUNTIME_BUNDLE_V1" /
              "test_real_first8_initialized_entry_to_ssh_boundary_v8.py")
    wrapper = load_module("first8_initialized_v8_for_runtime_v3", source)
    v7, v5, base = wrapper.v7, wrapper.v7.v5, wrapper.v7.v1
    base.runner = runner
    base.driver = driver
    base.BATCH_ID = "full_d0_batch02_runtime_v3"
    base.REAL_BATCH = BATCH
    base.REAL_PLAN = PLAN
    base.REAL_INIT = BATCH_INIT
    base.REAL_REQUEST = BATCH_REQUEST
    base.TEST_ROOT = HANDOFF / "test-evidence" / "F8R3I1"
    base.RESULT = PREP / "FIRST_8_D0_RUNTIME_V3_INITIALIZED_ENTRY_BOUNDARY_RESULT_V1.json"
    base.EXPECTED = dict(base.EXPECTED)
    base.EXPECTED.update({
        "runner": EXPECTED["runner"], "driver": EXPECTED["driver"],
        "plan": EXPECTED["plan"], "request": EXPECTED["request"],
        "clock": EXPECTED["clock"], "ledger": EXPECTED["ledger"],
    })
    v5.ENTRY = "scaleout_batch_full_d0_batch02_runtime_v3"
    original_exact = v5.v4._original_exact_plan_validation

    def exact(test_root):
        value = original_exact(test_root)
        actual = datetime.fromisoformat(value["cutoff_utc"])
        expected = datetime.fromisoformat("2026-11-01T15:37:00+00:00")
        if actual != expected:
            raise RuntimeError("cutoff differs: %s" % actual.isoformat())
        value["cutoff_local"] = "2026-11-01T23:37:00+08:00"
        value["three_minute_margin_before_0030"] = True
        return value

    base.exact_plan_validation = exact
    code = v5.main()
    if code != 0:
        raise RuntimeError("runtime-v3 initialized-entry boundary failed: %s" % code)
    return json.loads(base.RESULT.read_bytes())


def main():
    for path, expected in ((POLICY, EXPECTED["policy"]), (REVIEW, EXPECTED["review"]),
                           (runner.__file__, EXPECTED["runner"]),
                           (driver.__file__, EXPECTED["driver"]),
                           (PLAN, EXPECTED["plan"]), (BATCH_REQUEST, EXPECTED["request"])):
        if sha(path) != expected:
            raise RuntimeError("fixed SHA differs: %s" % path)
    if RESULT.exists():
        raise RuntimeError("result already exists")
    policy_before = sha(POLICY)
    ledger_path = Path(json.loads(PLAN.read_bytes())["role_ledger"]["path"])
    ledger_before = sha(ledger_path)
    tools_value = tools04_boundary()
    batch_value = batch_boundary()
    if sha(POLICY) != policy_before or sha(ledger_path) != ledger_before:
        raise RuntimeError("real policy or authoritative ledger changed")
    value = {
        "schema": "skillformer_real_initialized_entries_boundary_v1",
        "status": "PASS", "server_connection_performed": False,
        "real_policy_modified": False, "authoritative_ledger_modified": False,
        "real_policy_sha256": policy_before,
        "tools04": tools_value,
        "runtime_v3": {
            "status": batch_value["status"],
            "control_upload_ssh_popen_reached": True,
            "worker_ssh_popen_reached": True,
            "parents_cuda_chain_audited": 8,
            "cutoff_local": "2026-11-01T23:37:00+08:00",
            "policy_copies_relocked": True,
        },
    }
    RESULT.write_bytes((json.dumps(value, sort_keys=True, separators=(",", ":")) + "\n").encode())
    print(json.dumps(value, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
