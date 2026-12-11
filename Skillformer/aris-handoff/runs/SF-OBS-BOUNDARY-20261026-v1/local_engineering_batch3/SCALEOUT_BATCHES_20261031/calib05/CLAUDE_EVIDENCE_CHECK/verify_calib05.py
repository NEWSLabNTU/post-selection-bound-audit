"""One-off, local only: recheck calib05's extraction records.  Connects to nothing, opens no array, reads no exclusion file."""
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
C = ROOT / "calib05"
R = C / "BATCH_EXTRACT_ATTEMPT1"
L = ROOT / "ledgers" / "D0"
PARENT = "2021.09.10.15.00.33_veh-45"
RUN = H / "runs/SF-OBS-BOUNDARY-20261026-v1"
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
problems = []


def check(ok, text):
    print(("ok   " if ok else "FAIL ") + text)
    if not ok:
        problems.append(text)


plan = json.loads((C / "bundle/plan.json").read_bytes())
summary = json.loads((R / "batch_summary.json").read_bytes())
print("summary sha", sha(R / "batch_summary.json"), "policy now", sha(H / "config/execution_policy.json"))
check(summary["status"] == "COMPLETE_ALL_PLANNED_PARENTS_ENGINEERING_ACCEPTED" and summary["unclosed_running_parent"] is None and summary["reason"] is None, "summary status, no unclosed parent, no reason")
check(summary["accepted_parents"] == [PARENT] == summary["planned_parents"], "the one planned parent accepted")
check(summary["retry_performed"] is False and summary["automatic_cleanup_performed"] is False, "no retry, no cleanup")
check((R / "plan_used.json").read_bytes() == (C / "bundle/plan.json").read_bytes(), "driver used the approved plan")
clock = ROOT.parent / "POST_REVIEW_119_LIGHT_ACTIONS_FIX_20261031/SCALEOUT_LIGHT_CLOCK_MEASURE_ATTEMPT1/clock_measurement.json"
check((R / "clock_measurement_used.json").read_bytes() == clock.read_bytes(), "driver used the accepted clock record")
print("     events", [{k: e.get(k) for k in ("status", "worker_exit_code", "local_cooldown_seconds")} for e in summary["events"]])
print("     gate samples", summary["events"][0].get("server_gate_samples"))
folders = [p for p in R.iterdir() if p.is_dir()]
check(len(folders) == 1, "one attempt folder")
A = folders[0]
print("     files", sorted((p.name, p.stat().st_size) for p in A.iterdir()))
check(not (A / "failure_record.json").exists(), "no failure_record.json")
raw = (A / "worker.stdout.bin").read_bytes()
ready = driver.READY_PREFIX + plan["remote_worker"]["sha256"].encode("ascii") + b"\n"
check(raw.startswith(ready), "stdout starts with READY naming the plan's worker")
rest = raw[len(ready):]
value = json.loads(rest)
check(driver.canonical(value) == rest and (A / "worker_result.json").read_bytes() == rest, "rest is one canonical result, identical to worker_result.json")
check((A / "worker.stderr.bin").stat().st_size == 0, "outer stderr empty")
receipt_raw = base64.b64decode(value["receipt_b64"], validate=True)
check(hashlib.sha256(receipt_raw).hexdigest() == value["receipt_sha256"] == sha(A / "parent_receipt.json"), "receipt in stdout equals parent_receipt.json")
r = json.loads(receipt_raw)
print("     receipt sha", sha(A / "parent_receipt.json"))
print("    ", {k: r.get(k) for k in ("status", "role", "parent_log", "attempt_id", "records", "exclusion_count", "stderr_disposition", "arrays_checked", "numeric_arrays_read_by_receipt", "scientific_conclusion")})
check(r["role"] == "D0" and r["parent_log"] == PARENT and r["attempt_id"] == "calib05-" + PARENT and r["status"] == "ENGINEERING_ACCEPTED", "receipt identity")
check(r["arrays_checked"] is False and r["numeric_arrays_read_by_receipt"] is False and r["scientific_conclusion"] is False, "no array read, no scientific conclusion")
ctl = json.loads((C / "bundle" / PARENT / "worker_request.json").read_bytes())
check(r["control_sha256"] == ctl["control_sha256"] and r["stat_report"]["sha256"] == ctl["stat_report"]["sha256"] and r["map_report"]["sha256"] == ctl["map_report"]["sha256"], "control, stat, map match the request")
res = dict(r["resource"])
procs = res.pop("processes")
print("     resource", res)
print("     processes", [(row.get("exit_code"), row.get("proc_io", {}).get("rchar")) for row in procs])
print("     limits", r["limits"])
print("     stderr_validation", value["stderr_validation"])
check(r["stderr"]["bytes"] == len(worker.WARNING_BLOCK) * value["stderr_validation"]["warning_repetitions"], "extractor stderr %d = whole whitelist blocks" % r["stderr"]["bytes"])
check(value["stderr_validation"]["whitelist_sha256"] == worker.WARNING_BLOCK_SHA256, "whitelist SHA is the worker's")
print("     timing", (A / "handshake_timing.json").read_text().strip())
rows = list(csv.DictReader(open(RUN / "roles/role_allocation_run03/parents.csv", newline="")))
row = [item for item in rows if item["recording_id"] == PARENT][0]
print("     parents.csv grid", row["grid_points"], "valid", row["valid_anchors_provisional"])
check(int(row["valid_anchors_provisional"]) == r["records"], "records = valid_anchors_provisional (counts only, not the same point set)")
timeline = None
for path in sorted((RUN / "preflight").glob("timeline_full_run01_b*of4/stdout.json")):
    for item in json.loads(path.read_bytes())["recordings"]:
        if item["recording_id"] == PARENT:
            timeline = item["timeline"]
