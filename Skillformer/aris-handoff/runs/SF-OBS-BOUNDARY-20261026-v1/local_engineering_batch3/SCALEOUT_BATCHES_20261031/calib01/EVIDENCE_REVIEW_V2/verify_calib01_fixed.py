"""One-off, local only: recompute what review 134 could not see for calib01.  Connects to nothing, opens no array."""
import base64
import csv
import hashlib
import json
import sys
from pathlib import Path

H = Path(r"D:\Codex\Skillformer\aris-handoff")
sys.path.insert(0, str(H / "tools"))
import formal_extraction_ledger_v2 as ledger_v2
import formal_scaleout_driver_v11 as driver
import formal_scaleout_remote_worker_v11 as worker

ROOT = H / "runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/SCALEOUT_BATCHES_20261031"
C = ROOT / "calib01"
PARENT = "2021.08.25.18.10.09_veh-28"
A = C / "BATCH_EXTRACT_ATTEMPT1" / ("001_%s_calib01-%s" % (PARENT, PARENT))
L = ROOT / "ledgers" / "D0"
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
problems = []


def check(ok, text):
    print(("ok   " if ok else "FAIL ") + text)
    if not ok:
        problems.append(text)


plan = json.loads((C / "bundle/plan.json").read_bytes())
raw = (A / "worker.stdout.bin").read_bytes()
ready = driver.READY_PREFIX + plan["remote_worker"]["sha256"].encode("ascii") + b"\n"
check(raw.startswith(ready), "worker.stdout.bin starts with the READY line naming the plan's worker %s" % plan["remote_worker"]["sha256"][:12])
rest = raw[len(ready):]
value = json.loads(rest)
check(driver.canonical(value) == rest, "the rest of stdout is exactly one canonical JSON result, no extra output (%d bytes)" % len(rest))
check((A / "worker_result.json").read_bytes() == rest, "worker_result.json is byte-identical to that result")
receipt_raw = base64.b64decode(value["receipt_b64"], validate=True)
check(hashlib.sha256(receipt_raw).hexdigest() == value["receipt_sha256"] == sha(A / "parent_receipt.json"), "base64 receipt in stdout decodes to the saved parent_receipt.json")
print("     stderr_validation", value["stderr_validation"])
receipt = json.loads(receipt_raw)
block = worker.WARNING_BLOCK
check(receipt["stderr"]["bytes"] == len(block) * value["stderr_validation"]["warning_repetitions"], "stderr bytes %d = %d warning blocks of %d bytes" % (receipt["stderr"]["bytes"], value["stderr_validation"]["warning_repetitions"], len(block)))
check(value["stderr_validation"]["whitelist_sha256"] == worker.WARNING_BLOCK_SHA256, "whitelist SHA is the worker's")

final = ledger_v2.validate_ledger_chain(str(L / "ledger_revision_000002.json"), sha(L / "ledger_revision_000002.json"))
check(final["revision"] == 2, "ledger_v2.validate_ledger_chain accepts revision 2 back to revision 0")
revisions = [json.loads((L / ("ledger_revision_%06d.json" % n)).read_bytes()) for n in range(3)]
for n in (1, 2):
    check(revisions[n]["previous_ledger_sha256"] == sha(L / ("ledger_revision_%06d.json" % (n - 1))), "revision %d names revision %d as its predecessor" % (n, n - 1))
for n in (1, 2):
    before = {row["parent_log"]: row for row in revisions[n - 1]["entries"]}
    after = {row["parent_log"]: row for row in revisions[n]["entries"]}
    changed = [key for key in before if before[key] != after[key]]
    check(set(before) == set(after) and changed == [PARENT], "revision %d changes only this parent (%d entries)" % (n, len(after)))
check(sum(1 for row in revisions[2]["entries"] if row["state"] == "NOT_STARTED") == 173, "173 other parents remain NOT_STARTED")
ledger_plan = L / "ledger_plan.json"
print("     ledger plan_sha256 field", revisions[0]["plan_sha256"][:12], "ledger_plan.json", sha(ledger_plan)[:12], "batch plan", sha(C / "bundle/plan.json")[:12])
check(all(row["plan_sha256"] == sha(ledger_plan) for row in revisions), "the ledger's plan_sha256 is its own role-level ledger_plan.json, in every revision")
lp = json.loads(ledger_plan.read_bytes())
print("     ledger_plan schema", lp["schema"], "role", lp["role"], "parents", len(lp["parents"]))
check(plan["role_ledger"]["sha256"] == sha(L / "ledger_revision_000000.json"), "the batch plan pins the role ledger's revision 0")

summary = json.loads((C / "BATCH_EXTRACT_ATTEMPT1/batch_summary.json").read_bytes())
check(summary["final_ledger"]["sha256"] == sha(L / "ledger_revision_000002.json"), "driver summary names revision 2 as the final ledger")
check(not (A / "failure_record.json").exists(), "no failure_record.json")
with open(H / "runs/SF-OBS-BOUNDARY-20261026-v1/roles/role_allocation_run03/parents.csv", newline="") as handle:
    row = [item for item in csv.DictReader(handle) if item["recording_id"] == PARENT][0]
print("     parents.csv", row)
check(int(row["valid_anchors_provisional"]) == receipt["records"] and int(row["grid_points"]) == receipt["records"] + receipt["exclusion_count"], "parents.csv: valid anchors = records, grid points = records + exclusions")
clock = ROOT.parent / "POST_REVIEW_119_LIGHT_ACTIONS_FIX_20261031/SCALEOUT_LIGHT_CLOCK_MEASURE_ATTEMPT1/clock_measurement.json"
check((C / "BATCH_EXTRACT_ATTEMPT1/clock_measurement_used.json").read_bytes() == clock.read_bytes(), "the driver used the accepted clock record, unchanged")
check((C / "BATCH_EXTRACT_ATTEMPT1/plan_used.json").read_bytes() == (C / "bundle/plan.json").read_bytes(), "the driver used the approved plan, unchanged")
print("PROBLEMS", problems)
