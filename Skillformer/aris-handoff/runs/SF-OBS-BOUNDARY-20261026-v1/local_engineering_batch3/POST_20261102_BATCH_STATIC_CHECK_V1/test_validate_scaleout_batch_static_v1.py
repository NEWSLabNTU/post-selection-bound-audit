"""CLI tests for the static batch validator; local metadata only."""
from __future__ import annotations

import hashlib
import json
import shutil
import subprocess
import sys
from datetime import timedelta
from pathlib import Path


ROOT = Path(r"D:\Codex\Skillformer")
HANDOFF = ROOT / "aris-handoff"
TOOL = HANDOFF / "tools" / "validate_scaleout_batch_static_v1.py"
BASE = (HANDOFF / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
        "local_engineering_batch3")
A_PREP = BASE / "POST_20261102_A0B02_LOCAL_PREP_V1"
D_PREP = BASE / "POST_20261102_D0B05_LOCAL_PREP_V1"
EVIDENCE = HANDOFF / "test-evidence" / "BATCH_STATIC_CHECK_V1_ATTEMPT1"
RESULT = (BASE / "POST_20261102_BATCH_STATIC_CHECK_V1" /
          "BATCH_STATIC_CHECK_TEST_RESULT_V1.json")


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def canonical(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=True,
                       separators=(",", ":")) + "\n").encode("utf-8")


def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(canonical(value))
    return path


def run(spec, output):
    completed = subprocess.run(
        [sys.executable, "-I", "-B", str(TOOL), str(spec), digest(spec), str(output)],
        shell=False, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
        timeout=120, check=False)
    return {"returncode": completed.returncode,
            "stdout": completed.stdout.decode("utf-8", "strict"),
            "stderr": completed.stderr.decode("utf-8", "strict"),
            "output_exists": output.exists()}


def cloned_spec(name, source_spec):
    case = EVIDENCE / name
    case.mkdir(parents=True)
    value = json.loads(source_spec.read_bytes())
    return case, value


def main():
    if EVIDENCE.exists() or RESULT.exists():
        raise RuntimeError("test evidence already exists")
    EVIDENCE.mkdir(parents=True)
    cases = {}

    for name, spec in (("real_a0b02", A_PREP / "A0B02_BUNDLE_VALIDATION_SPEC_V2.json"),
                       ("real_d0b05", D_PREP / "D0B05_BUNDLE_VALIDATION_SPEC_V2.json")):
        output = EVIDENCE / name / "result.json"
        output.parent.mkdir()
        cases[name] = run(spec, output)
        if cases[name]["returncode"] != 0 or not output.exists():
            raise RuntimeError(name + " real entry did not pass")

    case, value = cloned_spec("wrong_batch_sources_sha", A_PREP / "A0B02_BUNDLE_VALIDATION_SPEC_V2.json")
    value["batch_sources"]["sha256"] = "0" * 64
    spec = write(case / "spec.json", value)
    cases["wrong_batch_sources_sha"] = run(spec, case / "result.json")

    case, value = cloned_spec("deferred_d0_present", D_PREP / "D0B05_BUNDLE_VALIDATION_SPEC_V2.json")
    source_batch = Path(value["batch_spec"]["path"])
    source_plan = Path(value["plan"]["path"])
    batch = json.loads(source_batch.read_bytes())
    plan = json.loads(source_plan.read_bytes())
    banned = "2021.05.14.00.01.18_veh-30"
    batch["parents"] = sorted(batch["parents"] + [banned])
    plan["jobs"] = ([{"parent_log": banned}] + plan["jobs"])
    plan["jobs"] = sorted(plan["jobs"], key=lambda row: row["parent_log"])
    batch_path = write(case / "batch_spec.json", batch)
    plan_path = write(case / "plan.json", plan)
    value["batch_spec"] = {"path": str(batch_path), "sha256": digest(batch_path)}
    value["plan"] = {"path": str(plan_path), "sha256": digest(plan_path)}
    spec = write(case / "spec.json", value)
    cases["deferred_d0_present"] = run(spec, case / "result.json")

    case, value = cloned_spec("expiry_2999_seconds", A_PREP / "A0B02_BUNDLE_VALIDATION_SPEC_V2.json")
    batch = json.loads(Path(value["batch_spec"]["path"]).read_bytes())
    plan = json.loads(Path(value["plan"]["path"]).read_bytes())
    start = __import__("datetime").datetime.fromisoformat(
        plan["true_start_deadline_utc"].replace("Z", "+00:00"))
    mainline = __import__("datetime").datetime.fromisoformat(
        plan["true_next_mainline_action_utc"].replace("Z", "+00:00"))
    cutoff = min(start, mainline - timedelta(seconds=2880)) - timedelta(seconds=300)
    batch["policy_expires_at"] = (cutoff + timedelta(seconds=2999)).isoformat()
    batch_path = write(case / "batch_spec.json", batch)
    value["batch_spec"] = {"path": str(batch_path), "sha256": digest(batch_path)}
    spec = write(case / "spec.json", value)
    cases["expiry_2999_seconds"] = run(spec, case / "result.json")

    for name in ("wrong_batch_sources_sha", "deferred_d0_present",
                 "expiry_2999_seconds"):
        if cases[name]["returncode"] == 0 or cases[name]["output_exists"]:
            raise RuntimeError(name + " negative case did not fail closed")

    result = {
        "schema": "skillformer_scaleout_batch_static_test_v1",
        "status": "PASS",
        "cases": cases,
        "real_entry_count": 2,
        "negative_case_count": 3,
        "server_connected": False,
        "real_policy_modified": False,
    }
    RESULT.parent.mkdir(parents=True, exist_ok=True)
    RESULT.write_bytes(canonical(result))
    print(json.dumps({"status": "PASS", "cases": len(cases)}, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
