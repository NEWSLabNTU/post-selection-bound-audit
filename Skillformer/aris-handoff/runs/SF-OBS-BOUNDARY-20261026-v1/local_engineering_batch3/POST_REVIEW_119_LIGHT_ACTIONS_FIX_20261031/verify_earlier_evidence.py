"""One-off, local only: recompute every checkable claim of the earlier action records from the raw files."""
import glob
import hashlib
import json
import re
from pathlib import Path

H = Path(r"D:\Codex\Skillformer\aris-handoff")
B = H / "runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3"
E = B / "POST_REVIEW_100_EVIDENCE_ACTIONS_REPAIR_20261031"
STAT = B / "POST_REVIEW_091_SCALEOUT_PREPARATION_20261031/FULL_STAT_EXECUTE_V2_ATTEMPT3/001_full_stat.stdout.bin"
sha = lambda raw: hashlib.sha256(raw).hexdigest()
problems = []


def check(ok, text):
    if not ok:
        problems.append(text)


stat_raw = STAT.read_bytes()
stat = json.loads(stat_raw)
print("stat sha", sha(stat_raw)[:12], len(stat_raw))
check(sha(stat_raw).startswith("b2de1b37"), "stat sha")
final = (E / "SCALEOUT_EVIDENCE_STAT_REPORT_UPLOAD_ATTEMPT1/003_finalize.stdout.bin").read_text()
print(final.strip())
check(sha(stat_raw) in final and str(len(stat_raw)) in final and "mode=400" in final.replace("mode", "mode"), "stat finalize line")


def steps(folder):
    for path in sorted(folder.glob("*.receipt.json")):
        value = json.loads(path.read_bytes())
        check(value["returncode"] == 0 and value["transport_error"] is None and value["stream_complete"] is True, "%s step %s" % (folder.name, path.name))
        if value["payload"]:
            check(value["streamed_sha256"] == value["payload"]["sha256"], "%s streamed sha" % path.name)
        check(Path(str(path).replace(".receipt.json", ".stderr.bin")).stat().st_size == 0, "%s stderr" % path.name)


steps(E / "SCALEOUT_EVIDENCE_STAT_REPORT_UPLOAD_ATTEMPT1")
CITIES = {1: ("singapore", "SGP"), 2: ("boston", "BOS"), 3: ("pittsburgh", "PIT"), 4: ("las_vegas", "LV")}
for n, (city, short) in CITIES.items():
    recheck = E / ("SCALEOUT_EVIDENCE_MAP_RECHECK_ATTEMPT%d" % n)
    readback = E / ("SCALEOUT_EVIDENCE_MAP_REPORTS_READBACK_ATTEMPT%d" % n)
    steps(recheck)
    steps(readback)
    execute = json.loads((recheck / "003_execute.stdout.bin").read_bytes())
    raw = (readback / "001_readback.stdout.bin").read_bytes()
    first = raw.find(b"\n")
    second = raw.find(b"\n", first + 1)
    head = raw[first + 1:second].decode().split()
    body = raw[second + 1:]
    check(head[0] == "SKILLFORMER_REPORT_V1" and head[1] == sha(body) and int(head[2]) == len(body), city + " readback head")
    check(execute["report_sha256"] == sha(body) and execute["report_bytes"] == len(body) and execute["city"] == city, city + " execute vs body")
    check(execute["supervisor_status"] == "completed" and execute["retry_performed"] is False, city + " execute status")
    check(execute["artifact_sizes"]["stderr_bytes"] == 0 and execute["final_output_bytes"] == 0 and execute["visible_output_root_exists"] is False, city + " outputs")
    for key in ("rchar", "read_bytes"):
        check(execute["final_cumulative"][key] <= execute["limits"][key], city + " limit " + key)
    report = json.loads(body)
    print(city, sha(body)[:8], "keys", [k for k in report if "read" in k or "listing" in k or k in ("role", "parent_log")])
    check(report["city"] == city and report["role"] == "D0" and report["parent_log"] == execute["parent_log"], city + " identity")
    check(report.get("future_target_or_label_read") is False and report.get("directory_listing") is False, city + " flags")
    passes = lambda row: row["median_m"] <= 1.0 and row["p95_m"] <= 3.0 and row["fraction_within_5m"] >= 0.95
    actual, controls = report["actual"], report["controls_shifted"]
    rule = passes(actual) and not passes(controls["east_50m"]) and not passes(controls["north_50m"])
    check(rule is True and report["aligned_by_precommitted_rule"] is True, city + " rule recompute")
    print("  actual", passes(actual), "ctl", {k: passes(v) for k, v in controls.items()}, "max", round(actual["max_m"], 3),
          "io", execute["final_cumulative"]["read_bytes"], execute["limits"]["read_bytes"])
    size = sum(row["size_bytes"] for row in report["db_files"])
    stat_row = [row for row in stat["parents"] if row["parent_log"] == report["parent_log"]]
    check(len(stat_row) == 1 and stat_row[0]["total_size_bytes"] == size and stat_row[0]["shard_count"] == len(report["db_files"]), city + " shard sum vs stat")
    for gate, folder in (("MAP_%s_A%d_GATE" % (short, n), recheck), ("READBACK_%s_A%d_GATE" % (short, n), readback)):
        text = (E / gate / "ACCEPTANCE_REPORT.md").read_text(encoding="utf-8")
        summary_sha = sha((folder / "SUMMARY.json").read_bytes())
        check(summary_sha in text, gate + " summary sha not in report")
        summary = json.loads((folder / "SUMMARY.json").read_bytes())
        check(summary.get("private_key_path_recorded") is False and summary.get("retry_performed") is False, gate + " summary flags")

# The policy chain across all audits: every before-SHA follows some after-SHA, and it ends at today's file.
rows = []
for path in glob.glob(str(E / "*_GATE" / "*audit.json")):
    value = json.loads(Path(path).read_bytes())
    rows.append((Path(path).parent.name + "/" + Path(path).name, value))
befores = {value["policy_sha256_before"]: name for name, value in rows}
afters = {value["policy_sha256_after"]: name for name, value in rows}
starts = [name for name, value in rows if value["policy_sha256_before"] not in afters]
ends = [name for name, value in rows if value["policy_sha256_after"] not in befores]
last = [value["policy_sha256_after"] for name, value in rows if value["policy_sha256_after"] not in befores]
current = sha((H / "config/execution_policy.json").read_bytes())
print("audits", len(rows), "starts", starts, "ends", ends, "other-entry aggregates", {value["non_target_aggregate_sha256_after"][:8] for name, value in rows})
check(len(starts) == 1 and len(ends) == 1 and last == [current], "policy chain")
check(all(value["non_target_entries_equal"] is True for name, value in rows), "other entries")
print("current policy", current[:12], "is the end of the chain", last == [current])
print("PROBLEMS", problems)
