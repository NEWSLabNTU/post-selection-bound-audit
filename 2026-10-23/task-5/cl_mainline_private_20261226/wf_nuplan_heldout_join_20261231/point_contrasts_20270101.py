"""Read only the three returned aggregate JSON documents and the signed desk board.
No per-window input, new resampling, remote call, or randomization.
"""
from pathlib import Path
import sys,platform,json,hashlib,math,re
T5 = Path(__file__).resolve().parents[2]
SOURCES = {
  "b7": [
    "cl_mainline_private_20261226/mainline_board6_1228_merge_10/MAINLINE_BOARD_6_20261228_r7_4.md",
    "456a1af2a49cb2598ba682e4417f3534cc8206c8b3c8ef4418b0425f80ffd7a2"
  ],
  "sum16": [
    "cl_mainline_private_20261226/wf_nuplan_heldout_join_20261231/ssh_log/0016_10.4.42.241/stdout.txt",
    "16b2f00eb7d6065d5336187bb9d13becf9c6e7689a380175a9fd1fa46a74265c"
  ],
  "sum18": [
    "cl_mainline_private_20261226/wf_nuplan_heldout_join_20261231/ssh_log/0018_10.4.42.241/stdout.txt",
    "89f19aeb94a3680c6c97c13d9f060a9f0adea0fd8ff11fde8c4214eacf3411e2"
  ],
  "sum19": [
    "cl_mainline_private_20261226/wf_nuplan_heldout_join_20261231/ssh_log/0019_10.4.42.241/stdout.txt",
    "764c8bc3b692c71fc9a70216c031b28ea2ddced5751075ace144c318f125b134"
  ]
}
print("Python",platform.python_version(), "stdlib only; no sampling")
print("From T5: python -IB -X utf8 cl_mainline_private_20261226/wf_nuplan_heldout_join_20261231/point_contrasts_20270101.py")
def read(k):
    path, exp = SOURCES[k]
    b = (T5/path).read_bytes()
    assert hashlib.sha256(b).hexdigest() == exp
    print(k, exp)
    return b.decode('utf-8-sig')
board=read("b7").splitlines()
s,x,z=[json.loads(read(k)) for k in ("sum16","sum18","sum19")]
def near(a,b):
    assert math.isclose(a,b,abs_tol=1e-9,rel_tol=1e-12), (a,b)
for support in ("full","replaceable"):
    row=s[support]
    m=row["values"]
    v=m["average"]
    print(support,row["windows"], row["days"])
    for key,n in v.items():
        near(n,math.fsum(m[str(k)][key] for k in range(20261006,20261009))/3)
    for t in m.values():
        near(t["G"],t["J0"]-t["JCG"])
        near(t["S-S0"]-t["G"],t["S-CG(F0)"])
        near(t["N6-S0"]+t["S-N6"],t["S-S0"])
        near(t["N6-C-med"]+t["C-med-S0"],t["N6-S0"])
        near(t["S-C-med"]+t["C-med-S0"],t["S-S0"])
    print("C, N6, CG, S over native (mm)",*[v[k] for k in ("C-med-S0","N6-S0","G","S-S0")])
    print("S vs CG, S vs N6 (mm)",v["S-CG(F0)"],v["S-N6"])
u=s["full"]["values"]["average"]
r=s["replaceable"]["values"]["average"]
near(s["prediction"]["ratio"],r["G"]/r["H"])
near(s["prediction"]["D"],u["S-CG(F0)"])
print("registered trigger % and D mm",100*r["G"]/r["H"],u["S-CG(F0)"])
b=s["bands"]
for k in ("S-CG(F0)","S-CG_S","S-N6","S-C-med","N6-C-med"):
    near(u[k],b[k]["point"])
print("day and cluster both strictly positive", [k for k,j in b.items() if min(j["day"][0],j["cluster"][0])>0])
print("CG_S minus native mm",u["S-S0"]-u["S-CG_S"])
print("CG minus CG_S mm",u["S-CG_S"]-u["S-CG(F0)"])
print("uniform over C, N6 over uniform (mm)",u["S-C-med"]-b["S-A-S"]["point"],b["S-A-S"]["point"]-u["S-N6"])
print("C deficit relative to W1 %", -100*u["C-med-S0"]/u["S-C-med"])
p=x["points"]
d=z["cal3_shared"]["ratio"]
assert d["support"]["D"]==d["support"]["B"]=={"windows":4817,"recordings":243,"days":243}
near(p["H_C"],d["B_mean"])
near(p["W1"],u["S-C-med"])
near(p["H_C"],p["on_H_C"]+p["off_H_C"])
near(p["W1"]/p["H_C"],x["cal_bands"]["W1_over_H_C"]["point"])
near(d["D_mean"]/d["B_mean"],d["point"])
near(d["B_mean"]-d["D_mean"],z["cal3_shared"]["difference_mm"]["point"])
near(p["H_C"]-u["S-C-med"],math.fsum(x["decomposition"][i] for i in ["missed","forced_loss","choice_gap"]))
print("W1/H_C, H_Cprime/H_C, W1/open_H_C, open_AMprime/open_AM (%)", 100*p["W1"]/p["H_C"],100*d["D_mean"]/d["B_mean"],100*p["W1"]/p["on_H_C"],100*z["forced"]["shared3"]["AM_prime"]/p["AM"])
print("H_C minus H_Cprime (mm)",d["B_mean"]-d["D_mean"])
print("exploratory audit: beginning-dependent relative levels, full support; displayed WOMD and AutoBot inputs only")
print("model : B + W4 + W2 = S_total ; N6_total, gross N6/S %, W4/W1 %")
def parts(model,cal,w4,w2,w1,nt,st):
    for a,b in [(w4+w2,w1),(cal+w1,st),(cal+w4,nt)]:
        assert abs(a-b)<=.001501,(model,a,b)
    print(model,*(round(a,6) for a in (cal,w4,w2,st,nt)),("opposing signs" if st*nt<0 else f"{100*nt/st:.2f}"),f"{100*w4/w1:.2f}")
def num(s):
    return float(s.strip().split(" ")[0].replace("−","-"))
def fields(n):
    return [v.strip() for v in board[n-1].strip('|').split('|')]
for j in range(5):
    row,sums=fields(36+j),fields(72+j)
    assert row[0].strip("*").startswith(sums[0]+" WOMD")
    parts(sums[0]+" WOMD",num(sums[1]),*(num(a) for a in row[2:5]),*(num(a) for a in sums[4].split(" / ")))
cal=float(re.search(r"AutoBot nuPlan .*?B 为 ([0-9.]+)",board[77])[1])
w4,w2,w1=[num(a) for a in fields(41)[2:5]]
parts("AutoBot nuPlan",cal,w4,w2,w1,cal+w4,cal+w1)
parts("Wayformer nuPlan",*(u[k] for k in ("C-med-S0","N6-C-med","S-N6","S-C-med","N6-S0","S-S0")))
print("AutoBot nuPlan B/S %",100*cal/(cal+w1))
print("registered anchors: AutoBot S - uniform from §6",re.search(r"等概率替换为 ([0-9.]+)",board[507])[1],"mm")
