"""CL1313 independent algebra. Standard library only. No model, outcome data, fitting, simulation or resampling.
Usage from T5: python -IB cl_mainline_review_1313_20261216/ceiling.py
Only the artificial aggregate and the public fixture's constants are used in the bound.
"""
import hashlib
import json
import math
import sys
from datetime import datetime
from pathlib import Path
root = Path(__file__).resolve().parents[1]
d = root / "cl1313_keyan10"
a = d / "WF-PC-CL1313-a01"
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def load(p):
    return json.loads(p.read_bytes())
start, result, end = (load(a / (s + ".json")) for s in ("start", "result", "end"))
outer = load(d / "work/pc_outer/exit.json")
assert sha(a / "result.json") == end["result"] == "7d65db8d1c2e44186a3f2ef63ba5f40bda41c76c3fdbb6f5f2ed6426c16702d3"
assert sha(a / "start.json") == end["start"]
assert len({record["pid"] for record in (start, result, end, outer)}) == 1 and outer["rc"] == 0
assert start["manifest"] == sha(d / "wf/SOURCE.tsv")
assert sha(root / "cl1312_keyan10/wf/artificial_r2.py") == "01f4fdf5489afd41f651dd232cfa00c7bb5d824091806cf495a7913fcc736020"
elapsed = (datetime.fromisoformat(outer["end"])-datetime.fromisoformat(outer["start"])).total_seconds()
print("python", sys.version.split()[0], "standard library, deterministic algebra, no RNG")
print("original synthetic process", start["pid"], "seconds", elapsed, "exit", outer["rc"])
print("result sha256", end["result"])
assert result["columns"] == ["B","W3","W4","N6_S0","W2","W1","S_S0","B_minus_W3"]
assert [r[0] for r in result["rows"]] == ["null","signal","broken"]
assert sum((i%20 < 10) != ((i+5)%20 < 10) for i in range(1000)) == result["count"] == 500
for name, gate, data in result["rows"]:
    b,w3,w4,n6,w2,w1,s,gap = data
    assert gate["pass"] and gate["high"] < 0 and gate["n"] == 1000
    err = max(abs(u-v) for u,v in ((b+w4,n6),(w4+w2,w1),(b+w1,s),(n6+w2,s),(b-w3,gap)))
    print(name, "n",gate["n"],"gate",gate["pass"],"max decomposition discrepancy mm",err)
null, sig, broken = (r[2] for r in result["rows"])
# artificial_r2.py 19-26,43-54. Per-frame norm difference in mm, using the formula only.
# x is the magnitude of the null longitudinal background. Native Top-1 is at the origin.
def raw_delta(i,t):
    x = 150 + 7*(1+(i//20)%10)
    y = 20*math.sin(i*1.137+t*.37)
    return math.hypot(x + (-80 if i%20<10 else 80),y)-math.hypot(x,y)
delta = math.fsum(raw_delta(i,t) for i in range(1000) for t in range(30))/30000
# Each fold and each speed contains ten of each sign. The x median is unchanged,
# and the y residual is unchanged. For a purely longitudinal action the norm cannot
# fall below the absolute y residual, equal to the null post-calibration loss.
ceiling = null[0] - sig[0] + delta
print("ADE native signal minus null, mm",delta)
print("B null minus signal, mm",null[0]-sig[0])
print("N6 vs native: signal minus null, mm",sig[3]-null[3])
print("W1 longitudinal upper bound, observed W1, difference, mm",ceiling,sig[5],ceiling-sig[5])
print("W4, fraction (%) of upper bound",sig[2],100*sig[2]/ceiling)
print("W2 longitudinal upper bound, observed W2, difference, mm",ceiling-sig[2],sig[4],ceiling-sig[2]-sig[4])
# Bounds below round down deliberately. After calibration |y| <= 40 mm. One abstention
# leaves >= sqrt(80^2+40^2)-40 mm of the ideal unclaimed on that row. A uniform legal
# action has the opposite sign with probability 1/2. Even with float32 rounding each
# candidate has magnitude >77.8 mm. This is a bound on expectation, no random draw.
one = (math.hypot(80,40)-40)/1000
wrong = math.hypot(80+77.8,40)-40
print("minimum mean shortfall for even one abstention, mm",one)
print("minimum loss from opposite sign on one row, mm",wrong)
print("expected S advantage lower bound vs uniform legal replacement, mm",wrong/2 - (ceiling-sig[5]))
print("S vs N6 gain in signal minus broken, mm",sig[4]-broken[4])
print("W4 in signal minus broken, mm",sig[2]-broken[2])