span = timeline["last_frame_us"] - timeline["origin_us"]
n = span // 5000000 + 1
print("     probe grid", timeline["grid_points"], "valid", timeline["valid_anchors"], "segments", timeline["segments"], "extractor grid from probe origin", n, "last desired to last frame s", (span - (n - 1) * 5000000) / 1e6)
check(r["records"] + r["exclusion_count"] == n, "records + exclusions = extractor grid from probe origin")
revs = sorted(L.glob("ledger_revision_*.json"))
print("     revisions", [p.name for p in revs])
final = ledger_v2.validate_ledger_chain(str(revs[-1]), sha(revs[-1]))
check(final["revision"] == len(revs) - 1, "ledger chain valid to revision %d" % final["revision"])
check(summary["final_ledger"]["sha256"] == sha(revs[-1]), "summary names the final ledger (%s)" % sha(revs[-1])[:12])
data = [json.loads(p.read_bytes()) for p in revs]
for n2, state in ((len(revs) - 2, "RUNNING"), (len(revs) - 1, "ENGINEERING_ACCEPTED")):
    before = {x["parent_log"]: x for x in data[n2 - 1]["entries"]}
    after = {x["parent_log"]: x for x in data[n2]["entries"]}
    changed = [key for key in before if before[key] != after[key]]
    check(changed == [PARENT] and after[PARENT]["state"] == state and data[n2]["previous_ledger_sha256"] == sha(revs[n2 - 1]), "revision %d only moves this parent to %s" % (n2, state))
states = {}
for x in data[-1]["entries"]:
    states[x["state"]] = states.get(x["state"], 0) + 1
print("     states", states)
e = json.loads((H / "config/execution_policy.json").read_bytes())["scaleout_batch_calib05"]
check(e["execution_forbidden"] is True and not [k for k in e if k.endswith("_authorized") and e[k] is True], "calib05 switches all off")
print("PROBLEMS", problems)
sys.exit(1 if problems else 0)
