"""Print the predeclared expectations alongside the original matrix receipts."""
from pathlib import Path
import hashlib
import json


root = Path(__file__).resolve().parent
records = root / "records"


def read(name):
    return json.loads((records / name).read_bytes())


def check(name, observed, expected):
    row = dict(check=name, observed=observed, expected=expected)
    print(json.dumps(row, ensure_ascii=False))
    assert observed == expected, row
    return row


inputs = read("PLAN_BEFORE.json")
rows = [check("plan_pin", hashlib.sha256((root / "TEST_PLAN.json").read_bytes()).hexdigest(), inputs["test_plan_sha256"])]
for script, pin in inputs["prepared"].items():
    rows.append(check("script_pin/" + script, hashlib.sha256((root / script).read_bytes()).hexdigest(), pin))
versions = ("rev07", "rev08", "rev09", "rev10", "rev11")
matrix = read("matrix.after.json")
rows.append(check("order", [x["case"] for x in matrix["cases"]], [v+"_"+f for v in versions for f in ("old","distinct")]))
for case in matrix["cases"]:
    name = case["case"]
    verification = read("matrix_" + name + ".PASSED.json")
    rows.append(check(name + "/return", case["rc"], 0))
    rows.append(check(name + "/expected_behavior", verification["expected_behavior_verified"], True))
    rows.append(check(name + "/expected_failure", verification["expected_failure"], name == "rev07_distinct"))
    rows.append(check(name + "/original_assertions", verification["original_assertion_count"], 0 if name == "rev07_distinct" else 89))
    if name.startswith(("rev09", "rev10", "rev11")):
        rows.append(check(name + "/slices", verification["checks"][-2]["got"], "True 144"))
        rows.append(check(name + "/fields", verification["checks"][-1]["got"], "True 840"))
for version in ("rev08","rev10"):
    data = read("compare_" + version + "_rev11/compare_resume.result.json")
    rows.append(check(version + "/reduced_byte_equal", [r["byte_equal"] for r in data["reduced_payloads"]], [True]*15))
    for key in ("report_byte_equal_after_declared_metadata_exemptions", "completed_continuation_no_reopen", "continued_report_byte_equal"):
        rows.append(check(version + "/" + key, data["result"][key], True))
    rows.append(check(version + "/resume_error", data["error"], None))
rows.append(check("writer_faults", [v["rc"] for v in read("faults.after.json")["cases"]], [0]*7))
rows.append(check("receipt_test6", [v["ok"] for v in read("test6.result.json")["checks"]], [True]*45))
with (records / "REGRESSION_SUMMARY.json").open("x", encoding="utf8") as stream:
    json.dump(rows, stream, ensure_ascii=False, indent=2)
