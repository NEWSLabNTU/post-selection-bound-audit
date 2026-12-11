"""Produce one batch and retain each CLI's first output and input inventories."""
import csv
import datetime
import json
import os
import subprocess
import sys
from collections import Counter
from pathlib import Path
from input_snapshot import snapshot, changes
from build_register import OUT, ROOT, sha

R = OUT / "records"
def save(name, obj):
    with (R / name).open("x", encoding="utf8") as f:
        json.dump(obj,f,ensure_ascii=False,indent=2)

def invoke(name):
    with (R / ("B_" + name + ".txt")).open("xb") as stream:
        result = subprocess.run([sys.executable,"-B",str(OUT / (name + ".py"))],stdout=stream,stderr=subprocess.STDOUT,
                                env=dict(os.environ,PYTHONIOENCODING="utf-8"))
    return result.returncode

def main():
    a = json.loads((R/"A_after.json").read_text(encoding="utf8"))
    assert a["exit"] == 0 and a["expected_sha256"] == a["observed_sha256"]
    assert all(sha((OUT/key).read_bytes()) == v for key,v in a["observed_sha256"].items())
    assert (R/"A_first.txt").read_text(encoding="utf8").splitlines()[-1] == "RESULT: PASS"
    before = snapshot(ROOT)
    save("B_before.json",before)
    codes = {}
    try:
        codes["build_register"] = invoke("build_register")
        if codes["build_register"]:
            raise RuntimeError("builder failed")
        codes["validate_register"] = invoke("validate_register")
        with (OUT/"RESULTS_REGISTER.csv").open(encoding="utf8",newline="") as stream:
            rows = list(csv.DictReader(stream))
        bad = [r for r in rows if r["row_check"] != "PASS"]
        # A nonzero validator may reflect listed source-row issues. Table builder independently
        # compares the saved register to a new read and excludes all reported problem rows.
        if codes["validate_register"] and not bad:
            raise RuntimeError("unexpected validator discrepancy; see saved stdout")
        codes["make_tables"] = invoke("make_tables")
        if codes["make_tables"]:
            raise RuntimeError("table generation failed")
        stats = {"rows":len(rows),"statuses":dict(Counter(r["status"] for r in rows)),
                 "admitted":sum(r["status"] == "current" and r["row_check"] == "PASS" for r in rows),
                 "problem_rows":len(bad),"problems":dict(Counter(k for r in bad for k in r["row_check"].split("|"))),
                 "tables":[p.name for p in sorted((OUT/"tables").glob("*.md"))]}
        save("B_counts.json",stats)
        print(json.dumps(stats,ensure_ascii=False))
    finally:
        after = snapshot(ROOT)
        save("B_after.json",after)
        diffs = changes(before,after)
        save("B_run.json",{"completed_utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),
                           "cli_exit_codes":codes,"expected_input_changes":0,"observed_input_changes":diffs,
                           "input_files":len(before["hashed"]),"source_exclusions":before["excluded"]})
        print("exit codes",codes,"input files",len(before["hashed"]),"differences",len(diffs))
        if diffs:
            raise RuntimeError("P7 difference; see B_run.json")


if __name__ == "__main__":
    main()

