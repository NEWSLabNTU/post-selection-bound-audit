"""One-off, local only: read and recheck the saved records of calib02's extraction.  Connects to nothing, opens no array."""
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
C = ROOT / "calib02"
R = C / "BATCH_EXTRACT_ATTEMPT1"
L = ROOT / "ledgers" / "V0"
PARENTS = ["2021.06.14.13.29.49_veh-16", "2021.09.30.07.54.03_veh-50"]
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
problems = []


def check(ok, text):
    print(("ok   " if ok else "FAIL ") + text)
    if not ok:
        problems.append(text)


plan = json.loads((C / "bundle/plan.json").read_bytes())
summary = json.loads((R / "batch_summary.json").read_bytes())
print("summary sha", sha(R / "batch_summary.json"))
check(summary["status"] == "COMPLETE_ALL_PLANNED_PARENTS_ENGINEERING_ACCEPTED", "summary status")
check(summary["unclosed_running_parent"] is None and summary["reason"] is None, "no unclosed parent, no reason")
check(summary["accepted_parents"] == PARENTS == summary["planned_parents"], "both planned parents accepted, in order")
check(summary["retry_performed"] is False and summary["automatic_cleanup_performed"] is False, "no retry, no cleanup")
check((R / "plan_used.json").read_bytes() == (C / "bundle/plan.json").read_bytes(), "driver used the approved plan, unchanged")
clock = ROOT.parent / "POST_REVIEW_119_LIGHT_ACTIONS_FIX_20261031/SCALEOUT_LIGHT_CLOCK_MEASURE_ATTEMPT1/clock_measurement.json"
check((R / "clock_measurement_used.json").read_bytes() == clock.read_bytes(), "driver used the accepted clock record, unchanged")
rows = list(csv.DictReader(open(H / "runs/SF-OBS-BOUNDARY-20261026-v1/roles/role_allocation_run03/parents.csv", newline="")))

for index, parent in enumerate(PARENTS, 1):
    attempt = "calib02-" + parent
    A = R / ("%03d_%s_%s" % (index, parent, attempt))
    print("==", parent)
    print("     files", sorted((p.name, p.stat().st_size) for p in A.iterdir()))
    check(not (A / "failure_record.json").exists(), "no failure_record.json")
    raw = (A / "worker.stdout.bin").read_bytes()
    ready = driver.READY_PREFIX + plan["remote_worker"]["sha256"].encode("ascii") + b"\n"
    check(raw.startswith(ready), "stdout starts with READY naming worker %s" % plan["remote_worker"]["sha256"][:12])
    rest = raw[len(ready):]
    value = json.loads(rest)
    check(driver.canonical(value) == rest, "rest of stdout is one canonical JSON result (%d bytes)" % len(rest))
    check((A / "worker_result.json").read_bytes() == rest, "worker_result.json identical to it")
    check((A / "worker.stderr.bin").stat().st_size == 0, "worker.stderr.bin is empty")
    receipt_raw = base64.b64decode(value["receipt_b64"], validate=True)
    check(hashlib.sha256(receipt_raw).hexdigest() == value["receipt_sha256"] == sha(A / "parent_receipt.json"), "base64 receipt decodes to parent_receipt.json")
    r = json.loads(receipt_raw)
    print("     receipt sha", sha(A / "parent_receipt.json"))
    print("    ", {k: r.get(k) for k in ("schema", "status", "role", "parent_log", "attempt_id", "records", "exclusion_count", "stderr_disposition", "arrays_checked", "numeric_arrays_read_by_receipt", "scientific_conclusion")})
    check(r["role"] == "V0" and r["parent_log"] == parent and r["attempt_id"] == attempt, "receipt identity")
    check(r["arrays_checked"] is False and r["numeric_arrays_read_by_receipt"] is False, "no array read")
    ctl = json.loads((C / "bundle" / parent / "worker_request.json").read_bytes())
    check(r["control_sha256"] == ctl["control_sha256"] and r["stat_report"]["sha256"] == ctl["stat_report"]["sha256"] and r["map_report"]["sha256"] == ctl["map_report"]["sha256"], "control, stat, map match the request")
    print("     limits", r.get("limits"))
    print("     evidence", r.get("engineering_evidence"))
    res = dict(r["resource"])
    procs = res.pop("processes")
    print("     resource", res)
    print("     processes", [(row.get("pid"), row.get("exit_code"), row.get("proc_io", {}).get("rchar"), row.get("proc_io", {}).get("read_bytes")) for row in procs])
    print("     stderr_validation", value["stderr_validation"])
    block = worker.WARNING_BLOCK
    check(r["stderr"]["bytes"] == len(block) * value["stderr_validation"]["warning_repetitions"], "extractor stderr %d = %d blocks of %d" % (r["stderr"]["bytes"], value["stderr_validation"]["warning_repetitions"], len(block)))
    check(value["stderr_validation"]["whitelist_sha256"] == worker.WARNING_BLOCK_SHA256, "whitelist SHA is the worker's")
    print("     manifests", list(r["manifests"]), "artifacts", len(r["numeric_artifacts"]))
    print("     timing", (A / "handshake_timing.json").read_text())
    print("     limits.json", (A / "limits.json").read_text())
    row = [item for item in rows if item["recording_id"] == parent][0]
    print("     parents.csv", row)
    check(int(row["valid_anchors_provisional"]) == r["records"], "parents.csv: valid anchors = records")
    print("     records + exclusions", r["records"] + r["exclusion_count"], "parents.csv grid_points", row["grid_points"], "(the grids differ in definition; see GRID_RECHECK.txt)")

revs = sorted(L.glob("ledger_revision_*.json"))
print("revisions", [p.name for p in revs])
check(len(revs) == 5, "five ledger revisions")
final = ledger_v2.validate_ledger_chain(str(revs[-1]), sha(revs[-1]))
check(final["revision"] == 4, "validate_ledger_chain accepts revision 4 back to 0")
check(summary["final_ledger"]["sha256"] == sha(revs[-1]), "summary names revision 4 (%s)" % sha(revs[-1])[:12])
data = [json.loads(p.read_bytes()) for p in revs]
expected = [(PARENTS[0], "RUNNING"), (PARENTS[0], "ENGINEERING_ACCEPTED"), (PARENTS[1], "RUNNING"), (PARENTS[1], "ENGINEERING_ACCEPTED")]
for n, (parent, state) in enumerate(expected, 1):
    before = {row["parent_log"]: row for row in data[n - 1]["entries"]}
    after = {row["parent_log"]: row for row in data[n]["entries"]}
    changed = [key for key in before if before[key] != after[key]]
    check(data[n]["previous_ledger_sha256"] == sha(revs[n - 1]) and changed == [parent] and after[parent]["state"] == state, "revision %d: only %s -> %s" % (n, parent, state))
check(data[0]["revision"] == 0 and sha(revs[0]).startswith("7a33dc45"), "revision 0 is the one the plan pinned")
check(plan["role_ledger"]["sha256"] == sha(revs[0]), "plan pins revision 0")
states = {}
for row in data[-1]["entries"]:
    states[row["state"]] = states.get(row["state"], 0) + 1
print("states", states)
check(states == {"ENGINEERING_ACCEPTED": 2, "NOT_STARTED": 131}, "2 accepted, 131 not started")
print("policy", sha(H / "config/execution_policy.json"))
print("PROBLEMS", problems)
