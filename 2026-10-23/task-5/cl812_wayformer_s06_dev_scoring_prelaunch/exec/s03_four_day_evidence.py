"""Replay the registered bootstrap on a synthetic day contrast, without an H5."""
import base64
import hashlib
import json
from pathlib import Path
import re
import shlex

task = Path(__file__).resolve().parents[1]
pair = task.parent / "cl788_wayformer_ledger_stage_b/records/rehearsal_r5_exec_01"
receipt = json.loads((pair / "packing_receipt.json").read_bytes())
bindings = json.loads((task / "records/S03_INPUTS.json").read_bytes())
day_lists = []
for role in ("formal", "certificate"):
    data = (pair / role / "INDEX.json").read_bytes()
    expected = receipt[role + "_sha256"]
    observed = hashlib.sha256(data).hexdigest()
    print("INDEX", role, "expected", expected, "observed", observed, flush=True)
    assert observed == expected
    rows = json.loads(data)["windows"]
    day_lists.append([(r["window_id"], r["key"]["recording_id"], r["vehicle_day"]) for r in rows])
    print(role, json.dumps(day_lists[-1]))
assert day_lists[0] == day_lists[1]
days = sorted({r[2] for r in day_lists[0]})
print("unique days", days, "count", len(days), "required by registered bootstrap for finite output: >=2")
program = """
import csv, gzip, hashlib, json, sys
from pathlib import Path
from datetime import datetime
print("TIME", datetime.now().astimezone().isoformat(), flush=True)
for role in ("scorer", "references", "matched", "windows"):
    path, expected = B["files"][role]
    observed = hashlib.sha256(Path(path).read_bytes()).hexdigest()
    print(role, "expected", expected, "observed", observed, flush=True)
    assert observed == expected
sys.path.insert(0, str(Path(B["files"]["scorer"][0]).parent))
import ego_scorer as es
assert Path(es.__file__).resolve() == Path(B["files"]["scorer"][0]).resolve()
with open(B["files"]["matched"][0], encoding="utf-8-sig", newline="") as f:
    matched = {r["recording_id"]:r["vehicle_day"] for r in csv.DictReader(f)}
with gzip.open(B["files"]["windows"][0], "rt", encoding="utf-8-sig", newline="") as f:
    registry = {(r["recording_id"], int(r["actual_anchor_timestamp_us"])): r["vehicle_day"] for r in csv.DictReader(f)}
actual = []
for rec, anchor, day in PAIRS:
    assert day == registry[rec, anchor]
    actual.append(day)
    print("WINDOW", rec, anchor, day, "on_registered_matched", rec in matched)
n = len(set(actual))
print("REPLAY_INPUT synthetic minus-one mm per distinct day; no labels or trajectories", n)
for count in (n, 2):
    result = es.minimum_usability_gate([-1.] * count, [-1.] * count)
    print("BOOTSTRAP", count, json.dumps(result, sort_keys=True), flush=True)
"""
rows = json.loads((pair/"formal/INDEX.json").read_bytes())["windows"]
points = [(r["key"]["recording_id"], r["key"]["anchor_us"], r["vehicle_day"]) for r in rows]
with (task/"records/S03_FOUR_DAY_241.sh").open("x", encoding="utf-8", newline="\n") as f:
    f.write("nvidia-smi -L\nset -eu\n" + shlex.quote(bindings["python"]) + " -IB - <<'CL812'\n")
    f.write("B = " + repr(bindings) + "\nPAIRS = " + repr(points) + "\n" + program + "\nCL812\n")
