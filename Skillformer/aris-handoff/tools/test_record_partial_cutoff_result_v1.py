"""Local synthetic and real-evidence-copy tests for partial cutoff registrar v1."""
from __future__ import annotations

import hashlib
import json
import subprocess
import sys
import tempfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
TOOL = Path(__file__).with_name("record_partial_cutoff_result_v1.py")
POLICY = ROOT / "config" / "execution_policy.json"
BATCH = (ROOT / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
         "local_engineering_batch3" / "SCALEOUT_BATCHES_20261031" / "v0b02")
RESULT = BATCH / "LOCAL_ACCEPTANCE_PARTIAL_V1" / "V0B02_FULL_BATCH_ACCEPTANCE_RESULT_V1.json"
REPORT = BATCH / "V0B02_PARTIAL_CUTOFF_ACCEPTANCE_REPORT_V1.md"
REVIEW = (ROOT / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
          "local_engineering_batch3" / "POST_20261103_V0B02_LOCAL_PREP_V1" /
          "CLAUDE_V0B02_LIMITED_REVIEW_RESPONSE_V1.md")
ENTRY = "scaleout_batch_v0b02"


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def run_case(root, result_path, expected):
    policy = root / "policy.json"
    audit = root / "audit.json"
    command = [
        sys.executable, "-I", "-B", str(TOOL),
        "--policy", str(policy), "--audit", str(audit),
        "--expected-before-sha256", sha(policy),
        "--entry", ENTRY, "--attempt-number", "1",
        "--validation-result", str(result_path),
        "--validation-result-sha256", sha(result_path),
        "--acceptance-report", str(REPORT),
        "--review-response", str(REVIEW),
        "--review-response-sha256", sha(REVIEW),
    ]
    completed = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                               shell=False, timeout=30)
    assert completed.returncode == expected, completed.stderr.decode("utf-8", "replace")
    return completed, audit


def main():
    with tempfile.TemporaryDirectory(prefix="sf_partial_result_") as temp:
        root = Path(temp)
        original = POLICY.read_bytes()
        original_value = json.loads(original)

        positive = root / "positive"
        positive.mkdir()
        (positive / "policy.json").write_bytes(original)
        completed, audit = run_case(positive, RESULT, 0)
        after = json.loads((positive / "policy.json").read_bytes())
        target = after[ENTRY]
        assert target["actions"]["batch-extract"]["result_status"] == "PARTIAL_PASS"
        assert target["actions"]["batch-extract"]["status"] == "RESULT_PARTIAL_PASS_RECORDED"
        assert not [key for key, value in target.items()
                    if key.endswith("_authorized") and value]
        assert target["execution_forbidden"] is True
        assert all(original_value[key] == after[key] for key in original_value if key != ENTRY)
        assert json.loads(audit.read_bytes())["non_target_entries_equal"] is True

        second_audit = positive / "audit2.json"
        command = [sys.executable, "-I", "-B", str(TOOL), "--policy", str(positive / "policy.json"),
                   "--audit", str(second_audit), "--expected-before-sha256", sha(positive / "policy.json"),
                   "--entry", ENTRY, "--attempt-number", "1", "--validation-result", str(RESULT),
                   "--validation-result-sha256", sha(RESULT), "--acceptance-report", str(REPORT),
                   "--review-response", str(REVIEW), "--review-response-sha256", sha(REVIEW)]
        again = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                               shell=False, timeout=30)
        assert again.returncode == 2 and not second_audit.exists()

        source = json.loads(RESULT.read_bytes())
        mutations = {
            "bad_status": lambda value: value.update(status="COMPLETE_ALL_PLANNED_PARENTS_ENGINEERING_ACCEPTED"),
            "bad_suffix": lambda value: value["remaining_not_started_parents"].pop(),
            "bad_grid": lambda value: value["parent_evidence"][0].update(extractor_grid_count=0),
            "bad_safety": lambda value: value.update(authorizes_next_batch=True),
        }
        for name, mutate in mutations.items():
            case = root / name
            case.mkdir()
            (case / "policy.json").write_bytes(original)
            value = json.loads(json.dumps(source))
            mutate(value)
            result_path = case / "result.json"
            result_path.write_text(json.dumps(value, sort_keys=True) + "\n", encoding="utf-8")
            run_case(case, result_path, 2)
            assert (case / "policy.json").read_bytes() == original
            assert not (case / "audit.json").exists()

    print(json.dumps({"status": "PASS", "positive": 1, "negative": 5,
                      "server_connected": False, "real_policy_modified": False}, sort_keys=True))


if __name__ == "__main__":
    main()
