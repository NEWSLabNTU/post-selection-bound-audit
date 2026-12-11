"""Read only bound documents and previously released training aggregates."""
import csv
import hashlib
import json
import math
import re
import statistics
from pathlib import Path

root = Path(__file__).resolve().parents[3]
task = root / "cl844_cl417_design_amendment_01"
dispatch = task / "DISPATCH_CL844_GPT_FINAL_REVIEW.md"
results = root / "cl826_cl417_pc_train_scoring"
gate = results / "GATE_CL826_TRAIN_POSITIVE_CONTROL.md"

def check(name, observed, expected):
    print(f"{name}: observed={observed} expected={expected}")
    if observed != expected:
        raise ValueError(name)

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

expected = "ccb5263b0ce04d5787a82df0410f1c3472df318c13b8e567727ec3d6c81fe2da"
check("dispatch", digest(dispatch), expected)
receipt = (task / "CLAIMS_DISPATCH_CL844_GPT_FINAL_REVIEW.txt").read_text(encoding="utf8").splitlines()
check("receipt", (receipt[1].split()[-1], receipt[-1]), (expected, "RESULT: PASS"))
for line in dispatch.read_text(encoding="utf8").splitlines():
    if re.match(r"^C\d+ \| sha \| ", line):
        key, _, path, expected = line.split(" | ")
        check(key, digest(root / path.removeprefix("T5\\")), expected)
raw = results / "gate_recompute/recompute.stdout.txt"
omits = results / "run_02/CL826_OMIT_ONE_POINTS.csv"
for path, key in [(raw, "C09"), (omits, "C27")]:
    binding = next(l for l in gate.read_text(encoding="utf8").splitlines() if l.startswith(key+" | sha | "))
    check(key+" CL826", digest(path), binding.split(" | ")[-1])
daily = results / "run_02/terminal_products/241/score/J_daily_tables.json"
days = json.loads(daily.read_text(encoding="utf8"))
se = math.sqrt(sum(statistics.variance(days[b].values()) / len(days[b]) for b in ("X", "Y"))) / 2
rows = [r for r in csv.DictReader(omits.open(encoding="utf8")) if r["metric"] == "J"]
vals = [float(r["e_mm"]) for r in rows if r["omit_kind"] == "vehicle"]
n = len(vals)
jack = math.sqrt((n - 1) / n * sum((v - statistics.mean(vals))**2 for v in vals))
print(f"Released daily J sha={digest(daily)} nX={len(days['X'])} nY={len(days['Y'])} observed analytic SE={se:.9f} mm")
print(f"Released omissions n={n} vehicle jackknife SE={jack:.9f} mm; vehicle/date min={min(float(r['e_mm']) for r in rows):.9f} max={max(float(r['e_mm']) for r in rows):.9f} mm")
for line in raw.read_text(encoding="utf8").splitlines():
    if line.startswith("RECOMPUTE "):
        r = json.loads(line.partition(" ")[2])
        for key in (("e", "e_X", "e_Y", "delta") if r["metric"] == "J" else ("e",)):
            point, lo, hi = r[key]
            print(f"{r['metric']} {key}: nearest point={point:.2f} outward band=[{math.floor(100*lo)/100:.2f},{math.ceil(100*hi)/100:.2f}]")
            if (r["metric"], key) == ("J", "e"):
                print(f"half-width={(hi-lo)/2:.9f}, half-width/1.96={(hi-lo)/3.92:.9f} mm")

